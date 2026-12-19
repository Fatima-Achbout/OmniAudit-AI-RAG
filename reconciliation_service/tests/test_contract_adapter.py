"""Unit & Sprint 2 integration checkpoint tests for E3-S2-03 contract adapter."""

from __future__ import annotations

from pathlib import Path

from reconciliation_service.app.clients.rag_client import (
    MockContractClient,
    build_analyze_request,
    map_discrepancy_type_for_rag,
)
from reconciliation_service.app.reconciliation.header_match import match_headers
from reconciliation_service.app.reconciliation.line_match import match_lines
from reconciliation_service.app.schemas.inputs import ExtractionResult
from reconciliation_service.app.schemas.report import DocumentsRef, Finding, ReconciliationResult

REPO_ROOT = Path(__file__).resolve().parents[2]
DOC_DEMO_DIR = REPO_ROOT / "doc_service" / "data" / "demo"


def test_discrepancy_type_mapping_filters_deterministic_only() -> None:
    assert map_discrepancy_type_for_rag("price_variance") == "price_variance"
    assert map_discrepancy_type_for_rag("late_delivery") == "late_delivery"
    assert map_discrepancy_type_for_rag("arithmetic_error") is None
    assert map_discrepancy_type_for_rag("duplicate_invoice") is None

    findings = [
        Finding(
            discrepancy_id="D-001",
            type="price_variance",
            severity="medium",
            rule_applied="r1",
            explanation="Price 12.50 vs 11.90",
        ),
        Finding(
            discrepancy_id="D-002",
            type="duplicate_invoice",
            severity="critical",
            rule_applied="r2",
            explanation="Duplicate invoice",
        ),
    ]
    req = build_analyze_request(findings, supplier_id="SUP-001")
    assert len(req.discrepancies) == 1
    assert req.discrepancies[0].discrepancy_id == "D-001"


def test_mock_contract_client_reads_rag_sample_and_populates_reconciliation_result() -> None:
    po = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_purchase_order.result.json").read_text(encoding="utf-8")
    )
    grn = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_goods_received_note.result.json").read_text(encoding="utf-8")
    )
    inv = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_invoice.result.json").read_text(encoding="utf-8")
    )

    header_res = match_headers(inv, po, [grn])
    assert header_res.needs_verification is False
    assert header_res.supplier_id == "SUP-001"
    assert header_res.contract_id == "CTR-FR-001"

    line_res = match_lines(inv, po, [grn])
    assert line_res.needs_verification is False
    assert len(line_res.aligned_lines) == 3

    # Simulate a finding to verify MockContractClient attachment into ReconciliationResult
    finding = Finding(
        discrepancy_id="D-001",
        type="price_variance",
        severity="medium",
        line_reference="ROUL-6204",
        deltas={"delta_unit_price": "0.60"},
        rule_applied="three_way_match.unit_price_check",
        explanation="Invoiced 12.50 vs PO 11.90",
    )
    client = MockContractClient()
    req = build_analyze_request([finding], supplier_id=header_res.supplier_id)
    resp = client.analyze(header_res.contract_id, req)
    assert resp.mock is True
    assert len(resp.items) == 1
    finding.contract_analysis = resp.items[0]

    rec_result = ReconciliationResult(
        dossier_id="DEMO-S2-CHECKPOINT",
        supplier_id=header_res.supplier_id,
        contract_id=header_res.contract_id,
        documents=DocumentsRef(
            invoice_id=inv.document_id,
            purchase_order_id=po.document_id,
            goods_received_note_ids=[grn.document_id],
        ),
        aligned_lines_count=len(line_res.aligned_lines),
        needs_verification=False,
        functional_status="Écart contractuellement justifié",
        risk_level="medium",
        findings=[finding],
    )
    assert rec_result.human_validation_required is True
    assert rec_result.findings[0].contract_analysis is not None
    assert rec_result.findings[0].contract_analysis.citations[0].clause_number == "4.2"
