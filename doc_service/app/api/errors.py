"""Team-wide error convention: every error body is an ``ErrorResponse``.

Same shape as ``rag_service`` so the other services handle both the same way.
"""

from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class ErrorResponse(BaseModel):
    """JSON body returned for every error."""

    model_config = ConfigDict(extra="forbid")

    error_code: str = Field(description="Stable machine-readable code, e.g. 'unsupported_file'.")
    message: str = Field(description="Human-readable error message.")
    detail: Optional[dict] = Field(default=None, description="Optional structured details.")


class ServiceError(Exception):
    """Raised by routes; rendered as an ``ErrorResponse`` with the given HTTP status."""

    def __init__(
        self,
        status_code: int,
        error_code: str,
        message: str,
        detail: Optional[dict] = None,
    ):
        super().__init__(message)
        self.status_code = status_code
        self.error_code = error_code
        self.message = message
        self.detail = detail
