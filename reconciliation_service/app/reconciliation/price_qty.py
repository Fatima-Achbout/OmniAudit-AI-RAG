"""E3-S3-01 — Deterministic Decimal price, quantity, and delivery-date reconciliation."""

from __future__ import annotations

from datetime import date
from decimal import Decimal

from reconciliation_service.app.reconciliation.line_match import AlignedLine
from reconciliation_service.app.reconciliation.tolerances import ToleranceConfig
from reconciliation_service.app.schemas.inputs import ExtractedField, ExtractionResult
from reconciliation_service.app.schemas.report import DocumentEvidenceRef, Finding, Severity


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


def _parse_iso_date(field_obj: ExtractedField) -> date | None:
    if field_obj.status in ("missing", "invalid") or not field_obj.value:
        return None
    try:
        return date.fromisoformat(field_obj.value.strip())
    except ValueError:
        return None


def check_price_and_quantity(
    aligned_lines: list[AlignedLine],
    *,
    purchase_order: ExtractionResult | None = None,
    goods_received_notes: list[ExtractionResult] | None = None,
    tolerances: ToleranceConfig | None = None,
    start_index: int = 1,
) -> list[Finding]:
    """Compare unit prices, quantities (vs PO & GRN), and delivery dates using Decimal."""
    tol = tolerances or ToleranceConfig()
    findings: list[Finding] = []
    counter = start_index

    def next_id() -> str:
        nonlocal counter
        did = f"D-{counter:03d}"
        counter += 1
        return did

    for line in aligned_lines:
        if line.invoiced_unit_price is not None and line.ordered_unit_price is not None:
            delta_p = line.invoiced_unit_price - line.ordered_unit_price
            if delta_p > Decimal("0"):
                pct_p = (
                    ((delta_p / line.ordered_unit_price) * Decimal("100")).quantize(Decimal("0.01"))
                    if line.ordered_unit_price > Decimal("0")
                    else Decimal("100.00")
                )
                exceeds_abs = delta_p > tol.price_tolerance_abs
                exceeds_pct = pct_p > tol.price_tolerance_percent
                if exceeds_abs and exceeds_pct:
                    impact = (
                        (delta_p * line.invoiced_qty).quantize(Decimal("0.01"))
                        if line.invoiced_qty is not None
                        else Decimal("0.00")
                    )
                    severity: Severity = "high" if pct_p > Decimal("5.00") else "medium"
                    findings.append(
                        Finding(
                            discrepancy_id=next_id(),
                            type="price_variance",
                            severity=severity,
                            line_reference=line.reference,
                            deltas={
                                "invoiced_unit_price": f"{line.invoiced_unit_price:.2f}",
                                "ordered_unit_price": f"{line.ordered_unit_price:.2f}",
                                "delta_unit_price": f"{delta_p:.2f}",
                                "delta_percent": f"{pct_p:.2f}",
                                "line_amount_impact": f"{impact:.2f}",
                            },
                            rule_applied="three_way_match.unit_price_check",
                            document_evidence=(
                                _evidence_ref(line.invoice_line.unit_price)
                                + _evidence_ref(line.po_line.unit_price)
                            ),
                            explanation=(
                                f"Line {line.reference}: invoiced unit price {line.invoiced_unit_price:.2f} "
                                f"exceeds PO price {line.ordered_unit_price:.2f} (+{pct_p:.2f} %, impact {impact:.2f})."
                            ),
                        )
                    )

        if line.invoiced_qty is not None:
            admissible_qty = (
                min(line.ordered_qty, line.received_qty)
                if line.ordered_qty is not None
                else line.received_qty
            )
            delta_q = line.invoiced_qty - admissible_qty
            if delta_q > Decimal("0"):
                pct_q = (
                    ((delta_q / admissible_qty) * Decimal("100")).quantize(Decimal("0.01"))
                    if admissible_qty > Decimal("0")
                    else Decimal("100.00")
                )
                if pct_q > tol.qty_tolerance_percent:
                    impact_q = (
                        (delta_q * line.invoiced_unit_price).quantize(Decimal("0.01"))
                        if line.invoiced_unit_price is not None
                        else Decimal("0.00")
                    )
                    evidence = _evidence_ref(line.invoice_line.quantity)
                    for gl in line.grn_lines:
                        evidence.extend(_evidence_ref(gl.quantity_received))
                    findings.append(
                        Finding(
                            discrepancy_id=next_id(),
                            type="quantity_over_po",
                            severity="high",
                            line_reference=line.reference,
                            deltas={
                                "invoiced_quantity": str(line.invoiced_qty),
                                "ordered_quantity": str(line.ordered_qty) if line.ordered_qty is not None else "",
                                "received_quantity": str(line.received_qty),
                                "admissible_quantity": str(admissible_qty),
                                "delta_quantity": str(delta_q),
                                "delta_percent": f"{pct_q:.2f}",
                                "line_amount_impact": f"{impact_q:.2f}",
                            },
                            rule_applied="three_way_match.quantity_check",
                            document_evidence=evidence,
                            explanation=(
                                f"Line {line.reference}: invoiced quantity {line.invoiced_qty} "
                                f"exceeds admissible quantity {admissible_qty} by {delta_q} (+{pct_q:.2f} %)."
                            ),
                        )
                    )

    if purchase_order is not None and goods_received_notes:
        expected_date = _parse_iso_date(purchase_order.document.expected_delivery_date)
        if expected_date is not None:
            dated_grns = [
                (grn, _parse_iso_date(grn.document.receipt_date))
                for grn in goods_received_notes
            ]
            valid_dates = [(grn, dt) for grn, dt in dated_grns if dt is not None]
            if valid_dates:
                latest_grn, actual_date = max(valid_dates, key=lambda pair: pair[1])
                delay_days = (actual_date - expected_date).days
                if delay_days > tol.delivery_grace_days:
                    delay_sev: Severity = "low" if delay_days <= 3 else "medium"
                    findings.append(
                        Finding(
                            discrepancy_id=next_id(),
                            type="late_delivery",
                            severity=delay_sev,
                            deltas={
                                "expected_delivery_date": expected_date.isoformat(),
                                "actual_delivery_date": actual_date.isoformat(),
                                "delay_days": str(delay_days),
                            },
                            rule_applied="three_way_match.delivery_date_check",
                            document_evidence=(
                                _evidence_ref(latest_grn.document.receipt_date)
                                + _evidence_ref(purchase_order.document.expected_delivery_date)
                            ),
                            explanation=(
                                f"Delivery received on {actual_date.isoformat()}, "
                                f"{delay_days} day(s) after expected date {expected_date.isoformat()}."
                            ),
                        )
                    )

    return findings
