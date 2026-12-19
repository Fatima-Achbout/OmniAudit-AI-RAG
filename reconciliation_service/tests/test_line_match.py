"""Unit tests for E3-S2-02 line-item alignment and unit comparability."""

from __future__ import annotations

import json
from decimal import Decimal
from pathlib import Path

from reconciliation_service.app.reconciliation.line_match import match_lines, normalize_unit
from reconciliation_service.app.schemas.inputs import DocumentLine, ExtractedField, ExtractionResult

FIXTURES_DIR = Path(__file__).resolve().parents[1] / "data" / "fixtures"


def _load_case(filename: str) -> tuple[ExtractionResult, list[ExtractionResult], ExtractionResult]:
    payload = json.loads((FIXTURES_DIR / filename).read_text(encoding="utf-8"))
    po = ExtractionResult.model_validate(payload["purchase_order"])
    grns = [ExtractionResult.model_validate(g) for g in payload["goods_received_notes"]]
    inv = ExtractionResult.model_validate(payload["invoices"][0])
    return po, grns, inv


def test_one_to_one_line_match_with_unit_synonym() -> None:
    po, grns, inv = _load_case("case_01_compliant.json")
    inv.document.lines[0].unit.value = "pcs"
    res = match_lines(inv, po, grns)

    assert res.needs_verification is False
    assert res.findings == []
    assert len(res.aligned_lines) == 1
    line = res.aligned_lines[0]
    assert line.reference == "ROUL-6204"
    assert line.canonical_unit == "unit"
    assert line.invoiced_qty == Decimal("100")
    assert line.received_qty == Decimal("100")
    assert normalize_unit("Boîtes") == "box"


def test_partial_delivery_sums_multiple_grns() -> None:
    po, grns, inv = _load_case("case_04_partial_delivery.json")
    res = match_lines(inv, po, grns)

    assert res.needs_verification is False
    assert len(res.aligned_lines) == 1
    line = res.aligned_lines[0]
    assert line.ordered_qty == Decimal("100")
    assert line.received_qty == Decimal("100")  # 60 + 40 across 2 GRNs
    assert line.invoiced_qty == Decimal("120")
    assert len(line.grn_lines) == 2


def test_extra_unordered_invoice_line_flagged() -> None:
    po, grns, inv = _load_case("case_01_compliant.json")
    inv.document.lines.append(
        DocumentLine(
            line_number=2,
            reference=ExtractedField(value="EXTRA-999", status="ok"),
            quantity=ExtractedField(value="5", status="ok"),
            unit=ExtractedField(value="unité", status="ok"),
            unit_price=ExtractedField(value="10.00", status="ok"),
        )
    )
    res = match_lines(inv, po, grns)

    assert len(res.aligned_lines) == 1
    assert len(res.unmatched_invoice_lines) == 1
    assert [f.type for f in res.findings] == ["unmatched_line"]
    assert res.findings[0].line_reference == "EXTRA-999"


def test_unit_mismatch_flags_verification() -> None:
    po, grns, inv = _load_case("case_01_compliant.json")
    inv.document.lines[0].unit.value = "box"
    res = match_lines(inv, po, grns)

    assert res.needs_verification is True
    assert res.aligned_lines == []
    assert [f.type for f in res.findings] == ["unit_mismatch"]
