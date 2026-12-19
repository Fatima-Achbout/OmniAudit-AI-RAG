"""Print the final values (full pipeline) of every sample against its ground truth.

The samples were seen while writing the rules: this is a development set, not an independent
test. Scanned samples go through OCR (a few seconds each). Usage, from the repository root::

    python -m doc_service.tools.evaluate_values
"""

from typing import get_args

from doc_service.app.evaluation.ground_truth import GroundTruth
from doc_service.app.evaluation.value_accuracy import ValueOutcome, value_accuracy
from doc_service.app.pipeline import process_pdf
from doc_service.tools.make_samples import SAMPLES_DIR

OUTCOMES = get_args(ValueOutcome)


def main() -> None:
    print(f"{'sample':<20} " + " ".join(f"{o:>15}" for o in OUTCOMES))
    totals = {source: dict.fromkeys(OUTCOMES, 0) for source in ("native_text", "ocr")}
    for truth_path in sorted(SAMPLES_DIR.glob("*.truth.json")):
        truth = GroundTruth.model_validate_json(truth_path.read_text(encoding="utf-8"))
        result = process_pdf((SAMPLES_DIR / truth.file).read_bytes(), truth.document_id)
        accuracy = value_accuracy(result, truth)
        counts = {outcome: accuracy.count(outcome) for outcome in OUTCOMES}
        print(f"{truth.document_id:<20} " + " ".join(f"{counts[o]:>15}" for o in OUTCOMES))
        for error in accuracy.errors():
            print(
                f"    {error.outcome}: {error.path}: expected {error.expected!r}, "
                f"found {error.found!r} ({error.status})"
            )
        for issue in result.issues:
            print(f"    issue {issue.severity} {issue.code}: {issue.field_path}: {issue.message}")
        for outcome, count in counts.items():
            totals[truth.text_source][outcome] += count
    for source, counts in totals.items():
        total = sum(counts.values())
        print(
            f"{source}: {counts['correct']}/{total} correct, "
            + ", ".join(f"{counts[o]} {o}" for o in OUTCOMES[1:])
        )


if __name__ == "__main__":
    main()
