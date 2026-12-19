"""Service key (``DOC_SERVICE_API_KEY``, header ``X-API-Key``)."""

import logging

import pytest
from fastapi.testclient import TestClient

from doc_service.app.config import Settings
from doc_service.app.main import create_app

KEY = "k" * 16 + "-service-key"


@pytest.fixture
def invoice(samples_dir) -> bytes:
    return (samples_dir / "invoice_001.pdf").read_bytes()


def make_client(**settings) -> TestClient:
    return TestClient(create_app(Settings(**settings)))


def extract(client, data, headers=None):
    return client.post(
        "/documents/extract",
        files={"file": ("invoice.pdf", data, "application/pdf")},
        data={"document_id": "DOC-1"},
        headers=headers or {},
    )


def test_without_a_configured_key_no_key_is_asked(invoice):
    client = make_client()

    assert extract(client, invoice).status_code == 200
    assert client.get("/documents/DOC-1").status_code == 200


@pytest.mark.parametrize("headers", [{}, {"X-API-Key": "wrong-key-of-enough-length"}])
def test_every_document_endpoint_refuses_a_missing_or_wrong_key(invoice, headers):
    client = make_client(api_key=KEY)

    for response in (
        extract(client, invoice, headers),
        client.get("/documents/DOC-1", headers=headers),
        client.get("/documents/DOC-1/pages", headers=headers),
    ):
        assert response.status_code == 401
        assert response.json() == {
            "error_code": "unauthorized",
            "message": "A valid service key is required in the X-API-Key header.",
            "detail": None,
        }


def test_the_right_key_is_accepted_and_health_stays_open(invoice):
    client = make_client(api_key=KEY)
    headers = {"X-API-Key": KEY}

    assert client.get("/health").status_code == 200
    assert extract(client, invoice, headers).status_code == 200
    assert client.get("/documents/DOC-1", headers=headers).status_code == 200
    assert client.get("/documents/DOC-1/pages", headers=headers).status_code == 200


def test_a_request_without_the_key_never_reaches_the_extraction(monkeypatch):
    """A caller without the key cannot make the service process a file (FastAPI still
    receives the upload, within the size limit of the server)."""
    from doc_service.app import service as extraction

    calls = []
    monkeypatch.setattr(extraction, "run_pipeline", lambda *a, **k: calls.append(a))
    client = make_client(api_key=KEY)

    assert extract(client, b"%PDF-1.4 not read").status_code == 401
    assert calls == []


def test_neither_key_is_logged(invoice, caplog):
    client = make_client(api_key=KEY)
    with caplog.at_level(logging.WARNING, logger="doc_service"):
        extract(client, invoice, {"X-API-Key": "wrong-key-of-enough-length"})

    assert "refused POST /documents/extract: wrong service key" in caplog.text
    assert KEY not in caplog.text and "wrong-key-of-enough-length" not in caplog.text


def test_the_key_is_declared_in_the_openapi_schema():
    schema = make_client(api_key=KEY).get("/openapi.json").json()

    assert schema["components"]["securitySchemes"]["APIKeyHeader"] == {
        "type": "apiKey",
        "description": "Service key, asked when DOC_SERVICE_API_KEY is set.",
        "in": "header",
        "name": "X-API-Key",
    }


def test_a_short_key_is_refused_at_start(monkeypatch):
    with pytest.raises(ValueError, match="at least 16 characters"):
        Settings(api_key="short")
    monkeypatch.setenv("DOC_SERVICE_API_KEY", f"  {KEY}  ")
    assert Settings.from_env().api_key == KEY


def test_the_key_is_not_in_the_settings_repr():
    assert KEY not in repr(Settings(api_key=KEY))
