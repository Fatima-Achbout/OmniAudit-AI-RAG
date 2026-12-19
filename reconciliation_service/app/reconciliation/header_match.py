"""E3-S2-01 — Deterministic supplier, reference, and currency header matching."""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from reconciliation_service.app.clients.supplier_map import (
    DEFAULT_SUPPLIER_REGISTRY,
    SupplierRegistry,
    normalize_supplier_name,
)
from reconciliation_service.app.schemas.inputs import ExtractedField, ExtractionResult, PartyInfo
from reconciliation_service.app.schemas.report import DocumentEvidenceRef, Finding

# REVISE: Load allowed ISO 4217 currencies from config/DB when onboarding multi-country suppliers.
KNOWN_CURRENCIES = frozenset({"EUR", "MAD", "USD", "GBP", "CHF", "CAD"})
_ISO_CURRENCY_RE = re.compile(r"^[A-Z]{3}$")


@dataclass
class HeaderMatchResult:
    """Result of header-level matching across Invoice, PO, and GRN(s)."""

    findings: list[Finding] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)
    needs_verification: bool = False
    supplier_id: str | None = None
    contract_id: str | None = None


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


def _suppliers_match(a: PartyInfo, b: PartyInfo) -> bool:
    """Compare two supplier blocks by ICE (if both present) and normalized name."""
    ice_a = (a.tax_id.value or "").strip() if a.tax_id.status not in ("missing", "invalid") else ""
    ice_b = (b.tax_id.value or "").strip() if b.tax_id.status not in ("missing", "invalid") else ""
    if ice_a and ice_b and ice_a != ice_b:
        return False

    name_a = a.name.value if a.name.status not in ("missing", "invalid") else None
    name_b = b.name.value if b.name.status not in ("missing", "invalid") else None
    if name_a and name_b:
        return normalize_supplier_name(name_a) == normalize_supplier_name(name_b)
    return bool(ice_a and ice_b and ice_a == ice_b)


