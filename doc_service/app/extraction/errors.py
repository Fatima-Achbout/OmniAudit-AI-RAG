"""Errors raised when a file cannot be read as a PDF."""

from typing import Literal

ExtractionErrorCode = Literal[
    "invalid_pdf", "encrypted_pdf", "empty_pdf", "too_many_pages", "ocr_failed"
]


class ExtractionError(Exception):
    """A PDF that cannot be processed. ``code`` is stable and safe to show to the API caller."""

    def __init__(self, code: ExtractionErrorCode, message: str):
        super().__init__(message)
        self.code = code
        self.message = message
