"""End-to-end tests for E3-S4-02 agents A1, A2, A3, and A4."""

from __future__ import annotations

from pathlib import Path

from reconciliation_service.app.agents.a1_document import DocumentAnalystAgent
from reconciliation_service.app.agents.a2_reconcile import ReconciliationAgent
from reconciliation_service.app.agents.a3_contract import ContractAuditorAgent
from reconciliation_service.app.agents.a4_synthesis import SynthesisAgent
from reconciliation_service.app.agents.llm_client import FakeLLMClient
from reconciliation_service.app.agents.orchestrator import AuditOrchestrator
from reconciliation_service.app.agents.state import AuditState
from reconciliation_service.app.clients.rag_client import MockContractClient
from reconciliation_service.app.schemas.inputs import ExtractionResult

REPO_ROOT = Path(__file__).resolve().parents[2]
DOC_DEMO_DIR = REPO_ROOT / "doc_service" / "data" / "demo"


def _load_demo_state(dossier_id: str = "DEMO-S4-02") -> AuditState:
    po = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_purchase_order.result.json").read_text(encoding="utf-8")
    )
    grn = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_goods_received_note.result.json").read_text(encoding="utf-8")
    )
    inv = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_invoice.result.json").read_text(encoding="utf-8")
    )
    return AuditState(
        dossier_id=dossier_id,
        purchase_order=po,
        goods_received_notes=[grn],
        invoices=[inv],
    )


def test_full_a1_to_a4_pipeline_on_demo_with_decimal_contract_math() -> None:
    llm = FakeLLMClient(canned_response="3 discrepancies found; human validation required.")
    orchestrator = AuditOrchestrator(
        [
            DocumentAnalystAgent(),
            ReconciliationAgent(),
            ContractAuditorAgent(MockContractClient()),
            SynthesisAgent(llm),
        ]
    )

    final = orchestrator.run(_load_demo_state())

    assert [t.agent_name for t in final.trace] == [
        "A1_document_analyst",
        "A2_reconciliation",
        "A3_contract_auditor",
        "A4_synthesis",
    ]
    assert final.document_issues == []
    assert final.reconciliation_result is not None
    assert final.reconciliation_result.functional_status == "Écart non justifié détecté"
    assert final.human_validation_required is True

    by_type = {f.type: f for f in final.reconciliation_result.findings}
    assert by_type["price_variance"].contract_analysis is not None
    assert by_type["price_variance"].contract_analysis.status == "contradicted_by_clause"
    assert final.contract_penalties[by_type["price_variance"].discrepancy_id]["cap_exceeded"] == "true"

    assert by_type["late_delivery"].contract_analysis is not None
    assert by_type["late_delivery"].contract_analysis.citations[0].clause_number == "8.1"
    assert final.contract_penalties[by_type["late_delivery"].discrepancy_id]["computed_penalty_percent"] == "2.50"

    assert by_type["quantity_over_po"].contract_analysis is not None
    assert by_type["quantity_over_po"].contract_analysis.status == "contradicted_by_clause"

    assert final.draft_dispute is not None
    assert final.draft_dispute.requires_human_approval is True
    assert "<UNTRUSTED_DATA>" in llm.calls[0][1]


def test_a1_flags_low_confidence_field_and_routes_to_verification() -> None:
    state = _load_demo_state("DEMO-LOW-CONF")
    state.invoices[0].document.supplier.name.confidence = 0.55

    orchestrator = AuditOrchestrator(
        [
            DocumentAnalystAgent(min_confidence=0.80),
            ReconciliationAgent(),
            ContractAuditorAgent(MockContractClient()),
            SynthesisAgent(FakeLLMClient()),
        ]
    )
    final = orchestrator.run(state)

    assert final.needs_verification is True
    assert any("low_confidence=0.55" in issue for issue in final.document_issues)
    assert final.reconciliation_result is not None
    assert final.reconciliation_result.functional_status == "À vérifier"
