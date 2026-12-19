"""E3-S3-02 — Deterministic Decimal recalculation of line totals, subtotals, discounts, taxes, and grand total."""

from __future__ import annotations

from decimal import Decimal, InvalidOperation

from reconciliation_service.app.reconciliation.tolerances import ToleranceConfig
from reconciliation_service.app.schemas.inputs import ExtractedField, ExtractionResult
from reconciliation_service.app.schemas.report import DocumentEvidenceRef, Finding


def _to_decimal(field_obj: ExtractedField) -> Decimal | None:
    if field_obj.status in ("missing", "invalid") or field_obj.value is None:
        return None
    try:
        return Decimal(field_obj.value)
    except InvalidOperation:
        return None


def _evidence_ref(field_obj: ExtractedField) -> list[DocumentEvidenceRef]:
    if field_obj.evidence is None:
        return []
    return [
        DocumentEvidenceRef(
            document_id=field_obj.evidence.document_id,
            page=field_obj.evidence.page,
            bbox=field_obj.evidence.bbox,
        )
    ]


def check_invoice_arithmetic(
    invoice: ExtractionResult,
    *,
    tolerances: ToleranceConfig | None = None,
    start_index: int = 1,
) -> list[Finding]:
    """Recalculate line totals, subtotal, per-rate taxes, and grand total using Decimal."""
    tol = tolerances or ToleranceConfig()
    findings: list[Finding] = []
    counter = start_index

    def next_id() -> str:
        nonlocal counter
        did = f"D-{counter:03d}"
        counter += 1
        return did

    line_totals_sum = Decimal("0.00")
    has_all_line_totals = bool(invoice.document.lines)
    expected_tax_sum = Decimal("0.00")
    has_all_line_taxes = bool(invoice.document.lines)

    for line in invoice.document.lines:
        qty = _to_decimal(line.quantity)
        unit_price = _to_decimal(line.unit_price)
        disc = _to_decimal(line.discount) or Decimal("0.00")
        actual_line = _to_decimal(line.line_total_excl_tax)

        if qty is not None and unit_price is not None and actual_line is not None:
            expected_line = (qty * unit_price - disc).quantize(Decimal("0.01"))
            diff = abs(actual_line - expected_line)
            if diff > tol.rounding_epsilon:
                findings.append(
                    Finding(
                        discrepancy_id=next_id(),
                        type="arithmetic_error",
                        severity="high",
                        line_reference=line.reference.value,
                        deltas={
                            "expected_line_total": f"{expected_line:.2f}",
                            "actual_line_total": f"{actual_line:.2f}",
                            "difference": f"{diff:.2f}",
                        },
                        rule_applied="arithmetic.line_total",
                        document_evidence=_evidence_ref(line.line_total_excl_tax),
                        explanation=(
                            f"Line {line.reference.value or line.line_number}: "
                            f"printed line total {actual_line:.2f} != expected {expected_line:.2f}."
                        ),
                    )
                )

        if actual_line is not None:
            line_totals_sum += actual_line
        else:
            has_all_line_totals = False

        rate = _to_decimal(line.tax_rate_percent)
        if actual_line is not None and rate is not None:
            expected_tax_sum += actual_line * (rate / Decimal("100"))
        else:
            has_all_line_taxes = False

    totals = invoice.document.totals
    if totals is None:
        return findings

    global_discount = _to_decimal(totals.discount) or Decimal("0.00")
    actual_excl = _to_decimal(totals.total_excl_tax)
    actual_tax = _to_decimal(totals.total_tax)
    actual_incl = _to_decimal(totals.total_incl_tax)

    if has_all_line_totals and actual_excl is not None:
        expected_excl = (line_totals_sum - global_discount).quantize(Decimal("0.01"))
        diff_excl = abs(actual_excl - expected_excl)
        if diff_excl > tol.rounding_epsilon:
            findings.append(
                Finding(
                    discrepancy_id=next_id(),
                    type="arithmetic_error",
                    severity="high",
                    deltas={
                        "expected_total_excl_tax": f"{expected_excl:.2f}",
                        "actual_total_excl_tax": f"{actual_excl:.2f}",
                        "difference": f"{diff_excl:.2f}",
                    },
                    rule_applied="arithmetic.subtotal",
                    document_evidence=_evidence_ref(totals.total_excl_tax),
                    explanation=(
                        f"Invoice subtotal {actual_excl:.2f} != sum of lines minus discount ({expected_excl:.2f})."
                    ),
                )
            )

    if has_all_line_taxes and actual_tax is not None:
        expected_tax = expected_tax_sum.quantize(Decimal("0.01"))
        diff_tax = abs(actual_tax - expected_tax)
        if diff_tax > tol.rounding_epsilon:
            findings.append(
                Finding(
                    discrepancy_id=next_id(),
                    type="tax",
                    severity="high",
                    deltas={
                        "expected_total_tax": f"{expected_tax:.2f}",
                        "actual_total_tax": f"{actual_tax:.2f}",
                        "difference": f"{diff_tax:.2f}",
                    },
                    rule_applied="arithmetic.tax_total",
                    document_evidence=_evidence_ref(totals.total_tax),
                    explanation=f"Invoice tax {actual_tax:.2f} != recalculated tax ({expected_tax:.2f}).",
                )
            )

    if actual_excl is not None and actual_tax is not None and actual_incl is not None:
        expected_incl = (actual_excl + actual_tax).quantize(Decimal("0.01"))
        diff_incl = abs(actual_incl - expected_incl)
        if diff_incl > tol.rounding_epsilon:
            findings.append(
                Finding(
                    discrepancy_id=next_id(),
                    type="arithmetic_error",
                    severity="high",
                    deltas={
                        "expected_total_incl_tax": f"{expected_incl:.2f}",
                        "actual_total_incl_tax": f"{actual_incl:.2f}",
                        "difference": f"{diff_incl:.2f}",
                    },
                    rule_applied="arithmetic.grand_total",
                    document_evidence=_evidence_ref(totals.total_incl_tax),
                    explanation=f"Invoice total_incl_tax {actual_incl:.2f} != subtotal + tax ({expected_incl:.2f}).",
                )
            )

    return findings