def match_headers(
    invoice: ExtractionResult | None,
    purchase_order: ExtractionResult | None,
    goods_received_notes: list[ExtractionResult],
    *,
    registry: SupplierRegistry = DEFAULT_SUPPLIER_REGISTRY,
    start_index: int = 1,
) -> HeaderMatchResult:
    """Validate document presence, PO references, supplier identity, and currency consistency."""
    result = HeaderMatchResult()
    counter = start_index

    def add_finding(
        ftype: str,
        explanation: str,
        *,
        severity: str = "high",
        rule: str,
        deltas: dict[str, str] | None = None,
        evidence: list[DocumentEvidenceRef] | None = None,
        verify: bool = True,
    ) -> None:
        nonlocal counter
        result.findings.append(
            Finding(
                discrepancy_id=f"D-{counter:03d}",
                type=ftype,
                severity=severity,  # type: ignore[arg-type]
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

    missing_docs = []
    if invoice is None:
        missing_docs.append("invoice")
    if purchase_order is None:
        missing_docs.append("purchase_order")
    if not goods_received_notes:
        missing_docs.append("goods_received_note")
    if missing_docs:
        add_finding(
            "missing_document",
            f"Missing required document(s): {', '.join(missing_docs)}.",
            rule="header_match.required_documents",
        )
        if invoice is not None:
            rec = registry.resolve(invoice.document.supplier.name.value, invoice.document.supplier.tax_id.value)
            if rec:
                result.supplier_id = rec.supplier_id
                result.contract_id = rec.contract_id
        return result

    assert invoice is not None and purchase_order is not None

    rec = registry.resolve(invoice.document.supplier.name.value, invoice.document.supplier.tax_id.value)
    if rec:
        result.supplier_id = rec.supplier_id
        result.contract_id = rec.contract_id

    po_num = (purchase_order.document.po_number.value or "").strip()
    inv_po_ref = (invoice.document.po_reference.value or "").strip()
    if not po_num or not inv_po_ref or inv_po_ref != po_num:
        add_finding(
            "po_reference_mismatch",
            f"Invoice PO reference '{inv_po_ref or 'MISSING'}' does not match PO number '{po_num or 'MISSING'}'.",
            rule="header_match.invoice_po_reference",
            deltas={"invoice_po_reference": inv_po_ref, "po_number": po_num},
            evidence=_evidence_ref(invoice.document.po_reference) + _evidence_ref(purchase_order.document.po_number),
        )

    for grn in goods_received_notes:
        grn_po_ref = (grn.document.po_reference.value or "").strip()
        if not po_num or not grn_po_ref or grn_po_ref != po_num:
            add_finding(
                "po_reference_mismatch",
                f"GRN {grn.document_id} PO reference '{grn_po_ref or 'MISSING'}' does not match PO number '{po_num or 'MISSING'}'.",
                rule="header_match.grn_po_reference",
                deltas={"grn_id": grn.document_id, "grn_po_reference": grn_po_ref, "po_number": po_num},
                evidence=_evidence_ref(grn.document.po_reference) + _evidence_ref(purchase_order.document.po_number),
            )

    if not _suppliers_match(invoice.document.supplier, purchase_order.document.supplier):
        add_finding(
            "supplier_mismatch",
            (
                f"Supplier mismatch between Invoice ('{invoice.document.supplier.name.value}') "
                f"and PO ('{purchase_order.document.supplier.name.value}')."
            ),
            rule="header_match.invoice_po_supplier",
            deltas={
                "invoice_supplier": str(invoice.document.supplier.name.value or ""),
                "po_supplier": str(purchase_order.document.supplier.name.value or ""),
            },
            evidence=_evidence_ref(invoice.document.supplier.name) + _evidence_ref(purchase_order.document.supplier.name),
        )

    for grn in goods_received_notes:
        if not _suppliers_match(invoice.document.supplier, grn.document.supplier):
            add_finding(
                "supplier_mismatch",
                (
                    f"Supplier mismatch between Invoice ('{invoice.document.supplier.name.value}') "
                    f"and GRN {grn.document_id} ('{grn.document.supplier.name.value}')."
                ),
                rule="header_match.invoice_grn_supplier",
                deltas={
                    "grn_id": grn.document_id,
                    "invoice_supplier": str(invoice.document.supplier.name.value or ""),
                    "grn_supplier": str(grn.document.supplier.name.value or ""),
                },
                evidence=_evidence_ref(invoice.document.supplier.name) + _evidence_ref(grn.document.supplier.name),
            )

    inv_curr = (invoice.document.currency.value or "").strip().upper()
    po_curr = (purchase_order.document.currency.value or "").strip().upper()

    if (
        not _ISO_CURRENCY_RE.match(inv_curr)
        or inv_curr not in KNOWN_CURRENCIES
        or not _ISO_CURRENCY_RE.match(po_curr)
        or po_curr not in KNOWN_CURRENCIES
    ):
        add_finding(
            "unknown_currency",
            f"Unknown or missing currency (Invoice: '{inv_curr or 'MISSING'}', PO: '{po_curr or 'MISSING'}').",
            rule="header_match.known_currency",
            deltas={"invoice_currency": inv_curr, "po_currency": po_curr},
            evidence=_evidence_ref(invoice.document.currency) + _evidence_ref(purchase_order.document.currency),
        )
    elif inv_curr != po_curr:
        add_finding(
            "currency_mismatch",
            f"Currency mismatch: Invoice is '{inv_curr}' while PO is '{po_curr}' (no implicit FX conversion).",
            rule="header_match.currency_consistency",
            deltas={"invoice_currency": inv_curr, "po_currency": po_curr},
            evidence=_evidence_ref(invoice.document.currency) + _evidence_ref(purchase_order.document.currency),
        )

    return result
