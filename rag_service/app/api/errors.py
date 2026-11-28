"""Team-wide error convention (B6): every error body is an ``ErrorResponse``."""

from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class ErrorResponse(BaseModel):
    """JSON body returned for every error."""

    model_config = ConfigDict(extra="forbid")

    error_code: str = Field(
        description="Stable machine-readable error code, e.g. 'contract_not_found'."
    )
    message: str = Field(description="Human-readable error message.")
    detail: Optional[dict] = Field(
        default=None, description="Optional structured details about the error."
    )


def error(code: str, message: str, detail: Optional[dict] = None) -> ErrorResponse:
    """Build an ``ErrorResponse``."""
    return ErrorResponse(error_code=code, message=message, detail=detail)


class ServiceError(Exception):
    """Exception for routers to raise; an exception handler renders it as ``ErrorResponse``."""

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

    def to_response(self) -> ErrorResponse:
        return error(self.error_code, self.message, self.detail)
