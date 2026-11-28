"""MinIO-backed DocumentSource; the 'minio' package is imported lazily in load()."""

import re
from typing import Any, Callable, List, Optional

from rag_service.app.ingestion.loader import (
    DocumentSource,
    Page,
    PyMuPDFSource,
    parse_marked_text,
)

_OBJECT_KEY_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9/_.-]*\.(pdf|txt)$")
_NOT_FOUND_CODES = {"NoSuchKey", "NoSuchBucket", "NoSuchObject"}


def _validate_object_key(object_key: Any) -> str:
    if (
        not isinstance(object_key, str)
        or not _OBJECT_KEY_RE.fullmatch(object_key)
        or ".." in object_key.split("/")
    ):
        raise ValueError(f"invalid MinIO object key: {object_key!r}")
    return object_key


def _default_client_factory(settings: Any) -> Any:
    try:
        from minio import Minio  # type: ignore
    except ImportError as exc:
        raise ImportError(
            "the minio package is required to read contracts from MinIO (pip install minio)"
        ) from exc
    if Minio is None:  # defensive
        raise ImportError("the minio package is required to read contracts from MinIO")
    return Minio(
        settings.MINIO_ENDPOINT,
        access_key=settings.MINIO_ACCESS_KEY,
        secret_key=settings.MINIO_SECRET_KEY,
        secure=settings.MINIO_SECURE,
    )


def _is_not_found(exc: BaseException) -> bool:
    return getattr(exc, "code", None) in _NOT_FOUND_CODES


class MinioSource(DocumentSource):
    def __init__(
        self,
        object_key: str,
        settings: Any,
        client_factory: Optional[Callable[[Any], Any]] = None,
    ):
        self.object_key = _validate_object_key(object_key)
        self.settings = settings
        self.client_factory = client_factory or _default_client_factory

    def _read_bytes(self) -> bytes:
        bucket = self.settings.MINIO_BUCKET
        client = self.client_factory(self.settings)
        try:
            response = client.get_object(bucket, self.object_key)
        except FileNotFoundError:
            raise FileNotFoundError(
                f"MinIO object not found: bucket={bucket!r} key={self.object_key!r}"
            ) from None
        except Exception as exc:
            if _is_not_found(exc):
                raise FileNotFoundError(
                    f"MinIO object not found: bucket={bucket!r} key={self.object_key!r}"
                ) from None
            raise
        try:
            return response.read()
        finally:
            try:
                response.close()
            finally:
                response.release_conn()

    def load(self, contract_id: str) -> List[Page]:
        data = self._read_bytes()
        if self.object_key.endswith(".pdf"):
            return PyMuPDFSource(pdf_bytes=data).load(contract_id)
        text = data.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
        return parse_marked_text(text)
