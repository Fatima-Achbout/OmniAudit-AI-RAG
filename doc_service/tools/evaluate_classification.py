"""Print the detected type of every sample, then of rag_service's contracts (read only).

The doc_service samples were seen while writing the rules; rag_service's contracts were
written by Engineer 2 and are the independent check. Usage, from the repository root::

    python -m doc_service.tools.evaluate_classification
"""

from pathlib import Path

from doc_service.app.classification.classifier import classify
from doc_service.app.evaluation.ground_truth import GroundTruth
from doc_service.app.evaluation.text_pages import content_from_tagged_text
from doc_service.app.extraction.document import read_document
from doc_service.tools.make_samples import SAMPLES_DIR

RAG_SAMPLES = Path(__file__).resolve().parents[2] / "rag_service" / "data" / "samples"


def main() -> None:
    rows = []
    for truth_path in sorted(SAMPLES_DIR.glob("*.truth.json")):
        truth = GroundTruth.model_validate_json(truth_path.read_text(encoding="utf-8"))
        result = classify(read_document((SAMPLES_DIR / truth.file).read_bytes()))
        rows.append(("doc_service", truth.document_id, truth.document_type, result))
    for path in sorted(RAG_SAMPLES.glob("contract_*.txt")):
        result = classify(content_from_tagged_text(path.read_text(encoding="utf-8")))
        rows.append(("rag_service", path.stem, "contract", result))

    print(f"{'set':<12} {'document':<26} {'expected':<20} {'detected':<20} {'conf':>5}")
    for group, name, expected, result in rows:
        mark = "" if result.document_type == expected else "  <- WRONG"
        print(
            f"{group:<12} {name:<26} {expected:<20} {result.document_type:<20} "
            f"{result.confidence:>5.2f}{mark}"
        )
        print(f"{'':<12} {result.reason}")
    for group in ("doc_service", "rag_service"):
        selected = [row for row in rows if row[0] == group]
        correct = sum(row[2] == row[3].document_type for row in selected)
        if selected:
            print(f"{group}: {correct}/{len(selected)} correct")


if __name__ == "__main__":
    main()
