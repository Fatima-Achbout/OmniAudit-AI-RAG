"""Generate the end-to-end demo set: one order, its receipt and its invoice, with three seeded
discrepancies, deterministically.

The plan's minimum demo uploads an invoice, a PO, a GRN and a supplier contract, then finds at
least one seeded mismatch. These three documents belong to the supplier of ``rag_service``'s
sample contract ``CTR-FR-001`` (Atlas Composants SA, supplier ``SUP-001``). Their discrepancies
are those of ``rag_service/data/samples/mock_discrepancies.json``:

- ``price_variance``: ROUL-6204 invoiced 12.50 EUR, ordered at 11.90 EUR (+5.0 %; the contract
  caps a yearly revision at 3 %, article 4.2);
- ``late_delivery``: received on 28 November 2026, expected on 23 November (5 days late; the
  contract's 21 days from the order of 2 November, article 7);
- ``quantity_over_po``: JOINT-T40 invoiced 110, ordered and received 100 (+10 %).

Run from the repository root::

    doc_service\\.venv\\Scripts\\python.exe -m doc_service.tools.make_demo

It writes ``data/demo/``: the three PDFs, their ground truth, ``scenario.json`` (the seeded
discrepancies, for the audit service's tests) and ``*.result.json`` (what ``doc_service``
returns for each PDF, for the other services to code against). All companies, identifiers and
amounts are fictitious.
"""

import json
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

from doc_service.app.pipeline import process_pdf
from doc_service.tools.make_samples import (
    ClassicDoc,
    Line,
    Party,
    _date_ref,
    _text_ref,
    _truth,
    render_classic,
    truth_json,
)

DEMO_DIR = Path(__file__).resolve().parents[1] / "data" / "demo"

SUPPLIER = Party("Atlas Composants SA", "001122334000056", "14 rue Ibn Batouta, 20250 Casablanca")
BUYER = Party("Nordia Industrie SARL", "009988776000043", "3 avenue Hassan II, 90000 Tanger")
CONTRACT_ID = "CTR-FR-001"
SUPPLIER_ID = "SUP-001"

PO_NUMBER = "PO-2026-0081"
PO_DATE = date(2026, 11, 2)
DELIVERY_DAYS = 21  # contract CTR-FR-001, article 7
EXPECTED_DELIVERY = PO_DATE + timedelta(days=DELIVERY_DAYS)
RECEIPT_DATE = EXPECTED_DELIVERY + timedelta(days=5)
INVOICE_DATE = date(2026, 11, 30)
PAYMENT_DAYS = 45  # contract CTR-FR-001, article 5.1

_ITEMS = {
    # reference: (description, unit, ordered quantity, ordered unit price)
    "ROUL-6204": ("Roulement à billes 6204", "unité", "200", "11.90"),
    "JOINT-T40": ("Joint torique 40 mm", "unité", "100", "2.35"),
    "VIS-M8-30": ("Vis tête hexagonale M8x30", "unité", "500", "0.42"),
}
_INVOICED = {"ROUL-6204": ("200", "12.50"), "JOINT-T40": ("110", "2.35")}
"""Invoice lines that differ from the order: (quantity, unit price)."""


def _lines(overrides: dict[str, tuple[str, str]] | None = None) -> list[Line]:
    lines = []
    for reference, (description, unit, quantity, price) in _ITEMS.items():
        quantity, price = (overrides or {}).get(reference, (quantity, price))
        lines.append(
            Line(reference, description, Decimal(quantity), unit, Decimal(price), Decimal("20"))
        )
    return lines


