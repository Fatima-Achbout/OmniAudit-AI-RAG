"""Asynchronous extraction (``DOC_SERVICE_QUEUE=celery``): endpoints, states and settings.

Most tests run Celery in eager mode (the task runs inside the request, states kept in
memory). Tests marked ``integration`` use a real Redis and a worker thread (see docs/queue.md).
"""

import hashlib
import os
import time
import uuid

import pytest
from fastapi.testclient import TestClient
from kombu.exceptions import OperationalError

from doc_service.app import jobs
from doc_service.app import service as extraction
from doc_service.app.config import Settings
from doc_service.app.main import create_app
from doc_service.app.store import MemoryStore, StorageError

KEY = "k" * 16 + "-service-key"
MINIO = {"storage": "minio", "minio_access_key": "access-key", "minio_secret_key": "secret-key"}


@pytest.fixture(autouse=True)
def _empty_eager_states():
    """In eager mode Celery keeps the states in one dictionary per process (one service per
    process in use); emptied so the tests do not see each other's."""
    from celery.backends.cache import _DUMMY_CLIENT_CACHE

    _DUMMY_CLIENT_CACHE.clear()
    yield
    _DUMMY_CLIENT_CACHE.clear()


@pytest.fixture
def invoice(samples_dir) -> bytes:
    return (samples_dir / "invoice_001.pdf").read_bytes()


@pytest.fixture
def order(samples_dir) -> bytes:
    return (samples_dir / "purchase_order_001.pdf").read_bytes()


def eager_client(**settings) -> TestClient:
    return TestClient(create_app(Settings(queue="celery", celery_eager=True, **settings)))


def send(client, data, document_id=None, headers=None):
    return client.post(
        "/documents/extract/async",
        files={"file": ("doc.pdf", data, "application/pdf")},
        data={"document_id": document_id} if document_id else {},
        headers=headers or {},
    )


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


# ------------------------------------------------------------------ queue off


def test_without_the_queue_the_async_endpoint_is_refused(client, invoice):
    response = send(client, invoice, "DOC-1")

    assert response.status_code == 503
    assert response.json()["error_code"] == "queue_disabled"
    assert client.get("/documents/DOC-1").status_code == 404


def test_without_the_queue_the_status_tells_what_is_stored(client, invoice):
    client.post(
        "/documents/extract",
        files={"file": ("doc.pdf", invoice, "application/pdf")},
        data={"document_id": "DOC-1"},
    )

    assert client.get("/documents/DOC-1/status").json() == {
        "document_id": "DOC-1",
        "task_id": "doc-service-extract-DOC-1",
        "status": "completed",
        "error_code": None,
        "message": None,
    }
    assert client.get("/documents/DOC-2/status").json()["error_code"] == "document_not_found"


# ------------------------------------------------------------------ eager mode


def test_a_queued_extraction_gives_the_result_of_the_synchronous_endpoint(client, invoice):
    queued = eager_client()

    response = send(queued, invoice, "DOC-1")

    assert response.status_code == 200  # eager: finished within the request
    assert response.json()["status"] == "completed"
    direct = client.post(
        "/documents/extract",
        files={"file": ("doc.pdf", invoice, "application/pdf")},
        data={"document_id": "DOC-1"},
    )
    assert queued.get("/documents/DOC-1").json() == direct.json()
    assert (
        queued.get("/documents/DOC-1/pages").json() == client.get("/documents/DOC-1/pages").json()
    )
    assert queued.get("/documents/DOC-1/status").json()["status"] == "completed"


def test_the_default_id_comes_from_the_file(invoice):
    response = send(eager_client(), invoice)

    assert response.json()["document_id"] == f"doc-{sha(invoice)[:16]}"


def test_an_unreadable_file_is_reported_failed_with_the_synchronous_code():
    client = eager_client()

    response = send(client, b"not a pdf", "DOC-1")

    assert response.status_code == 200
    assert response.json() == {
        "document_id": "DOC-1",
        "task_id": "doc-service-extract-DOC-1",
        "status": "failed",
        "error_code": "invalid_pdf",
        "message": response.json()["message"],
    }
    assert client.get("/documents/DOC-1/status").json()["error_code"] == "invalid_pdf"
    assert client.get("/documents/DOC-1").status_code == 404


def test_a_failed_extraction_is_sent_again(invoice, monkeypatch):
    client = eager_client()
    real = extraction.run_pipeline

    def broken(*args, **kwargs):
        raise StorageError("DOC-1", "put DOC-1: unreachable")

    monkeypatch.setattr(extraction, "run_pipeline", broken)
    assert send(client, invoice, "DOC-1").json()["error_code"] == "storage_unavailable"

    monkeypatch.setattr(extraction, "run_pipeline", real)
    assert send(client, invoice, "DOC-1").json()["status"] == "completed"
    assert client.get("/documents/DOC-1").status_code == 200


def test_an_unexpected_error_is_reported_without_internals(invoice, monkeypatch):
    def crash(*args, **kwargs):
        raise RuntimeError("secret detail")

    monkeypatch.setattr(extraction, "run_pipeline", crash)
    client = eager_client()

    body = send(client, invoice, "DOC-1").json()

    assert (body["status"], body["error_code"]) == ("failed", "internal_error")
    assert "secret" not in body["message"]
    assert client.get("/documents/DOC-1/status").json() == body


