"""Generate E3-S1-01 synthetic Invoice / PO / GRN JSON fixtures matching doc_service schema."""

from __future__ import annotations

import json
from decimal import Decimal
from pathlib import Path
from typing import Any

FIXTURES_DIR = Path(__file__).resolve().parents[1] / "data" / "fixtures"


def _field(
    value: str | None,
    doc_id: str,
    page: int = 1,
    bbox: list[float] | None = None,
    confidence: float = 1.0,
    status: str = "ok",
    raw_text: str | None = None,
) -> dict[str, Any]:
    if value is None:
        return {
            "value": None,
            "raw_text": None,
            "confidence": 0.0,
            "status": "missing",
            "evidence": None,
        }
    return {
        "value": value,
        "raw_text": raw_text if raw_text is not None else value,
        "confidence": confidence,
        "status": status,
        "evidence": {
            "document_id": doc_id,
            "page": page,
            "bbox": bbox or [40.0, 100.0, 140.0, 112.0],
            "source": "native_text",
        },
    }


def _party(doc_id: str, name: str, tax_id: str, address: str) -> dict[str, Any]:
    return {
        "name": _field(name, doc_id, confidence=0.95),
        "tax_id": _field(tax_id, doc_id, confidence=0.95),
        "address": _field(address, doc_id, confidence=0.90),
    }


def _make_line(
    doc_id: str,
    line_num: int,
    ref: str,
    desc: str,
    qty: str,
    unit: str,
    unit_price: str | None = None,
    tax_rate: str = "20.00",
    is_grn: bool = False,
) -> dict[str, Any]:
    y = 280.0 + (line_num - 1) * 18.0
    if is_grn:
        return {
            "line_number": line_num,
            "reference": _field(ref, doc_id, bbox=[40.0, y, 90.0, y + 12.0]),
            "description": _field(desc, doc_id, bbox=[110.0, y, 210.0, y + 12.0]),
            "quantity_received": _field(qty, doc_id, bbox=[310.0, y, 340.0, y + 12.0]),
            "unit": _field(unit, doc_id, bbox=[350.0, y, 390.0, y + 12.0]),
        }
    assert unit_price is not None
    line_total = (Decimal(qty) * Decimal(unit_price)).quantize(Decimal("0.01"))
    return {
        "line_number": line_num,
        "reference": _field(ref, doc_id, bbox=[40.0, y, 90.0, y + 12.0]),
        "description": _field(desc, doc_id, bbox=[110.0, y, 210.0, y + 12.0]),
        "quantity": _field(qty, doc_id, bbox=[310.0, y, 340.0, y + 12.0]),
        "unit": _field(unit, doc_id, bbox=[350.0, y, 390.0, y + 12.0]),
        "unit_price": _field(unit_price, doc_id, bbox=[420.0, y, 455.0, y + 12.0]),
        "tax_rate_percent": _field(tax_rate, doc_id, bbox=[470.0, y, 500.0, y + 12.0]),
        "line_total_excl_tax": _field(str(line_total), doc_id, bbox=[515.0, y, 555.0, y + 12.0]),
    }


def _totals(doc_id: str, lines: list[dict[str, Any]], override_incl: str | None = None) -> dict[str, Any]:
    excl = sum(Decimal(line["line_total_excl_tax"]["value"]) for line in lines)
    tax = (excl * Decimal("0.20")).quantize(Decimal("0.01"))
    incl = Decimal(override_incl) if override_incl is not None else (excl + tax).quantize(Decimal("0.01"))
    return {
        "total_excl_tax": _field(f"{excl:.2f}", doc_id, bbox=[515.0, 360.0, 555.0, 372.0]),
        "total_tax": _field(f"{tax:.2f}", doc_id, bbox=[515.0, 375.0, 555.0, 387.0]),
        "total_incl_tax": _field(f"{incl:.2f}", doc_id, bbox=[515.0, 390.0, 555.0, 402.0]),
    }


def _wrap_doc(doc_id: str, doc_type: str, document: dict[str, Any]) -> dict[str, Any]:
    return {
        "schema_version": "0.1",
        "document_id": doc_id,
        "document_type": doc_type,
        "type_confidence": 0.95,
        "pages": [{"number": 1, "width": 595.28, "height": 841.89, "text_source": "native_text"}],
        "document": document,
        "issues": [],
    }


