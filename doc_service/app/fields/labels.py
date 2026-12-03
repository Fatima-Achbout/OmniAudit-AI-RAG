"""Label dictionaries of the field extractor (French and English), per document type.

Phrases are in the normalised form of ``classification.rules.normalise``: lower case, no
accents, punctuation replaced by spaces (``N°`` is ``n``, ``Réf.`` is ``ref``). They come from
usual business vocabulary; docs/fields.md lists what they cover and what they do not.
"""

from typing import Literal

ValueKind = Literal["id", "date", "currency", "text"]
"""What a value next to a label must look like (checked before accepting it):

- ``id`` and ``date``: contains a digit;
- ``currency``: a short code or symbol (``MAD``, ``EUR``, ``DH``, ``€``);
- ``text``: anything, but only after an explicit ``:`` or on its own segment.
"""

HeaderField = tuple[str, ValueKind, tuple[str, ...]]
"""(field path under ``document.``, value kind, label phrases)."""

_CURRENCY = ("devise", "monnaie", "montants exprimes en", "currency", "amounts in")

HEADER_FIELDS: dict[str, tuple[HeaderField, ...]] = {
    "invoice": (
        (
            "invoice_number",
            "id",
            (
                "facture n",
                "n facture",
                "n de facture",
                "numero de facture",
                "facture numero",
                "ref facture",
                "reference facture",
                "invoice no",
                "invoice number",
                "invoice n",
            ),
        ),
        (
            "invoice_date",
            "date",
            (
                "date",
                "date de facture",
                "date facture",
                "date d emission",
                "invoice date",
                "date of issue",
                "issue date",
            ),
        ),
        (
            "due_date",
            "date",
            (
                "echeance",
                "date d echeance",
                "date limite de paiement",
                "a payer avant le",
                "due date",
                "payment due",
                "due",
            ),
        ),
        (
            "po_reference",
            "id",
            (
                "ref commande",
                "reference commande",
                "votre commande",
                "votre ref",
                "votre reference",
                "bon de commande n",
                "commande n",
                "n de commande",
                "n commande",
                "po number",
                "po no",
                "po n",
                "po ref",
                "customer po",
                "your order",
                "order ref",
                "order reference",
            ),
        ),
        ("currency", "currency", _CURRENCY),
    ),
    "purchase_order": (
        (
            "po_number",
            "id",
            (
                "commande n",
                "bon de commande n",
                "n commande",
                "n de commande",
                "numero de commande",
                "ref commande",
                "reference commande",
                "po number",
                "po no",
                "po n",
                "order number",
                "order no",
                "purchase order no",
            ),
        ),
        (
            "po_date",
            "date",
            ("date", "date de commande", "date commande", "emis le", "order date", "po date"),
        ),
        (
            "expected_delivery_date",
            "date",
            (
                "livraison prevue",
                "date de livraison",
                "date de livraison prevue",
                "date de livraison souhaitee",
                "livraison souhaitee le",
                "delai de livraison",
                "delivery date",
                "expected delivery",
                "requested delivery date",
                "required by",
            ),
        ),
        ("currency", "currency", _CURRENCY),
    ),
    "goods_received_note": (
        (
            "grn_number",
            "id",
            (
                "bon n",
                "bon de reception n",
                "br n",
                "n bon",
                "numero de reception",
                "n de reception",
                "reception n",
                "n br",
                "grn no",
                "grn number",
                "grn n",
                "receipt no",
                "receipt number",
            ),
        ),
        (
            "receipt_date",
            "date",
            (
                "date de reception",
                "recu le",
                "date",
                "received on",
                "receipt date",
                "date received",
            ),
        ),
        (
            "po_reference",
            "id",
            (
                "ref commande",
                "reference commande",
                "votre commande",
                "votre ref",
                "votre reference",
                "commande n",
                "bon de commande n",
                "n de commande",
                "n commande",
                "po number",
                "po no",
                "po n",
                "po ref",
                "customer po",
                "your order",
                "order ref",
                "order reference",
            ),
        ),
    ),
}

