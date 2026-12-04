"""Generate the evaluation sets: documents unlike the development samples, with their truth.

The development samples (``make_samples.py``) were seen while writing the rules. These sets
are built differently: other companies, numbers and items; layouts, labels, formats and
options drawn at random (fixed seed) from variants seen on real French, Moroccan and English
business documents; and realistic traps (letterhead of the buyer on orders and receipts,
ordered and received quantities side by side, phone and bank lines, wrapped descriptions,
tables over several pages, a blank page, labels the rules may not know).

- ``data/eval`` (set 1): frozen before the first run. Its errors were then studied to improve
  the rules, so it is a development set since then.
- ``data/eval2`` (set 2): another seed, and new variants added to every pool (labels,
  headings, companies, items, date format, line-number column, currency after the totals,
  a registry number after the tax id). Frozen before the rules were changed, run once on the
  improved rules; its errors were then studied to improve the rules again, so it is a
  development set since then.
- ``data/eval3`` (set 3): another seed, and its own new variants of the same kinds, disjoint
  from those of sets 1 and 2 and unknown to the rules when it was frozen (tests check both).
  Frozen before the rules were changed on set 2; the rules must not be tuned on it.
- ``data/eval4`` (set 4): another seed, and its own new variants of the same kinds, disjoint
  from those of sets 1 to 3 and unknown to the rules. Frozen before the local-model fallback
  was written; neither the rules nor the model's prompt may be tuned on it.
- ``data/eval5`` (set 5): another seed, and its own new variants of the same kinds, disjoint
  from those of sets 1 to 4 and unknown to the rules. Frozen before the table reading by
  column geometry was written; the rules must not be tuned on it.
- ``data/eval6`` (set 6): another seed, and its own new variants of the same kinds, disjoint
  from those of sets 1 to 5 and unknown to the rules, with two new titles per type and
  language. Frozen before the classification of new titles and the header-label changes; the
  rules must not be tuned on it.

Sets 1 and 2 are drawn exactly as before: the variants of a set never consume a random draw
in another set. See ``docs/evaluation.md``. Only the page drawing and the scan
simulation are shared with ``make_samples.py``. Run from the repository root::

    doc_service\\.venv\\Scripts\\python.exe -m doc_service.tools.make_eval_set

All companies, people, identifiers and amounts are fictitious.
"""

import random
from dataclasses import dataclass, field
from datetime import date, timedelta
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import pymupdf

from doc_service.app.evaluation.ground_truth import GroundTruth, TruthValue
from doc_service.app.fields.models import field_paths
from doc_service.tools.make_samples import (
    _FONTS,
    BOLD,
    PAGE_H,
    PAGE_W,
    REGULAR,
    SCAN_BBOX_TOLERANCE,
    Sheet,
    _rotated,
    _truth,
    scan,
    text_width,
    truth_json,
)

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
CENT = Decimal("0.01")
COUNTS = {"invoice": 14, "purchase_order": 8, "goods_received_note": 8}
SCANNED = 8
"""Native documents of each type, then scanned copies of some of them."""


# --------------------------------------------------------------------------- data

SUPPLIERS = [
    ("Sahara Bureautique SARL", ["N° 14, rue Ibn Battouta", "90000 Tanger"]),
    ("Nord Équipement SA", ["Zone industrielle Gzenaya, lot 52", "90100 Tanger"]),
    ("Médina Papeterie SARL", ["7 place du 9 Avril", "93000 Tétouan"]),
    ("Oasis Industrie SARL", ["Route de Rabat km 8", "90000 Tanger"]),
    ("Kasbah Informatique SA", ["112 boulevard Zerktouni", "20000 Casablanca"]),
    ("Cèdre Logistique SARL", ["Parc d'activités Ouled Saleh, lot 9", "27182 Bouskoura"]),
    ("Argan Services SARL", ["3 avenue Moulay Youssef", "10000 Rabat"]),
    ("Delta Pièces Techniques SA", ["Zone franche, îlot 4", "90000 Tanger"]),
]
BUYERS = [
    ("Groupe Horizon Distribution SA", ["Avenue des FAR, immeuble Nour", "20000 Casablanca"]),
    ("Tanja Agro SA", ["Zone industrielle Mghogha, lot 120", "90000 Tanger"]),
    ("Rif Textile SARL", ["25 rue de Fès", "93000 Tétouan"]),
    ("Atlantique Santé SA", ["9 boulevard Mohammed VI", "10000 Rabat"]),
]
CATALOGUE = [
    # reference, French description, English description, French unit, English unit, price
    (
        "PAP-A3-90",
        "Papier A3 90 g, ramette de 500",
        "A3 paper 90 g, ream of 500",
        "ramette",
        "ream",
        "62.40",
    ),
    (
        "STY-BL-50",
        "Stylos bille bleus, boîte de 50",
        "Blue ballpoint pens, box of 50",
        "boîte",
        "box",
        "38.90",
    ),
    ("TON-HP-26X", "Toner noir HP 26X", "HP 26X black toner", "unité", "unit", "1249.00"),
    ("CLE-USB-64", "Clé USB 64 Go", "USB stick 64 GB", "unité", "unit", "79.50"),
    (
        "CHA-ERG-02",
        "Chaise de bureau ergonomique",
        "Ergonomic office chair",
        "unité",
        "unit",
        "1890.00",
    ),
    (
        "CAB-RJ45-5",
        "Câble réseau RJ45 cat. 6, 5 m",
        "RJ45 cat. 6 network cable, 5 m",
        "unité",
        "unit",
        "24.75",
    ),
    (
        "GAN-NIT-M",
        "Gants nitrile taille M, boîte de 100",
        "Nitrile gloves size M, box of 100",
        "boîte",
        "box",
        "56.00",
    ),
    (
        "ENV-C4-250",
        "Enveloppes C4 kraft, paquet de 250",
        "C4 kraft envelopes, pack of 250",
        "paquet",
        "pack",
        "143.20",
    ),
    (
        "HUI-15W40",
        "Huile moteur 15W40, bidon 5 L",
        "15W40 engine oil, 5 L can",
        "bidon",
        "can",
        "215.00",
    ),
    (
        "FIL-PET-1K",
        "Film étirable 500 mm, rouleau",
        "Stretch film 500 mm, roll",
        "rouleau",
        "roll",
        "88.60",
    ),
    ("ROU-6205", "Roulement à billes 6205-2RS", "Ball bearing 6205-2RS", "pièce", "piece", "31.80"),
    (
        "DET-SOL-5L",
        "Détergent sols, bidon 5 L",
        "Floor detergent, 5 L can",
        "bidon",
        "can",
        "64.90",
    ),
    (
        "CAR-DBL-A4",
        "Cartons double cannelure 40x30x30",
        "Double wall boxes 40x30x30",
        "lot",
        "lot",
        "412.00",
    ),
    (
        "ECR-24-FHD",
        "Écran 24 pouces Full HD",
        "24 inch Full HD monitor",
        "unité",
        "unit",
        "1375.00",
    ),
    (
        "CAF-GR-1K",
        "Café en grains, sachet 1 kg",
        "Coffee beans, 1 kg bag",
        "sachet",
        "bag",
        "149.00",
    ),
    ("MAS-FFP2", "Masques FFP2, boîte de 20", "FFP2 masks, box of 20", "boîte", "box", "45.60"),
]
LONG_DESCRIPTIONS = {
    "fr": "Prestation de maintenance préventive trimestrielle des équipements de production",
    "en": "Quarterly preventive maintenance service for the production equipment",
}
RATES = [Decimal("20"), Decimal("20"), Decimal("20"), Decimal("14"), Decimal("10"), Decimal("7")]
MONTHS = {
    "fr": (
        "janvier", "février", "mars", "avril", "mai", "juin",
        "juillet", "août", "septembre", "octobre", "novembre", "décembre",
    ),
    "en": (
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December",
    ),
}  # fmt: skip

