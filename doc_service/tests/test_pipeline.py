"""Full pipeline on the samples (development set): final values, statuses and issues."""

import pytest

from doc_service.app.evaluation.ground_truth import GroundTruth
from doc_service.app.evaluation.value_accuracy import _outcome, value_accuracy
from doc_service.app.pipeline import process_pdf
from doc_service.tools.make_samples import SAMPLES_DIR

SAMPLES = sorted(path.name.removesuffix(".truth.json") for path in SAMPLES_DIR.glob("*.truth.json"))
EXPECTED_ISSUES = {"invoice_002": [("info", "missing_field", "document.buyer.tax_id")]}
"""Native samples: the only issue is a field that is really absent from the document."""


def run(name):
    truth = GroundTruth.model_validate_json(
        (SAMPLES_DIR / f"{name}.truth.json").read_text(encoding="utf-8")
    )
    result = process_pdf((SAMPLES_DIR / truth.file).read_bytes(), truth.document_id)
    return result, value_accuracy(result, truth)


@pytest.mark.parametrize("name", [n for n in SAMPLES if not n.endswith("_scan")])
def test_native_samples_are_exact_and_quiet(name):
    result, accuracy = run(name)

    assert accuracy.errors() == []
    assert [(i.severity, i.code, i.field_path) for i in result.issues] == EXPECTED_ISSUES.get(
        name, []
    )


@pytest.mark.integration
@pytest.mark.parametrize("name", [n for n in SAMPLES if n.endswith("_scan")])
def test_scanned_samples_have_no_wrong_or_invented_value(name):
    """Every value is right; some are flagged by a low OCR score (step 4), never the reverse."""
    result, accuracy = run(name)

    assert {e.outcome for e in accuracy.errors()} <= {"correct_flagged"}
    flagged = {e.path for e in accuracy.errors()}
    assert flagged == {i.field_path for i in result.issues if i.code == "low_confidence"}


@pytest.mark.parametrize(
    ("expected", "value", "status", "outcome"),
    [
        ("45.00", "45.00", "ok", "correct"),
        (None, None, "missing", "correct"),
        (None, None, None, "correct"),  # line beyond the real ones, not produced
        ("45.00", "45.00", "uncertain", "correct_flagged"),
        ("45.00", "45", "uncertain", "wrong_flagged"),
        ("45.00", "45", "ok", "wrong_silent"),
        ("45.00", None, "invalid", "invalid"),
        ("45.00", None, "missing", "missed"),
        ("45.00", None, None, "missed"),  # line not produced
        (None, "45.00", "ok", "invented"),
        (None, None, "invalid", "invented"),
    ],
)
def test_value_outcomes(expected, value, status, outcome):
    assert _outcome(expected, value, status) == outcome
