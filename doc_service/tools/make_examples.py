"""Write the clean contract examples: the real output of the pipeline on their sample PDFs.

``invoice_scanned_with_issues.json`` is not written here: it is an illustration of failures
that the clean scans do not show (see ``docs/document_contract.md``). Usage, from the
repository root::

    python -m doc_service.tools.make_examples
"""

import json
from pathlib import Path

from doc_service.app.evaluation.ground_truth import GroundTruth
from doc_service.app.pipeline import process_pdf
from doc_service.tools.make_samples import SAMPLES_DIR

EXAMPLES_DIR = Path(__file__).resolve().parents[1] / "docs" / "examples"
GENERATED = {
    "invoice.json": "invoice_001",
    "purchase_order.json": "purchase_order_001",
    "goods_received_note.json": "goods_received_note_001",
}
"""Example file -> sample it is generated from."""


def build_example(name: str) -> str:
    sample = GENERATED[name]
    truth = GroundTruth.model_validate_json(
        (SAMPLES_DIR / f"{sample}.truth.json").read_text(encoding="utf-8")
    )
    result = process_pdf((SAMPLES_DIR / truth.file).read_bytes(), truth.document_id)
    return json.dumps(result.model_dump(mode="json"), indent=2, ensure_ascii=False) + "\n"


def main() -> None:
    for name in GENERATED:
        (EXAMPLES_DIR / name).write_text(build_example(name), encoding="utf-8")
        print(f"wrote {EXAMPLES_DIR / name}")


if __name__ == "__main__":
    main()