TITLES = {
    ("invoice", "fr"): ["FACTURE", "Facture", "FACTURE ORIGINALE"],
    ("invoice", "en"): ["INVOICE", "Tax Invoice", "Invoice"],
    ("purchase_order", "fr"): ["BON DE COMMANDE", "Bon de commande", "COMMANDE FOURNISSEUR"],
    ("purchase_order", "en"): ["PURCHASE ORDER", "Purchase Order"],
    ("goods_received_note", "fr"): [
        "BON DE RÉCEPTION",
        "Bon de réception",
        "BORDEREAU DE RÉCEPTION",
    ],
    ("goods_received_note", "en"): ["GOODS RECEIVED NOTE", "Goods Receipt", "Receiving Report"],
}
HEADER_LABELS = {
    ("invoice_number", "fr"): [
        "Facture N°",
        "N° de facture",
        "Numéro de facture",
        "Facture n°",
        "Réf. facture",
    ],
    ("invoice_number", "en"): ["Invoice No.", "Invoice #", "Invoice Number"],
    ("invoice_date", "fr"): ["Date", "Date de facture", "Date facture", "Date d'émission"],
    ("invoice_date", "en"): ["Date", "Invoice Date", "Date of issue"],
    ("due_date", "fr"): [
        "Échéance",
        "Date d'échéance",
        "Date limite de paiement",
        "À payer avant le",
    ],
    ("due_date", "en"): ["Due Date", "Payment due", "Due"],
    ("po_reference", "fr"): [
        "Votre commande",
        "Réf. commande",
        "N° commande",
        "Bon de commande N°",
        "Votre réf.",
    ],
    ("po_reference", "en"): ["PO Number", "Your order", "Order ref.", "Customer PO"],
    ("po_number", "fr"): ["Commande N°", "N° de commande", "Bon de commande N°", "Réf. commande"],
    ("po_number", "en"): ["PO Number", "Order No.", "PO #"],
    ("po_date", "fr"): ["Date", "Date de commande", "Date commande", "Émis le"],
    ("po_date", "en"): ["Date", "Order Date", "PO Date"],
    ("expected_delivery_date", "fr"): [
        "Livraison prévue",
        "Date de livraison",
        "Livraison souhaitée le",
        "Délai de livraison",
    ],
    ("expected_delivery_date", "en"): ["Delivery Date", "Expected delivery", "Required by"],
    ("grn_number", "fr"): ["Réception N°", "N° de réception", "Bon de réception N°", "N° BR"],
    ("grn_number", "en"): ["GRN No.", "Receipt No.", "GRN #"],
    ("receipt_date", "fr"): ["Date de réception", "Reçu le", "Date"],
    ("receipt_date", "en"): ["Receipt Date", "Received on", "Date"],
    ("currency", "fr"): ["Devise", "Monnaie"],
    ("currency", "en"): ["Currency"],
}
SUPPLIER_HEADINGS = {
    "fr": ["Fournisseur", "Vendeur", "Émetteur"],
    "en": ["Supplier", "Vendor", "From"],
}
BUYER_HEADINGS = {
    "fr": ["Client", "Facturé à", "Adressé à", "Destinataire", "Acheteur"],
    "en": ["Bill To", "Customer", "Sold To", "Buyer"],
}
PO_BUYER_HEADINGS = {
    "fr": ["Acheteur", "Client", "Commandé par"],
    "en": ["Buyer", "Ordered by", "Bill To"],
}
TAX_LABELS = {"fr": ["ICE :", "ICE", "I.C.E. :", "ICE N°"], "en": ["ICE:", "Tax ID:", "VAT No.:"]}
COLUMN_HEADERS = {
    ("reference", "fr"): ["Réf.", "Référence", "Code article", "Code"],
    ("reference", "en"): ["Ref.", "Item code", "SKU"],
    ("description", "fr"): ["Désignation", "Description", "Libellé", "Article"],
    ("description", "en"): ["Description", "Item"],
    ("quantity", "fr"): ["Qté", "Quantité", "Qté."],
    ("quantity", "en"): ["Qty", "Quantity"],
    ("unit", "fr"): ["Unité", "U.", "UM"],
    ("unit", "en"): ["Unit", "UoM"],
    ("unit_price", "fr"): ["P.U. HT", "Prix unitaire", "PU HT", "Prix U."],
    ("unit_price", "en"): ["Unit Price", "Price"],
    ("tax_rate_percent", "fr"): ["TVA", "TVA %", "Taux TVA"],
    ("tax_rate_percent", "en"): ["VAT", "VAT %", "Tax"],
    ("line_total_excl_tax", "fr"): ["Total HT", "Montant HT", "Montant"],
    ("line_total_excl_tax", "en"): ["Amount", "Line Total", "Net"],
    ("quantity_ordered", "fr"): ["Qté commandée", "Qté cdée"],
    ("quantity_ordered", "en"): ["Ordered", "Qty ordered"],
    ("quantity_received", "fr"): ["Qté reçue", "Quantité reçue", "Reçu"],
    ("quantity_received", "en"): ["Received", "Qty received"],
}
TOTAL_LABELS = {
    ("total_excl_tax", "fr"): ["Total HT", "Sous-total HT", "Montant HT", "Total hors taxes"],
    ("total_excl_tax", "en"): ["Subtotal", "Total excl. VAT", "Net total"],
    ("total_tax", "fr"): ["TVA", "Total TVA", "Montant TVA"],
    ("total_tax", "en"): ["VAT", "Total VAT", "Tax"],
    ("total_incl_tax", "fr"): ["Total TTC", "Net à payer", "Montant TTC", "Total à payer"],
    ("total_incl_tax", "en"): ["Total", "Total due", "Grand total", "Amount due"],
}
CURRENCY_PRINTS = {
    ("MAD", "fr"): ["MAD", "MAD", "DH", "Dhs"],
    ("MAD", "en"): ["MAD"],
    ("EUR", "fr"): ["EUR", "Euro"],
    ("EUR", "en"): ["EUR", "Euro"],
}
"""Printed currency. No "€": the base-14 Helvetica used to draw cannot print it."""

# New variants of set 2, added to the pools above (no other set draws them).
NEW_SUPPLIERS = [
    ("Souss Emballages SARL", ["Parc industriel Aït Melloul, lot 18", "80150 Agadir"]),
    ("Fès Électro Distribution SA", ["45 avenue des Almohades", "30000 Fès"]),
    ("Oriental Matériaux SARL", ["Route de Taourirt km 4", "60000 Oujda"]),
]
NEW_BUYERS = [
    ("Imperial Hôtels Maroc SA", ["Boulevard de la Corniche", "20180 Casablanca"]),
    ("Coopérative Laitière Saïss", ["Route d'Imouzzer km 6", "30000 Fès"]),
]
NEW_CATALOGUE = [
    (
        "VIS-M8-40",
        "Vis inox M8 x 40, boîte de 200",
        "Stainless screws M8 x 40, box of 200",
        "boîte",
        "box",
        "37.50",
    ),
    ("DIS-SSD-1T", "Disque SSD 1 To", "1 TB SSD drive", "unité", "unit", "689.00"),
    ("PAL-1208", "Palette bois 1200 x 800", "Wooden pallet 1200 x 800", "pièce", "piece", "95.00"),
    (
        "SAC-PP-50",
        "Sacs polypropylène 50 kg, lot de 100",
        "50 kg PP bags, lot of 100",
        "lot",
        "lot",
        "310.00",
    ),
]
NEW_VARIANTS: dict[str, dict[tuple[str, str], list[str]]] = {
    "titles": {
        ("invoice", "fr"): ["Facture commerciale"],
        ("invoice", "en"): ["Commercial Invoice"],
        ("purchase_order", "fr"): ["ORDRE D'ACHAT"],
        ("purchase_order", "en"): ["Purchase Order Form"],
        ("goods_received_note", "fr"): ["RÉCEPTION DE MARCHANDISES"],
        ("goods_received_note", "en"): ["Receiving Slip"],
    },
    "header_labels": {
        ("invoice_number", "fr"): ["N° Facture", "Facture No", "Pièce N°"],
        ("invoice_number", "en"): ["Invoice Ref.", "Bill No."],
        ("invoice_date", "fr"): ["Date de la facture", "Émise le"],
        ("invoice_date", "en"): ["Issued", "Billing date"],
        ("due_date", "fr"): ["Date d'échéance de paiement", "Payable le", "Paiement avant le"],
        ("due_date", "en"): ["Pay by", "Payment due date"],
        ("po_reference", "fr"): ["Réf. BC", "N° BC", "Commande client"],
        ("po_reference", "en"): ["P.O. No.", "Purchase order", "Your PO"],
        ("po_number", "fr"): ["N° BC", "Ordre d'achat N°", "Numéro BC"],
        ("po_number", "en"): ["P.O. No.", "Purchase Order #"],
        ("po_date", "fr"): ["Date BC", "Date d'émission"],
        ("po_date", "en"): ["Issue date", "Dated"],
        ("expected_delivery_date", "fr"): ["Date de livraison prévue", "À livrer le"],
        ("expected_delivery_date", "en"): ["Deliver by", "Delivery due"],
        ("grn_number", "fr"): ["N° bon de réception", "Bon N°", "BR N°"],
        ("grn_number", "en"): ["Receipt #", "Receiving No."],
        ("receipt_date", "fr"): ["Date d'entrée", "Réceptionné le"],
        ("receipt_date", "en"): ["Date received", "Receiving date"],
        ("currency", "fr"): ["Devise de facturation"],
        ("currency", "en"): ["Currency code"],
    },
    "supplier_headings": {("fr", ""): ["Prestataire", "Expéditeur"], ("en", ""): ["Seller"]},
    "buyer_headings": {("fr", ""): ["Facturer à", "Client facturé"], ("en", ""): ["Invoice to"]},
    "po_buyer_headings": {
        ("fr", ""): ["Donneur d'ordre", "Société acheteuse"],
        ("en", ""): ["Purchaser", "Issued by"],
    },
    "tax_labels": {("fr", ""): ["N° ICE :", "Identifiant ICE :"], ("en", ""): ["Tax No.:"]},
    "column_headers": {
        ("reference", "fr"): ["Réf. article", "N° article"],
        ("reference", "en"): ["Code", "Part No."],
        ("description", "fr"): ["Libellé article", "Désignation des articles"],
        ("description", "en"): ["Item description", "Product"],
        ("quantity", "fr"): ["Qté fact.", "Nombre"],
        ("quantity", "en"): ["Qty.", "No. of units"],
        ("unit", "fr"): ["U.M.", "U.V."],
        ("unit", "en"): ["UOM", "Pack"],
        ("unit_price", "fr"): ["Prix unit. HT", "P.U.", "PU"],
        ("unit_price", "en"): ["Rate", "Unit cost"],
        ("tax_rate_percent", "fr"): ["Taux", "% TVA"],
        ("tax_rate_percent", "en"): ["Tax %", "VAT rate"],
        ("line_total_excl_tax", "fr"): ["Montant total HT", "Total ligne"],
        ("line_total_excl_tax", "en"): ["Total", "Net amount"],
        ("quantity_ordered", "fr"): ["Commandé", "Qté BC"],
        ("quantity_ordered", "en"): ["Ordered qty", "PO qty"],
        ("quantity_received", "fr"): ["Qté livrée", "Livré", "Qté réceptionnée"],
        ("quantity_received", "en"): ["Qty rec'd", "Delivered"],
    },
    "total_labels": {
        ("total_excl_tax", "fr"): ["Total H.T.", "Base HT"],
        ("total_excl_tax", "en"): ["Total before tax", "Net amount"],
        ("total_tax", "fr"): ["Montant de la TVA", "T.V.A."],
        ("total_tax", "en"): ["Total tax", "VAT amount"],
        ("total_incl_tax", "fr"): ["Total T.T.C.", "Montant à payer"],
        ("total_incl_tax", "en"): ["Total amount", "Balance due"],
    },
}
LINE_NUMBER_HEADERS = {"fr": ["N°", "#", "Ligne"], "en": ["#", "No.", "Line"]}
REGISTRY_TEXT = {"fr": "- RC : 48213", "en": "- Reg. No. 48213"}
"""Printed after the tax id on some documents of set 2 (another identifier on the same line)."""
NEW_NUMBERS = {
    "invoice": "FCT{:06d}",
    "purchase_order": "OA-26-{:04d}",
    "goods_received_note": "RM{:05d}",
}
MONTHS_SHORT = {
    "fr": (
        "janv.", "févr.", "mars", "avr.", "mai", "juin",
        "juil.", "août", "sept.", "oct.", "nov.", "déc.",
    ),
    "en": (
        "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
    ),
}  # fmt: skip

