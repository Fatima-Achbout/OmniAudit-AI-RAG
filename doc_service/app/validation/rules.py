"""Which fields are required, and how fields are named in issue messages."""

import re

REQUIRED: dict[str, frozenset[str]] = {
    "invoice": frozenset(
        {
            "invoice_number",
            "invoice_date",
            "due_date",
            "po_reference",
            "supplier.name",
            "supplier.tax_id",
            "buyer.name",
            "currency",
            "lines[].description",
            "lines[].quantity",
            "lines[].unit_price",
            "lines[].line_total_excl_tax",
            "totals.total_excl_tax",
            "totals.total_tax",
            "totals.total_incl_tax",
        }
    ),
    "purchase_order": frozenset(
        {
            "po_number",
            "po_date",
            "supplier.name",
            "supplier.tax_id",
            "buyer.name",
            "currency",
            "lines[].description",
            "lines[].quantity",
            "lines[].unit_price",
            "lines[].line_total_excl_tax",
            "totals.total_excl_tax",
            "totals.total_tax",
            "totals.total_incl_tax",
        }
    ),
    "goods_received_note": frozenset(
        {
            "grn_number",
            "receipt_date",
            "po_reference",
            "supplier.name",
            "lines[].description",
            "lines[].quantity_received",
        }
    ),
}
"""Fields the audit needs, per document type (paths below ``document.``, ``[]`` for any line).

A required field that is not found is a ``warning``; any other one is an ``info``.
"""

_LABELS = {
    "invoice_number": "Invoice number",
    "invoice_date": "Invoice date",
    "due_date": "Due date",
    "po_reference": "Purchase order reference",
    "po_number": "Purchase order number",
    "po_date": "Order date",
    "expected_delivery_date": "Expected delivery date",
    "grn_number": "Receipt note number",
    "receipt_date": "Receipt date",
    "currency": "Currency",
    "name": "name",
    "tax_id": "tax identifier",
    "address": "address",
    "reference": "reference",
    "description": "description",
    "quantity": "quantity",
    "unit": "unit",
    "unit_price": "unit price",
    "tax_rate_percent": "tax rate",
    "line_total_excl_tax": "total excluding tax",
    "quantity_received": "quantity received",
    "total_excl_tax": "Total excluding tax",
    "total_tax": "Total tax",
    "total_incl_tax": "Total including tax",
}
_LINE = re.compile(r"^lines\[(\d+)\]$")


def generic_path(path: str) -> str:
    """``document.lines[3].quantity`` -> ``lines[].quantity``."""
    return re.sub(r"\[\d+\]", "[]", path.removeprefix("document."))


def is_required(document_type: str, path: str) -> bool:
    return generic_path(path) in REQUIRED.get(document_type, frozenset())


def describe(path: str) -> str:
    """Name of a field for a reader: ``Line 2 quantity``, ``Buyer tax identifier``."""
    *parents, name = path.removeprefix("document.").split(".")
    label = _LABELS.get(name, name.replace("_", " "))
    if not parents:
        return label
    parent = parents[-1]
    if parent in ("supplier", "buyer"):
        return f"{parent.capitalize()} {label}"
    if match := _LINE.match(parent):
        return f"Line {int(match.group(1)) + 1} {label}"
    return label
