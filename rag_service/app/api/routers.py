"""REST endpoints of the contract RAG service (B6)."""

from pathlib import Path as Path_
from typing import List

from fastapi import APIRouter, Depends, Path, Response

from rag_service.app.api.dependencies import get_service_components
from rag_service.app.api.errors import ErrorResponse, ServiceError
from rag_service.app.api.schemas import (
    AnalyzeRequest,
    AnalyzeResponse,
    AskRequest,
    AskResponse,
    ClauseOut,
    DeleteResponse,
    IngestRequest,
    IngestResponse,
    RankedChunk,
    SearchRequest,
    SearchResponse,
)
from rag_service.app.components import Components
from rag_service.app.tasks.ingest import submit_ingestion

CONTRACT_ID_PATTERN = r"^[A-Za-z0-9_-]{1,64}$"

router = APIRouter()

ContractId = Path(
    pattern=CONTRACT_ID_PATTERN,
    description="Contract identifier, 1 to 64 characters among letters, digits, '_' and '-'.",
)

_ERRORS = {
    404: {"model": ErrorResponse, "description": "Contract not indexed or source not found."},
    422: {"model": ErrorResponse, "description": "Request validation error."},
}
_ERRORS_LLM = {**_ERRORS, 502: {"model": ErrorResponse, "description": "Invalid LLM output."}}


def _require_indexed(components: Components, contract_id: str) -> None:
    if not components.vector_store.has_contract(contract_id):
        raise ServiceError(
            404,
            "contract_not_indexed",
            f"Contract '{contract_id}' is not indexed.",
            {"contract_id": contract_id},
        )


@router.post(
    "/contracts/{contract_id}/ingest",
    response_model=IngestResponse,
    status_code=202,
    summary="Ingest and index a contract",
    description=(
        "Queues preprocessing, chunking, embedding and indexing of a contract from a "
        "sample file name or a MinIO object key (never a filesystem path). Returns 202 "
        "while the task is pending and 200 when it already completed."
    ),
    responses={200: {"model": IngestResponse, "description": "Ingestion completed."}, **_ERRORS},
)
def ingest_contract(
    request: IngestRequest,
    response: Response,
    contract_id: str = ContractId,
    components: Components = Depends(get_service_components),
) -> IngestResponse:
    if request.source_type == "sample":
        # source_ref is already a validated bare file name; fail fast when it is absent.
        if not (Path_(components.settings.SAMPLES_DIR) / request.source_ref).is_file():
            raise FileNotFoundError(request.source_ref)
    try:
        task_id, status, summary = submit_ingestion(contract_id, request)
    except ValueError as exc:
        raise ServiceError(422, "validation_error", str(exc)) from exc
    completed = status == "SUCCESS"
    if completed:
        response.status_code = 200
    chunks = summary.get("chunks_indexed") if isinstance(summary, dict) else None
    return IngestResponse(
        contract_id=contract_id,
        task_id=task_id,
        status="completed" if completed else status.lower(),
        chunks_indexed=chunks,
    )


@router.get(
    "/contracts/{contract_id}/clauses",
    response_model=List[ClauseOut],
    summary="List indexed chunks of extracted clauses",
    description=(
        "Lists indexed chunks of extracted clauses: one row per indexed chunk ordered by "
        "chunk_index, with chunk_id and chunk_index set. The text is the indexed text, "
        "including the prepended heading when CHUNK_PREPEND_TITLE is on. A clause split "
        "into several windows appears once per window."
    ),
    responses=_ERRORS,
)
def list_clauses(
    contract_id: str = ContractId,
    components: Components = Depends(get_service_components),
) -> List[ClauseOut]:
    _require_indexed(components, contract_id)
    rows = components.vector_store.get_clauses(contract_id)
    return [
        ClauseOut(
            clause_number=c.clause_number,
            title=c.title,
            text=c.text,
            page_start=c.page_start,
            page_end=c.page_end,
            categories=list(c.categories),
            parent_clause=c.parent_clause,
            chunk_id=c.chunk_id,
            chunk_index=c.chunk_index,
        )
        for c in rows
    ]


@router.post(
    "/contracts/{contract_id}/search",
    response_model=SearchResponse,
    summary="Search contract chunks",
    description="Ranked chunks with vector, keyword and final scores (hybrid, vector or keyword).",
    responses=_ERRORS,
)
def search_contract(
    request: SearchRequest,
    contract_id: str = ContractId,
    components: Components = Depends(get_service_components),
) -> SearchResponse:
    _require_indexed(components, contract_id)
    chunks, evidence_found = components.retriever.search(
        contract_id,
        request.query,
        top_k=request.top_k,
        mode=request.mode,
        categories=request.categories,
    )
    return SearchResponse(
        contract_id=contract_id,
        mode=request.mode,
        results=[
            RankedChunk(
                chunk_id=c.chunk_id,
                clause_number=c.clause_number,
                page=c.page,
                text=c.text,
                vector_score=c.vector_score,
                keyword_score=c.keyword_score,
                final_score=c.final_score,
            )
            for c in chunks
        ],
        evidence_found=evidence_found,
    )


@router.post(
    "/contracts/{contract_id}/ask",
    response_model=AskResponse,
    summary="Ask a question about a contract",
    description=(
        "Grounded answer with verified citations; evidence_found is false when no "
        "supporting clause exists."
    ),
    responses=_ERRORS_LLM,
)
def ask_contract(
    request: AskRequest,
    contract_id: str = ContractId,
    components: Components = Depends(get_service_components),
) -> AskResponse:
    _require_indexed(components, contract_id)
    return components.pipeline.answer(contract_id, request.question, top_k=request.top_k)


@router.post(
    "/contracts/{contract_id}/analyze",
    response_model=AnalyzeResponse,
    summary="Analyze discrepancies against contract clauses",
    description=(
        "Returns one analysis per discrepancy with status, citations, extracted parameters "
        "and missing evidence. Human validation is always required."
    ),
    responses=_ERRORS,
)
def analyze_contract(
    request: AnalyzeRequest,
    contract_id: str = ContractId,
    components: Components = Depends(get_service_components),
) -> AnalyzeResponse:
    _require_indexed(components, contract_id)
    items = components.analyzer.analyze(
        contract_id, request.discrepancies, supplier_id=request.supplier_id
    )
    return AnalyzeResponse(contract_id=contract_id, items=items)


@router.delete(
    "/contracts/{contract_id}/index",
    response_model=DeleteResponse,
    summary="Delete a contract index",
    description="Removes the contract chunks from both the vector store and the full-text index.",
    responses=_ERRORS,
)
def delete_index(
    contract_id: str = ContractId,
    components: Components = Depends(get_service_components),
) -> DeleteResponse:
    _require_indexed(components, contract_id)
    deleted = components.vector_store.delete_contract(contract_id)
    components.fulltext_index.delete_contract(contract_id)
    return DeleteResponse(contract_id=contract_id, deleted_chunks=deleted)
