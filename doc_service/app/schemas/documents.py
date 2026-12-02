"""Content of the financial documents: invoice, purchase order, goods received note."""

from typing import Annotated, Literal

from pydantic import Field

from doc_service.app.schemas.common import SchemaModel
from doc_service.app.schemas.field import AmountField, CurrencyField, DateField, TextField

LineNumber = Annotated[
    int, Field(ge=1, description="1-based position of the line in the document.")
]


class Party(SchemaModel):
    """Supplier or buyer as printed on the document."""

    name: TextField
    tax_id: TextField
    address: TextField


class LineItem(SchemaModel):
    """Priced line of an invoice or a purchase order."""

    line_number: LineNumber
    reference: TextField
    description: TextField
    quantity: AmountField
    unit: TextField
    unit_price: AmountField
    tax_rate_percent: AmountField
    line_total_excl_tax: AmountField


class ReceivedLineItem(SchemaModel):
    """Line of a goods received note: what was physically received."""

    line_number: LineNumber
    reference: TextField
    description: TextField
    quantity_received: AmountField
    unit: TextField


class Totals(SchemaModel):
    """Document totals as printed (never recomputed here)."""

    total_excl_tax: AmountField
    total_tax: AmountField
    total_incl_tax: AmountField


class Invoice(SchemaModel):
    document_type: Literal["invoice"]
    invoice_number: TextField
    invoice_date: DateField
    due_date: DateField
    po_reference: TextField
    supplier: Party
    buyer: Party
    currency: CurrencyField
    lines: list[LineItem]
    totals: Totals


class PurchaseOrder(SchemaModel):
    document_type: Literal["purchase_order"]
    po_number: TextField
    po_date: DateField
    expected_delivery_date: DateField
    supplier: Party
    buyer: Party
    currency: CurrencyField
    lines: list[LineItem]
    totals: Totals


class GoodsReceivedNote(SchemaModel):
    document_type: Literal["goods_received_note"]
    grn_number: TextField
    receipt_date: DateField
    po_reference: TextField
    supplier: Party
    lines: list[ReceivedLineItem]


FinancialDocument = Annotated[
    Invoice | PurchaseOrder | GoodsReceivedNote,
    Field(discriminator="document_type"),
]
