"""Evidence: where in the source PDF an extracted value was read."""

from typing import Annotated, Literal, Self

from pydantic import Field, model_validator

from doc_service.app.schemas.common import DocumentId, SchemaModel

Coordinate = Annotated[float, Field(ge=0.0, allow_inf_nan=False)]

BBox = tuple[Coordinate, Coordinate, Coordinate, Coordinate]
"""Box ``(x0, y0, x1, y1)`` in PDF points (1/72 inch), origin at the top-left corner of the page."""

TextSource = Literal["native_text", "ocr"]
"""How the text was obtained: embedded PDF text, or optical character recognition."""


class Evidence(SchemaModel):
    """Anchor of an extracted value in its source document."""

    document_id: DocumentId
    page: Annotated[int, Field(ge=1, description="1-based page number (same as PDF.js).")]
    bbox: BBox | None = Field(
        default=None,
        description="Zone of the value on the page; null when the position is unknown.",
    )
    source: TextSource

    @model_validator(mode="after")
    def _check_bbox(self) -> Self:
        if self.bbox is not None:
            x0, y0, x1, y1 = self.bbox
            if x0 > x1 or y0 > y1:
                raise ValueError("bbox must satisfy x0 <= x1 and y0 <= y1")
        return self
