"""Service settings, read from environment variables (defaults suit a local demo)."""

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    max_upload_bytes: int = 20 * 1024 * 1024
    """Largest accepted PDF (``DOC_SERVICE_MAX_UPLOAD_MB``, default 20)."""
    store_size: int = 200
    """Results kept in memory, oldest dropped first (``DOC_SERVICE_STORE_SIZE``, default 200)."""
    pii_masking: bool = True
    """Mask personal data in the page text (``DOC_SERVICE_PII_MASKING``, default true); see
    docs/privacy.md. Turn off only for local debugging."""

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            max_upload_bytes=_positive_int("DOC_SERVICE_MAX_UPLOAD_MB", 20) * 1024 * 1024,
            store_size=_positive_int("DOC_SERVICE_STORE_SIZE", 200),
            pii_masking=_boolean("DOC_SERVICE_PII_MASKING", True),
        )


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
