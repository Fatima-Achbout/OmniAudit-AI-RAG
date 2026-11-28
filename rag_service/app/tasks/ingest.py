"""Asynchronous contract ingestion (B6). Delegates to ``indexing.run_ingestion`` (B9)."""

from typing import Any, Dict, Optional, Tuple

from rag_service.app.api.schemas import IngestRequest
from rag_service.app.components import get_components, make_source
from rag_service.app.indexing import run_ingestion
from rag_service.app.tasks.celery_app import celery_app


@celery_app.task(name="rag_service.ingest_contract")
def ingest_contract_task(
    contract_id: str,
    source_type: str,
    source_ref: str,
    supplier_id: Optional[str] = None,
    language: Optional[str] = None,
) -> Dict[str, Any]:
    components = get_components()
    source = make_source(source_type, source_ref, components.settings)
    return run_ingestion(
        contract_id,
        supplier_id,
        source,
        components.embedder,
        components.vector_store,
        components.fulltext_index,
        components.settings,
        language=language,
    )


def submit_ingestion(
    contract_id: str, request: IngestRequest
) -> Tuple[str, str, Optional[Dict[str, Any]]]:
    """Queue an ingestion; returns (task_id, status, summary or None while pending)."""
    result = ingest_contract_task.apply_async(
        args=[contract_id, request.source_type, request.source_ref],
        kwargs={"supplier_id": request.supplier_id, "language": request.language},
    )
    status = str(result.status)
    summary = result.result if status == "SUCCESS" else None
    return str(result.id), status, summary
