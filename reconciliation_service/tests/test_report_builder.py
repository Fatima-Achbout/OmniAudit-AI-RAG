"""Unit tests for E3-S5-01 structured AuditReport builder and Markdown renderer."""

from __future__ import annotations

import json
from pathlib import Path

from reconciliation_service.app.agents.llm_client import FakeLLMClient
from reconciliation_service.app.clients.rag_client import MockContractClient
from reconciliation_service.app.pipeline import run_audit_workflow
from reconciliation_service.app.reporting.report_builder import (
    AuditReport,
    build_audit_report,
    render_markdown_report,
)
from reconciliation_service.app.schemas.inputs import ExtractionResult

REPO_ROOT = Path(__file__).resolve().parents[2]
DOC_DEMO_DIR = REPO_ROOT / "doc_service" / "data" / "demo"
FIXTURES_DIR = Path(__file__).resolve().parents[1] / "data" / "fixtures"


def test_build_and_render_audit_report_on_demo() -> None:
    po = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_purchase_order.result.json").read_text(encoding="utf-8")
    )
    grn = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_goods_received_note.result.json").read_text(encoding="utf-8")
    )
    inv = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_invoice.result.json").read_text(encoding="utf-8")
    )

    workflow = run_audit_workflow(
        dossier_id="DEMO-S5-01",
        purchase_order=po,
        goods_received_notes=[grn],
        invoices=[inv],
        contract_client=MockContractClient(),
        llm_client=FakeLLMClient("Atlas Composants SA invoice has 3 discrepancies requiring review."),
    )
    report = build_audit_report(workflow, model_info="deterministic-v0.2 + fake-llm")

    round_trip = AuditReport.model_validate_json(report.model_dump_json())
    assert round_trip.dossier_id == "DEMO-S5-01"
    assert round_trip.supplier_name == "Atlas Composants SA"
    assert round_trip.human_validation_required is True
    assert round_trip.evidence.traceability_ratio == "100.0%"
    assert len(round_trip.findings) == 3
    assert round_trip.draft_dispute is not None

    md = render_markdown_report(round_trip)
    assert "# Audit Report — DEMO-S5-01" in md
    assert "ROUL-6204" in md
    assert "Clause 4.2" in md
    assert "Clause 8.1" in md
    assert "Requires Human Approval" in md


def test_build_audit_report_on_compliant_case() -> None:
    payload = json.loads((FIXTURES_DIR / "case_01_compliant.json").read_text(encoding="utf-8"))
    po = ExtractionResult.model_validate(payload["purchase_order"])
    grns = [ExtractionResult.model_validate(g) for g in payload["goods_received_notes"]]
    invoices = [ExtractionResult.model_validate(i) for i in payload["invoices"]]

    workflow = run_audit_workflow(
        dossier_id="COMPLIANT-S5-01",
        purchase_order=po,
        goods_received_notes=grns,
        invoices=invoices,
        contract_client=MockContractClient(),
        llm_client=FakeLLMClient("Compliant 3-way match."),
    )
    report = build_audit_report(workflow)

    assert report.functional_status == "Conforme — à approuver"
    assert report.assigned_role == "ap_analyst"
    assert report.draft_dispute is None
    assert "No discrepancies detected." in render_markdown_report(report)
