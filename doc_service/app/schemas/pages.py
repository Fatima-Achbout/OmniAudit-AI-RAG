"""Text of each page as read, for services that reuse the reading layer (e.g. rag_service)."""

from typing import Annotated, Literal

from pydantic import Field

from doc_service.app.schemas.common import DocumentId, SchemaModel
from doc_service.app.schemas.evidence import TextSource

PiiType = Literal["PERSON", "PHONE", "EMAIL", "BANK_ACCOUNT"]
"""Personal data masked in the page text (specification §6.2: names, phones, bank details;
e-mail addresses added as direct contact details). See docs/privacy.md."""


class PageText(SchemaModel):
    number: Annotated[int, Field(ge=1, description="1-based, same as PDF.js and rag_service.")]
    width: Annotated[float, Field(gt=0, allow_inf_nan=False, description="PDF points.")]
    height: Annotated[float, Field(gt=0, allow_inf_nan=False, description="PDF points.")]
    kind: Literal["native", "scanned", "blank"]
    text_source: TextSource
    text: str = Field(description="One text line per line, top to bottom; empty for a blank page.")


class DocumentPages(SchemaModel):
    document_id: DocumentId
    masked: bool = Field(
        description="True when personal data was replaced by placeholders numbered per document "
        "(`<PERSON_1>`, `<PHONE_1>`, `<EMAIL_1>`, `<BANK_ACCOUNT_1>`; the same value keeps the "
        "same placeholder on every page). False only when masking is turned off on the service "
        "(`DOC_SERVICE_PII_MASKING=false`)."
    )
    masked_values: dict[PiiType, int] = Field(
        default_factory=dict,
        description="Distinct values replaced, per type (types with none left out).",
    )
    pages: Annotated[list[PageText], Field(min_length=1)]