_BASE_POOLS = {
    "titles": TITLES,
    "header_labels": HEADER_LABELS,
    "column_headers": COLUMN_HEADERS,
    "total_labels": TOTAL_LABELS,
}
_BASE_BY_LANG = {
    "supplier_headings": SUPPLIER_HEADINGS,
    "buyer_headings": BUYER_HEADINGS,
    "po_buyer_headings": PO_BUYER_HEADINGS,
    "tax_labels": TAX_LABELS,
}


@dataclass(frozen=True)
class Variants:
    """New variants of one set, added to the base pools (same structure as set 2's above)."""

    suppliers: list
    buyers: list
    catalogue: list
    labels: dict[str, dict[tuple[str, str], list[str]]]
    numbers: dict[str, str]
    """One more numbering scheme per document type."""
    line_number_headers: dict[str, list[str]]
    registry_text: dict[str, str]


SET_2_VARIANTS = Variants(
    NEW_SUPPLIERS,
    NEW_BUYERS,
    NEW_CATALOGUE,
    NEW_VARIANTS,
    NEW_NUMBERS,
    LINE_NUMBER_HEADERS,
    REGISTRY_TEXT,
)
SET_3_VARIANTS = Variants(
    suppliers=[
        (
            "Atlas Froid Industriel SARL",
            ["Zone industrielle Sidi Ghanem, lot 77", "40110 Marrakech"],
        ),
        ("Kénitra Plastiques SA", ["Route de Mehdia km 3", "14000 Kénitra"]),
        ("Saharienne de Services SARL", ["Avenue Mekka, n° 12", "70000 Laâyoune"]),
    ],
    buyers=[
        ("Clinique Al Amal SA", ["Rue Ibn Sina, quartier Agdal", "10090 Rabat"]),
        ("Minoterie du Gharb SARL", ["Route de Sidi Kacem km 2", "16000 Sidi Slimane"]),
    ],
    catalogue=[
        (
            "GEL-HY-500",
            "Gel hydroalcoolique, flacon 500 ml",
            "Hand sanitiser gel, 500 ml bottle",
            "flacon",
            "bottle",
            "42.00",
        ),
        ("CAD-LT-40", "Cadenas laiton 40 mm", "40 mm brass padlock", "pièce", "piece", "58.90"),
        (
            "RUB-AD-50",
            "Ruban adhésif 50 mm, rouleau de 66 m",
            "50 mm packing tape, 66 m roll",
            "rouleau",
            "roll",
            "14.20",
        ),
        ("LED-T8-18", "Tube LED 18 W, 120 cm", "18 W LED tube, 120 cm", "unité", "unit", "36.50"),
    ],
    labels={
        "titles": {
            ("invoice", "fr"): ["FACTURE CLIENT"],
            ("invoice", "en"): ["Sales Invoice"],
            ("purchase_order", "fr"): ["COMMANDE D'ACHAT"],
            ("purchase_order", "en"): ["Procurement Order"],
            ("goods_received_note", "fr"): ["PV DE RÉCEPTION"],
            ("goods_received_note", "en"): ["Delivery Receipt"],
        },
        "header_labels": {
            ("invoice_number", "fr"): ["Facture réf.", "N° de pièce"],
            ("invoice_number", "en"): ["Invoice ID", "Document No."],
            ("invoice_date", "fr"): ["Établie le", "Date de pièce"],
            ("invoice_date", "en"): ["Invoiced on", "Document date"],
            ("due_date", "fr"): ["Exigible le", "Date de règlement"],
            ("due_date", "en"): ["Payment date", "Payable by"],
            ("po_reference", "fr"): ["Bon de commande client", "Vos réf."],
            ("po_reference", "en"): ["Buyer PO", "Order code"],
            ("po_number", "fr"): ["Commande numéro", "N° d'ordre"],
            ("po_number", "en"): ["Order ID", "Purchase No."],
            ("po_date", "fr"): ["Établi le", "Date de l'ordre"],
            ("po_date", "en"): ["Ordered on", "Order issued"],
            ("expected_delivery_date", "fr"): ["Livrable le", "Mise à disposition"],
            ("expected_delivery_date", "en"): ["Ship by", "Requested delivery"],
            ("grn_number", "fr"): ["PV N°", "N° d'entrée"],
            ("grn_number", "en"): ["Delivery receipt No.", "Inbound No."],
            ("receipt_date", "fr"): ["Livré le", "Date d'arrivée"],
            ("receipt_date", "en"): ["Arrival date", "Delivered on"],
            ("currency", "fr"): ["Monnaie de règlement"],
            ("currency", "en"): ["Billing currency"],
        },
        "supplier_headings": {
            ("fr", ""): ["Fourni par", "Société émettrice"],
            ("en", ""): ["Provider"],
        },
        "buyer_headings": {
            ("fr", ""): ["Débiteur", "Doit"],
            ("en", ""): ["Charge to"],
        },
        "po_buyer_headings": {
            ("fr", ""): ["Commanditaire", "Service acheteur"],
            ("en", ""): ["Requested by", "Ordering party"],
        },
        "tax_labels": {("fr", ""): ["Num. ICE :", "Code ICE :"], ("en", ""): ["Company ID:"]},
        "column_headers": {
            ("reference", "fr"): ["Code produit", "Réf. produit"],
            ("reference", "en"): ["Product code", "Item No."],
            ("description", "fr"): ["Nature des articles", "Libellé produit"],
            ("description", "en"): ["Goods", "Details"],
            ("quantity", "fr"): ["Qtés", "Quantités"],
            ("quantity", "en"): ["Units", "Count"],
            ("unit", "fr"): ["U. mesure", "Cond."],
            ("unit", "en"): ["Measure", "Pkg"],
            ("unit_price", "fr"): ["Prix HT", "Tarif"],
            ("unit_price", "en"): ["Price each", "Unit rate"],
            ("tax_rate_percent", "fr"): ["Tx TVA", "Taux appl."],
            ("tax_rate_percent", "en"): ["Tax band", "VAT pct"],
            ("line_total_excl_tax", "fr"): ["Valeur HT", "Montant net"],
            ("line_total_excl_tax", "en"): ["Extended price", "Line amount"],
            ("quantity_ordered", "fr"): ["Qté prévue", "Quantité attendue"],
            ("quantity_ordered", "en"): ["Expected qty", "Qty due"],
            ("quantity_received", "fr"): ["Qté constatée", "Quantité entrée"],
            ("quantity_received", "en"): ["Qty in", "Accepted"],
        },
        "total_labels": {
            ("total_excl_tax", "fr"): ["Total hors TVA", "Cumul HT"],
            ("total_excl_tax", "en"): ["Goods total", "Amount before VAT"],
            ("total_tax", "fr"): ["Total des taxes", "Montant des taxes"],
            ("total_tax", "en"): ["Sales tax", "Tax amount"],
            ("total_incl_tax", "fr"): ["Total général", "Somme à régler"],
            ("total_incl_tax", "en"): ["Total payable", "Invoice total"],
        },
    },
    numbers={
        "invoice": "FV-26-{:05d}",
        "purchase_order": "DA/2026/{:04d}",
        "goods_received_note": "PVR-{:04d}",
    },
    line_number_headers={"fr": ["Pos.", "Rang"], "en": ["Pos.", "Seq."]},
    registry_text={"fr": "/ IF : 40217853", "en": "/ Trade reg. 40217853"},
)


