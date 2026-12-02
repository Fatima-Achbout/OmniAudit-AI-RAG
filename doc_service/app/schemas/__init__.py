"""Pydantic models of the document JSON shared with the other services."""

from doc_service.app.schemas.common import SCHEMA_VERSION
from doc_service.app.schemas.documents import (
    GoodsReceivedNote,
    Invoice,
    LineItem,
    Party,
    PurchaseOrder,
    ReceivedLineItem,
    Totals,
)
from doc_service.app.schemas.evidence import Evidence
from doc_service.app.schemas.field import CONFIDENCE_OK_THRESHOLD, ExtractedField
from doc_service.app.schemas.result import ExtractionResult, Issue, PageInfo

__all__ = [
    "CONFIDENCE_OK_THRESHOLD",
    "SCHEMA_VERSION",
    "Evidence",
    "ExtractedField",
    "ExtractionResult",
    "GoodsReceivedNote",
    "Invoice",
    "Issue",
    "LineItem",
    "PageInfo",
    "Party",
    "PurchaseOrder",
    "ReceivedLineItem",
    "Totals",
]
