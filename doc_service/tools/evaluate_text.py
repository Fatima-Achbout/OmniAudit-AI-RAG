"""Print, for every sample, how much of the printed text the reading layer recovers.

Scanned samples go through OCR (a few seconds each). Usage, from the repository root::

    python -m doc_service.tools.evaluate_text
"""

import time

from doc_service.app.evaluation.ground_truth import GroundTruth
from doc_service.app.evaluation.text_recall import raw_text_recall
from doc_service.app.extraction.document import read_document
from doc_service.tools.make_samples import SAMPLES_DIR


def main() -> None:
    print(f"{'sample':<20} {'pages':<14} {'text':>9} {'text+box':>9} {'seconds':>8}")
    totals = {"native_text": [0, 0, 0], "ocr": [0, 0, 0]}
    for truth_path in sorted(SAMPLES_DIR.glob("*.truth.json")):
        truth = GroundTruth.model_validate_json(truth_path.read_text(encoding="utf-8"))
        start = time.perf_counter()
        content = read_document((SAMPLES_DIR / truth.file).read_bytes())
        elapsed = time.perf_counter() - start
        result = raw_text_recall(content, truth)
        text_ok = result.total - len(result.missed)
        kinds = ",".join(page.kind for page in content.pages)
        print(
            f"{truth.document_id:<20} {kinds:<14} {text_ok:>4}/{result.total:<4} "
            f"{result.found:>4}/{result.total:<4} {elapsed:>8.1f}"
        )
        for path in result.missed:
            print(f"    text differs: {path}")
        for path in result.misplaced:
            print(f"    box outside tolerance: {path}")
        total = totals[truth.text_source]
        total[0] += text_ok
        total[1] += result.found
        total[2] += result.total
    for source, (text_ok, found, total) in totals.items():
        if total:
            print(f"{source}: text {text_ok}/{total}, text+box {found}/{total}")


if __name__ == "__main__":
    main()