SET_4_VARIANTS = Variants(
    suppliers=[
        ("Oasis Emballages SARL", ["Lotissement Al Massira, lot 214", "45000 Ouarzazate"]),
        ("Rif Matériaux SA", ["Boulevard Mohammed V, n° 88", "93000 Tétouan"]),
        ("Tadla Agro Services SARL", ["Route de Fquih Ben Salah km 5", "23000 Béni Mellal"]),
    ],
    buyers=[
        ("Hôtel Les Remparts SA", ["Place Bab Mansour", "50000 Meknès"]),
        ("Coopérative Laitière Azrou", ["Route d'Ifrane km 2", "53100 Azrou"]),
    ],
    catalogue=[
        ("SAV-LQ-5L", "Savon liquide, bidon 5 L", "Liquid soap, 5 L can", "bidon", "can", "64.00"),
        (
            "GAN-NIT-100",
            "Gants nitrile, boîte de 100",
            "Nitrile gloves, box of 100",
            "boîte",
            "box",
            "79.50",
        ),
        (
            "CBL-RJ45-3",
            "Câble réseau RJ45, 3 m",
            "3 m RJ45 network cable",
            "pièce",
            "piece",
            "24.90",
        ),
        (
            "PAL-EU-120",
            "Palette bois 120 x 80 cm",
            "120 x 80 cm wooden pallet",
            "unité",
            "unit",
            "95.00",
        ),
    ],
    labels={
        "titles": {
            ("invoice", "fr"): ["NOTE DE FACTURATION"],
            ("invoice", "en"): ["Billing Statement"],
            ("purchase_order", "fr"): ["BON D'ACHAT"],
            ("purchase_order", "en"): ["Order Form"],
            ("goods_received_note", "fr"): ["ATTESTATION DE RÉCEPTION"],
            ("goods_received_note", "en"): ["Receiving Record"],
        },
        "header_labels": {
            ("invoice_number", "fr"): ["N° facture client", "Référence pièce"],
            ("invoice_number", "en"): ["Statement No.", "Billing ref."],
            ("invoice_date", "fr"): ["Facturé le", "Date d'édition"],
            ("invoice_date", "en"): ["Statement date", "Statement issued"],
            ("due_date", "fr"): ["Paiement attendu le", "Date butoir"],
            ("due_date", "en"): ["Pay before", "Settlement date"],
            ("po_reference", "fr"): ["Selon commande", "Commande client N°"],
            ("po_reference", "en"): ["Purchase order ref.", "Ref. of your PO"],
            ("po_number", "fr"): ["Numéro d'achat", "Ordre N°"],
            ("po_number", "en"): ["Procurement ref.", "Buying order No."],
            ("po_date", "fr"): ["Commandé le", "Date d'émission de l'ordre"],
            ("po_date", "en"): ["Raised on", "Order raised"],
            ("expected_delivery_date", "fr"): ["Date de mise en livraison", "Livraison attendue"],
            ("expected_delivery_date", "en"): ["Delivery deadline", "Due on site"],
            ("grn_number", "fr"): ["Attestation N°", "Numéro d'arrivage"],
            ("grn_number", "en"): ["Receiving record No.", "Intake No."],
            ("receipt_date", "fr"): ["Arrivé en magasin le", "Date d'entrée en stock"],
            ("receipt_date", "en"): ["Received date", "Intake date"],
            ("currency", "fr"): ["Monnaie de la facture"],
            ("currency", "en"): ["Payment currency"],
        },
        "supplier_headings": {
            ("fr", ""): ["Société prestataire", "Société venderesse"],
            ("en", ""): ["Supplied by"],
        },
        "buyer_headings": {
            ("fr", ""): ["À facturer au nom de", "Payeur"],
            ("en", ""): ["Billed party"],
        },
        "po_buyer_headings": {
            ("fr", ""): ["Entité commanditaire", "Acquéreur"],
            ("en", ""): ["Purchasing entity", "Ordering company"],
        },
        "tax_labels": {
            ("fr", ""): ["ID commun :", "Réf. ICE :"],
            ("en", ""): ["Business ID:"],
        },
        "column_headers": {
            ("reference", "fr"): ["Code art.", "Référence article"],
            ("reference", "en"): ["Article No.", "Catalogue ref."],
            ("description", "fr"): ["Nature du produit", "Désignation des biens"],
            ("description", "en"): ["Goods description", "Material"],
            ("quantity", "fr"): ["Nb unités", "Qté vend."],
            ("quantity", "en"): ["Pcs", "Billed"],
            ("unit", "fr"): ["U. vente", "Colisage"],
            ("unit", "en"): ["Sales unit", "Packing"],
            ("unit_price", "fr"): ["Prix de vente", "P.V. unitaire"],
            ("unit_price", "en"): ["Price per item", "Cost per unit"],
            ("tax_rate_percent", "fr"): ["Tx taxe", "TVA appl."],
            ("tax_rate_percent", "en"): ["Tax pct", "VAT band"],
            ("line_total_excl_tax", "fr"): ["Valeur de la ligne", "Prix total HT"],
            ("line_total_excl_tax", "en"): ["Line value", "Total net"],
            ("quantity_ordered", "fr"): ["Qté demandée", "Qté souhaitée"],
            ("quantity_ordered", "en"): ["Qty requested", "On order"],
            ("quantity_received", "fr"): ["Qté mise en stock", "Quantité arrivée"],
            ("quantity_received", "en"): ["Qty delivered", "Units accepted"],
        },
        "total_labels": {
            ("total_excl_tax", "fr"): ["Montant hors taxe", "Base imposable"],
            ("total_excl_tax", "en"): ["Net value", "Sum before tax"],
            ("total_tax", "fr"): ["TVA due", "Taxe sur la valeur ajoutée"],
            ("total_tax", "en"): ["VAT charged", "Tax total"],
            ("total_incl_tax", "fr"): ["Montant à régler", "Total facture"],
            ("total_incl_tax", "en"): ["Amount payable", "Total to pay"],
        },
    },
    numbers={
        "invoice": "FA{:04d}-26",
        "purchase_order": "ACH-{:05d}",
        "goods_received_note": "AR/26/{:04d}",
    },
    line_number_headers={"fr": ["Ord.", "Lg"], "en": ["Ln", "Idx"]},
    registry_text={"fr": "- TP : 51837264", "en": "- Lic. 51837264"},
)
"""Written before any local-model code existed, to measure the rules with and without the
model on wording that neither saw (docs/evaluation.md, set 4)."""

SET_5_VARIANTS = Variants(
    suppliers=[
        ("Océan Froid Services SARL", ["Zone industrielle Ain Sebaa, lot 57", "20250 Casablanca"]),
        ("Souss Irrigation SA", ["Avenue Hassan Ier, n° 12", "80000 Agadir"]),
        ("Gharb Plastiques SARL", ["Quartier industriel Bir Rami, lot 9", "14000 Kénitra"]),
    ],
    buyers=[
        ("Clinique Les Orangers SA", ["Rue Ibn Sina, n° 4", "40000 Marrakech"]),
        ("Lycée Technique Al Khawarizmi", ["Avenue des FAR", "60000 Oujda"]),
    ],
    catalogue=[
        (
            "TUY-PVC-50",
            "Tube PVC diamètre 50 mm, 4 m",
            "PVC pipe 50 mm, 4 m",
            "barre",
            "bar",
            "38.40",
        ),
        (
            "ROB-LAI-34",
            "Robinet laiton 3/4 pouce",
            "3/4 inch brass tap",
            "pièce",
            "piece",
            "57.80",
        ),
        (
            "MSQ-FFP2-50",
            "Masques FFP2, carton de 50",
            "FFP2 masks, carton of 50",
            "carton",
            "carton",
            "112.00",
        ),
        (
            "ENC-NR-305",
            "Cartouche d'encre noire 305",
            "Black ink cartridge 305",
            "unité",
            "unit",
            "143.90",
        ),
    ],
    labels={
        "titles": {
            ("invoice", "fr"): ["AVIS DE FACTURE"],
            ("invoice", "en"): ["Customer Bill"],
            ("purchase_order", "fr"): ["BON D'APPROVISIONNEMENT"],
            ("purchase_order", "en"): ["Supply Order"],
            ("goods_received_note", "fr"): ["CONSTAT D'ARRIVAGE"],
            ("goods_received_note", "en"): ["Goods Receipt Slip"],
        },
        "header_labels": {
            ("invoice_number", "fr"): ["Pièce de facturation N°", "N° de pièce comptable"],
            ("invoice_number", "en"): ["Bill number", "Accounting doc. No."],
            ("invoice_date", "fr"): ["Émise en date du", "Date de la pièce"],
            ("invoice_date", "en"): ["Charged on", "Bill issued on"],
            ("due_date", "fr"): ["Règlement au plus tard le", "À solder avant le"],
            ("due_date", "en"): ["Payment deadline", "Settle by"],
            ("po_reference", "fr"): ["Réf. bon de commande", "Votre ordre"],
            ("po_reference", "en"): ["Customer order ref.", "Your supply order"],
            ("po_number", "fr"): ["N° d'approvisionnement", "Réf. achat"],
            ("po_number", "en"): ["Supply order No.", "Supply ref. No."],
            ("po_date", "fr"): ["Passée le", "Date de passation"],
            ("po_date", "en"): ["Placed on", "Ordering date"],
            ("expected_delivery_date", "fr"): ["À livrer pour le", "Mise à disposition le"],
            ("expected_delivery_date", "en"): ["Ship-to date", "Expected on site"],
            ("grn_number", "fr"): ["Constat N°", "Réception numéro"],
            ("grn_number", "en"): ["Receipt slip No.", "Slip ref."],
            ("receipt_date", "fr"): ["Constaté le", "Date du PV"],
            ("receipt_date", "en"): ["Goods in on", "Slip date"],
            ("currency", "fr"): ["Devise de règlement"],
            ("currency", "en"): ["Settlement currency"],
        },
        "supplier_headings": {
            ("fr", ""): ["Fournisseur titulaire", "Entreprise émettrice"],
            ("en", ""): ["Provided by"],
        },
        "buyer_headings": {
            ("fr", ""): ["Facturé à l'ordre de", "Client destinataire"],
            ("en", ""): ["Bill recipient"],
        },
        "po_buyer_headings": {
            ("fr", ""): ["Direction des achats", "Établissement demandeur"],
            ("en", ""): ["Requesting party", "Buyer organisation"],
        },
        "tax_labels": {
            ("fr", ""): ["ICE ent. :", "ICE soc. :"],
            ("en", ""): ["Firm ICE:"],
        },
        "column_headers": {
            ("reference", "fr"): ["Réf. fournisseur", "Code interne"],
            ("reference", "en"): ["Vendor code", "Stock No."],
            ("description", "fr"): ["Détail de la fourniture", "Objet"],
            ("description", "en"): ["Merchandise", "Particulars"],
            ("quantity", "fr"): ["Qté servie", "Nbre"],
            ("quantity", "en"): ["Volume", "Supplied"],
            ("unit", "fr"): ["Condit.", "U. cpte"],
            ("unit", "en"): ["Basis", "Unit of sale"],
            ("unit_price", "fr"): ["Tarif unitaire", "P. unit."],
            ("unit_price", "en"): ["Unit charge", "Each"],
            ("tax_rate_percent", "fr"): ["Tx appl.", "Taxe en %"],
            ("tax_rate_percent", "en"): ["Levy %", "VAT ratio"],
            ("line_total_excl_tax", "fr"): ["Montant de ligne", "Valeur nette"],
            ("line_total_excl_tax", "en"): ["Extended", "Ext. amount"],
            ("quantity_ordered", "fr"): ["Qté programmée", "Qté attendue"],
            ("quantity_ordered", "en"): ["Qty expected", "Planned"],
            ("quantity_received", "fr"): ["Qté arrivée", "Qté comptée"],
            ("quantity_received", "en"): ["Qty counted", "Qty landed"],
        },
        "total_labels": {
            ("total_excl_tax", "fr"): ["Sous-total marchandises", "Montant net HT"],
            ("total_excl_tax", "en"): ["Merchandise value", "Pre-tax sum"],
            ("total_tax", "fr"): ["Montant de taxe", "TVA facturée"],
            ("total_tax", "en"): ["VAT total", "VAT payable"],
            ("total_incl_tax", "fr"): ["Total dû TTC", "Somme due"],
            ("total_incl_tax", "en"): ["Bill total", "Balance payable"],
        },
    },
    numbers={
        "invoice": "F-{:05d}/26",
        "purchase_order": "CF26-{:04d}",
        "goods_received_note": "CA-{:04d}/26",
    },
    line_number_headers={"fr": ["Rg.", "Nl"], "en": ["Pos", "Row"]},
    registry_text={"fr": "- IF : 40218753", "en": "- Tax reg. 40218753"},
)
"""Written before the table reading by column geometry, to measure line items under column
titles the rules do not know (docs/evaluation.md, set 5)."""

