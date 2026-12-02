"""How much of the expected printed text the extraction layer recovers, at the right place.

For every present value of the ground truth:

1. the words whose centre lies in the expected box (plus 0.5 pt) are taken in reading order;
2. joined by spaces, they must read exactly as the printed text (else: ``missed``);
3. the box around them must match the expected box within the sample's ``bbox_tolerance``
   (plus 0.5 pt) on every side (else: ``misplaced``).

``recall`` counts values passing both checks, ``text_recall`` only the first two.

This measures the reading layer only (native text or OCR), before any field extraction.
"""

from doc_service.app.evaluation.ground_truth import GroundTruth, TruthValue
from doc_service.app.extraction.models import DocumentContent, Word
from doc_service.app.schemas.common import SchemaModel

BASE_TOLERANCE = 0.5
"""Margin in points added to every box, to absorb rounding."""


class TextRecall(SchemaModel):
    total: int
    found: int
    """Values whose text is exact and whose box is at its place."""
    missed: list[str]
    """Paths whose text was not read exactly."""
    misplaced: list[str]
    """Paths whose text is exact but whose box is outside the tolerance."""

    @property
    def recall(self) -> float:
        """Share of values read exactly, at their place."""
        return self.found / self.total if self.total else 1.0

    @property
    def text_recall(self) -> float:
        """Share of values read exactly, whatever the precision of the box."""
        return (self.total - len(self.missed)) / self.total if self.total else 1.0


def raw_text_recall(content: DocumentContent, truth: GroundTruth) -> TextRecall:
    """Compare the words read from a PDF with its ground truth."""
    if content.page_count != truth.page_count:
        raise ValueError(
            f"page count differs: read {content.page_count}, expected {truth.page_count}"
        )
    tolerance = BASE_TOLERANCE + truth.bbox_tolerance
    missed, misplaced = [], []
    present = [item for item in truth.values if item.value is not None]
    for item in present:
        words = words_in_box(content.pages[item.page - 1].words, item)
        if " ".join(word.text for word in words) != item.raw_text:
            missed.append(item.path)
        elif not _box_matches(words, item, tolerance):
            misplaced.append(item.path)
    return TextRecall(
        total=len(present),
        found=len(present) - len(missed) - len(misplaced),
        missed=missed,
        misplaced=misplaced,
    )


def words_in_box(words: list[Word], item: TruthValue) -> list[Word]:
    """Words whose centre is inside the expected box, in reading order."""
    x0, y0, x1, y1 = item.bbox
    margin = BASE_TOLERANCE
    inside = []
    for word in words:
        wx0, wy0, wx1, wy1 = word.bbox
        cx, cy = (wx0 + wx1) / 2, (wy0 + wy1) / 2
        if x0 - margin <= cx <= x1 + margin and y0 - margin <= cy <= y1 + margin:
            inside.append(word)
    return inside


def text_in_box(words: list[Word], item: TruthValue) -> str:
    """Text read inside the expected box (useful to explain a miss)."""
    return " ".join(word.text for word in words_in_box(words, item))


def _box_matches(words: list[Word], item: TruthValue, tolerance: float) -> bool:
    found = (
        min(w.bbox[0] for w in words),
        min(w.bbox[1] for w in words),
        max(w.bbox[2] for w in words),
        max(w.bbox[3] for w in words),
    )
    return all(abs(a - b) <= tolerance for a, b in zip(found, item.bbox, strict=True))
