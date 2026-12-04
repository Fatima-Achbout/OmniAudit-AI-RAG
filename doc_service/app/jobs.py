"""Asynchronous extraction through Celery (``DOC_SERVICE_QUEUE=celery``); see docs/queue.md.

The API sends the PDF to a Celery worker and answers at once with a status; the worker runs
``service.extract_and_store``, the same function as the synchronous endpoint, and stores the
result in the shared storage (MinIO), where ``GET /documents/{id}`` reads it.

One task per document id, with a task id derived from it, so the status is asked by document
id. Before the PDF is sent, a ``QUEUED`` state holding the file's SHA-256 is written, so an id
never sent stays unknown (404) and another file sent under a busy id is refused (409).
"""

import base64
import logging
from collections.abc import Callable
from typing import Literal

import redis.exceptions
from celery import Celery, Task
from kombu.exceptions import KombuError
from pydantic import BaseModel, Field

from doc_service.app.components import Components
from doc_service.app.config import Settings
from doc_service.app.extraction.errors import ExtractionError
from doc_service.app.service import DocumentIdConflict, extract_and_store, file_hash
from doc_service.app.store import DocumentStore, StorageError

logger = logging.getLogger("doc_service")

TASK_NAME = "doc_service.extract"
QUEUE_NAME = "doc_service"
"""Celery queue of the service, apart from rag_service's."""
RESULT_TTL_S = 24 * 3600
"""Task states are kept one day; the extraction result itself stays in the storage."""

QUEUED = "QUEUED"
RUNNING = "RUNNING"
"""States written by the service (the meta holds the file's SHA-256)."""

_SEND_RETRY = {"max_retries": 2, "interval_start": 0, "interval_step": 0.5, "interval_max": 1}
"""A broker that does not answer is reported within seconds, not retried for long."""

Status = Literal["queued", "running", "completed", "failed"]


class ExtractionStatus(BaseModel):
    """Where an asynchronous extraction stands."""

    document_id: str
    task_id: str = Field(description="Celery task id, derived from the document id.")
    status: Status = Field(
        description="`queued` (waiting for a worker), `running`, `completed` (the result is "
        "at `GET /documents/{document_id}`) or `failed`."
    )
    error_code: str | None = Field(
        default=None,
        description="When failed: the code the synchronous endpoint would have returned "
        "(invalid_pdf, encrypted_pdf, empty_pdf, too_many_pages, ocr_failed, "
        "document_id_conflict, storage_unavailable) or internal_error.",
    )
    message: str | None = None


class QueueUnavailable(Exception):
    """Redis (broker or state store) cannot be reached."""


class AlreadyQueued(Exception):
    """Another file is queued or running under this document id."""

    def __init__(self, document_id: str) -> None:
        super().__init__(f"Document id '{document_id}' is already queued for another file.")
        self.document_id = document_id


_QUEUE_ERRORS = (KombuError, redis.exceptions.RedisError, OSError)


def task_id_for(document_id: str) -> str:
    return f"doc-service-extract-{document_id}"


def make_celery(settings: Settings, components: Callable[[], Components]) -> Celery:
    """Celery application of the service. ``components`` gives the parts the task uses: the
    API's own in eager mode, the worker's otherwise."""
    eager = settings.celery_eager
    app = Celery(
        "doc_service",
        broker="memory://" if eager else settings.celery_broker_url,
        backend="cache+memory://" if eager else settings.celery_result_backend,
        set_as_current=False,
    )
    app.conf.update(
        task_always_eager=eager,
        task_store_eager_result=eager,
        task_default_queue=QUEUE_NAME,
        task_serializer="json",
        result_serializer="json",
        accept_content=["json"],
        result_expires=RESULT_TTL_S,
        # One backend (one Redis connection pool) for all the API's threads instead of one per
        # thread: FastAPI runs each request in a worker thread.
        result_backend_thread_safe=True,
        # A task taken by a worker that dies is given to another one; running it twice is
        # harmless (the first stored result is kept).
        task_acks_late=True,
        task_reject_on_worker_lost=True,
        worker_prefetch_multiplier=1,
        broker_connection_retry_on_startup=True,
        broker_connection_timeout=5,
        redis_socket_connect_timeout=5,
        redis_socket_timeout=10,
        result_backend_transport_options={"retry_policy": {"max_retries": 2}},
        worker_hijack_root_logger=False,
    )

    @app.task(name=TASK_NAME, bind=True, shared=False)  # this app only, with its components
    def extract(task: Task, document_id: str, pdf_base64: str) -> dict:
        data = base64.b64decode(pdf_base64)
        task.update_state(state=RUNNING, meta={"sha256": file_hash(data)})
        return run_extraction(components(), document_id, data)

    return app