SET_6_VARIANTS = Variants(
    suppliers=[
        ("Rif Métallerie SARL", ["Zone industrielle Selouane, lot 31", "62000 Nador"]),
        ("Tadla Agro Services SA", ["Boulevard Mohammed V, n° 140", "23000 Béni Mellal"]),
        ("Atlantique Électricité SARL", ["Rue de Fès, n° 27", "24000 El Jadida"]),
    ],
    buyers=[
        ("Hôtel Palmeraie Ouarzazate SA", ["Avenue Moulay Rachid", "45000 Ouarzazate"]),
        ("Laiterie du Saïss SARL", ["Route d'Imouzzer km 6", "30000 Fès"]),
    ],
    catalogue=[
        (
            "DISJ-16A",
            "Disjoncteur modulaire 16 A",
            "16 A miniature circuit breaker",
            "pièce",
            "piece",
            "64.50",
        ),
        (
            "PRS-DBL-16",
            "Prise murale double 16 A",
            "Double wall socket 16 A",
            "pièce",
            "piece",
            "27.40",
        ),
        (
            "SPB-100L",
            "Sacs poubelle 100 L, rouleau de 25",
            "100 L bin bags, roll of 25",
            "rouleau",
            "roll",
            "18.60",
        ),
        (
            "GAN-CR-10",
            "Gants de manutention cuir, taille 10",
            "Leather handling gloves, size 10",
            "paire",
            "pair",
            "33.00",
        ),
    ],
    labels={
        "titles": {
            ("invoice", "fr"): ["NOTE D'HONORAIRES", "MÉMOIRE DE TRAVAUX"],
            ("invoice", "en"): ["Bill for Services", "Sales Bill"],
            ("purchase_order", "fr"): ["LETTRE DE COMMANDE", "BULLETIN DE COMMANDE"],
            ("purchase_order", "en"): ["Purchasing Order", "Material Order"],
            ("goods_received_note", "fr"): ["BON D'ENTRÉE EN MAGASIN", "FICHE DE RÉCEPTION"],
            ("goods_received_note", "en"): ["Goods Inwards Note", "Material Receipt Note"],
        },
        "header_labels": {
            ("invoice_number", "fr"): ["Note n°", "Numéro de la note"],
            ("invoice_number", "en"): ["Charge note No.", "Bill serial No."],
            ("invoice_date", "fr"): ["Note établie le", "Fait le"],
            ("invoice_date", "en"): ["Issue day", "Bill raised on"],
            ("due_date", "fr"): ["Payable au plus tard le", "Délai de paiement"],
            ("due_date", "en"): ["Remit by", "Payment expected"],
            ("po_reference", "fr"): ["Lettre de commande", "Commande liée"],
            ("po_reference", "en"): ["Linked order", "Order cited"],
            ("po_number", "fr"): ["Lettre n°", "Commande n° interne"],
            ("po_number", "en"): ["Material order No.", "Purchasing ref."],
            ("po_date", "fr"): ["Lettre datée du", "Date d'envoi"],
            ("po_date", "en"): ["Sent on", "Date ordered"],
            ("expected_delivery_date", "fr"): ["Réception souhaitée le", "À recevoir le"],
            ("expected_delivery_date", "en"): ["Needed on site", "Arrival expected"],
            ("grn_number", "fr"): ["Entrée n°", "Fiche n°"],
            ("grn_number", "en"): ["Inwards note No.", "Receipt note ref."],
            ("receipt_date", "fr"): ["Entré en magasin le", "Jour d'entrée"],
            ("receipt_date", "en"): ["Booked in on", "Date booked in"],
            ("currency", "fr"): ["Monnaie de compte"],
            ("currency", "en"): ["Currency of bill"],
        },
        "supplier_headings": {
            ("fr", ""): ["Prestataire de services", "Émetteur de la note"],
            ("en", ""): ["Service provider"],
        },
        "buyer_headings": {
            ("fr", ""): ["Note adressée à", "Débiteur de la note"],
            ("en", ""): ["Charged to"],
        },
        "po_buyer_headings": {
            ("fr", ""): ["Pôle achats", "Entité donneuse d'ordre"],
            ("en", ""): ["Ordering entity", "Purchasing unit"],
        },
        "tax_labels": {
            ("fr", ""): ["Numéro ICE :", "Identifiant commun :"],
            ("en", ""): ["ICE number:"],
        },
        "column_headers": {
            ("reference", "fr"): ["Réf. art."],
            ("reference", "en"): ["Item ref."],
            ("description", "fr"): ["Libellé de l'article"],
            ("description", "en"): ["Item details"],
            ("quantity", "fr"): ["Qté fournie"],
            ("quantity", "en"): ["Qty supplied"],
            ("unit", "fr"): ["Unité vente"],
            ("unit", "en"): ["Sold per"],
            ("unit_price", "fr"): ["Prix net unit."],
            ("unit_price", "en"): ["Net price"],
            ("tax_rate_percent", "fr"): ["Taux TVA appl."],
            ("tax_rate_percent", "en"): ["Rate of tax"],
            ("line_total_excl_tax", "fr"): ["Total net HT"],
            ("line_total_excl_tax", "en"): ["Net line value"],
            ("quantity_ordered", "fr"): ["Qté sollicitée"],
            ("quantity_ordered", "en"): ["Qty asked"],
            ("quantity_received", "fr"): ["Qté entrée"],
            ("quantity_received", "en"): ["Qty booked in"],
        },
        "total_labels": {
            ("total_excl_tax", "fr"): ["Total des honoraires HT", "Assiette HT"],
            ("total_excl_tax", "en"): ["Amount net of tax", "Amount before tax"],
            ("total_tax", "fr"): ["TVA à payer", "Taxes totales"],
            ("total_tax", "en"): ["Tax sum", "VAT added"],
            ("total_incl_tax", "fr"): ["Reste à régler", "Total de la note"],
            ("total_incl_tax", "en"): ["Sum to pay", "Bill amount"],
        },
    },
    numbers={
        "invoice": "NH-{:04d}-26",
        "purchase_order": "LC/{:04d}/2026",
        "goods_received_note": "EM-26-{:04d}",
    },
    line_number_headers={"fr": ["Num.", "Lig."], "en": ["L#", "Item"]},
    registry_text={"fr": "- CNSS : 7351204", "en": "- Social sec. 7351204"},
)
"""Written before the classification of new titles and the header-label changes, to measure
document types and header fields under wording the rules do not know (docs/evaluation.md,
set 6)."""


class Pools:
    """Variant pools of one set: the base pools, plus the set's own new variants if any."""

    def __init__(self, variants: Variants | None) -> None:
        self.variants = variants
        self.suppliers = SUPPLIERS + (variants.suppliers if variants else [])
        self.buyers = BUYERS + (variants.buyers if variants else [])
        self.catalogue = CATALOGUE + (variants.catalogue if variants else [])

    def __call__(self, table: str, key) -> list[str]:
        if table in _BASE_BY_LANG:
            base, new_key = _BASE_BY_LANG[table][key], (key, "")
        else:
            base, new_key = _BASE_POOLS[table][key], key
        new = self.variants.labels[table].get(new_key, []) if self.variants else []
        return base + new


@dataclass(frozen=True)
class EvalSpec:
    """One evaluation set: its folder, seed, id prefix, and its own new variants (if any)."""

    name: str
    seed: int
    id_prefix: str
    variants: Variants | None

    @property
    def directory(self) -> Path:
        return DATA_DIR / self.name


SET_1 = EvalSpec("eval", 20261203, "EVAL", variants=None)
SET_2 = EvalSpec("eval2", 20261204, "EVAL2", variants=SET_2_VARIANTS)
SET_3 = EvalSpec("eval3", 20261206, "EVAL3", variants=SET_3_VARIANTS)
"""Seed 20261205 drew no invoice without a due date (a case the set must cover); the next one
was taken, before any extraction was run on set 3."""
SET_4 = EvalSpec("eval4", 20261209, "EVAL4", variants=SET_4_VARIANTS)
"""Seed 20261207 drew no French date with the month in words, 20261208 no document without
a VAT total (cases the set must cover); the next one was taken, before any extraction was run
on set 4."""
SET_5 = EvalSpec("eval5", 20261210, "EVAL5", variants=SET_5_VARIANTS)
SET_6 = EvalSpec("eval6", 20261211, "EVAL6", variants=SET_6_VARIANTS)
SETS = {spec.name: spec for spec in (SET_1, SET_2, SET_3, SET_4, SET_5, SET_6)}
EVAL_DIR = SET_1.directory


# --------------------------------------------------------------------------- formats


def fmt_amount(value: Decimal, style: str) -> str:
    grouped = f"{value:,.2f}"  # 6,190.00
    if style == "fr_space":
        return grouped.replace(",", " ").replace(".", ",")
    if style == "fr_dot":
        return grouped.replace(",", "#").replace(".", ",").replace("#", ".")
    if style == "en":
        return grouped
    if style == "plain_comma":
        return f"{value:.2f}".replace(".", ",")
    return f"{value:.2f}"  # plain_dot


def fmt_quantity(value: Decimal, lang: str) -> str:
    text = str(value)
    return text.replace(".", ",") if lang == "fr" else text


