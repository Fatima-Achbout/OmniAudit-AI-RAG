"""E3-S2-02 — Line-item alignment, multi-GRN aggregation, and unit comparability."""

from __future__ import annotations

import unicodedata
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation

from reconciliation_service.app.schemas.inputs import DocumentLine, ExtractedField, ExtractionResult
from reconciliation_service.app.schemas.report import DocumentEvidenceRef, Finding

# REVISE: Extend unit aliases or load from config/DB when supporting new supplier measurement units.
_UNIT_ALIASES: dict[str, str] = {
    "u": "unit",
    "unit": "unit",
    "units": "unit",
    "unite": "unit",
    "unites": "unit",
    "pc": "unit",
    "pcs": "unit",
    "piece": "unit",
    "pieces": "unit",
    "ea": "unit",
    "each": "unit",
    "box": "box",
    "boxes": "box",
    "boite": "box",
    "boites": "box",
    "carton": "box",
    "cartons": "box",
    "ctn": "box",
    "kg": "kg",
    "kilogram": "kg",
    "kilograms": "kg",
    "kilogramme": "kg",
    "kilogrammes": "kg",
    "g": "g",
    "gram": "g",
    "grams": "g",
    "gramme": "g",
    "grammes": "g",
    "l": "l",
    "liter": "l",
    "liters": "l",
    "litre": "l",
    "litres": "l",
    "m": "m",
    "meter": "m",
    "meters": "m",
    "metre": "m",
    "metres": "m",
}


def normalize_unit(unit: str | None) -> str | None:
    """Normalize a unit string to a canonical key for comparability checks."""
    if unit is None:
        return None
    decomposed = unicodedata.normalize("NFKD", unit)
    ascii_only = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    cleaned = ascii_only.strip().lower()
    if not cleaned:
        return None
    return _UNIT_ALIASES.get(cleaned, cleaned)


def _norm_ref(ref: str | None) -> str | None:
    if ref is None:
        return None
    cleaned = ref.strip().upper()
    return cleaned or None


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


@dataclass
class AlignedLine:
    """Aligned Invoice <-> PO <-> GRN(s) record ready for Sprint 3 arithmetic/tolerance checks."""

    reference: str
    canonical_unit: str | None
    invoiced_qty: Decimal | None
    invoiced_unit_price: Decimal | None
    invoiced_line_total: Decimal | None
    ordered_qty: Decimal | None
    ordered_unit_price: Decimal | None
    received_qty: Decimal
    invoice_line: DocumentLine
    po_line: DocumentLine
    grn_lines: list[DocumentLine] = field(default_factory=list)


@dataclass
class LineMatchResult:
    """Output of line-item alignment across Invoice, PO, and GRN(s)."""

    aligned_lines: list[AlignedLine] = field(default_factory=list)
    unmatched_invoice_lines: list[DocumentLine] = field(default_factory=list)
    findings: list[Finding] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)
    needs_verification: bool = False


def match_lines(
    invoice: ExtractionResult,
    purchase_order: ExtractionResult,
    goods_received_notes: list[ExtractionResult],
    *,
    start_index: int = 1,
) -> LineMatchResult:
    """Align Invoice lines with PO lines and aggregated GRN lines, checking unit comparability."""
    result = LineMatchResult()
    counter = start_index

    def add_finding(
        ftype: str,
        explanation: str,
        *,
        severity: str = "high",
        line_ref: str | None = None,
        rule: str,
        deltas: dict[str, str] | None = None,
        evidence: list[DocumentEvidenceRef] | None = None,
        verify: bool = False,
    ) -> None:
        nonlocal counter
        result.findings.append(
            Finding(
                discrepancy_id=f"D-{counter:03d}",
                type=ftype,
                severity=severity,  # type: ignore[arg-type]
                line_reference=line_ref,
                deltas=deltas or {},
                rule_applied=rule,
                document_evidence=evidence or [],
                explanation=explanation,
            )
        )
        counter += 1
        if verify:
            result.needs_verification = True
            result.limitations.append(explanation)

    po_by_ref: dict[str, DocumentLine] = {}
    for po_line in purchase_order.document.lines:
        ref = _norm_ref(po_line.reference.value)
        if ref and ref not in po_by_ref:
            po_by_ref[ref] = po_line

    grn_qty_by_ref: dict[str, Decimal] = {}
    grn_lines_by_ref: dict[str, list[DocumentLine]] = {}
    for grn in goods_received_notes:
        for grn_line in grn.document.lines:
            ref = _norm_ref(grn_line.reference.value)
            if not ref:
                continue
            qty = _to_decimal(grn_line.quantity_received) or Decimal("0")
            grn_qty_by_ref[ref] = grn_qty_by_ref.get(ref, Decimal("0")) + qty
            grn_lines_by_ref.setdefault(ref, []).append(grn_line)

    for inv_line in invoice.document.lines:
        ref = _norm_ref(inv_line.reference.value)
        if not ref or ref not in po_by_ref:
            result.unmatched_invoice_lines.append(inv_line)
            add_finding(
                "unmatched_line",
                f"Invoice line {inv_line.line_number} (ref '{ref or 'MISSING'}') has no matching PO line.",
                line_ref=ref,
                rule="line_match.po_line_exists",
                deltas={"line_number": str(inv_line.line_number), "reference": ref or ""},
                evidence=_evidence_ref(inv_line.reference),
                verify=(ref is None),
            )
            continue

        po_line = po_by_ref[ref]
        g_lines = grn_lines_by_ref.get(ref, [])

        inv_unit = normalize_unit(inv_line.unit.value)
        po_unit = normalize_unit(po_line.unit.value)
        grn_units = {normalize_unit(gl.unit.value) for gl in g_lines if gl.unit.value}

        units_present = {u for u in ([inv_unit, po_unit] + list(grn_units)) if u is not None}
        if len(units_present) > 1:
            add_finding(
                "unit_mismatch",
                (
                    f"Line {ref}: non-comparable units across documents "
                    f"(Invoice: '{inv_line.unit.value}', PO: '{po_line.unit.value}', "
                    f"GRN: '{', '.join(gl.unit.value or '' for gl in g_lines)}')."
                ),
                line_ref=ref,
                rule="line_match.unit_comparability",
                deltas={
                    "invoice_unit": str(inv_line.unit.value or ""),
                    "po_unit": str(po_line.unit.value or ""),
                },
                evidence=_evidence_ref(inv_line.unit) + _evidence_ref(po_line.unit),
                verify=True,
            )
            continue

        result.aligned_lines.append(
            AlignedLine(
                reference=ref,
                canonical_unit=inv_unit or po_unit,
                invoiced_qty=_to_decimal(inv_line.quantity),
                invoiced_unit_price=_to_decimal(inv_line.unit_price),
                invoiced_line_total=_to_decimal(inv_line.line_total_excl_tax),
                ordered_qty=_to_decimal(po_line.quantity),
                ordered_unit_price=_to_decimal(po_line.unit_price),
                received_qty=grn_qty_by_ref.get(ref, Decimal("0")),
                invoice_line=inv_line,
                po_line=po_line,
                grn_lines=g_lines,
            )
        )

    return result