def test_a_stored_document_is_not_extracted_again(invoice, monkeypatch):
    client = eager_client()
    send(client, invoice, "DOC-1")
    calls = []
    monkeypatch.setattr(extraction, "run_pipeline", lambda *a, **k: calls.append(a))

    response = send(client, invoice, "DOC-1")

    assert (response.status_code, response.json()["status"]) == (200, "completed")
    assert calls == []


def test_another_file_under_a_used_id_is_refused(invoice, order):
    client = eager_client()
    send(client, invoice, "DOC-1")

    response = send(client, order, "DOC-1")

    assert response.status_code == 409
    assert response.json()["error_code"] == "document_id_conflict"
    assert client.get("/documents/DOC-1").json()["document_type"] == "invoice"


@pytest.mark.parametrize(("state", "status"), [(jobs.QUEUED, "queued"), (jobs.RUNNING, "running")])
def test_a_document_waiting_in_the_queue(invoice, order, monkeypatch, state, status):
    """The same file sent again is not sent twice; another file under its id is refused."""
    client = eager_client()
    celery = client.app.state.celery
    celery.backend.store_result(jobs.task_id_for("DOC-1"), {"sha256": sha(invoice)}, state)
    sent = []
    monkeypatch.setattr(celery.tasks[jobs.TASK_NAME], "apply_async", lambda *a, **k: sent.append(a))

    again = send(client, invoice, "DOC-1")
    other = send(client, order, "DOC-1")

    assert (again.status_code, again.json()["status"]) == (202, status)
    assert sent == []
    assert other.status_code == 409
    assert other.json()["message"] == "Document id 'DOC-1' is already queued for another file."
    assert client.get("/documents/DOC-1/status").json()["status"] == status


def test_a_document_sent_to_a_real_queue_answers_202(invoice, monkeypatch):
    """Without eager mode the request returns before the extraction (simulated: the send
    succeeds but no worker runs)."""
    client = eager_client()
    celery = client.app.state.celery
    sent = []
    monkeypatch.setattr(celery.tasks[jobs.TASK_NAME], "apply_async", lambda *a, **k: sent.append(k))

    response = send(client, invoice, "DOC-1")

    assert response.status_code == 202
    assert response.json()["status"] == "queued"
    assert client.get("/documents/DOC-1").status_code == 404
    # Logs and monitoring tools show the id and the size, never the file.
    assert sent[0]["argsrepr"] == f"('DOC-1', '<pdf, {len(invoice)} bytes>')"
    assert sent[0]["task_id"] == "doc-service-extract-DOC-1"


def test_a_document_sent_again_after_a_failure_shows_its_new_state(monkeypatch):
    """The finished state of the first try is not kept in a cache."""
    client = eager_client()
    assert send(client, b"not a pdf", "DOC-1").json()["status"] == "failed"
    celery = client.app.state.celery
    monkeypatch.setattr(celery.tasks[jobs.TASK_NAME], "apply_async", lambda *a, **k: None)

    again = send(client, b"not a pdf", "DOC-1")

    assert (again.status_code, again.json()["status"]) == (202, "queued")
    assert client.get("/documents/DOC-1/status").json()["status"] == "queued"


def test_a_send_that_fails_leaves_no_queued_state(invoice, monkeypatch):
    client = eager_client()
    celery = client.app.state.celery

    def down(*args, **kwargs):
        raise OperationalError("broker down")

    monkeypatch.setattr(celery.tasks[jobs.TASK_NAME], "apply_async", down)

    response = send(client, invoice, "DOC-1")

    assert response.status_code == 503
    assert response.json()["error_code"] == "queue_unavailable"
    assert client.get("/documents/DOC-1/status").status_code == 404


def test_an_unknown_document_has_no_status():
    response = eager_client().get("/documents/DOC-404/status")

    assert response.status_code == 404
    assert response.json()["error_code"] == "document_not_found"


def test_the_status_id_is_checked():
    assert eager_client().get("/documents/bad%20id/status").status_code == 422


def test_the_size_limit_applies(invoice):
    client = TestClient(
        create_app(Settings(queue="celery", celery_eager=True, max_upload_bytes=100))
    )

    response = send(client, invoice, "DOC-1")

    assert response.status_code == 413
    assert response.json()["error_code"] == "file_too_large"


def test_the_service_key_protects_the_queue_endpoints(invoice):
    client = eager_client(api_key=KEY)

    assert send(client, invoice, "DOC-1").status_code == 401
    assert client.get("/documents/DOC-1/status").status_code == 401
    assert send(client, invoice, "DOC-1", {"X-API-Key": KEY}).json()["status"] == "completed"
    assert client.get("/documents/DOC-1/status", headers={"X-API-Key": KEY}).status_code == 200