def _make_po(
    doc_id: str,
    po_number: str,
    po_date: str,
    expected_delivery: str,
    lines: list[dict[str, Any]],
    supplier_name: str = "Atlas Composants SA",
    supplier_ice: str = "001234567000089",
    currency: str = "EUR",
) -> dict[str, Any]:
    return _wrap_doc(
        doc_id,
        "purchase_order",
        {
            "document_type": "purchase_order",
            "po_number": _field(po_number, doc_id),
            "po_date": _field(po_date, doc_id),
            "expected_delivery_date": _field(expected_delivery, doc_id),
            "supplier": _party(doc_id, supplier_name, supplier_ice, "14 rue Ibn Batouta, Casablanca"),
            "buyer": _party(doc_id, "Nordia Industrie SARL", "009988776000043", "3 avenue Hassan II, Tanger"),
            "currency": _field(currency, doc_id),
            "lines": lines,
            "totals": _totals(doc_id, lines),
        },
    )


def _make_grn(
    doc_id: str,
    grn_number: str,
    receipt_date: str,
    po_ref: str,
    lines: list[dict[str, Any]],
    supplier_name: str = "Atlas Composants SA",
    supplier_ice: str = "001234567000089",
) -> dict[str, Any]:
    return _wrap_doc(
        doc_id,
        "goods_received_note",
        {
            "document_type": "goods_received_note",
            "grn_number": _field(grn_number, doc_id),
            "receipt_date": _field(receipt_date, doc_id),
            "po_reference": _field(po_ref, doc_id),
            "supplier": _party(doc_id, supplier_name, supplier_ice, "14 rue Ibn Batouta, Casablanca"),
            "buyer": _party(doc_id, "Nordia Industrie SARL", "009988776000043", "3 avenue Hassan II, Tanger"),
            "lines": lines,
        },
    )


def _make_invoice(
    doc_id: str,
    inv_number: str,
    inv_date: str,
    due_date: str,
    po_ref: str,
    lines: list[dict[str, Any]],
    supplier_name: str = "Atlas Composants SA",
    supplier_ice: str = "001234567000089",
    currency: str = "EUR",
    override_incl: str | None = None,
) -> dict[str, Any]:
    return _wrap_doc(
        doc_id,
        "invoice",
        {
            "document_type": "invoice",
            "invoice_number": _field(inv_number, doc_id),
            "invoice_date": _field(inv_date, doc_id),
            "due_date": _field(due_date, doc_id),
            "po_reference": _field(po_ref, doc_id),
            "supplier": _party(doc_id, supplier_name, supplier_ice, "14 rue Ibn Batouta, Casablanca"),
            "buyer": _party(doc_id, "Nordia Industrie SARL", "009988776000043", "3 avenue Hassan II, Tanger"),
            "currency": _field(currency, doc_id),
            "lines": lines,
            "totals": _totals(doc_id, lines, override_incl=override_incl),
        },
    )