def fmt_rate(rate: Decimal, style: str, lang: str) -> str:
    comma = lang == "fr"
    if style == "int_space":
        return f"{rate} %"
    if style == "int":
        return f"{rate}%"
    two = f"{rate:.2f}".replace(".", ",") if comma else f"{rate:.2f}"
    return f"{two} %" if style == "two_space" else two


def fmt_date(day: date, style: str, lang: str) -> str:
    if style == "slash":
        return day.strftime("%d/%m/%Y")
    if style == "dash":
        return day.strftime("%d-%m-%Y")
    if style == "dot":
        return day.strftime("%d.%m.%Y")
    if style == "short":
        return day.strftime("%d/%m/%y")
    if style == "iso":
        return day.isoformat()
    if style == "short_month":  # sets 2 and 3 only: 3 déc. 2026, 03 Dec 2026
        short = MONTHS_SHORT[lang][day.month - 1]
        return f"{day.day} {short} {day.year}" if lang == "fr" else f"{day:%d} {short} {day.year}"
    month = MONTHS[lang][day.month - 1]
    if lang == "en":
        return f"{month} {day.day}, {day.year}"
    return f"{'1er' if day.day == 1 else day.day} {month} {day.year}"


# --------------------------------------------------------------------------- document model


@dataclass
class Line:
    reference: str
    description: str
    unit: str
    quantity: Decimal
    unit_price: Decimal
    rate: Decimal
    ordered: Decimal | None = None  # goods received notes: quantity on the order

    @property
    def total(self) -> Decimal:
        return (self.quantity * self.unit_price).quantize(CENT, rounding=ROUND_HALF_UP)


@dataclass
class Style:
    lang: str
    title: str
    amounts: str
    dates: str
    rates: str
    header_mode: str  # inline | right | grid
    header_side: str  # left | right
    labels: dict[str, str]
    supplier_heading: str | None  # None: letterhead
    buyer_heading: str | None  # None: buyer printed as letterhead (orders and receipts)
    tax_label: str
    columns: list[tuple[str, str]]
    totals: dict[str, str]
    vat_by_rate: bool  # one VAT row per rate (with or without a VAT total)
    vat_total_row: bool
    currency_print: str | None
    address_lines: int
    phone_line: bool
    bank_footer: bool
    page_numbers: bool
    repeat_header: bool
    wrap_long: bool
    blank_last_page: bool
    size: float = 9.0
    # Sets 2 and 3 only:
    line_numbers: str | None = None  # header of a first column numbering the lines
    currency_after_totals: bool = False  # "130 348,08 MAD"
    registry_after_tax_id: str | None = None  # printed after the tax id: "- RC : 48213"


@dataclass
class Doc:
    kind: str
    name: str
    document_id: str
    number: str
    issued: date
    other_date: date | None  # due date, expected delivery; None if not printed
    po_reference: str | None
    supplier: tuple[str, list[str]]
    supplier_tax_id: str | None
    buyer: tuple[str, list[str]]
    buyer_tax_id: str | None
    currency: str
    lines: list[Line]
    style: Style
    values: list[TruthValue] = field(default_factory=list)


def _ice(rng: random.Random) -> str:
    return "00" + "".join(str(rng.randrange(10)) for _ in range(13))


def _lines(
    rng: random.Random, kind: str, lang: str, count: int, rates: list[Decimal], pools: Pools
) -> list[Line]:
    catalogue = pools.catalogue
    items = rng.sample(catalogue, min(count, len(catalogue)))
    while len(items) < count:
        items.append(rng.choice(catalogue))
    lines = []
    for index, (ref, desc_fr, desc_en, unit_fr, unit_en, price) in enumerate(items):
        quantity = Decimal(
            rng.choice([1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 24, 25, 30, 40, 50, 60, 100, 120, 250])
        )
        if unit_fr in ("bidon", "rouleau") and rng.random() < 0.3:
            quantity = Decimal(rng.choice(["2.5", "7.5", "12.5"]))
        description = desc_fr if lang == "fr" else desc_en
        reference = ref if count <= len(catalogue) else f"{ref}-{index + 1:02d}"
        line = Line(
            reference=reference,
            description=description,
            unit=unit_fr if lang == "fr" else unit_en,
            quantity=quantity,
            unit_price=Decimal(price),
            rate=rng.choice(rates),
        )
        if kind == "goods_received_note":
            line.ordered = quantity
            if rng.random() < 0.3 and quantity > 2:
                line.quantity = quantity - rng.randrange(1, int(min(quantity, 5)))
        lines.append(line)
    return lines


def _style(rng: random.Random, kind: str, lang: str, many_lines: bool, pools: Pools) -> Style:
    pick = rng.choice
    variants = pools.variants
    header_fields = {
        "invoice": ["invoice_number", "invoice_date", "due_date", "po_reference", "currency"],
        "purchase_order": ["po_number", "po_date", "expected_delivery_date", "currency"],
        "goods_received_note": ["grn_number", "receipt_date", "po_reference"],
    }[kind]
    labels = {name: pick(pools("header_labels", (name, lang))) for name in header_fields}
    amounts = (
        pick(["fr_space", "fr_space", "fr_dot", "plain_comma"])
        if lang == "fr"
        else pick(["en", "plain_dot"])
    )
    if kind == "goods_received_note":
        columns = [
            ("reference", pick(pools("column_headers", ("reference", lang)))),
            ("description", pick(pools("column_headers", ("description", lang)))),
            ("quantity_ordered", pick(pools("column_headers", ("quantity_ordered", lang)))),
            ("quantity_received", pick(pools("column_headers", ("quantity_received", lang)))),
            ("unit", pick(pools("column_headers", ("unit", lang)))),
        ]
        if rng.random() < 0.3:
            columns = [c for c in columns if c[0] != "quantity_ordered"]
    else:
        keys = [
            "reference",
            "description",
            "quantity",
            "unit",
            "unit_price",
            "tax_rate_percent",
            "line_total_excl_tax",
        ]
        if rng.random() < 0.25:
            keys.remove("unit")
        if rng.random() < 0.2:
            keys.remove("reference")
        if rng.random() < 0.25:
            keys.remove("tax_rate_percent")
        if rng.random() < 0.3 and "unit" in keys:  # unit before quantity
            keys.remove("unit")
            keys.insert(keys.index("quantity"), "unit")
        columns = [(key, pick(pools("column_headers", (key, lang)))) for key in keys]
    totals = {
        name: pick(pools("total_labels", (name, lang)))
        for name in ("total_excl_tax", "total_tax", "total_incl_tax")
    }
    by_rate = rng.random() < 0.4
    return Style(
        lang=lang,
        title=pick(pools("titles", (kind, lang))),
        amounts=amounts,
        dates=pick(
            ["slash", "slash", "dash", "dot", "short", "iso", "long"]
            + (["short_month", "short_month"] if pools.variants else [])
        ),
        rates=pick(["int_space", "int", "two_space", "two"]),
        header_mode=pick(["inline", "right", "grid"]),
        header_side=pick(["left", "right"]),
        labels=labels,
        supplier_heading=None
        if (kind == "invoice" and rng.random() < 0.6)
        else pick(pools("supplier_headings", lang)),
        # Orders: the buyer (issuer) under a heading, or only as the letterhead. Receipts: the
        # receiving company is always the letterhead (a receipt has no buyer field).
        buyer_heading=(
            pick(pools("buyer_headings", lang))
            if kind == "invoice"
            else (
                pick(pools("po_buyer_headings", lang))
                if kind == "purchase_order" and rng.random() < 0.5
                else None
            )
        ),
        tax_label=pick(pools("tax_labels", lang)),
        columns=columns,
        totals=totals,
        vat_by_rate=by_rate,
        vat_total_row=(not by_rate) or rng.random() < 0.6,
        currency_print=None,
        address_lines=pick([1, 2, 2]),
        phone_line=rng.random() < 0.5,
        bank_footer=rng.random() < 0.5,
        page_numbers=many_lines or rng.random() < 0.3,
        repeat_header=(not many_lines) or rng.random() < 0.7,
        wrap_long=rng.random() < 0.3,
        blank_last_page=False,
        size=pick([8.5, 9.0, 9.5]),
        # Sets with new variants only: "variants and ..." draws nothing in set 1.
        line_numbers=(
            pick(variants.line_number_headers[lang]) if variants and rng.random() < 0.3 else None
        ),
        currency_after_totals=bool(variants) and rng.random() < 0.3,
        registry_after_tax_id=(
            variants.registry_text[lang] if variants and rng.random() < 0.3 else None
        ),
    )