def test_the_storage_error_inside_the_task_is_reported(invoice, monkeypatch):
    client = eager_client()

    def broken_put(*args, **kwargs):
        raise StorageError("DOC-1", "put DOC-1: unreachable")

    monkeypatch.setattr(client.app.state.store, "put", broken_put)

    body = send(client, invoice, "DOC-1").json()

    assert (body["status"], body["error_code"]) == ("failed", "storage_unavailable")


# ------------------------------------------------------------------ unreachable Redis


def test_an_unreachable_redis_answers_quickly(invoice):
    """Nothing listens on port 9: 503 within seconds, for sending and for the status."""
    settings = Settings(
        queue="celery",
        celery_broker_url="redis://127.0.0.1:9/2",
        celery_result_backend="redis://127.0.0.1:9/3",
        **MINIO,
    )
    client = TestClient(create_app(settings, store=MemoryStore(10)))

    started = time.perf_counter()
    sent = send(client, invoice, "DOC-1")
    asked = client.get("/documents/DOC-1/status")

    assert time.perf_counter() - started < 30
    for response in (sent, asked):
        assert response.status_code == 503
        assert response.json()["error_code"] == "queue_unavailable"


# ------------------------------------------------------------------ settings


def test_the_queue_settings_are_checked():
    with pytest.raises(ValueError, match="off or celery"):
        Settings(queue="rabbit")  # type: ignore[arg-type]
    with pytest.raises(ValueError, match="needs DOC_SERVICE_STORAGE=minio"):
        Settings(queue="celery")
    with pytest.raises(ValueError, match="redis:// or rediss://"):
        Settings(queue="celery", celery_broker_url="amqp://localhost", **MINIO)
    assert Settings(queue="celery", celery_eager=True).storage == "memory"


def test_the_queue_settings_come_from_the_environment(monkeypatch):
    monkeypatch.setenv("DOC_SERVICE_QUEUE", "Celery")
    monkeypatch.setenv("DOC_SERVICE_CELERY_EAGER", "true")
    monkeypatch.setenv("DOC_SERVICE_CELERY_BROKER_URL", "redis://:password-1@redis:6379/4")

    settings = Settings.from_env()

    assert (settings.queue, settings.celery_eager) == ("celery", True)
    assert settings.celery_broker_url == "redis://:password-1@redis:6379/4"
    assert settings.celery_result_backend == "redis://localhost:6379/3"
    assert "password-1" not in repr(settings)


def test_the_worker_refuses_to_start_without_the_queue(monkeypatch):
    import importlib
    import sys

    monkeypatch.delenv("DOC_SERVICE_QUEUE", raising=False)
    sys.modules.pop("doc_service.app.worker", None)
    with pytest.raises(RuntimeError, match="DOC_SERVICE_QUEUE=celery"):
        importlib.import_module("doc_service.app.worker")
    sys.modules.pop("doc_service.app.worker", None)


# ------------------------------------------------------------------ real Redis


@pytest.fixture
def redis_settings() -> Settings:
    """A real Redis (``DOC_SERVICE_TEST_REDIS_URL``, default local port 6379, databases 14 and
    15); skipped when none answers."""
    import redis

    base = os.environ.get("DOC_SERVICE_TEST_REDIS_URL", "redis://localhost:6379").rstrip("/")
    try:
        redis.Redis.from_url(f"{base}/14", socket_connect_timeout=2).ping()
    except redis.exceptions.RedisError:
        pytest.skip("a Redis server is needed (docker compose up -d redis)")
    return Settings(
        queue="celery",
        celery_broker_url=f"{base}/14",
        celery_result_backend=f"{base}/15",
        **MINIO,
    )


@pytest.mark.integration
def test_real_redis_and_worker(redis_settings, invoice, client):
    """API and worker thread share one in-memory store here; in service they share MinIO."""
    from celery.contrib.testing.worker import start_worker

    api = TestClient(create_app(redis_settings, store=MemoryStore(10)))
    celery = api.app.state.celery
    document_id = f"TEST-{uuid.uuid4().hex[:12]}"
    broken_id = f"TEST-{uuid.uuid4().hex[:12]}"

    first = send(api, invoice, document_id)
    assert (first.status_code, first.json()["status"]) == (202, "queued")
    assert send(api, b"not a pdf", broken_id).status_code == 202
    assert api.get(f"/documents/{document_id}/status").json()["status"] == "queued"

    with start_worker(celery, pool="solo", perform_ping_check=False, shutdown_timeout=30):
        deadline = time.monotonic() + 120
        states = {}
        while time.monotonic() < deadline:
            states = {
                name: api.get(f"/documents/{name}/status").json()["status"]
                for name in (document_id, broken_id)
            }
            if all(state in ("completed", "failed") for state in states.values()):
                break
            time.sleep(0.2)

    assert states == {document_id: "completed", broken_id: "failed"}
    assert api.get(f"/documents/{broken_id}/status").json()["error_code"] == "invalid_pdf"
    direct = client.post(
        "/documents/extract",
        files={"file": ("doc.pdf", invoice, "application/pdf")},
        data={"document_id": document_id},
    )
    assert api.get(f"/documents/{document_id}").json() == direct.json()
    for name in (document_id, broken_id):
        celery.AsyncResult(jobs.task_id_for(name)).forget()
