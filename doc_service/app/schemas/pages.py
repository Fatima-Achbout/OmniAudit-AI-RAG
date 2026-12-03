"""Text of each page as read, for services that reuse the reading layer (e.g. rag_service)."""

from typing import Annotated, Literal

from pydantic import Field

from doc_service.app.schemas.common import DocumentId, SchemaModel
from doc_service.app.schemas.evidence import TextSource


class PageText(SchemaModel):
    number: Annotated[int, Field(ge=1, description="1-based, same as PDF.js and rag_service.")]
    width: Annotated[float, Field(gt=0, allow_inf_nan=False, description="PDF points.")]
    height: Annotated[float, Field(gt=0, allow_inf_nan=False, description="PDF points.")]
    kind: Literal["native", "scanned", "blank"]
    text_source: TextSource
    text: str = Field(description="One text line per line, top to bottom; empty for a blank page.")


class DocumentPages(SchemaModel):
    document_id: DocumentId
    pages: Annotated[list[PageText], Field(min_length=1)]