def build_docs(spec: EvalSpec = SET_1) -> list[Doc]:
    rng = random.Random(spec.seed)
    pools = Pools(spec.variants)
    prefixes = {"invoice": "INV", "purchase_order": "PO", "goods_received_note": "GRN"}
    numbers = {
        "invoice": ["FA-2026-{:04d}", "F2026/{:05d}", "INV-{:05d}", "2026-FAC-{:04d}"],
        "purchase_order": ["BC-2026-{:03d}", "PO/26/{:04d}", "CMD-{:05d}"],
        "goods_received_note": ["BR-2026-{:04d}", "REC-26-{:04d}", "GRN-{:04d}"],
    }
    if spec.variants:
        for kind, scheme in spec.variants.numbers.items():
            numbers[kind].append(scheme)
    docs = []
    for kind, count in COUNTS.items():
        for index in range(1, count + 1):
            lang = "en" if rng.random() < 0.25 else "fr"
            many = index == 3 or (kind == "invoice" and index == 9)
            line_count = rng.randrange(34, 46) if many else rng.randrange(2, 9)
            rates = [Decimal("20")] if rng.random() < 0.6 else rng.sample(sorted(set(RATES)), 2)
            style = _style(rng, kind, lang, many, pools)
            issued = date(2026, rng.randrange(9, 12), rng.randrange(1, 29))
            if kind == "invoice":
                other = (
                    issued + timedelta(days=rng.choice([30, 45, 60]))
                    if rng.random() < 0.8
                    else None
                )
            elif kind == "purchase_order":
                other = (
                    issued + timedelta(days=rng.choice([7, 10, 15, 21]))
                    if rng.random() < 0.75
                    else None
                )
            else:
                other = None
            currency = "EUR" if rng.random() < 0.15 else "MAD"
            if kind != "goods_received_note" and rng.random() < 0.8:
                style.currency_print = rng.choice(CURRENCY_PRINTS[(currency, lang)])
            supplier = rng.choice(pools.suppliers)
            buyer = rng.choice(pools.buyers)
            doc = Doc(
                kind=kind,
                name=f"{spec.name}_{kind}_{index:02d}",
                document_id=f"{spec.id_prefix}-{prefixes[kind]}-{index:02d}",
                number=rng.choice(numbers[kind]).format(rng.randrange(1, 9999)),
                issued=issued,
                other_date=other,
                po_reference=(
                    rng.choice(numbers["purchase_order"]).format(rng.randrange(1, 999))
                    if kind != "purchase_order" and rng.random() < 0.8
                    else None
                ),
                supplier=supplier,
                supplier_tax_id=_ice(rng) if rng.random() < 0.9 else None,
                buyer=buyer,
                buyer_tax_id=_ice(rng) if rng.random() < 0.7 else None,
                currency=currency,
                lines=_lines(rng, kind, lang, line_count, rates, pools),
                style=style,
            )
            if style.wrap_long and kind != "goods_received_note":
                doc.lines[0].description = LONG_DESCRIPTIONS[lang]
            if kind == "invoice" and index == 9:
                style.blank_last_page = True
            docs.append(doc)
    return docs


# --------------------------------------------------------------------------- drawing

LEFT, RIGHT = 40.0, PAGE_W - 40
MIN_SIZE = 6.5


def fit(text: str, width: float, size: float, *, bold: bool = False) -> float:
    """Largest font size (down to MIN_SIZE) at which ``text`` fits in ``width``."""
    while text_width(text, bold=bold, size=size) > width and size > MIN_SIZE:
        size -= 0.5
    if text_width(text, bold=bold, size=size) > width:
        raise AssertionError(f"'{text}' does not fit in {width:.0f} pt")
    return size


def wrap(text: str, width: float, size: float) -> list[str]:
    """Greedy word wrap of ``text`` into lines no wider than ``width``."""
    lines, current = [], ""
    for word in text.split():
        candidate = f"{current} {word}".strip()
        if current and text_width(candidate, size=size) > width:
            lines.append(current)
            current = word
        else:
            current = candidate
    lines.append(current)
    if any(text_width(line, size=size) > width for line in lines):
        raise AssertionError(f"'{text}' cannot be wrapped into {width:.0f} pt")
    return lines


def _box(x0: float, baseline: float, text: str, size: float, bold: bool) -> tuple:
    font = _FONTS[BOLD if bold else REGULAR]
    width = text_width(text, bold=bold, size=size)
    return (x0, baseline - font.ascender * size, x0 + width, baseline - font.descender * size)


class Page:
    """One page of a document; values drawn with ``value``/``block`` are recorded as truth."""

    def __init__(self, sheet: Sheet, doc: Doc) -> None:
        self.sheet, self.doc = sheet, doc
        self._index = sheet.new_page().number
        self.size = doc.style.size

    @property
    def page(self) -> pymupdf.Page:
        """Loaded again on each use: adding a page to the document invalidates the page
        objects already loaded."""
        return self.sheet.doc[self._index]

    @property
    def number(self) -> int:
        return self._index + 1

    def text(self, x, y, text, *, bold=False, right=False, size=None) -> float:
        return self.sheet.text(
            self.page, x, y, text, size=size or self.size, bold=bold, right=right
        )

    def value(self, x, y, printed, path, value, *, bold=False, right=False, size=None) -> None:
        self.block(x, y, [printed], path, value=value, step=0, bold=bold, right=right, size=size)

    def block(
        self, x, y, lines, path, *, value=None, step, bold=False, right=False, size=None
    ) -> None:
        """A value printed on one or several lines; its printed text is the lines joined by
        spaces, its box the union of the line boxes."""
        size = size or self.size
        boxes = []
        for offset, text in enumerate(lines):
            baseline = y + offset * step
            x0 = x - text_width(text, bold=bold, size=size) if right else x
            self.text(x0, baseline, text, bold=bold, size=size)
            boxes.append(_box(x0, baseline, text, size, bold))
        joined = " ".join(lines)
        bbox = tuple(round(f(b[i] for b in boxes), 2) for i, f in enumerate((min, min, max, max)))
        self.doc.values.append(
            TruthValue(
                path=path,
                value=joined if value is None else value,
                raw_text=joined,
                page=self.number,
                bbox=bbox,
            )
        )


def _absent(doc: Doc, path: str) -> None:
    doc.values.append(TruthValue(path=path, value=None, raw_text=None, page=None, bbox=None))


def _party(page: Page, x: float, y: float, party, tax_id, prefix, *, heading) -> float:
    """Heading (optional), name, address, phone (supplier, optional), tax id; next y."""
    style, step = page.doc.style, page.size + 4
    name, address = party
    if heading:
        page.text(x, y, heading, bold=True)
        y += step
    page.value(x, y, name, f"{prefix}.name", name, bold=True, size=page.size + 2)
    y += step + 1
    lines = [", ".join(address)] if style.address_lines == 1 else list(address)
    page.block(x, y, lines, f"{prefix}.address", step=step)
    y += step * len(lines)
    if style.phone_line and prefix == "document.supplier":
        phone = "Tél : +212 5 39 34 12 78" if style.lang == "fr" else "Phone: +212 5 39 34 12 78"
        page.text(x, y, phone)
        y += step
    if tax_id is None:
        _absent(page.doc, f"{prefix}.tax_id")
        return y
    gap = text_width(" ", size=page.size)
    end = page.text(x, y, style.tax_label)
    page.value(end + gap, y, tax_id, f"{prefix}.tax_id", tax_id)
    if style.registry_after_tax_id:
        extra_x = end + gap + text_width(tax_id, size=page.size) + gap
        extra = style.registry_after_tax_id
        if extra_x + text_width(extra, size=page.size) > RIGHT:
            raise AssertionError(f"{page.doc.name}: '{extra}' goes past the right margin")
        page.text(extra_x, y, extra)
    return y + step


def _header_items(doc: Doc) -> list[tuple[str, str | None, str | None]]:
    """(field, printed text, expected value) of the header fields; None when not printed."""
    style = doc.style

    def day(value: date) -> str:
        return fmt_date(value, style.dates, style.lang)

    first, second = {
        "invoice": ("invoice_number", "invoice_date"),
        "purchase_order": ("po_number", "po_date"),
        "goods_received_note": ("grn_number", "receipt_date"),
    }[doc.kind]
    items = [(first, doc.number, doc.number), (second, day(doc.issued), doc.issued.isoformat())]
    other = {"invoice": "due_date", "purchase_order": "expected_delivery_date"}.get(doc.kind)
    if other:
        when = doc.other_date
        items.append((other, day(when) if when else None, when.isoformat() if when else None))
    if doc.kind != "purchase_order":
        items.append(("po_reference", doc.po_reference, doc.po_reference))
    if doc.kind != "goods_received_note":
        shown = style.currency_print
        items.append(("currency", shown, doc.currency if shown else None))
    return items


def _header(page: Page, x: float, y: float) -> float:
    doc, style = page.doc, page.doc.style
    step = page.size + 5
    shown = []
    for name, printed, value in _header_items(doc):
        if printed is None:
            _absent(doc, f"document.{name}")
        else:
            shown.append((name, printed, value))
    if style.header_mode == "grid":
        width = (RIGHT - LEFT) / len(shown)
        for column, (name, printed, value) in enumerate(shown):
            cx = LEFT + column * width
            label = style.labels[name]
            page.text(cx, y, label, bold=True, size=fit(label, width - 8, page.size, bold=True))
            page.value(cx, y + step, printed, f"document.{name}", value)
        return y + 2 * step + 6
    for row, (name, printed, value) in enumerate(shown):
        row_y = y + row * step
        label = style.labels[name]
        if style.header_mode == "inline":
            label = f"{label} :" if style.lang == "fr" else f"{label}:"
            end = page.text(x, row_y, label)
            gap = text_width(" ", size=page.size)
            page.value(end + gap, row_y, printed, f"document.{name}", value)
        else:
            page.text(x, row_y, label, size=fit(label, 110, page.size))
            page.value(x + 118, row_y, printed, f"document.{name}", value)
    return y + len(shown) * step + 6


WIDTHS = {
    "reference": 82, "description": 160, "quantity": 45, "unit": 50, "unit_price": 66,
    "tax_rate_percent": 46, "line_total_excl_tax": 76, "quantity_ordered": 72,
    "quantity_received": 72, "line_no": 26,
}  # fmt: skip
NUMERIC = {
    "quantity", "unit_price", "tax_rate_percent", "line_total_excl_tax", "quantity_ordered",
    "quantity_received", "line_no",
}  # fmt: skip
LINE_FIELDS = {
    "invoice": [
        "reference", "description", "quantity", "unit", "unit_price", "tax_rate_percent",
        "line_total_excl_tax",
    ],
    "goods_received_note": ["reference", "description", "quantity_received", "unit"],
}  # fmt: skip
LINE_FIELDS["purchase_order"] = LINE_FIELDS["invoice"]


def _columns(keys: list[str]) -> dict[str, tuple[float, float, bool]]:
    """(left, right, numeric) of each column across the page width."""
    scale = (RIGHT - LEFT) / sum(WIDTHS[key] for key in keys)
    columns, x = {}, LEFT
    for key in keys:
        width = WIDTHS[key] * scale
        columns[key] = (x, x + width - 8, key in NUMERIC)
        x += width
    return columns


