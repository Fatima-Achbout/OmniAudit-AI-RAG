"""API tests for E3-S5-03 FastAPI endpoints, OpenAPI schema, and team error convention."""

from __future__ import annotations

import json
from pathlib import Path

from fastapi.testclient import TestClient

from reconciliation_service.app.api.routes import ServiceState
from reconciliation_service.app.main import create_app

REPO_ROOT = Path(__file__).resolve().parents[2]
DOC_DEMO_DIR = REPO_ROOT / "doc_service" / "data" / "demo"


def test_health_and_openapi_exposed() -> None:
    client = TestClient(create_app(ServiceState(profile="local")))
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"
    assert r.json()["service"] == "reconciliation_service"

    spec = client.get("/openapi.json")
    assert spec.status_code == 200
    assert "/reconcile" in spec.json()["paths"]
    assert "/reconcile/{dossier_id}/review" in spec.json()["paths"]


def test_reconcile_report_markdown_and_human_review_flow() -> None:
    client = TestClient(create_app(ServiceState(profile="local")))

    po = json.loads((DOC_DEMO_DIR / "demo_purchase_order.result.json").read_text(encoding="utf-8"))
    grn = json.loads((DOC_DEMO_DIR / "demo_goods_received_note.result.json").read_text(encoding="utf-8"))
    inv = json.loads((DOC_DEMO_DIR / "demo_invoice.result.json").read_text(encoding="utf-8"))

    r_post = client.post(
        "/reconcile",
        json={
            "dossier_id": "API-DEMO-01",
            "purchase_order": po,
            "goods_received_notes": [grn],
            "invoices": [inv],
        },
    )
    assert r_post.status_code == 200
    body = r_post.json()
    assert body["functional_status"] == "Écart non justifié détecté"
    assert body["human_validation_required"] is True
    assert body["assigned_role"] == "finance_manager"
    assert len(body["findings"]) == 3

    r_get = client.get("/reconcile/API-DEMO-01")
    assert r_get.status_code == 200
    assert r_get.json()["dossier_id"] == "API-DEMO-01"

    r_md = client.get("/reconcile/API-DEMO-01/markdown")
    assert r_md.status_code == 200
    assert "# Audit Report — API-DEMO-01" in r_md.text

    r_rev = client.post(
        "/reconcile/API-DEMO-01/review",
        json={
            "dossier_id": "API-DEMO-01",
            "reviewer_id": "USR-FIN-01",
            "reviewer_role": "finance_manager",
            "decision": "reject",
            "note": "Dispute approved for sending.",
            "approve_dispute_draft": True,
        },
    )
    assert r_rev.status_code == 200
    assert r_rev.json()["decision"] == "reject"

    r_list = client.get("/reconcile/API-DEMO-01/reviews")
    assert r_list.status_code == 200
    assert len(r_list.json()) == 1


def test_missing_dossier_returns_team_error_envelope() -> None:
    client = TestClient(create_app(ServiceState(profile="local")))
    r = client.get("/reconcile/UNKNOWN-999")
    assert r.status_code == 404
    err = r.json()
    assert err["error_code"] == "DOSSIER_NOT_FOUND"
    assert "message" in err
    assert "detail" in err
