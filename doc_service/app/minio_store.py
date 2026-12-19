"""Results kept in MinIO (S3-compatible local storage, specification §5): the original PDF and
the extraction result with the masked page text. See docs/storage.md.

Layout in the service's bucket, one prefix per document:

- ``documents/{document_id}/original.pdf``: the file as received;
- ``documents/{document_id}/record.json``: file hash, extraction result and page text (masked;
  ``null`` when masking could not run). Written last: a document exists once its record does.

The correspondence table of masked values is never written here (docs/privacy.md).
"""

import io
import os
import threading
from typing import Any, Literal

import certifi
import urllib3
from minio import Minio
from minio.error import MinioException, S3Error
from pydantic import BaseModel, ConfigDict, Field, ValidationError

from doc_service.app.config import Settings
from doc_service.app.schemas.pages import DocumentPages
from doc_service.app.schemas.result import ExtractionResult
from doc_service.app.store import StorageError, StoredDocument

PREFIX = "documents"
_NOT_FOUND = {"NoSuchKey", "NoSuchBucket", "NoSuchObject"}
_FAILURES = (MinioException, urllib3.exceptions.HTTPError, OSError)
"""What the client raises when the server cannot be reached or refuses a request."""


class _Record(BaseModel):
    model_config = ConfigDict(extra="forbid")

    format: Literal[1] = 1
    sha256: str = Field(pattern=r"^[0-9a-f]{64}$")
    result: ExtractionResult
    pages: DocumentPages | None


def record_key(document_id: str) -> str:
    return f"{PREFIX}/{document_id}/record.json"


def original_key(document_id: str) -> str:
    return f"{PREFIX}/{document_id}/original.pdf"


def minio_client(settings: Settings) -> Minio:
    """Client with short timeouts and few retries: an unreachable server answers 503 within
    seconds instead of the client's default of minutes. No network call is made here."""
    http = urllib3.PoolManager(
        timeout=urllib3.Timeout(connect=5, read=30),
        maxsize=10,
        cert_reqs="CERT_REQUIRED",
        ca_certs=os.environ.get("SSL_CERT_FILE") or certifi.where(),
        retries=urllib3.Retry(total=2, backoff_factor=0.2, status_forcelist=[500, 502, 503, 504]),
    )
    return Minio(
        settings.minio_endpoint,
        access_key=settings.minio_access_key,
        secret_key=settings.minio_secret_key,
        secure=settings.minio_secure,
        http_client=http,
    )


class MinioStore:
    """Results in a MinIO bucket, kept until deleted (no size bound).

    Writes for one id are serialised inside the process, so two requests cannot store two
    files under one id. Several service instances on one bucket are not supported: the client
    offers no conditional write, so their checks could interleave.
    """

    def __init__(self, client: Any, bucket: str) -> None:
        self._client = client
        self._bucket = bucket
        self._write_lock = threading.Lock()
        self._bucket_ready = False

    @classmethod
    def from_settings(cls, settings: Settings) -> "MinioStore":
        return cls(minio_client(settings), settings.minio_bucket)

    def get(self, document_id: str) -> StoredDocument | None:
        data = self._read(document_id, record_key(document_id))
        if data is None:
            return None
        try:
            record = _Record.model_validate_json(data)
        except ValidationError:
            # The validation message quotes the stored values: not passed on.
            raise StorageError(
                document_id, f"stored record of {document_id} is unreadable"
            ) from None
        if record.result.document_id != document_id:
            raise StorageError(document_id, f"stored record of {document_id} names another id")
        return StoredDocument(sha256=record.sha256, result=record.result, pages=record.pages)

    def put(self, document_id: str, stored: StoredDocument, pdf: bytes) -> StoredDocument:
        record = _Record(sha256=stored.sha256, result=stored.result, pages=stored.pages)
        data = record.model_dump_json().encode("utf-8")
        with self._write_lock:
            existing = self.get(document_id)
            if existing is not None:
                return existing
            self._ensure_bucket(document_id)
            self._write(document_id, original_key(document_id), pdf, "application/pdf")
            self._write(document_id, record_key(document_id), data, "application/json")
            return stored

    def delete(self, document_id: str) -> bool:
        """Record first, so the document disappears at once, then the original PDF."""
        with self._write_lock:
            existed = self._exists(document_id, record_key(document_id))
            for key in (record_key(document_id), original_key(document_id)):
                try:
                    self._client.remove_object(self._bucket, key)
                except S3Error as exc:
                    if exc.code not in _NOT_FOUND:
                        raise _failure(document_id, "delete", exc) from None
                except _FAILURES as exc:
                    raise _failure(document_id, "delete", exc) from None
            return existed

    def original(self, document_id: str) -> bytes | None:
        """The PDF as received, or ``None``."""
        return self._read(document_id, original_key(document_id))

    def _read(self, document_id: str, key: str) -> bytes | None:
        try:
            response = self._client.get_object(self._bucket, key)
        except S3Error as exc:
            if exc.code in _NOT_FOUND:
                return None
            raise _failure(document_id, "read", exc) from None
        except _FAILURES as exc:
            raise _failure(document_id, "read", exc) from None
        try:
            return response.read()
        except _FAILURES as exc:
            raise _failure(document_id, "read", exc) from None
        finally:
            response.close()
            response.release_conn()

    def _exists(self, document_id: str, key: str) -> bool:
        try:
            self._client.stat_object(self._bucket, key)
        except S3Error as exc:
            if exc.code in _NOT_FOUND:
                return False
            raise _failure(document_id, "read", exc) from None
        except _FAILURES as exc:
            raise _failure(document_id, "read", exc) from None
        return True

    def _write(self, document_id: str, key: str, data: bytes, content_type: str) -> None:
        try:
            self._client.put_object(
                self._bucket, key, io.BytesIO(data), len(data), content_type=content_type
            )
        except _FAILURES as exc:
            raise _failure(document_id, "write", exc) from None

    def _ensure_bucket(self, document_id: str) -> None:
        if self._bucket_ready:
            return
        try:
            if not self._client.bucket_exists(self._bucket):
                self._client.make_bucket(self._bucket)
        except S3Error as exc:
            if exc.code != "BucketAlreadyOwnedByYou":  # created meanwhile by this account
                raise _failure(document_id, "bucket check", exc) from None
        except _FAILURES as exc:
            raise _failure(document_id, "bucket check", exc) from None
        self._bucket_ready = True


def _failure(document_id: str, operation: str, exc: BaseException) -> StorageError:
    """Names the error class and S3 code only: no URL, no credentials, no content."""
    code = getattr(exc, "code", None)
    cause = f"{type(exc).__name__}" + (f" {code}" if isinstance(code, str) else "")
    return StorageError(document_id, f"MinIO {operation} failed for {document_id}: {cause}")
