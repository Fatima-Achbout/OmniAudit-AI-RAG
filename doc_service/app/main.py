"""FastAPI application factory of the document intelligence service."""

from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from doc_service.app.api.errors import ErrorResponse, ServiceError

SERVICE_NAME = "doc_service"
SERVICE_VERSION = "0.1.0"


def _json(status_code: int, code: str, message: str, detail: dict | None = None) -> JSONResponse:
    body = ErrorResponse(error_code=code, message=message, detail=detail).model_dump()
    return JSONResponse(status_code=status_code, content=jsonable_encoder(body))


async def _service_error(request: Request, exc: ServiceError) -> JSONResponse:
    return _json(exc.status_code, exc.error_code, exc.message, exc.detail)


async def _validation_error(request: Request, exc: RequestValidationError) -> JSONResponse:
    errors = [
        {
            "loc": list(e.get("loc", ())),
            "msg": str(e.get("msg", "")),
            "type": str(e.get("type", "")),
        }
        for e in exc.errors()
    ]
    return _json(422, "validation_error", "Request validation failed.", {"errors": errors})


async def _http_error(request: Request, exc: StarletteHTTPException) -> JSONResponse:
    code = "not_found" if exc.status_code == 404 else f"http_{exc.status_code}"
    return _json(exc.status_code, code, str(exc.detail))


def create_app() -> FastAPI:
    """Build the FastAPI application."""
    application = FastAPI(
        title="OmniAudit doc_service",
        version=SERVICE_VERSION,
        description=(
            "Document intelligence service: PDF in, document type, validated fields, "
            "confidence and page-level evidence out."
        ),
    )
    application.add_exception_handler(ServiceError, _service_error)
    application.add_exception_handler(RequestValidationError, _validation_error)
    application.add_exception_handler(StarletteHTTPException, _http_error)

    @application.get("/health", tags=["system"])
    def health() -> dict:
        """Liveness check."""
        return {"status": "ok", "service": SERVICE_NAME, "version": SERVICE_VERSION}

    return application


app = create_app()
