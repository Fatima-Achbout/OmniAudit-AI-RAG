"""Unit tests for E3-S5-02 draft supplier-dispute builder and human-review journal."""

from __future__ import annotations

import json
from pathlib import Path

from reconciliation_service.app.agents.llm_client import FakeLLMClient
from reconciliation_service.app.clients.rag_client import MockContractClient
from reconciliation_service.app.pipeline import run_audit_workflow
from reconciliation_service.app.reporting.dispute_draft import build_dispute_letter
from reconciliation_service.app.reporting.report_builder import build_audit_report
from reconciliation_service.app.reporting.review_store import (
    FieldCorrection,
    ReviewDecisionRequest,
    ReviewJournalStore,
)
from reconciliation_service.app.schemas.inputs import ExtractionResult

REPO_ROOT = Path(__file__).resolve().parents[2]
DOC_DEMO_DIR = REPO_ROOT / "doc_service" / "data" / "demo"
FIXTURES_DIR = Path(__file__).resolve().parents[1] / "data" / "fixtures"


def test_dispute_draft_generated_only_for_unjustified_discrepancies() -> None:
    po = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_purchase_order.result.json").read_text(encoding="utf-8")
    )
    grn = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_goods_received_note.result.json").read_text(encoding="utf-8")
    )
    inv = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_invoice.result.json").read_text(encoding="utf-8")
    )

    demo_report = build_audit_report(
        run_audit_workflow("DEMO-DISPUTE", po, [grn], [inv], contract_client=MockContractClient(), llm_client=FakeLLMClient())
    )
    draft = build_dispute_letter(demo_report)
    assert draft is not None
    assert draft.requires_human_approval is True
    assert "Clause 4.2" in draft.body
    assert "2.50 %" in draft.body
    assert "VALIDATION HUMAINE OBLIGATOIRE" in draft.body

    payload = json.loads((FIXTURES_DIR / "case_01_compliant.json").read_text(encoding="utf-8"))
    compliant_report = build_audit_report(
        run_audit_workflow(
            "COMPLIANT-DISPUTE",
            ExtractionResult.model_validate(payload["purchase_order"]),
            [ExtractionResult.model_validate(g) for g in payload["goods_received_notes"]],
            [ExtractionResult.model_validate(i) for i in payload["invoices"]],
            contract_client=MockContractClient(),
            llm_client=FakeLLMClient(),
        )
    )
    assert build_dispute_letter(compliant_report) is None


def test_review_journal_persists_decisions_and_corrections(tmp_path: Path) -> None:
    journal_file = tmp_path / "audit_journal.jsonl"
    store = ReviewJournalStore(journal_path=journal_file)

    rec = store.record(
        ReviewDecisionRequest(
            dossier_id="DEMO-S5-02",
            reviewer_id="USR-FIN-01",
            reviewer_role="finance_manager",
            decision="reject",
            note="Request credit note for ROUL-6204 & JOINT-T40.",
            corrections=[
                FieldCorrection(
                    field_path="lines[0].unit_price",
                    old_value="12.50",
                    new_value="11.90",
                    reason="Cap 3% exceeded",
                )
            ],
            approve_dispute_draft=True,
        ),
        rules_version="0.2.0",
        model_info="ollama:phi3.5:3.8b",
    )
    assert rec.decision_id.startswith("REV-")
    assert rec.approve_dispute_draft is True

    reloaded = ReviewJournalStore(journal_path=journal_file)
    entries = reloaded.list_for_dossier("DEMO-S5-02")
    assert len(entries) == 1
    assert entries[0].decision == "reject"
    assert entries[0].corrections[0].new_value == "11.90"
    assert entries[0].rules_version == "0.2.0"
