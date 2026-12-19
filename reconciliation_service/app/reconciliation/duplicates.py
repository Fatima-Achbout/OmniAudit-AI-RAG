"""E3-S3-03 — Exact and near-duplicate invoice detection."""

from __future__ import annotations

from decimal import Decimal, InvalidOperation

from reconciliation_service.app.clients.supplier_map import normalize_supplier_name
from reconciliation_service.app.schemas.inputs import ExtractedField, ExtractionResult
from reconciliation_service.app.schemas.report import DocumentEvidenceRef, Finding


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


def _supplier_key(inv: ExtractionResult) -> str:
    ice = (inv.document.supplier.tax_id.value or "").strip()
    if ice and inv.document.supplier.tax_id.status not in ("missing", "invalid"):
        return f"ice:{ice}"
    name = inv.document.supplier.name.value or ""
    return f"name:{normalize_supplier_name(name)}"


def _norm_total(inv: ExtractionResult) -> str | None:
    if inv.document.totals is None:
        return None
    val = inv.document.totals.total_incl_tax.value
    if not val or inv.document.totals.total_incl_tax.status in ("missing", "invalid"):
        return None
    try:
        return f"{Decimal(val):.2f}"
    except InvalidOperation:
        return None


def detect_duplicate_invoices(
    invoices: list[ExtractionResult],
    *,
    historical_invoices: list[ExtractionResult] | None = None,
    start_index: int = 1,
) -> list[Finding]:
    """Detect exact (supplier + invoice_number) and near-duplicate (supplier + total + date + PO) invoices."""
    findings: list[Finding] = []
    counter = start_index

    def next_id() -> str:
        nonlocal counter
        did = f"D-{counter:03d}"
        counter += 1
        return did

    seen_exact: dict[tuple[str, str], ExtractionResult] = {}
    seen_near: dict[tuple[str, str, str, str], ExtractionResult] = {}

    for hist in historical_invoices or []:
        s_key = _supplier_key(hist)
        inv_num = (hist.document.invoice_number.value or "").strip().upper()
        if inv_num:
            seen_exact.setdefault((s_key, inv_num), hist)
        total = _norm_total(hist)
        inv_date = (hist.document.invoice_date.value or "").strip()
        po_ref = (hist.document.po_reference.value or "").strip().upper()
        if total and inv_date and po_ref:
            seen_near.setdefault((s_key, total, inv_date, po_ref), hist)

    for inv in invoices:
        s_key = _supplier_key(inv)
        inv_num = (inv.document.invoice_number.value or "").strip().upper()

        if inv_num and (s_key, inv_num) in seen_exact:
            first = seen_exact[(s_key, inv_num)]
            if first.document_id != inv.document_id:
                findings.append(
                    Finding(
                        discrepancy_id=next_id(),
                        type="duplicate_invoice",
                        severity="critical",
                        deltas={
                            "invoice_number": inv_num,
                            "document_id": inv.document_id,
                            "colliding_document_id": first.document_id,
                        },
                        rule_applied="duplicates.exact_invoice_number",
                        document_evidence=(
                            _evidence_ref(inv.document.invoice_number)
                            + _evidence_ref(first.document.invoice_number)
                        ),
                        explanation=(
                            f"Exact duplicate invoice {inv_num} ({inv.document_id}) "
                            f"collides with {first.document_id}."
                        ),
                    )
                )
                continue

        if inv_num:
            seen_exact[(s_key, inv_num)] = inv

        total = _norm_total(inv)
        inv_date = (inv.document.invoice_date.value or "").strip()
        po_ref = (inv.document.po_reference.value or "").strip().upper()
        if total and inv_date and po_ref:
            sig = (s_key, total, inv_date, po_ref)
            if sig in seen_near:
                first = seen_near[sig]
                if first.document_id != inv.document_id:
                    findings.append(
                        Finding(
                            discrepancy_id=next_id(),
                            type="duplicate_invoice",
                            severity="high",
                            deltas={
                                "invoice_number": inv_num,
                                "total_incl_tax": total,
                                "invoice_date": inv_date,
                                "po_reference": po_ref,
                                "colliding_document_id": first.document_id,
                            },
                            rule_applied="duplicates.near_duplicate_signature",
                            document_evidence=(
                                _evidence_ref(inv.document.invoice_number)
                                + _evidence_ref(first.document.invoice_number)
                            ),
                            explanation=(
                                f"Suspicious near-duplicate invoice {inv_num} ({inv.document_id}): "
                                f"same supplier, amount {total}, date {inv_date}, and PO {po_ref} as {first.document_id}."
                            ),
                        )
                    )
                    continue
            seen_near[sig] = inv

    return findings
