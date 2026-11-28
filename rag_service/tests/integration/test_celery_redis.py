"""Celery <-> Redis: a real broker/backend and an in-process worker run ingest_contract_task."""

import pytest

_TASK_TIMEOUT_S = 60
_CONTRACT_ID = "CTR-IT-CELERY"
_SAMPLE = "contract_fr_001.txt"


@pytest.fixture
def ingest_worker(celery_real):
    """Local components shared with an in-process worker consuming a private queue."""
    from celery.contrib.testing.worker import start_worker

    from rag_service.app.components import build_local_components, reset_components, set_components
    from rag_service.app.config import Settings

    celery_app, queue = celery_real
    components = build_local_components(Settings.from_env({}))
    set_components(components)
    # Registers the task on the app before the worker starts.
    from rag_service.app.tasks.ingest import ingest_contract_task

    try:
        with start_worker(
            celery_app,
            pool="solo",
            perform_ping_check=False,
            loglevel="error",
            queues=queue,
            shutdown_timeout=30.0,
        ):
            yield ingest_contract_task, queue, components
    finally:
        reset_components()


def _submit(task, queue: str):
    return task.apply_async(
        args=[_CONTRACT_ID, "sample", _SAMPLE],
        kwargs={"supplier_id": "SUP-001", "language": "fr"},
        queue=queue,
    )


@pytest.mark.integration
def test_worker_runs_ingest_task_to_success(ingest_worker):
    task, queue, components = ingest_worker
    result = _submit(task, queue)
    try:
        summary = result.get(timeout=_TASK_TIMEOUT_S)
        assert result.status == "SUCCESS"
        assert summary["contract_id"] == _CONTRACT_ID
        assert summary["chunks_indexed"] > 0
        assert summary["language"] == "fr"
        stored = components.vector_store.get_clauses(_CONTRACT_ID)
        assert len(stored) == summary["chunks_indexed"]
        numbers = {chunk.clause_number for chunk in stored}
        assert {"5.1", "8.1"} <= numbers
        hits, found = components.retriever.search(_CONTRACT_ID, "délai de paiement des factures")
        assert found is True and hits
    finally:
        result.forget()
        components.vector_store.delete_contract(_CONTRACT_ID)
        components.fulltext_index.delete_contract(_CONTRACT_ID)


@pytest.mark.integration
def test_ingest_task_is_idempotent_through_the_broker(ingest_worker):
    task, queue, components = ingest_worker
    first = _submit(task, queue)
    second = _submit(task, queue)
    try:
        first_summary = first.get(timeout=_TASK_TIMEOUT_S)
        second_summary = second.get(timeout=_TASK_TIMEOUT_S)
        assert first.id != second.id
        assert first.status == "SUCCESS" and second.status == "SUCCESS"
        count = first_summary["chunks_indexed"]
        assert second_summary["chunks_indexed"] == count > 0
        assert len(components.vector_store.get_clauses(_CONTRACT_ID)) == count
        in_fulltext = sum(
            1
            for chunk in components.fulltext_index._chunks.values()
            if chunk.contract_id == _CONTRACT_ID
        )
        assert in_fulltext == count
    finally:
        first.forget()
        second.forget()
        components.vector_store.delete_contract(_CONTRACT_ID)
        components.fulltext_index.delete_contract(_CONTRACT_ID)
