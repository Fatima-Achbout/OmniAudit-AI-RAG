"""Top-level response of the extraction service."""

from collections.abc import Iterator
from typing import Annotated, Literal, Self

from pydantic import BaseModel, Field, StringConstraints, model_validator

from doc_service.app.schemas.common import SCHEMA_VERSION, Confidence, DocumentId, SchemaModel
from doc_service.app.schemas.documents import FinancialDocument
from doc_service.app.schemas.evidence import Evidence, TextSource

DocumentType = Literal["invoice", "purchase_order", "goods_received_note", "contract", "unknown"]

FINANCIAL_TYPES = ("invoice", "purchase_order", "goods_received_note")
"""Types whose fields are extracted into ``ExtractionResult.document``."""


class PageInfo(SchemaModel):
    """Description of one page of the source PDF."""

    number: Annotated[int, Field(ge=1)]
    width: Annotated[float, Field(gt=0, allow_inf_nan=False, description="PDF points.")]
    height: Annotated[float, Field(gt=0, allow_inf_nan=False, description="PDF points.")]
    text_source: TextSource


class Issue(SchemaModel):
    """Problem noticed during extraction, kept visible for the human reviewer."""

    code: Annotated[str, StringConstraints(pattern=r"^[a-z][a-z0-9_]*$")]
    severity: Literal["info", "warning", "error"]
    message: str
    field_path: str | None = Field(
        default=None,
        description=(
            "Path of the field concerned from the top level, 0-based list indexes, "
            "e.g. 'document.lines[1].quantity'."
        ),
    )


class ExtractionResult(SchemaModel):
    """What the service returns for one PDF."""

    schema_version: Literal["0.1"] = SCHEMA_VERSION
    document_id: DocumentId
    document_type: DocumentType
    type_confidence: Confidence
    pages: Annotated[list[PageInfo], Field(min_length=1)]
    document: FinancialDocument | None = Field(
        description="Extracted fields for invoice, purchase_order and goods_received_note; "
        "null for contract and unknown.",
    )
    issues: list[Issue]

    @model_validator(mode="after")
    def _check_consistency(self) -> Self:
        numbers = [page.number for page in self.pages]
        if numbers != list(range(1, len(numbers) + 1)):
            raise ValueError("pages must be numbered 1..n in order")

        if self.document_type in FINANCIAL_TYPES:
            if self.document is None:
                raise ValueError(f"a {self.document_type} result needs its extracted document")
            if self.document.document_type != self.document_type:
                raise ValueError("document.document_type differs from document_type")
        elif self.document is not None:
            raise ValueError(f"a {self.document_type} result has no extracted document")

        for evidence in _iter_evidence(self.document):
            if evidence.document_id != self.document_id:
                raise ValueError("evidence points to another document_id")
            if evidence.page > len(self.pages):
                raise ValueError(f"evidence points to page {evidence.page} beyond the last page")
        return self


def _iter_evidence(node: object) -> Iterator[Evidence]:
    """Yield every Evidence nested in a model tree."""
    if isinstance(node, Evidence):
        yield node
    elif isinstance(node, BaseModel):
        for name in type(node).model_fields:
            yield from _iter_evidence(getattr(node, name))
    elif isinstance(node, (list, tuple)):
        for item in node:
            yield from _iter_evidence(item)