def build_cases() -> list[dict[str, Any]]:
    c1 = {
        "case_id": "case_01_compliant",
        "description": "Exact 3-way match: Invoice, PO, and GRN match on supplier, lines, prices, quantities, and delivery date.",
        "expected_status": "Conforme — à approuver",
        "expected_discrepancies": [],
        "purchase_order": _make_po(
            "SYN-PO-01", "PO-2026-1001", "2026-11-01", "2026-11-15",
            [_make_line("SYN-PO-01", 1, "ROUL-6204", "Roulement 6204", "100", "unité", "11.90")],
        ),
        "goods_received_notes": [
            _make_grn(
                "SYN-GRN-01", "BR-2026-1001", "2026-11-14", "PO-2026-1001",
                [_make_line("SYN-GRN-01", 1, "ROUL-6204", "Roulement 6204", "100", "unité", is_grn=True)],
            )
        ],
        "invoices": [
            _make_invoice(
                "SYN-INV-01", "FA-2026-1001", "2026-11-16", "2026-12-31", "PO-2026-1001",
                [_make_line("SYN-INV-01", 1, "ROUL-6204", "Roulement 6204", "100", "unité", "11.90")],
            )
        ],
    }

    c2 = {
        "case_id": "case_02_price_higher",
        "description": "Invoiced unit price 12.50 EUR vs PO 11.90 EUR (+5.04 %).",
        "expected_status": "Écart non justifié détecté",
        "expected_discrepancies": ["price_variance"],
        "purchase_order": _make_po(
            "SYN-PO-02", "PO-2026-1002", "2026-11-02", "2026-11-20",
            [_make_line("SYN-PO-02", 1, "ROUL-6204", "Roulement 6204", "200", "unité", "11.90")],
        ),
        "goods_received_notes": [
            _make_grn(
                "SYN-GRN-02", "BR-2026-1002", "2026-11-19", "PO-2026-1002",
                [_make_line("SYN-GRN-02", 1, "ROUL-6204", "Roulement 6204", "200", "unité", is_grn=True)],
            )
        ],
        "invoices": [
            _make_invoice(
                "SYN-INV-02", "FA-2026-1002", "2026-11-21", "2027-01-05", "PO-2026-1002",
                [_make_line("SYN-INV-02", 1, "ROUL-6204", "Roulement 6204", "200", "unité", "12.50")],
            )
        ],
    }

    c3 = {
        "case_id": "case_03_qty_over_grn",
        "description": "Invoiced 110 units vs 100 ordered and 100 received.",
        "expected_status": "Écart non justifié détecté",
        "expected_discrepancies": ["quantity_over_po"],
        "purchase_order": _make_po(
            "SYN-PO-03", "PO-2026-1003", "2026-11-03", "2026-11-20",
            [_make_line("SYN-PO-03", 1, "JOINT-T40", "Joint torique 40 mm", "100", "unité", "2.10")],
        ),
        "goods_received_notes": [
            _make_grn(
                "SYN-GRN-03", "BR-2026-1003", "2026-11-20", "PO-2026-1003",
                [_make_line("SYN-GRN-03", 1, "JOINT-T40", "Joint torique 40 mm", "100", "unité", is_grn=True)],
            )
        ],
        "invoices": [
            _make_invoice(
                "SYN-INV-03", "FA-2026-1003", "2026-11-22", "2027-01-06", "PO-2026-1003",
                [_make_line("SYN-INV-03", 1, "JOINT-T40", "Joint torique 40 mm", "110", "unité", "2.10")],
            )
        ],
    }

    c4 = {
        "case_id": "case_04_partial_delivery",
        "description": "Two partial GRNs (60 + 40 = 100 received), but invoice bills 120 units.",
        "expected_status": "Écart non justifié détecté",
        "expected_discrepancies": ["quantity_over_po"],
        "purchase_order": _make_po(
            "SYN-PO-04", "PO-2026-1004", "2026-11-04", "2026-11-25",
            [_make_line("SYN-PO-04", 1, "VIS-M8-30", "Vis M8x30 inox", "100", "unité", "0.45")],
        ),
        "goods_received_notes": [
            _make_grn(
                "SYN-GRN-04A", "BR-2026-1004A", "2026-11-18", "PO-2026-1004",
                [_make_line("SYN-GRN-04A", 1, "VIS-M8-30", "Vis M8x30 inox", "60", "unité", is_grn=True)],
            ),
            _make_grn(
                "SYN-GRN-04B", "BR-2026-1004B", "2026-11-24", "PO-2026-1004",
                [_make_line("SYN-GRN-04B", 1, "VIS-M8-30", "Vis M8x30 inox", "40", "unité", is_grn=True)],
            ),
        ],
        "invoices": [
            _make_invoice(
                "SYN-INV-04", "FA-2026-1004", "2026-11-26", "2027-01-10", "PO-2026-1004",
                [_make_line("SYN-INV-04", 1, "VIS-M8-30", "Vis M8x30 inox", "120", "unité", "0.45")],
            )
        ],
    }

    c5 = {
        "case_id": "case_05_duplicate_invoice",
        "description": "Same invoice number FA-2026-1005 submitted twice for the same supplier.",
        "expected_status": "Écart non justifié détecté",
        "expected_discrepancies": ["duplicate_invoice"],
        "purchase_order": _make_po(
            "SYN-PO-05", "PO-2026-1005", "2026-11-05", "2026-11-20",
            [_make_line("SYN-PO-05", 1, "ROUL-6204", "Roulement 6204", "50", "unité", "11.90")],
        ),
        "goods_received_notes": [
            _make_grn(
                "SYN-GRN-05", "BR-2026-1005", "2026-11-19", "PO-2026-1005",
                [_make_line("SYN-GRN-05", 1, "ROUL-6204", "Roulement 6204", "50", "unité", is_grn=True)],
            )
        ],
        "invoices": [
            _make_invoice(
                "SYN-INV-05A", "FA-2026-1005", "2026-11-21", "2027-01-05", "PO-2026-1005",
                [_make_line("SYN-INV-05A", 1, "ROUL-6204", "Roulement 6204", "50", "unité", "11.90")],
            ),
            _make_invoice(
                "SYN-INV-05B", "FA-2026-1005", "2026-11-21", "2027-01-05", "PO-2026-1005",
                [_make_line("SYN-INV-05B", 1, "ROUL-6204", "Roulement 6204", "50", "unité", "11.90")],
            ),
        ],
    }

    c6 = {
        "case_id": "case_06_missing_grn",
        "description": "Invoice and PO exist, but no GRN has been received yet -> must route to À vérifier.",
        "expected_status": "À vérifier",
        "expected_discrepancies": ["missing_document"],
        "purchase_order": _make_po(
            "SYN-PO-06", "PO-2026-1006", "2026-11-06", "2026-11-25",
            [_make_line("SYN-PO-06", 1, "ROUL-6204", "Roulement 6204", "80", "unité", "11.90")],
        ),
        "goods_received_notes": [],
        "invoices": [
            _make_invoice(
                "SYN-INV-06", "FA-2026-1006", "2026-11-26", "2027-01-10", "PO-2026-1006",
                [_make_line("SYN-INV-06", 1, "ROUL-6204", "Roulement 6204", "80", "unité", "11.90")],
            )
        ],
    }

    c7 = {
        "case_id": "case_07_arithmetic_error",
        "description": "Invoice total_incl_tax is 1528.00 instead of 1428.00 (1190.00 HT + 238.00 TVA).",
        "expected_status": "Écart non justifié détecté",
        "expected_discrepancies": ["arithmetic_error"],
        "purchase_order": _make_po(
            "SYN-PO-07", "PO-2026-1007", "2026-11-07", "2026-11-22",
            [_make_line("SYN-PO-07", 1, "ROUL-6204", "Roulement 6204", "100", "unité", "11.90")],
        ),
        "goods_received_notes": [
            _make_grn(
                "SYN-GRN-07", "BR-2026-1007", "2026-11-21", "PO-2026-1007",
                [_make_line("SYN-GRN-07", 1, "ROUL-6204", "Roulement 6204", "100", "unité", is_grn=True)],
            )
        ],
        "invoices": [
            _make_invoice(
                "SYN-INV-07", "FA-2026-1007", "2026-11-23", "2027-01-07", "PO-2026-1007",
                [_make_line("SYN-INV-07", 1, "ROUL-6204", "Roulement 6204", "100", "unité", "11.90")],
                override_incl="1528.00",
            )
        ],
    }

    return [c1, c2, c3, c4, c5, c6, c7]


def main() -> None:
    FIXTURES_DIR.mkdir(parents=True, exist_ok=True)
    cases = build_cases()
    manifest = []
    for case in cases:
        out_path = FIXTURES_DIR / f"{case['case_id']}.json"
        out_path.write_text(json.dumps(case, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        manifest.append(
            {
                "case_id": case["case_id"],
                "file": out_path.name,
                "description": case["description"],
                "expected_status": case["expected_status"],
                "expected_discrepancies": case["expected_discrepancies"],
            }
        )
    (FIXTURES_DIR / "manifest.json").write_text(
        json.dumps({"cases": manifest}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Generated {len(cases)} fixture files in {FIXTURES_DIR}")


if __name__ == "__main__":
    main()
