"""Sprint 1 basic 3-way matching prototype using Python Decimal."""

from __future__ import annotations

from decimal import Decimal, InvalidOperation

from reconciliation_service.app.schemas.inputs import ExtractedField, ExtractionResult
from reconciliation_service.app.schemas.report import (
    AuditMetadata,
    AuditResult,
    DocumentEvidenceRef,
    DocumentsRef,
    Finding,
    FunctionalStatus,
    Severity,
)

ROUNDING_EPSILON = Decimal("0.02")


def _to_decimal(field: ExtractedField) -> Decimal | None:
    if field.status in ("missing", "invalid") or field.value is None:
        return None
    try:
        return Decimal(field.value)
    except InvalidOperation:
        return None


def _evidence_ref(field: ExtractedField) -> list[DocumentEvidenceRef]:
    if field.evidence is None:
        return []
    return [
        DocumentEvidenceRef(
            document_id=field.evidence.document_id,
            page=field.evidence.page,
            bbox=field.evidence.bbox,
        )
    ]


def _highest_severity(findings: list[Finding]) -> Severity:
    order: dict[Severity, int] = {"low": 1, "medium": 2, "high": 3, "critical": 4}
    if not findings:
        return "low"
    return max((f.severity for f in findings), key=lambda s: order[s])


def _resolve_status(findings: list[Finding]) -> FunctionalStatus:
    types = {f.type for f in findings}
    if "missing_document" in types:
        return "À vérifier"
    if findings:
        return "Écart non justifié détecté"
    return "Conforme — à approuver"


