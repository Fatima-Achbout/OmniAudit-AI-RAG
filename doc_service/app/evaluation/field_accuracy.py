"""Field extraction compared with the ground truth, field by field (printed text and box).

Every field of the contract model is judged, so a field the extractor forgot is counted:

- ``correct``: the printed text is exact and the box within the sample's tolerance (+ 0.5 pt),
  or the value is absent from the document and nothing was found;
- ``wrong_text``: something was found, but not the printed text;
- ``wrong_box``: the printed text is exact, but the box is elsewhere;
- ``missed``: the value is printed but nothing was found;
- ``invented``: nothing is printed but something was found (the worst error: a value that is
  not in the document). Lines found beyond the real ones count here too.

Values are compared as printed (``raw_text``); parsed values are checked at step 7.
"""

from typing import Literal

from doc_service.app.evaluation.ground_truth import GroundTruth
from doc_service.app.evaluation.text_recall import BASE_TOLERANCE
from doc_service.app.fields.models import FieldExtraction, field_paths
from doc_service.app.schemas.common import SchemaModel

Outcome = Literal["correct", "wrong_text", "wrong_box", "missed", "invented"]


class FieldOutcome(SchemaModel):
    path: str
    outcome: Outcome
    expected: str | None
    found: str | None


class FieldAccuracy(SchemaModel):
    outcomes: list[FieldOutcome]

    def count(self, outcome: Outcome) -> int:
        return sum(item.outcome == outcome for item in self.outcomes)

    @property
    def total(self) -> int:
        return len(self.outcomes)

    @property
    def accuracy(self) -> float:
        return self.count("correct") / self.total if self.total else 1.0

    def errors(self) -> list[FieldOutcome]:
        return [item for item in self.outcomes if item.outcome != "correct"]


def field_accuracy(extraction: FieldExtraction, truth: GroundTruth) -> FieldAccuracy:
    if extraction.document_type != truth.document_type:
        raise ValueError(
            f"extraction is for a {extraction.document_type}, truth for a {truth.document_type}"
        )
    tolerance = truth.bbox_tolerance + BASE_TOLERANCE
    expected = {item.path: item for item in truth.values}
    outcomes = []
    for path, item in expected.items():
        found = extraction.fields.get(path)
        raw = found.raw_text if found else None
        if item.value is None:
            outcome = "correct" if found is None else "invented"
        elif found is None:
            outcome = "missed"
        elif found.raw_text != item.raw_text:
            outcome = "wrong_text"
        elif found.page != item.page or any(
            abs(a - b) > tolerance for a, b in zip(found.bbox, item.bbox, strict=True)
        ):
            outcome = "wrong_box"
        else:
            outcome = "correct"
        outcomes.append(FieldOutcome(path=path, outcome=outcome, expected=item.raw_text, found=raw))
    known = set(field_paths(truth.document_type, extraction.line_count)) | set(expected)
    for path in sorted(set(extraction.fields) - set(expected)):
        if path not in known:
            raise ValueError(f"unknown field path {path!r}")
        found = extraction.fields[path]
        outcomes.append(
            FieldOutcome(path=path, outcome="invented", expected=None, found=found.raw_text)
        )
    return FieldAccuracy(outcomes=outcomes)