def run_extraction(components: Components, document_id: str, data: bytes) -> dict:
    """Body of the task. Expected failures are returned as a value (state SUCCESS) so the
    status gives the same code as the synchronous endpoint; anything else fails the task."""
    try:
        extract_and_store(components, data, document_id)
    except ExtractionError as exc:
        logger.info("extraction of %s failed: %s", document_id, exc.code)
        return _failed(exc.code, exc.message)
    except DocumentIdConflict as exc:
        return _failed("document_id_conflict", str(exc))
    except StorageError as exc:
        logger.warning("%s while extracting %s", exc, document_id)
        return _failed(
            "storage_unavailable", "The result storage is unavailable; send the document again."
        )
    return {"status": "completed"}


def _failed(code: str, message: str) -> dict:
    return {"status": "failed", "error_code": code, "message": message}


def submit(app: Celery, store: DocumentStore, data: bytes, document_id: str) -> ExtractionStatus:
    """Queue the extraction of ``data`` under ``document_id``, unless it is stored already or
    queued for the same file. A failed extraction is queued again (the cause may have been
    passing, e.g. the storage)."""
    sha256 = file_hash(data)
    task_id = task_id_for(document_id)
    existing = store.get(document_id)
    if existing is not None:
        if existing.sha256 != sha256:
            raise DocumentIdConflict(document_id)
        return ExtractionStatus(document_id=document_id, task_id=task_id, status="completed")
    try:
        state, info = _read_state(app, task_id)
        if state in (QUEUED, RUNNING):
            if not isinstance(info, dict) or info.get("sha256") != sha256:
                raise AlreadyQueued(document_id)
            return _from_state(document_id, state, info)
        if state != "PENDING":
            # Celery ignores any state written after SUCCESS: the old one is removed first.
            app.backend.forget(task_id)
        app.backend.store_result(task_id, {"sha256": sha256}, QUEUED)
        try:
            app.tasks[TASK_NAME].apply_async(
                (document_id, base64.b64encode(data).decode("ascii")),
                task_id=task_id,
                # Logs and monitoring show this instead of the arguments: never the file.
                argsrepr=repr((document_id, f"<pdf, {len(data)} bytes>")),
                retry=True,
                retry_policy=_SEND_RETRY,
            )
        except _QUEUE_ERRORS:
            _forget(app, task_id)
            raise
    except _QUEUE_ERRORS as exc:
        logger.warning("queue unavailable while sending %s: %s", document_id, type(exc).__name__)
        raise QueueUnavailable from exc
    logger.info("queued %s", document_id)
    return status(app, store, document_id)


def status(app: Celery | None, store: DocumentStore, document_id: str) -> ExtractionStatus | None:
    """Status of ``document_id``; ``None`` when it was never sent (or its state has expired
    and no result is stored)."""
    if store.get(document_id) is not None:
        return ExtractionStatus(
            document_id=document_id, task_id=task_id_for(document_id), status="completed"
        )
    if app is None:
        return None
    try:
        state, info = _read_state(app, task_id_for(document_id))
    except _QUEUE_ERRORS as exc:
        logger.warning("queue unavailable while reading %s: %s", document_id, type(exc).__name__)
        raise QueueUnavailable from exc
    if state == "SUCCESS" and isinstance(info, dict) and info.get("status") == "completed":
        # Done, but the result is no longer stored (removed since): nothing to show.
        return None
    return _from_state(document_id, state, info)


def _from_state(document_id: str, state: str, info: object) -> ExtractionStatus | None:
    task_id = task_id_for(document_id)
    if state in (QUEUED, "RETRY"):
        return ExtractionStatus(document_id=document_id, task_id=task_id, status="queued")
    if state in (RUNNING, "STARTED"):
        return ExtractionStatus(document_id=document_id, task_id=task_id, status="running")
    if state == "SUCCESS" and isinstance(info, dict) and info.get("status") == "failed":
        return ExtractionStatus(
            document_id=document_id,
            task_id=task_id,
            status="failed",
            error_code=str(info.get("error_code")),
            message=str(info.get("message")),
        )
    if state in ("FAILURE", "REVOKED", "SUCCESS"):
        return ExtractionStatus(
            document_id=document_id,
            task_id=task_id,
            status="failed",
            error_code="internal_error",
            message="Unexpected error; see the worker log.",
        )
    return None  # PENDING: never sent, or expired


def _read_state(app: Celery, task_id: str) -> tuple[str, object]:
    """State and its meta (or the task's return value), read from the backend each time:
    Celery's own cache would keep showing a finished state in this process after the document
    was sent again through another one."""
    meta = app.backend.get_task_meta(task_id, cache=False)
    return meta["status"], meta.get("result")


def _forget(app: Celery, task_id: str) -> None:
    try:
        app.backend.forget(task_id)
    except _QUEUE_ERRORS:
        logger.warning("could not clear the queued state of %s", task_id)