# REVISE: Sprint 1 prototype kept for CLI compatibility; migrate cli.py to engine.run_deterministic_reconciliation in Sprint 4/5.
def reconcile_case(
    dossier_id: str,
    purchase_order: ExtractionResult | None,
    goods_received_notes: list[ExtractionResult],
    invoices: list[ExtractionResult],
) -> AuditResult:
    """Run a basic deterministic 3-way match on a case using Decimal arithmetic."""
    findings: list[Finding] = []
    limitations: list[str] = []
    counter = 1

    def next_id() -> str:
        nonlocal counter
        did = f"D-{counter:03d}"
        counter += 1
        return did

    primary_inv = invoices[0] if invoices else None
    supplier_name = primary_inv.document.supplier.name.value if primary_inv else None

    if primary_inv is None or purchase_order is None or not goods_received_notes:
        missing_parts = []
        if primary_inv is None:
            missing_parts.append("invoice")
        if purchase_order is None:
            missing_parts.append("purchase_order")
        if not goods_received_notes:
            missing_parts.append("goods_received_note")
        msg = f"Missing required document(s): {', '.join(missing_parts)}."
        limitations.append(msg)
        findings.append(
            Finding(
                discrepancy_id=next_id(),
                type="missing_document",
                severity="high",
                rule_applied="prototype.required_documents",
                explanation=msg,
            )
        )
        return AuditResult(
            dossier_id=dossier_id,
            supplier_name=supplier_name,
            functional_status="À vérifier",
            risk_level="high",
            human_validation_required=True,
            documents=DocumentsRef(
                invoice_id=primary_inv.document_id if primary_inv else None,
                purchase_order_id=purchase_order.document_id if purchase_order else None,
                goods_received_note_ids=[g.document_id for g in goods_received_notes],
            ),
            findings=findings,
            limitations=limitations,
            metadata=AuditMetadata(tolerance_config={"rounding_epsilon": str(ROUNDING_EPSILON)}),
        )

    seen_numbers: dict[str, str] = {}
    for inv in invoices:
        inv_num = inv.document.invoice_number.value
        if inv_num and inv_num in seen_numbers:
            findings.append(
                Finding(
                    discrepancy_id=next_id(),
                    type="duplicate_invoice",
                    severity="critical",
                    deltas={"invoice_number": inv_num, "first_document_id": seen_numbers[inv_num]},
                    rule_applied="prototype.duplicate_invoice",
                    document_evidence=_evidence_ref(inv.document.invoice_number),
                    explanation=f"Duplicate invoice number {inv_num} detected (already seen in {seen_numbers[inv_num]}).",
                )
            )
        elif inv_num:
            seen_numbers[inv_num] = inv.document_id

    if primary_inv.document.totals is not None:
        excl = _to_decimal(primary_inv.document.totals.total_excl_tax)
        tax = _to_decimal(primary_inv.document.totals.total_tax)
        incl = _to_decimal(primary_inv.document.totals.total_incl_tax)
        if excl is not None and tax is not None and incl is not None:
            expected_incl = excl + tax
            diff = abs(incl - expected_incl)
            if diff > ROUNDING_EPSILON:
                findings.append(
                    Finding(
                        discrepancy_id=next_id(),
                        type="arithmetic_error",
                        severity="high",
                        deltas={
                            "expected_total_incl_tax": f"{expected_incl:.2f}",
                            "actual_total_incl_tax": f"{incl:.2f}",
                            "difference": f"{diff:.2f}",
                        },
                        rule_applied="prototype.total_arithmetic",
                        document_evidence=_evidence_ref(primary_inv.document.totals.total_incl_tax),
                        explanation=f"Invoice total_incl_tax {incl:.2f} does not equal subtotal + tax ({expected_incl:.2f}).",
                    )
                )

    po_lines = {
        line.reference.value: line
        for line in purchase_order.document.lines
        if line.reference.value is not None
    }
    grn_qty_by_ref: dict[str, Decimal] = {}
    for grn in goods_received_notes:
        for line in grn.document.lines:
            ref = line.reference.value
            qty = _to_decimal(line.quantity_received)
            if ref and qty is not None:
                grn_qty_by_ref[ref] = grn_qty_by_ref.get(ref, Decimal("0")) + qty

    for inv_line in primary_inv.document.lines:
        ref = inv_line.reference.value
        if not ref or ref not in po_lines:
            continue
        po_line = po_lines[ref]
        inv_price = _to_decimal(inv_line.unit_price)
        po_price = _to_decimal(po_line.unit_price)
        if inv_price is not None and po_price is not None and inv_price > po_price:
            delta_p = inv_price - po_price
            findings.append(
                Finding(
                    discrepancy_id=next_id(),
                    type="price_variance",
                    severity="medium",
                    line_reference=ref,
                    deltas={
                        "invoiced_unit_price": f"{inv_price:.2f}",
                        "ordered_unit_price": f"{po_price:.2f}",
                        "delta_unit_price": f"{delta_p:.2f}",
                    },
                    rule_applied="prototype.unit_price_check",
                    document_evidence=_evidence_ref(inv_line.unit_price) + _evidence_ref(po_line.unit_price),
                    explanation=f"Line {ref}: invoiced unit price {inv_price:.2f} exceeds PO price {po_price:.2f}.",
                )
            )

        inv_qty = _to_decimal(inv_line.quantity)
        grn_qty = grn_qty_by_ref.get(ref, Decimal("0"))
        if inv_qty is not None and inv_qty > grn_qty:
            delta_q = inv_qty - grn_qty
            findings.append(
                Finding(
                    discrepancy_id=next_id(),
                    type="quantity_over_po",
                    severity="high",
                    line_reference=ref,
                    deltas={
                        "invoiced_quantity": str(inv_qty),
                        "received_quantity": str(grn_qty),
                        "delta_quantity": str(delta_q),
                    },
                    rule_applied="prototype.quantity_check",
                    document_evidence=_evidence_ref(inv_line.quantity),
                    explanation=f"Line {ref}: invoiced quantity {inv_qty} exceeds received GRN quantity {grn_qty}.",
                )
            )

    return AuditResult(
        dossier_id=dossier_id,
        supplier_name=supplier_name,
        functional_status=_resolve_status(findings),
        risk_level=_highest_severity(findings),
        human_validation_required=True,
        documents=DocumentsRef(
            invoice_id=primary_inv.document_id,
            purchase_order_id=purchase_order.document_id,
            goods_received_note_ids=[g.document_id for g in goods_received_notes],
        ),
        findings=findings,
        limitations=limitations,
        metadata=AuditMetadata(tolerance_config={"rounding_epsilon": str(ROUNDING_EPSILON)}),
    )
