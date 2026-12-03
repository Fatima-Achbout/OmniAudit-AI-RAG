"""Output of field extraction: the printed text found for each field, before normalisation.

Step 7 turns these into the typed ``ExtractedField`` values of the contract (amounts,
dates, statuses, consistency checks). A path absent from ``fields`` was not found: it becomes
``missing``, never zero.
"""

from typing import Literal, get_args

from pydantic import BaseModel

from doc_service.app.schemas.common import Confidence, SchemaModel
from doc_service.app.schemas.documents import GoodsReceivedNote, Invoice, PurchaseOrder
from doc_service.app.schemas.evidence import BBox, TextSource
from doc_service.app.schemas.field import ExtractedField
from doc_service.app.schemas.result import DocumentType

Method = Literal[
    "label_inline",  # "Facture n° : FAC/2026/00731"
    "label_right",  # "Facture N°" ... "F-2026-0118" further right on the same row
    "label_below",  # label, value on the next line
    "party_block",  # line of a block under a heading such as "Client" or "Facturé à"
    "letterhead",  # supplier block at the top of page 1, without heading
    "table",  # cell of the line-item table
    "totals",  # amount on the row of a totals label
]


class FieldCandidate(SchemaModel):
    raw_text: str
    page: int
    bbox: BBox
    source: TextSource
    confidence: Confidence
    """Reading confidence (OCR score, 1.0 for native text) times the method factor."""
    method: Method


class FieldExtraction(SchemaModel):
    document_type: DocumentType
    fields: dict[str, FieldCandidate]
    """Found fields by path from the result root, e.g. ``document.lines[0].quantity``."""
    line_count: int
    notes: list[str]
    """Why something was not filled (e.g. several VAT amounts without a VAT total)."""


MODELS: dict[str, type[BaseModel]] = {
    "invoice": Invoice,
    "purchase_order": PurchaseOrder,
    "goods_received_note": GoodsReceivedNote,
}


def field_paths(document_type: str, line_count: int) -> list[str]:
    """Every field path of the contract model for this type, lines included."""
    paths: list[str] = []
    _collect(MODELS[document_type], "document", line_count, paths)
    return paths


def _collect(model: type[BaseModel], prefix: str, line_count: int, paths: list[str]) -> None:
    for name, info in model.model_fields.items():
        annotation = info.annotation
        if name in ("document_type", "line_number"):
            continue
        if isinstance(annotation, type) and issubclass(annotation, ExtractedField):
            paths.append(f"{prefix}.{name}")
        elif isinstance(annotation, type) and issubclass(annotation, BaseModel):
            _collect(annotation, f"{prefix}.{name}", line_count, paths)
        else:  # list[LineItem] or list[ReceivedLineItem]
            (item,) = get_args(annotation)
            for index in range(line_count):
                _collect(item, f"{prefix}.{name}[{index}]", line_count, paths)