def specs() -> dict[str, tuple[str, ClassicDoc]]:
    return {
        "demo_purchase_order": (
            "DEMO-PO-0081",
            ClassicDoc(
                kind="purchase_order",
                title="BON DE COMMANDE",
                references=[
                    _text_ref("Commande N°", PO_NUMBER, "document.po_number"),
                    _date_ref("Date", PO_DATE, "document.po_date"),
                    _date_ref(
                        "Livraison prévue", EXPECTED_DELIVERY, "document.expected_delivery_date"
                    ),
                ],
                supplier=SUPPLIER,
                buyer=BUYER,
                currency="EUR",
                lines=_lines(),
                footer=f"Commande passée selon le contrat-cadre {CONTRACT_ID}.",
            ),
        ),
        "demo_goods_received_note": (
            "DEMO-GRN-0215",
            ClassicDoc(
                kind="goods_received_note",
                title="BON DE RÉCEPTION",
                references=[
                    _text_ref("Bon N°", "BR-2026-0215", "document.grn_number"),
                    _date_ref("Date de réception", RECEIPT_DATE, "document.receipt_date"),
                    _text_ref("Réf. commande", PO_NUMBER, "document.po_reference"),
                ],
                supplier=SUPPLIER,
                buyer=None,
                currency=None,
                lines=_lines(),
                footer="Document interne de réception - Nordia Industrie SARL.",
            ),
        ),
        "demo_invoice": (
            "DEMO-INV-0342",
            ClassicDoc(
                kind="invoice",
                title="FACTURE",
                references=[
                    _text_ref("Facture N°", "FA-2026-0342", "document.invoice_number"),
                    _date_ref("Date", INVOICE_DATE, "document.invoice_date"),
                    _date_ref(
                        "Échéance",
                        INVOICE_DATE + timedelta(days=PAYMENT_DAYS),
                        "document.due_date",
                    ),
                    _text_ref("Réf. commande", PO_NUMBER, "document.po_reference"),
                ],
                supplier=SUPPLIER,
                buyer=BUYER,
                currency="EUR",
                lines=_lines(_INVOICED),
                footer="Conditions de paiement : 45 jours à compter de la date de facture.",
            ),
        ),
    }


def scenario() -> dict:
    """The seeded discrepancies, in the vocabulary of ``mock_discrepancies.json``."""
    ordered = _ITEMS["ROUL-6204"][3]
    invoiced = _INVOICED["ROUL-6204"][1]
    variance = (Decimal(invoiced) / Decimal(ordered) - 1) * 100
    return {
        "supplier_id": SUPPLIER_ID,
        "contract_id": CONTRACT_ID,
        "documents": {
            "purchase_order": "DEMO-PO-0081",
            "goods_received_note": "DEMO-GRN-0215",
            "invoice": "DEMO-INV-0342",
        },
        "expected_discrepancies": [
            {
                "type": "price_variance",
                "reference": "ROUL-6204",
                "description": f"Invoiced unit price {invoiced} EUR vs PO {ordered} EUR "
                f"(+{variance:.1f} %); contract caps a yearly revision at 3 %.",
                "evidence": [
                    "DEMO-INV-0342 lines[0].unit_price",
                    "DEMO-PO-0081 lines[0].unit_price",
                ],
            },
            {
                "type": "late_delivery",
                "description": f"Received on {RECEIPT_DATE.isoformat()}, expected on "
                f"{EXPECTED_DELIVERY.isoformat()} (5 days late).",
                "evidence": [
                    "DEMO-GRN-0215 receipt_date",
                    "DEMO-PO-0081 expected_delivery_date",
                ],
            },
            {
                "type": "quantity_over_po",
                "reference": "JOINT-T40",
                "description": "Quantity invoiced 110 vs 100 ordered and 100 received (+10 %).",
                "evidence": [
                    "DEMO-INV-0342 lines[1].quantity",
                    "DEMO-PO-0081 lines[1].quantity",
                    "DEMO-GRN-0215 lines[1].quantity_received",
                ],
            },
        ],
        "consistent": [
            "VIS-M8-30: same quantity and price on the three documents",
            f"Payment term: due date {PAYMENT_DAYS} days after the invoice date (article 5.1)",
        ],
    }


def build() -> dict[str, str | bytes]:
    """Every file of the demo set by name (no file written)."""
    files: dict[str, str | bytes] = {}
    for name, (document_id, spec) in specs().items():
        pdf, values = render_classic(spec)
        truth = _truth(name, document_id, spec.kind, "native_text", pdf, values)
        result = process_pdf(pdf, document_id)
        files[f"{name}.pdf"] = pdf
        files[f"{name}.truth.json"] = truth_json(truth)
        files[f"{name}.result.json"] = _json(result.model_dump(mode="json"))
    files["scenario.json"] = _json(scenario())
    return files


def _json(data: dict) -> str:
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def write_demo(target: Path = DEMO_DIR) -> None:
    target.mkdir(parents=True, exist_ok=True)
    for name, content in build().items():
        path = target / name
        if isinstance(content, bytes):
            path.write_bytes(content)
        else:
            path.write_text(content, encoding="utf-8")
        print(f"wrote {name}")


if __name__ == "__main__":
    write_demo()
