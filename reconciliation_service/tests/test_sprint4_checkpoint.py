"""E3-S4-03 — Sprint 4 Integration Checkpoint: evidence aggregation, risk assessment & HITL routing."""

from __future__ import annotations

import json
from pathlib import Path

from reconciliation_service.app.agents.llm_client import FakeLLMClient
from reconciliation_service.app.clients.rag_client import MockContractClient
from reconciliation_service.app.pipeline import run_audit_workflow
from reconciliation_service.app.schemas.inputs import ExtractionResult

REPO_ROOT = Path(__file__).resolve().parents[2]
DOC_DEMO_DIR = REPO_ROOT / "doc_service" / "data" / "demo"
FIXTURES_DIR = Path(__file__).resolve().parents[1] / "data" / "fixtures"


def test_sprint4_checkpoint_demo_preserves_all_evidence_and_routes_to_finance_manager() -> None:
    po = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_purchase_order.result.json").read_text(encoding="utf-8")
    )
    grn = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_goods_received_note.result.json").read_text(encoding="utf-8")
    )
    inv = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_invoice.result.json").read_text(encoding="utf-8")
    )

    out = run_audit_workflow(
        dossier_id="DEMO-S4-CHECKPOINT",
        purchase_order=po,
        goods_received_notes=[grn],
        invoices=[inv],
        contract_client=MockContractClient(),
        llm_client=FakeLLMClient("Executive summary for Atlas Composants SA."),
    )

    assert out.review_routing.human_validation_required is True
    assert out.review_routing.functional_status == "Écart non justifié détecté"
    assert out.review_routing.risk_level == "high"
    assert out.review_routing.assigned_role == "finance_manager"
    assert len(out.review_routing.reasons) >= 1

    assert out.evidence.traceability_ratio == "100.0%"
    assert len(out.evidence.document_refs) >= 3
    clauses = {c.clause_number for c in out.evidence.contract_citations}
    assert {"4.2", "8.1"}.issubset(clauses)
    assert out.state.draft_dispute is not None
    assert out.state.draft_dispute.requires_human_approval is True


def test_compliant_case_routes_to_ap_analyst_with_hitl_enabled() -> None:
    payload = json.loads((FIXTURES_DIR / "case_01_compliant.json").read_text(encoding="utf-8"))
    po = ExtractionResult.model_validate(payload["purchase_order"])
    grns = [ExtractionResult.model_validate(g) for g in payload["goods_received_notes"]]
    invoices = [ExtractionResult.model_validate(i) for i in payload["invoices"]]

    out = run_audit_workflow(
        dossier_id="COMPLIANT-S4",
        purchase_order=po,
        goods_received_notes=grns,
        invoices=invoices,
        contract_client=MockContractClient(),
        llm_client=FakeLLMClient("All checks passed; ready for AP analyst approval."),
    )

    assert out.review_routing.human_validation_required is True
    assert out.review_routing.functional_status == "Conforme — à approuver"
    assert out.review_routing.risk_level == "low"
    assert out.review_routing.assigned_role == "ap_analyst"
    assert out.evidence.traceability_ratio == "100.0%"
    assert out.state.draft_dispute is None
