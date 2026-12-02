"""Print, for every sample, how much of the printed text the reading layer recovers.

Usage, from the repository root::

    python -m doc_service.tools.evaluate_text
"""

from doc_service.app.evaluation.ground_truth import GroundTruth
from doc_service.app.evaluation.text_recall import raw_text_recall
from doc_service.app.extraction.native import read_pdf
from doc_service.tools.make_samples import SAMPLES_DIR


def main() -> None:
    print(f"{'sample':<32} {'pages':<16} {'recall':>8}  missed")
    for truth_path in sorted(SAMPLES_DIR.glob("*.truth.json")):
        truth = GroundTruth.model_validate_json(truth_path.read_text(encoding="utf-8"))
        content = read_pdf((SAMPLES_DIR / truth.file).read_bytes())
        result = raw_text_recall(content, truth)
        kinds = ",".join(page.kind for page in content.pages)
        print(
            f"{truth.document_id:<32} {kinds:<16} "
            f"{result.found:>3}/{result.total:<3}  {len(result.missed)}"
        )


if __name__ == "__main__":
    main()
