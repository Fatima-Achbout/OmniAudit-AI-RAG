"""Ground truth of a sample PDF: the exact values the extraction should find, and where."""

from typing import Annotated, Self

from pydantic import Field, StringConstraints, model_validator

from doc_service.app.schemas.common import DocumentId, SchemaModel
from doc_service.app.schemas.evidence import BBox, TextSource
from doc_service.app.schemas.result import DocumentType

FieldPath = Annotated[
    str,
    StringConstraints(pattern=r"^document(\.[a-z_]+(\[\d+\])?)+$"),
]
"""Same path convention as ``Issue.field_path``: ``document.lines[0].quantity``."""


class TruthValue(SchemaModel):
    """Expected value of one field.

    ``value`` uses the JSON form of the contract (amounts as strings, ISO dates).
    ``value = null`` means the field is absent from the document: the expected status is
    ``missing`` and ``raw_text``, ``page`` and ``bbox`` are null as well.
    """

    path: FieldPath
    value: str | None
    raw_text: str | None
    page: Annotated[int, Field(ge=1)] | None
    bbox: BBox | None

    @model_validator(mode="after")
    def _check_consistency(self) -> Self:
        located = (self.raw_text, self.page, self.bbox)
        if self.value is None and any(item is not None for item in located):
            raise ValueError(f"{self.path}: an absent value has no raw_text, page or bbox")
        if self.value is not None and any(item is None for item in located):
            raise ValueError(f"{self.path}: a present value needs raw_text, page and bbox")
        if self.bbox is not None:
            x0, y0, x1, y1 = self.bbox
            if x0 > x1 or y0 > y1:
                raise ValueError(f"{self.path}: bbox must satisfy x0 <= x1 and y0 <= y1")
        return self


class GroundTruth(SchemaModel):
    """Everything known about one sample PDF."""

    document_id: DocumentId
    file: Annotated[str, StringConstraints(pattern=r"^[a-z0-9_]+\.pdf$")]
    document_type: DocumentType
    text_source: TextSource
    page_count: Annotated[int, Field(ge=1)]
    bbox_tolerance: Annotated[float, Field(ge=0, allow_inf_nan=False)] = Field(
        description="Margin in PDF points within which a found box counts as correct "
        "(0 for native PDFs, larger for scans whose image is rotated and noisy).",
    )
    values: list[TruthValue]

    @model_validator(mode="after")
    def _check_values(self) -> Self:
        paths = [item.path for item in self.values]
        if len(paths) != len(set(paths)):
            raise ValueError("each path appears once")
        for item in self.values:
            if item.page is not None and item.page > self.page_count:
                raise ValueError(f"{item.path}: page {item.page} beyond page_count")
        return self

    def value_map(self) -> dict[str, TruthValue]:
        """Values indexed by path."""
        return {item.path: item for item in self.values}
