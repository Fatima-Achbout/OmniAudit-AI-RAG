"""Pydantic v2 input models matching doc_service ExtractionResult JSON."""

from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field

FieldStatus = Literal["ok", "uncertain", "missing", "invalid"]
DocumentType = Literal["invoice", "purchase_order", "goods_received_note", "contract", "unknown"]


class FieldEvidence(BaseModel):
    """Page-level and bounding-box evidence from doc_service."""

    document_id: str
    page: int = Field(ge=1)
    bbox: list[float]
    source: str


class ExtractedField(BaseModel):
    """Single extracted field with confidence, status, and evidence."""

    value: str | None = None
    raw_text: str | None = None
    confidence: float = 0.0
    status: FieldStatus = "missing"
    evidence: FieldEvidence | None = None


class PartyInfo(BaseModel):
    """Supplier or buyer party block."""

    name: ExtractedField = Field(default_factory=ExtractedField)
    tax_id: ExtractedField = Field(default_factory=ExtractedField)
    address: ExtractedField = Field(default_factory=ExtractedField)


class DocumentLine(BaseModel):
    """Line item for invoice, PO, or GRN."""

    line_number: int
    reference: ExtractedField = Field(default_factory=ExtractedField)
    description: ExtractedField = Field(default_factory=ExtractedField)
    quantity: ExtractedField = Field(default_factory=ExtractedField)
    quantity_received: ExtractedField = Field(default_factory=ExtractedField)
    unit: ExtractedField = Field(default_factory=ExtractedField)
    unit_price: ExtractedField = Field(default_factory=ExtractedField)
    discount: ExtractedField = Field(default_factory=ExtractedField)
    tax_rate_percent: ExtractedField = Field(default_factory=ExtractedField)
    line_total_excl_tax: ExtractedField = Field(default_factory=ExtractedField)


class TotalsBlock(BaseModel):
    """Document totals block."""

    discount: ExtractedField = Field(default_factory=ExtractedField)
    total_excl_tax: ExtractedField = Field(default_factory=ExtractedField)
    total_tax: ExtractedField = Field(default_factory=ExtractedField)
    total_incl_tax: ExtractedField = Field(default_factory=ExtractedField)


class ExtractedDocument(BaseModel):
    """Structured document payload for invoice, PO, or GRN."""

    document_type: DocumentType
    invoice_number: ExtractedField = Field(default_factory=ExtractedField)
    invoice_date: ExtractedField = Field(default_factory=ExtractedField)
    due_date: ExtractedField = Field(default_factory=ExtractedField)
    po_number: ExtractedField = Field(default_factory=ExtractedField)
    po_date: ExtractedField = Field(default_factory=ExtractedField)
    expected_delivery_date: ExtractedField = Field(default_factory=ExtractedField)
    grn_number: ExtractedField = Field(default_factory=ExtractedField)
    receipt_date: ExtractedField = Field(default_factory=ExtractedField)
    po_reference: ExtractedField = Field(default_factory=ExtractedField)
    supplier: PartyInfo = Field(default_factory=PartyInfo)
    buyer: PartyInfo = Field(default_factory=PartyInfo)
    currency: ExtractedField = Field(default_factory=ExtractedField)
    lines: list[DocumentLine] = Field(default_factory=list)
    totals: TotalsBlock | None = None


class ExtractionIssue(BaseModel):
    """Structured issue emitted by doc_service."""

    code: str = ""
    message: str = ""
    field_path: str | None = None
    severity: str | None = None


class ExtractionResult(BaseModel):
    """Top-level response returned by doc_service."""

    schema_version: str = "0.1"
    document_id: str
    document_type: DocumentType | str
    type_confidence: float = 0.0
    document: ExtractedDocument | None = None
    issues: list[str | ExtractionIssue | dict[str, Any]] = Field(default_factory=list)
