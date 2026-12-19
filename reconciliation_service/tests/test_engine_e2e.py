"""E3-S3-04 — Comprehensive tests for unified engine, tolerances, boundaries & Sprint 3 checkpoint."""

from __future__ import annotations

import json
from decimal import Decimal
from pathlib import Path

import pytest

from reconciliation_service.app.clients.rag_client import MockContractClient
from reconciliation_service.app.reconciliation.engine import run_deterministic_reconciliation
from reconciliation_service.app.reconciliation.tolerances import ToleranceConfig
from reconciliation_service.app.schemas.inputs import ExtractionResult

REPO_ROOT = Path(__file__).resolve().parents[2]
FIXTURES_DIR = Path(__file__).resolve().parents[1] / "data" / "fixtures"
DOC_DEMO_DIR = REPO_ROOT / "doc_service" / "data" / "demo"
MANIFEST = json.loads((FIXTURES_DIR / "manifest.json").read_text(encoding="utf-8"))["cases"]


@pytest.mark.parametrize("entry", MANIFEST, ids=[c["case_id"] for c in MANIFEST])
def test_unified_engine_on_all_synthetic_fixtures(entry: dict) -> None:
    payload = json.loads((FIXTURES_DIR / entry["file"]).read_text(encoding="utf-8"))
    po = ExtractionResult.model_validate(payload["purchase_order"]) if payload.get("purchase_order") else None
    grns = [ExtractionResult.model_validate(g) for g in payload.get("goods_received_notes", [])]
    invoices = [ExtractionResult.model_validate(i) for i in payload.get("invoices", [])]

    res = run_deterministic_reconciliation(
        dossier_id=entry["case_id"],
        purchase_order=po,
        goods_received_notes=grns,
        invoices=invoices,
    )
    assert res.human_validation_required is True
    assert res.functional_status == entry["expected_status"]
    for exp_type in entry["expected_discrepancies"]:
        assert any(f.type == exp_type for f in res.findings)


def test_tolerance_boundary_at_threshold_vs_over_threshold() -> None:
    payload = json.loads((FIXTURES_DIR / "case_02_price_higher.json").read_text(encoding="utf-8"))
    po = ExtractionResult.model_validate(payload["purchase_order"])
    grns = [ExtractionResult.model_validate(g) for g in payload["goods_received_notes"]]
    inv = ExtractionResult.model_validate(payload["invoices"][0])
    # case_02 has delta_unit_price = 0.60, delta_percent = 5.04 %
    # At exact boundary (0.60 abs, 5.04%): should NOT flag price_variance
    at_boundary = ToleranceConfig(
        price_tolerance_abs=Decimal("0.60"),
        price_tolerance_percent=Decimal("5.04"),
    )
    res_ok = run_deterministic_reconciliation("BOUNDARY-AT", po, grns, [inv], tolerances=at_boundary)
    assert not any(f.type == "price_variance" for f in res_ok.findings)

    # Just over boundary (0.59 abs, 5.03%): MUST flag price_variance
    just_over = ToleranceConfig(
        price_tolerance_abs=Decimal("0.59"),
        price_tolerance_percent=Decimal("5.03"),
    )
    res_flag = run_deterministic_reconciliation("BOUNDARY-OVER", po, grns, [inv], tolerances=just_over)
    assert any(f.type == "price_variance" for f in res_flag.findings)


def test_uncertain_critical_field_routes_to_verification() -> None:
    payload = json.loads((FIXTURES_DIR / "case_01_compliant.json").read_text(encoding="utf-8"))
    po = ExtractionResult.model_validate(payload["purchase_order"])
    grns = [ExtractionResult.model_validate(g) for g in payload["goods_received_notes"]]
    inv = ExtractionResult.model_validate(payload["invoices"][0])
    inv.document.invoice_number.status = "uncertain"

    res = run_deterministic_reconciliation("UNCERTAIN-01", po, grns, [inv])
    assert res.needs_verification is True
    assert res.functional_status == "À vérifier"


def test_sprint3_integration_checkpoint_demo_with_contract_evidence() -> None:
    po = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_purchase_order.result.json").read_text(encoding="utf-8")
    )
    grn = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_goods_received_note.result.json").read_text(encoding="utf-8")
    )
    inv = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_invoice.result.json").read_text(encoding="utf-8")
    )

    res = run_deterministic_reconciliation(
        dossier_id="DEMO-S3-CHECKPOINT",
        purchase_order=po,
        goods_received_notes=[grn],
        invoices=[inv],
        contract_client=MockContractClient(),
    )

    assert res.human_validation_required is True
    assert res.supplier_id == "SUP-001"
    assert res.contract_id == "CTR-FR-001"
    assert res.aligned_lines_count == 3
    assert [f.discrepancy_id for f in res.findings] == ["D-001", "D-002", "D-003"]
    assert {f.type for f in res.findings} == {"price_variance", "quantity_over_po", "late_delivery"}
    # Every finding has document evidence AND contract evidence attached
    for finding in res.findings:
        assert len(finding.document_evidence) >= 1
        assert finding.contract_analysis is not None
