"""How much of the expected printed text the extraction layer recovers, at the right place.

For every present value of the ground truth, the words whose centre lies in the expected box
(plus the tolerance) must read exactly as the printed text. This measures the reading layer
only (native text now, OCR at step 4), before any field extraction.
"""

from doc_service.app.evaluation.ground_truth import GroundTruth, TruthValue
from doc_service.app.extraction.models import DocumentContent, Word
from doc_service.app.schemas.common import SchemaModel

BASE_TOLERANCE = 0.5
"""Margin in points added to every box, to absorb rounding."""


class TextRecall(SchemaModel):
    total: int
    found: int
    missed: list[str]
    """Paths whose printed text was not recovered exactly in its box."""

    @property
    def recall(self) -> float:
        return self.found / self.total if self.total else 1.0


def raw_text_recall(content: DocumentContent, truth: GroundTruth) -> TextRecall:
    """Compare the words read from a PDF with its ground truth."""
    if content.page_count != truth.page_count:
        raise ValueError(
            f"page count differs: read {content.page_count}, expected {truth.page_count}"
        )
    tolerance = BASE_TOLERANCE + truth.bbox_tolerance
    present = [item for item in truth.values if item.value is not None]
    missed = [
        item.path
        for item in present
        if text_in_box(content.pages[item.page - 1].words, item, tolerance) != item.raw_text
    ]
    return TextRecall(total=len(present), found=len(present) - len(missed), missed=missed)


def text_in_box(words: list[Word], item: TruthValue, tolerance: float) -> str:
    """Words whose centre is inside the expected box, joined in reading order."""
    x0, y0, x1, y1 = item.bbox
    inside = []
    for word in words:
        wx0, wy0, wx1, wy1 = word.bbox
        cx, cy = (wx0 + wx1) / 2, (wy0 + wy1) / 2
        if x0 - tolerance <= cx <= x1 + tolerance and y0 - tolerance <= cy <= y1 + tolerance:
            inside.append(word.text)
    return " ".join(inside)
