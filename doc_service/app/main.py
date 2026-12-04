"""FastAPI application factory of the document intelligence service."""

import logging

from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from doc_service.app.api.errors import ErrorResponse, ServiceError
from doc_service.app.api.routes import router
from doc_service.app.assist.fallback import ModelFallback
from doc_service.app.assist.ollama import OllamaClient
from doc_service.app.config import Settings
from doc_service.app.extraction.ocr import OcrEngine
from doc_service.app.privacy.detector import PiiDetector, default_detector
from doc_service.app.privacy.masking import PiiVault
from doc_service.app.store import DocumentStore, MemoryStore, StorageError

logger = logging.getLogger("doc_service")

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


async def _storage_error(request: Request, exc: StorageError) -> JSONResponse:
    """Storage unreachable or unreadable: logged (operation and cause, no content), reported
    as temporarily unavailable."""
    logger.warning("%s on %s %s", exc, request.method, request.url.path)
    return _json(
        503,
        "storage_unavailable",
        "The result storage is unavailable; try again later.",
        {"document_id": exc.document_id},
    )


async def _http_error(request: Request, exc: StarletteHTTPException) -> JSONResponse:
    code = "not_found" if exc.status_code == 404 else f"http_{exc.status_code}"
    return _json(exc.status_code, code, str(exc.detail))


async def _unexpected_error(request: Request, exc: Exception) -> JSONResponse:
    """Anything else: logged with its trace, reported without internals."""
    logger.exception("unexpected error on %s %s", request.method, request.url.path)
    return _json(500, "internal_error", "Unexpected error; see the service log.")


def _configure_logging() -> None:
    """Show the service's own log lines (uvicorn only configures its loggers). No file
    content or field value is logged: ids, types, counts and durations only."""
    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter("%(levelname)s:     [doc_service] %(message)s"))
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
        logger.propagate = False


def _default_store(settings: Settings) -> DocumentStore:
    if settings.storage == "memory":
        return MemoryStore(settings.store_size)
    from doc_service.app.minio_store import MinioStore

    host = settings.minio_endpoint.rsplit(":", 1)[0].strip("[]")
    if not settings.minio_secure and host not in ("localhost", "127.0.0.1", "::1"):
        logger.warning(
            "MinIO at %s is reached without TLS: set DOC_SERVICE_MINIO_SECURE=true outside a "
            "private network",
            settings.minio_endpoint,
        )
    return MinioStore.from_settings(settings)


def _default_assistant(settings: Settings, detector: PiiDetector | None) -> ModelFallback | None:
    if not settings.llm_fallback or detector is None:
        return None
    client = OllamaClient(settings.ollama_url, settings.ollama_model, settings.llm_timeout_s)
    logger.info("local model fallback on: %s at %s", client.model, client.base_url)
    return ModelFallback(client, detector)


def create_app(
    settings: Settings | None = None,
    ocr_engine: OcrEngine | None = None,
    pii_detector: PiiDetector | None = None,
    store: DocumentStore | None = None,
    assistant: ModelFallback | None = None,
) -> FastAPI:
    """Build the FastAPI application.

    ``settings`` default to the environment (``Settings.from_env``); ``ocr_engine`` defaults to
    the shared RapidOCR engine, loaded on the first scanned page; ``pii_detector`` defaults to
    the shared personal-data detector, loaded on the first extraction (unused when
    ``settings.pii_masking`` is off); ``store`` defaults to the one ``settings.storage`` names;
    ``assistant`` (the local-model fallback) defaults to Ollama when ``settings.llm_fallback`` is
    on, and to none otherwise. The service does not contact Ollama at start.
    """
    settings = settings or Settings.from_env()
    _configure_logging()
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
    application.add_exception_handler(StorageError, _storage_error)
    application.add_exception_handler(StarletteHTTPException, _http_error)
    application.add_exception_handler(Exception, _unexpected_error)
    application.state.settings = settings
    application.state.store = store if store is not None else _default_store(settings)
    application.state.ocr_engine = ocr_engine
    application.state.pii_detector = (
        (pii_detector or default_detector()) if settings.pii_masking else None
    )
    application.state.pii_vault = PiiVault(settings.store_size)
    application.state.assistant = (
        assistant
        if assistant is not None
        else _default_assistant(settings, application.state.pii_detector)
    )
    application.include_router(router)

    @application.get("/health", tags=["system"])
    def health() -> dict:
        """Liveness check."""
        return {"status": "ok", "service": SERVICE_NAME, "version": SERVICE_VERSION}

    return application


app = create_app()
