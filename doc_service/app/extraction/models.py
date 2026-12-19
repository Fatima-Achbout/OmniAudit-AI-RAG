"""Text content read from a PDF: pages, lines and words with their boxes.

This is the internal output of the extraction layer, used by classification and field
extraction. Coordinates follow the contract: PDF points, origin at the top-left of the page
as displayed (page rotation applied), pages numbered from 1.
"""

from typing import Annotated, Literal, Self

from pydantic import Field, model_validator

from doc_service.app.schemas.common import Confidence, SchemaModel
from doc_service.app.schemas.evidence import BBox

PageKind = Literal["native", "scanned", "blank"]
"""
- ``native``: the page has a usable text layer.
- ``scanned``: little or no text but a large image; its text comes from OCR
  (``text_source == "ocr"``) once OCR has run, otherwise it has no lines.
- ``blank``: neither text nor a significant image.
"""


class Word(SchemaModel):
    text: Annotated[str, Field(min_length=1)]
    bbox: BBox
    confidence: Confidence = Field(
        default=1.0,
        description="1.0 for a native text layer, the engine score (0 to 1) for OCR.",
    )
    layout_bbox: BBox | None = Field(
        default=None,
        description="OCR of a skewed scan: the box on the straightened page, used to rebuild "
        "rows and columns; ``bbox`` stays the box on the page as scanned (evidence). None "
        "when the page was not straightened.",
    )

    @property
    def layout_box(self) -> BBox:
        """Box used for layout: on the straightened page if any, else ``bbox``."""
        return self.layout_bbox if self.layout_bbox is not None else self.bbox


class TextLine(SchemaModel):
    """Words that PyMuPDF reports on the same line, in reading order."""

    words: Annotated[list[Word], Field(min_length=1)]
    bbox: BBox

    @property
    def text(self) -> str:
        return " ".join(word.text for word in self.words)


class PageContent(SchemaModel):
    number: Annotated[int, Field(ge=1)]
    width: Annotated[float, Field(gt=0, allow_inf_nan=False)]
    height: Annotated[float, Field(gt=0, allow_inf_nan=False)]
    kind: PageKind
    text_source: Literal["native_text", "ocr"]
    lines: list[TextLine]
    image_coverage: Annotated[float, Field(ge=0, le=1, allow_inf_nan=False)] = Field(
        description="Share of the page area covered by images (0 to 1)."
    )

    @model_validator(mode="after")
    def _check_kind(self) -> Self:
        if self.kind == "native" and not self.lines:
            raise ValueError("a native page has text lines")
        if self.kind == "blank" and self.lines:
            raise ValueError("a blank page has no text lines")
        if self.text_source == "ocr" and self.kind != "scanned":
            raise ValueError("only a scanned page is read by OCR")
        return self

    @property
    def words(self) -> list[Word]:
        return [word for line in self.lines for word in line.words]

    @property
    def text(self) -> str:
        """Plain text of the page, one line per text line."""
        return "\n".join(line.text for line in self.lines)


class DocumentContent(SchemaModel):
    pages: Annotated[list[PageContent], Field(min_length=1)]

    @model_validator(mode="after")
    def _check_numbering(self) -> Self:
        if [page.number for page in self.pages] != list(range(1, len(self.pages) + 1)):
            raise ValueError("pages must be numbered 1..n in order")
        return self

    @property
    def page_count(self) -> int:
        return len(self.pages)

    @property
    def needs_ocr(self) -> bool:
        """True while a scanned page has not been read by OCR."""
        return any(page.kind == "scanned" and page.text_source != "ocr" for page in self.pages)
