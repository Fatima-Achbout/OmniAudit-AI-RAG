"""REST endpoints: extract a PDF, read a stored result, read the text of its pages."""

import hashlib
import logging
import time
from typing import Annotated

from fastapi import APIRouter, File, Form, Path, Request, UploadFile

from doc_service.app.api.errors import ErrorResponse, ServiceError
from doc_service.app.extraction.errors import ExtractionError
from doc_service.app.pipeline import run_pipeline
from doc_service.app.schemas.pages import DocumentPages, PageText
from doc_service.app.schemas.result import ExtractionResult
from doc_service.app.store import DocumentStore, StoredDocument

DOCUMENT_ID_PATTERN = r"^[A-Za-z0-9_-]{1,64}$"
"""Same format as ``contract_id`` in rag_service."""

logger = logging.getLogger("doc_service")
router = APIRouter(tags=["documents"])

DocumentIdPath = Annotated[
    str,
    Path(
        pattern=DOCUMENT_ID_PATTERN,
        description="Document identifier, 1 to 64 characters among letters, digits, '_' and '-'.",
    ),
]

_UNREADABLE_STATUS = {
    "invalid_pdf": 422,
    "encrypted_pdf": 422,
    "empty_pdf": 422,
    "too_many_pages": 422,
    "ocr_failed": 500,
}
_NOT_FOUND = {404: {"model": ErrorResponse, "description": "No result stored for this id."}}
_VALIDATION = {422: {"model": ErrorResponse, "description": "Request validation error."}}


@router.post(
    "/documents/extract",
    response_model=ExtractionResult,
    summary="Extract a PDF",
    description=(
        "Reads an invoice, purchase order or goods received note (native or scanned PDF) and "
        "returns its type, typed fields with status, confidence and page evidence, and the "
        "issues to review. The result is stored under `document_id` (given, or derived from "
        "the file content). Sending the same file again with the same id returns the stored "
        "result; another file under an id already used is refused (409)."
    ),
    responses={
        409: {"model": ErrorResponse, "description": "Id already used for another file."},
        413: {"model": ErrorResponse, "description": "File larger than the limit."},
        422: {
            "model": ErrorResponse,
            "description": "Request validation error, or a file that is not a readable PDF "
            "(invalid_pdf, encrypted_pdf, empty_pdf, too_many_pages).",
        },
        500: {"model": ErrorResponse, "description": "OCR failed (ocr_failed)."},
    },
)
def extract_document(
    request: Request,
    file: Annotated[UploadFile, File(description="The PDF to read.")],
    document_id: Annotated[
        str | None,
        Form(
            pattern=DOCUMENT_ID_PATTERN,
            description="Identifier chosen by the caller; default `doc-` + 16 hex characters "
            "of the file's SHA-256, so the same file always gets the same id.",
        ),
    ] = None,
) -> ExtractionResult:
    settings = request.app.state.settings
    store: DocumentStore = request.app.state.store
    data = file.file.read(settings.max_upload_bytes + 1)
    if len(data) > settings.max_upload_bytes:
        raise ServiceError(
            413,
            "file_too_large",
            f"The file is larger than {settings.max_upload_bytes} bytes.",
            {"max_bytes": settings.max_upload_bytes},
        )
    sha256 = hashlib.sha256(data).hexdigest()
    document_id = document_id or f"doc-{sha256[:16]}"

    existing = store.get(document_id)
    if existing is not None:
        return _same_file(existing, document_id, sha256).result

    started = time.perf_counter()
    try:
        processed = run_pipeline(data, document_id, engine=request.app.state.ocr_engine)
    except ExtractionError as exc:
        raise ServiceError(
            _UNREADABLE_STATUS[exc.code], exc.code, exc.message, {"document_id": document_id}
        ) from exc
    elapsed_ms = round((time.perf_counter() - started) * 1000)

    result = processed.result
    pages = tuple(
        PageText(
            number=page.number,
            width=page.width,
            height=page.height,
            kind=page.kind,
            text_source=page.text_source,
            text=page.text,
        )
        for page in processed.content.pages
    )
    stored = store.put(document_id, StoredDocument(sha256=sha256, result=result, pages=pages))
    logger.info(
        "extracted %s: %s, %d page(s), %d issue(s), %d ms",
        document_id,
        result.document_type,
        len(result.pages),
        len(result.issues),
        elapsed_ms,
    )
    return _same_file(stored, document_id, sha256).result


@router.get(
    "/documents/{document_id}",
    response_model=ExtractionResult,
    summary="Stored extraction result",
    responses={**_NOT_FOUND, **_VALIDATION},
)
def get_document(request: Request, document_id: DocumentIdPath) -> ExtractionResult:
    return _stored(request, document_id).result


@router.get(
    "/documents/{document_id}/pages",
    response_model=DocumentPages,
    summary="Text of each page",
    description=(
        "Text of every page as read (native text or OCR), 1-based, for services that reuse "
        "the reading layer (e.g. rag_service for a scanned contract)."
    ),
    responses={**_NOT_FOUND, **_VALIDATION},
)
def get_pages(request: Request, document_id: DocumentIdPath) -> DocumentPages:
    stored = _stored(request, document_id)
    return DocumentPages(document_id=document_id, pages=list(stored.pages))


def _stored(request: Request, document_id: str) -> StoredDocument:
    stored = request.app.state.store.get(document_id)
    if stored is None:
        raise ServiceError(
            404,
            "document_not_found",
            f"No result stored for document '{document_id}'.",
            {"document_id": document_id},
        )
    return stored


def _same_file(stored: StoredDocument, document_id: str, sha256: str) -> StoredDocument:
    if stored.sha256 != sha256:
        raise ServiceError(
            409,
            "document_id_conflict",
            f"Document id '{document_id}' is already used for another file.",
            {"document_id": document_id},
        )
    return stored
