"""Print the field extraction result of every sample against its ground truth.

The samples were seen while writing the rules: this is a development set, not an independent
test. Scanned samples go through OCR (a few seconds each). Usage, from the repository root::

    python -m doc_service.tools.evaluate_fields
"""

from doc_service.app.classification.classifier import classify
from doc_service.app.evaluation.field_accuracy import field_accuracy
from doc_service.app.evaluation.ground_truth import GroundTruth
from doc_service.app.extraction.document import read_document
from doc_service.app.fields.extract import extract_fields
from doc_service.tools.make_samples import SAMPLES_DIR

OUTCOMES = ("correct", "wrong_text", "wrong_box", "missed", "invented")


def main() -> None:
    print(f"{'sample':<20} {'lines':>5} " + " ".join(f"{o:>10}" for o in OUTCOMES))
    totals = {source: dict.fromkeys(OUTCOMES, 0) for source in ("native_text", "ocr")}
    for truth_path in sorted(SAMPLES_DIR.glob("*.truth.json")):
        truth = GroundTruth.model_validate_json(truth_path.read_text(encoding="utf-8"))
        content = read_document((SAMPLES_DIR / truth.file).read_bytes())
        extraction = extract_fields(content, classify(content))
        result = field_accuracy(extraction, truth)
        counts = {outcome: result.count(outcome) for outcome in OUTCOMES}
        print(
            f"{truth.document_id:<20} {extraction.line_count:>5} "
            + " ".join(f"{counts[o]:>10}" for o in OUTCOMES)
        )
        for error in result.errors():
            print(
                f"    {error.outcome}: {error.path}: expected {error.expected!r}, "
                f"found {error.found!r}"
            )
        for note in extraction.notes:
            print(f"    note: {note.field_path}: {note.message}")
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