SUPPLIER_HEADINGS = ("fournisseur", "vendeur", "emetteur", "supplier", "vendor", "seller", "from")
BUYER_HEADINGS = (
    "client",
    "acheteur",
    "facture a",
    "adresse a",
    "commande par",
    "adresse de facturation",
    "destinataire",
    "buyer",
    "customer",
    "bill to",
    "billed to",
    "sold to",
)
TAX_ID_LABELS = (
    "ice",
    "ice n",
    "identifiant commun de l entreprise",
    "identifiant fiscal",
    "tax id",
    "vat number",
    "vat no",
    "tva intracommunautaire",
    "siret",
)
CONTACT_LABELS = ("tel", "telephone", "phone", "fax", "gsm", "mobile", "email", "e mail", "web")
"""Contact lines of a party block: skipped, they neither end the block nor join the address."""

PARTIES: dict[str, tuple[str, ...]] = {
    "invoice": ("supplier", "buyer"),
    "purchase_order": ("supplier", "buyer"),
    "goods_received_note": ("supplier",),
}

_REFERENCE = ("ref", "reference", "code", "code article", "ref article", "sku", "item code")
_DESCRIPTION = ("designation", "description", "libelle", "produit", "article", "item")
_QUANTITY = ("qte", "quantite", "qty", "quantity", "qte commandee", "qte facturee")
_ORDERED = ("qte commandee", "quantite commandee", "qte cdee", "qty ordered", "ordered")
"""On a goods received note: the quantity on the order, never the quantity received."""
_RECEIVED = (
    "recu",
    "qte recue",
    "quantite recue",
    "qte livree",
    "quantite livree",
    "qty received",
    "received qty",
    "quantity received",
)
_UNIT = ("unite", "unit", "u", "um", "uom")

COLUMNS: dict[str, dict[str, tuple[str, ...]]] = {
    "invoice": {
        "reference": _REFERENCE,
        "description": _DESCRIPTION,
        "quantity": _QUANTITY,
        "unit": _UNIT,
        "unit_price": (
            "p u ht",
            "pu ht",
            "p u",
            "pu",
            "prix unit",
            "prix u",
            "prix unitaire",
            "prix unitaire ht",
            "prix unit ht",
            "unit price",
        ),
        "tax_rate_percent": (
            "tva",
            "taux tva",
            "tva %",
            "taux",
            "vat",
            "vat rate",
            "tax",
            "tax rate",
        ),
        "line_total_excl_tax": (
            "total ht",
            "montant ht",
            "montant",
            "total",
            "total ligne",
            "amount",
            "line total",
            "net",
        ),
    },
    "goods_received_note": {
        "reference": _REFERENCE,
        "description": _DESCRIPTION,
        "quantity_ordered": _ORDERED,
        "quantity_received": _RECEIVED + tuple(q for q in _QUANTITY if q not in _ORDERED),
        "unit": _UNIT,
    },
}
IGNORED_COLUMNS = frozenset({"quantity_ordered"})
"""Columns recognised so that their cells are not read as another field, but not extracted."""
COLUMNS["purchase_order"] = COLUMNS["invoice"]

MIN_HEADER_COLUMNS = 3
"""A table header row names at least this many columns."""

TOTALS: tuple[tuple[str, tuple[str, ...]], ...] = (
    (
        "total_excl_tax",
        (
            "total ht",
            "montant ht",
            "total hors taxes",
            "sous total",
            "sous total ht",
            "net ht",
            "subtotal",
            "total excl tax",
            "total excl vat",
            "total excluding tax",
            "net total",
        ),
    ),
    (
        "total_tax",
        (
            "tva",
            "total tva",
            "montant tva",
            "montant de la tva",
            "vat",
            "total vat",
            "tax",
            "total tax",
        ),
    ),
    (
        "total_incl_tax",
        (
            "total ttc",
            "montant ttc",
            "net a payer",
            "total a payer",
            "total incl tax",
            "total including tax",
            "amount due",
            "total due",
            "grand total",
            "total",
        ),
    ),
)
TOTALS_TYPES = ("invoice", "purchase_order")
TABLE_END_WORDS = ("total", "sous total", "montant total", "net a payer", "subtotal")
"""A row starting with one of these (without digits in that cell) ends the line table."""
