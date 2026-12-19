"""Unit tests for E3-S3-01 Decimal price, quantity, and delivery-date reconciliation."""

from __future__ import annotations

from decimal import Decimal
from pathlib import Path

from reconciliation_service.app.reconciliation.line_match import match_lines
from reconciliation_service.app.reconciliation.price_qty import check_price_and_quantity
from reconciliation_service.app.reconciliation.tolerances import ToleranceConfig
from reconciliation_service.app.schemas.inputs import ExtractionResult

REPO_ROOT = Path(__file__).resolve().parents[2]
DOC_DEMO_DIR = REPO_ROOT / "doc_service" / "data" / "demo"


def _load_demo() -> tuple[ExtractionResult, list[ExtractionResult], ExtractionResult]:
    po = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_purchase_order.result.json").read_text(encoding="utf-8")
    )
    grn = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_goods_received_note.result.json").read_text(encoding="utf-8")
    )
    inv = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_invoice.result.json").read_text(encoding="utf-8")
    )
    return po, [grn], inv


def test_demo_detects_all_three_seeded_discrepancies_with_exact_decimal_deltas() -> None:
    po, grns, inv = _load_demo()
    line_res = match_lines(inv, po, grns)
    findings = check_price_and_quantity(
        line_res.aligned_lines,
        purchase_order=po,
        goods_received_notes=grns,
    )

    by_type = {f.type: f for f in findings}
    assert set(by_type.keys()) == {"price_variance", "quantity_over_po", "late_delivery"}

    # D-001: ROUL-6204 12.50 vs 11.90 * 200 = 120.00 impact (+5.04 %)
    pv = by_type["price_variance"]
    assert pv.line_reference == "ROUL-6204"
    assert pv.deltas["delta_unit_price"] == "0.60"
    assert pv.deltas["delta_percent"] == "5.04"
    assert pv.deltas["line_amount_impact"] == "120.00"
    assert pv.severity == "high"  # > 5.00 %

    # D-002: JOINT-T40 110 vs 100
    qv = by_type["quantity_over_po"]
    assert qv.line_reference == "JOINT-T40"
    assert qv.deltas["delta_quantity"] == "10"
    assert qv.deltas["delta_percent"] == "10.00"

    # D-003: 2026-11-28 vs 2026-11-23 = 5 days late
    ld = by_type["late_delivery"]
    assert ld.deltas["delay_days"] == "5"
    assert ld.severity == "medium"


def test_tolerances_suppress_within_threshold_discrepancies() -> None:
    po, grns, inv = _load_demo()
    line_res = match_lines(inv, po, grns)
    tol = ToleranceConfig(
        price_tolerance_percent=Decimal("6.00"),
        price_tolerance_abs=Decimal("1.00"),
        qty_tolerance_percent=Decimal("10.00"),
        delivery_grace_days=5,
    )
    findings = check_price_and_quantity(
        line_res.aligned_lines,
        purchase_order=po,
        goods_received_notes=grns,
        tolerances=tol,
    )
    assert findings == []
