"""Unit tests for E3-S3-02 Decimal line total, subtotal, discount, tax, and grand total checks."""

from __future__ import annotations

import json
from pathlib import Path

from reconciliation_service.app.reconciliation.tax_totals import check_invoice_arithmetic
from reconciliation_service.app.schemas.inputs import ExtractedField, ExtractionResult

FIXTURES_DIR = Path(__file__).resolve().parents[1] / "data" / "fixtures"


def _load_compliant_invoice() -> ExtractionResult:
    payload = json.loads((FIXTURES_DIR / "case_01_compliant.json").read_text(encoding="utf-8"))
    return ExtractionResult.model_validate(payload["invoices"][0])


def test_compliant_invoice_arithmetic_passes() -> None:
    inv = _load_compliant_invoice()
    assert check_invoice_arithmetic(inv) == []


def test_miscalculated_line_total_and_discount_caught() -> None:
    inv = _load_compliant_invoice()
    inv.document.lines[0].discount = ExtractedField(value="50.00", status="ok")
    # Line total remained 1190.00 instead of 1140.00
    findings = check_invoice_arithmetic(inv)
    assert [f.rule_applied for f in findings] == ["arithmetic.line_total"]
    assert findings[0].deltas["expected_line_total"] == "1140.00"
    assert findings[0].deltas["actual_line_total"] == "1190.00"


def test_miscalculated_subtotal_tax_and_grand_total_caught() -> None:
    inv = _load_compliant_invoice()
    assert inv.document.totals is not None
    inv.document.totals.total_excl_tax.value = "1250.00"  # wrong subtotal (lines sum to 1190.00)
    inv.document.totals.total_tax.value = "300.00"        # wrong tax (expected 238.00)
    inv.document.totals.total_incl_tax.value = "1600.00"  # wrong grand total (1250 + 300 = 1550)

    findings = check_invoice_arithmetic(inv)
    assert [f.rule_applied for f in findings] == [
        "arithmetic.subtotal",
        "arithmetic.tax_total",
        "arithmetic.grand_total",
    ]
    assert findings[1].type == "tax"
    assert findings[1].deltas["expected_total_tax"] == "238.00"


def test_rounding_within_epsilon_is_accepted() -> None:
    inv = _load_compliant_invoice()
    assert inv.document.totals is not None
    inv.document.totals.total_incl_tax.value = "1428.01"  # 0.01 diff <= 0.02 epsilon
    assert check_invoice_arithmetic(inv) == []