def _table(sheet: Sheet, doc: Doc, page: Page, y: float, pages: list[Page]) -> tuple[Page, float]:
    style = doc.style
    titles = ([("line_no", style.line_numbers)] if style.line_numbers else []) + style.columns
    keys = [key for key, _ in titles]
    columns = _columns(keys)
    step = page.size + 6

    def header(target: Page, top: float) -> float:
        for key, title in titles:
            left, right, numeric = columns[key]
            size = fit(title, right - left, target.size, bold=True)
            target.text(right if numeric else left, top, title, bold=True, right=numeric, size=size)
        target.sheet.rule(target.page, top + 4)
        return top + step + 2

    y = header(page, y)
    for index, line in enumerate(doc.lines):
        printed = {
            "reference": (line.reference, line.reference),
            "description": (line.description, line.description),
            "unit": (line.unit, line.unit),
            "quantity": (fmt_quantity(line.quantity, style.lang), str(line.quantity)),
            "quantity_received": (fmt_quantity(line.quantity, style.lang), str(line.quantity)),
            "unit_price": (fmt_amount(line.unit_price, style.amounts), f"{line.unit_price:.2f}"),
            "tax_rate_percent": (fmt_rate(line.rate, style.rates, style.lang), f"{line.rate:.2f}"),
            "line_total_excl_tax": (fmt_amount(line.total, style.amounts), f"{line.total:.2f}"),
        }
        left, right, _ = columns["description"]
        description = wrap(line.description, right - left, page.size)
        needed = step + (len(description) - 1) * (page.size + 3)
        if y + needed > PAGE_H - 90:
            page = Page(sheet, doc)
            pages.append(page)
            y = 60.0
            if style.repeat_header:
                y = header(page, y)
        prefix = f"document.lines[{index}]"
        for key in keys:
            left, right, numeric = columns[key]
            if key == "quantity_ordered":
                page.text(right, y, fmt_quantity(line.ordered, style.lang), right=True)
                continue
            if key == "line_no":  # not a field of the contract
                page.text(right, y, str(index + 1), right=True)
                continue
            text, value = printed[key]
            if key == "description":
                page.block(left, y, description, f"{prefix}.description", step=page.size + 3)
                continue
            if text_width(text, size=page.size) > right - left:
                raise AssertionError(f"{doc.name}: '{text}' wider than column {key}")
            page.value(right if numeric else left, y, text, f"{prefix}.{key}", value, right=numeric)
        for name in LINE_FIELDS[doc.kind]:
            if name not in keys:
                _absent(doc, f"{prefix}.{name}")
        y += needed
    sheet.rule(page.page, y - step + 8)
    return page, y + 8


def _totals(sheet: Sheet, doc: Doc, page: Page, y: float, pages: list[Page]) -> Page:
    style = doc.style
    step = page.size + 6
    if y + 6 * step > PAGE_H - 60:
        page = Page(sheet, doc)
        pages.append(page)
        y = 80.0
    excl = sum((line.total for line in doc.lines), Decimal(0))
    bases: dict[Decimal, Decimal] = {}
    for line in doc.lines:
        bases[line.rate] = bases.get(line.rate, Decimal(0)) + line.total
    taxes = {
        rate: (base * rate / 100).quantize(CENT, rounding=ROUND_HALF_UP)
        for rate, base in bases.items()
    }
    tax = sum(taxes.values(), Decimal(0))
    rows: list[tuple[str, Decimal, str | None, bool]] = [
        (style.totals["total_excl_tax"], excl, "total_excl_tax", False)
    ]
    if style.vat_by_rate:
        word = "TVA" if style.lang == "fr" else "VAT"
        # With a single rate and no VAT total row, the one VAT row is the VAT total.
        single = len(taxes) == 1 and not style.vat_total_row
        for rate in sorted(taxes):
            label = f"{word} {fmt_rate(rate, 'int_space', style.lang)}"
            rows.append((label, taxes[rate], "total_tax" if single else None, False))
        if style.vat_total_row:
            rows.append(
                ("Total TVA" if style.lang == "fr" else "Total VAT", tax, "total_tax", False)
            )
        elif not single:
            _absent(doc, "document.totals.total_tax")
    else:
        rows.append((style.totals["total_tax"], tax, "total_tax", False))
    rows.append((style.totals["total_incl_tax"], excl + tax, "total_incl_tax", True))
    for offset, (label, amount, name, bold) in enumerate(rows):
        row_y = y + step * offset
        page.text(370, row_y, label, bold=bold)
        printed = fmt_amount(amount, style.amounts)
        if style.currency_after_totals and style.currency_print:
            printed = f"{printed} {style.currency_print}"
        if name is None:
            page.text(RIGHT, row_y, printed, bold=bold, right=True)
        else:
            path = f"document.totals.{name}"
            page.value(RIGHT, row_y, printed, path, f"{amount:.2f}", bold=bold, right=True)
    return page


def render(doc: Doc) -> tuple[bytes, list[TruthValue]]:
    """Draw a document; its truth is collected in ``doc.values``."""
    style = doc.style
    sheet = Sheet()
    page = Page(sheet, doc)
    pages = [page]
    size = page.size

    # Letterhead, top left: the supplier on an invoice without supplier heading; on an order
    # or a receipt without buyer heading, the buyer (who issues those documents).
    letterhead_is_buyer = doc.kind != "invoice" and style.buyer_heading is None
    top = 52.0
    if letterhead_is_buyer:
        name, address = doc.buyer
        joined = ", ".join(address)
        if doc.kind == "purchase_order":
            page.value(LEFT, top, name, "document.buyer.name", name, bold=True, size=size + 4)
            page.value(LEFT, top + size + 6, joined, "document.buyer.address", joined)
            _absent(doc, "document.buyer.tax_id")
        else:  # a receipt has no buyer field
            page.text(LEFT, top, name, bold=True, size=size + 4)
            page.text(LEFT, top + size + 6, joined)
    elif style.supplier_heading is None:
        _party(
            page, LEFT, top, doc.supplier, doc.supplier_tax_id, "document.supplier", heading=None
        )

    page.text(RIGHT, 60, style.title, bold=True, size=16, right=True)

    if style.header_mode != "grid" and style.header_side == "right":
        y = _header(page, 330, 90)
        y = max(y, 160)
    else:
        y = _header(page, LEFT, 160)

    party_y = max(y + 10, 190)
    supplier_end = buyer_end = party_y
    if style.supplier_heading is not None:
        supplier_end = _party(
            page,
            LEFT,
            party_y,
            doc.supplier,
            doc.supplier_tax_id,
            "document.supplier",
            heading=style.supplier_heading,
        )
    if doc.kind != "goods_received_note" and not letterhead_is_buyer:
        buyer_end = _party(
            page,
            320,
            party_y,
            doc.buyer,
            doc.buyer_tax_id,
            "document.buyer",
            heading=style.buyer_heading,
        )
    y = max(supplier_end, buyer_end) + 18

    page, y = _table(sheet, doc, page, y, pages)
    if doc.kind == "goods_received_note":
        signature = (
            "Réceptionné par : M. Karim Alaoui"
            if style.lang == "fr"
            else "Received by: Karim Alaoui"
        )
        page.text(LEFT, y + 30, signature)
    else:
        page = _totals(sheet, doc, page, y + 6, pages)

    if style.bank_footer:
        footer = "RIB : 011 640 0001234567890123 45 - Banque Populaire Tanger"
        for each in pages:
            each.text(LEFT, PAGE_H - 40, footer, size=7)
    if style.blank_last_page:
        sheet.new_page()
    if style.page_numbers:
        total = sheet.doc.page_count
        for each in pages:
            each.text(RIGHT, PAGE_H - 25, f"Page {each.number}/{total}", size=7, right=True)
    return sheet.to_bytes(f"Evaluation document {doc.document_id}"), doc.values


# --------------------------------------------------------------------------- set


@dataclass(frozen=True)
class EvalDocument:
    name: str
    pdf: bytes
    truth: GroundTruth


def build_eval_set(spec: EvalSpec = SET_1) -> list[EvalDocument]:
    built = []
    for doc in build_docs(spec):
        pdf, values = render(doc)
        truth = _truth(
            doc.name, doc.document_id, doc.kind, "native_text", pdf, _ordered(doc, values)
        )
        built.append(EvalDocument(doc.name, pdf, truth))
    rng = random.Random(spec.seed + 1)
    single_page = [item for item in built if item.truth.page_count == 1]
    for index, source in enumerate(sorted(rng.sample(single_page, SCANNED), key=lambda d: d.name)):
        angle = round(rng.uniform(-2.5, 2.5), 1)
        name = f"{source.name}_scan"
        pdf = scan(source.pdf, angle, seed=spec.seed + 10 + index)
        values = [_rotated(item, angle) for item in source.truth.values]
        truth = _truth(
            name,
            f"{source.truth.document_id}-SCAN",
            source.truth.document_type,
            "ocr",
            pdf,
            values,
            SCAN_BBOX_TOLERANCE,
        )
        built.append(EvalDocument(name, pdf, truth))
    return built


def _ordered(doc: Doc, values: list[TruthValue]) -> list[TruthValue]:
    """Every field of the model exactly once, in contract order: a field neither drawn nor
    declared absent is a bug of this generator."""
    paths = field_paths(doc.kind, len(doc.lines))
    by_path = {}
    for item in values:
        if item.path in by_path:
            raise AssertionError(f"{doc.name}: {item.path} recorded twice")
        by_path[item.path] = item
    if set(by_path) != set(paths):
        raise AssertionError(
            f"{doc.name}: missing {sorted(set(paths) - set(by_path))}, "
            f"extra {sorted(set(by_path) - set(paths))}"
        )
    return [by_path[path] for path in paths]


def write_eval_set(spec: EvalSpec) -> None:
    target = spec.directory
    target.mkdir(parents=True, exist_ok=True)
    for item in build_eval_set(spec):
        (target / f"{item.name}.pdf").write_bytes(item.pdf)
        (target / f"{item.name}.truth.json").write_text(truth_json(item.truth), encoding="utf-8")
        print(f"wrote {spec.name}/{item.name}.pdf ({len(item.pdf) // 1024} KB)")


if __name__ == "__main__":
    for each in SETS.values():
        write_eval_set(each)
