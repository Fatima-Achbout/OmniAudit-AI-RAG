"""API <-> MinIO: ingest contracts stored in MinIO through POST /ingest, then list clauses."""

import pytest

_PDF_PAGES = [
    [
        "Supply Agreement CTR-IT-PDF - synthetic document",
        "Article 1 - Purpose",
        "This agreement sets out the terms under which the Supplier delivers components.",
    ],
    [
        "Supply Agreement CTR-IT-PDF - synthetic document",
        "Article 2 - Payment Terms",
        "2.1 Payment deadline",
        "Invoices are payable within sixty (60) days from the invoice date.",
        "2.2 Disputed amounts",
        "The Buyer may withhold the disputed part of an invoice if the Supplier is notified in writing.",
    ],
]


def build_pdf_bytes() -> bytes:
    """A small two-page text PDF; PyMuPDF is imported only here."""
    fitz = pytest.importorskip("fitz")
    doc = fitz.open()
    try:
        for lines in _PDF_PAGES:
            page = doc.new_page()
            y = 72.0
            for line in lines:
                page.insert_text((72, y), line, fontsize=10)
                y += 18.0
        return doc.tobytes()
    finally:
        doc.close()


@pytest.fixture
def api_client(minio_area):
    """TestClient on the production app with local stores and the real MinioSource."""
    from fastapi.testclient import TestClient

    from rag_service.app.components import build_local_components, reset_components
    from rag_service.app.main import create_app

    components = build_local_components(minio_area.settings())
    client = TestClient(create_app(components))
    try:
        yield client, components
    finally:
        client.close()
        reset_components()


def _ingest(client, contract_id: str, key: str, **extra):
    from rag_service.app.tasks.celery_app import eager_mode

    body = {"source_type": "minio", "source_ref": key, **extra}
    with eager_mode():
        return client.post(f"/contracts/{contract_id}/ingest", json=body)


@pytest.mark.integration
def test_ingest_txt_from_minio_then_clauses_have_pages(minio_area, api_client, samples_dir):
    client, components = api_client
    data = (samples_dir / "contract_en_001.txt").read_bytes()
    key = minio_area.put("contract_en_001.txt", data, "text/plain")

    response = _ingest(client, "CTR-IT-TXT", key, supplier_id="SUP-IT", language="en")
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["status"] == "completed"
    assert body["chunks_indexed"] > 0

    clauses = client.get("/contracts/CTR-IT-TXT/clauses")
    assert clauses.status_code == 200
    rows = clauses.json()
    assert len(rows) == body["chunks_indexed"]
    assert all(row["page_start"] >= 1 and row["page_end"] >= row["page_start"] for row in rows)
    by_number = {row["clause_number"]: row for row in rows}
    assert by_number["2.1"]["page_start"] == 1
    assert by_number["4.2"]["page_start"] == 2
    assert by_number["5.1"]["page_start"] == 2
    assert "sixty (60) days" in by_number["5.1"]["text"]

    # Re-ingesting the same object is idempotent: same chunks, no duplicates.
    again = _ingest(client, "CTR-IT-TXT", key, supplier_id="SUP-IT", language="en")
    assert again.status_code == 200
    assert again.json()["chunks_indexed"] == body["chunks_indexed"]
    assert len(client.get("/contracts/CTR-IT-TXT/clauses").json()) == body["chunks_indexed"]

    deleted = client.delete("/contracts/CTR-IT-TXT/index")
    assert deleted.status_code == 200
    assert deleted.json()["deleted_chunks"] == body["chunks_indexed"]
    assert not components.vector_store.has_contract("CTR-IT-TXT")


@pytest.mark.integration
def test_ingest_generated_pdf_from_minio_keeps_clause_pages(minio_area, api_client):
    client, components = api_client
    key = minio_area.put("generated_contract.pdf", build_pdf_bytes(), "application/pdf")

    response = _ingest(client, "CTR-IT-PDF", key, supplier_id="SUP-IT", language="en")
    assert response.status_code == 200, response.text
    assert response.json()["chunks_indexed"] > 0

    rows = client.get("/contracts/CTR-IT-PDF/clauses").json()
    by_number = {row["clause_number"]: row for row in rows}
    assert by_number["2.1"]["page_start"] == 2
    assert by_number["2.1"]["page_end"] == 2
    assert "sixty (60) days" in by_number["2.1"]["text"]
    assert min(row["page_start"] for row in rows) == 1

    search = client.post(
        "/contracts/CTR-IT-PDF/search",
        json={"query": "invoices payable within sixty days", "top_k": 3},
    )
    assert search.status_code == 200
    payload = search.json()
    assert payload["evidence_found"] is True
    assert payload["results"][0]["clause_number"] == "2.1"
    assert payload["results"][0]["page"] == 2
    components.vector_store.delete_contract("CTR-IT-PDF")


@pytest.mark.integration
def test_ingest_missing_minio_object_returns_404(minio_area, api_client):
    client, components = api_client
    response = _ingest(client, "CTR-IT-MISSING", f"{minio_area.prefix}/does_not_exist.txt")
    assert response.status_code == 404
    assert response.json()["error_code"] == "source_not_found"
    assert not components.vector_store.has_contract("CTR-IT-MISSING")
