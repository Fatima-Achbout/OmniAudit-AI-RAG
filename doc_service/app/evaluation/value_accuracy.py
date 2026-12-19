"""Final values (typed, with status) compared with the ground truth, field by field.

The value is compared in its JSON form (``"45.00"``, ``"2026-11-20"``), so the printed
decimals and the date reading are checked too. What matters for the audit is whether an error
is **flagged** (``uncertain``/``invalid``/``missing``, with an issue) or **silent** (``ok``):

- ``correct``: right value and ``ok``, or absent and ``missing``;
- ``correct_flagged``: right value but ``uncertain`` (sent to review needlessly);
- ``wrong_flagged``: wrong value, ``uncertain``;
- ``wrong_silent``: wrong value reported ``ok``: the worst error;
- ``invalid``: printed, found, but not read as a value (``invalid``, error issue);
- ``missed``: printed but ``missing``;
- ``invented``: not printed but given a value.
"""

from collections.abc import Iterator
from dataclasses import dataclass
from typing import Literal

from pydantic import BaseModel

from doc_service.app.evaluation.ground_truth import GroundTruth
from doc_service.app.schemas.field import ExtractedField
from doc_service.app.schemas.result import ExtractionResult

ValueOutcome = Literal[
    "correct", "correct_flagged", "wrong_flagged", "wrong_silent", "invalid", "missed", "invented"
]


@dataclass(frozen=True)
class ValueResult:
    path: str
    outcome: ValueOutcome
    expected: str | None
    found: str | None
    status: str | None


@dataclass(frozen=True)
class ValueAccuracy:
    results: list[ValueResult]

    def count(self, outcome: ValueOutcome) -> int:
        return sum(1 for result in self.results if result.outcome == outcome)

    def errors(self) -> list[ValueResult]:
        return [result for result in self.results if result.outcome != "correct"]


def flatten(node: object, path: str = "document") -> Iterator[tuple[str, ExtractedField]]:
    """Every extracted field of a document with its path (``document.lines[0].quantity``)."""
    if isinstance(node, ExtractedField):
        yield path, node
    elif isinstance(node, BaseModel):
        for name in type(node).model_fields:
            yield from flatten(getattr(node, name), f"{path}.{name}")
    elif isinstance(node, list):
        for index, item in enumerate(node):
            yield from flatten(item, f"{path}[{index}]")


def value_accuracy(result: ExtractionResult, truth: GroundTruth) -> ValueAccuracy:
    found = dict(flatten(result.document)) if result.document is not None else {}
    expected = truth.value_map()
    results = []
    for path in [*expected, *(p for p in found if p not in expected)]:
        item = expected.get(path)
        field = found.get(path)
        value = field.model_dump(mode="json")["value"] if field is not None else None
        status = field.status if field is not None else None
        results.append(
            ValueResult(
                path=path,
                outcome=_outcome(item.value if item else None, value, status),
                expected=item.value if item else None,
                found=value,
                status=status,
            )
        )
    return ValueAccuracy(results)


def _outcome(expected: str | None, value: str | None, status: str | None) -> ValueOutcome:
    if expected is None:
        return "correct" if status in (None, "missing") else "invented"
    if status is None or status == "missing":
        return "missed"
    if status == "invalid":
        return "invalid"
    if value == expected:
        return "correct" if status == "ok" else "correct_flagged"
    return "wrong_silent" if status == "ok" else "wrong_flagged"
