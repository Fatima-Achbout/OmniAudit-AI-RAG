"""Service settings, read from environment variables (defaults suit a local demo)."""

import os
import re
from dataclasses import dataclass, field
from typing import Literal

Storage = Literal["memory", "minio"]

_BUCKET_NAME = re.compile(r"^[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]$")
"""S3 bucket naming rules (3 to 63 characters, lower case, digits, dots and hyphens)."""


@dataclass(frozen=True)
class Settings:
    max_upload_bytes: int = 20 * 1024 * 1024
    """Largest accepted PDF (``DOC_SERVICE_MAX_UPLOAD_MB``, default 20)."""
    store_size: int = 200
    """Results kept in memory, oldest dropped first (``DOC_SERVICE_STORE_SIZE``, default 200);
    with MinIO storage, only the correspondence tables of masked values are bounded by it."""
    pii_masking: bool = True
    """Mask personal data in the page text (``DOC_SERVICE_PII_MASKING``, default true); see
    docs/privacy.md. Turn off only for local debugging."""
    storage: Storage = "memory"
    """Where results are kept (``DOC_SERVICE_STORAGE``): ``memory`` (default, lost on restart)
    or ``minio``; see docs/storage.md."""
    minio_endpoint: str = "localhost:9000"
    """``host:port`` of the MinIO server (``DOC_SERVICE_MINIO_ENDPOINT``)."""
    minio_bucket: str = "doc-service"
    """Bucket of the service (``DOC_SERVICE_MINIO_BUCKET``), created on the first write."""
    minio_secure: bool = False
    """HTTPS to MinIO (``DOC_SERVICE_MINIO_SECURE``); required outside the local machine."""
    minio_access_key: str = field(default="", repr=False)
    """``DOC_SERVICE_MINIO_ACCESS_KEY``: from the environment only, never logged."""
    minio_secret_key: str = field(default="", repr=False)
    """``DOC_SERVICE_MINIO_SECRET_KEY``: from the environment only, never logged."""

    def __post_init__(self) -> None:
        if self.storage not in ("memory", "minio"):
            raise ValueError(f"DOC_SERVICE_STORAGE must be memory or minio, got {self.storage!r}")
        if self.storage != "minio":
            return
        if not self.pii_masking:
            raise ValueError(
                "DOC_SERVICE_PII_MASKING=false is for local debugging only and cannot be used "
                "with DOC_SERVICE_STORAGE=minio: unmasked page text would be stored"
            )
        if not self.minio_access_key or not self.minio_secret_key:
            raise ValueError(
                "DOC_SERVICE_STORAGE=minio needs DOC_SERVICE_MINIO_ACCESS_KEY and "
                "DOC_SERVICE_MINIO_SECRET_KEY"
            )
        if not self.minio_endpoint or "/" in self.minio_endpoint:
            raise ValueError(
                "DOC_SERVICE_MINIO_ENDPOINT must be host:port without scheme or path, "
                f"got {self.minio_endpoint!r}"
            )
        if _BUCKET_NAME.fullmatch(self.minio_bucket) is None or ".." in self.minio_bucket:
            raise ValueError(
                f"DOC_SERVICE_MINIO_BUCKET is not a valid bucket name: {self.minio_bucket!r}"
            )

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            max_upload_bytes=_positive_int("DOC_SERVICE_MAX_UPLOAD_MB", 20) * 1024 * 1024,
            store_size=_positive_int("DOC_SERVICE_STORE_SIZE", 200),
            pii_masking=_boolean("DOC_SERVICE_PII_MASKING", True),
            storage=_text("DOC_SERVICE_STORAGE", "memory").lower(),  # type: ignore[arg-type]
            minio_endpoint=_text("DOC_SERVICE_MINIO_ENDPOINT", "localhost:9000"),
            minio_bucket=_text("DOC_SERVICE_MINIO_BUCKET", "doc-service"),
            minio_secure=_boolean("DOC_SERVICE_MINIO_SECURE", False),
            minio_access_key=os.environ.get("DOC_SERVICE_MINIO_ACCESS_KEY", ""),
            minio_secret_key=os.environ.get("DOC_SERVICE_MINIO_SECRET_KEY", ""),
        )


def _text(name: str, default: str) -> str:
    raw = os.environ.get(name)
    if raw is None or raw.strip() == "":
        return default
    return raw.strip()


def _positive_int(name: str, default: int) -> int:
    raw = os.environ.get(name)
    if raw is None or raw.strip() == "":
        return default
    try:
        value = int(raw)
    except ValueError:
        raise ValueError(f"{name} must be a whole number, got {raw!r}") from None
    if value < 1:
        raise ValueError(f"{name} must be at least 1, got {value}")
    return value


_TRUE = ("1", "true", "yes", "on")
_FALSE = ("0", "false", "no", "off")


def _boolean(name: str, default: bool) -> bool:
    raw = os.environ.get(name)
    if raw is None or raw.strip() == "":
        return default
    value = raw.strip().lower()
    if value in _TRUE:
        return True
    if value in _FALSE:
        return False
    raise ValueError(f"{name} must be true or false, got {raw!r}")
