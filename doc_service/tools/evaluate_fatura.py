"""Run doc_service once on the frozen FATURA sample (external check, see ``docs/fatura.md``).

The sample, the truth and the metric were fixed in ``data/fatura/manifest.json`` and
``tools/fatura.py`` before this tool was ever run. For each annotated field that is scored, the
final value is compared with the truth (amounts as numbers, other values as printed):

- ``correct`` (right value, ``ok``), ``correct_flagged`` (right value, ``uncertain``);
- ``wrong_silent`` (wrong value reported ``ok``), ``wrong_flagged`` (wrong value, flagged);
- ``invalid`` (found but not read as its type), ``missed`` (``missing`` or not extracted).

Fields FATURA does not annotate are **not** scored (a field without annotation may still be
printed); the values the service gives them are only counted. Also reported: document type
(every document is an invoice) and time per document.

Usage, from the repository root (OCR of 100 images takes a few minutes)::

    python -m doc_service.tools.evaluate_fatura --root <folder>/invoices_dataset_final
"""

import argparse
import statistics
import time
from collections import Counter, defaultdict
from pathlib import Path

from doc_service.app.evaluation.value_accuracy import flatten
from doc_service.app.pipeline import run_pipeline
from doc_service.app.validation.rules import generic_path
from doc_service.tools.fatura import check_files, image_to_pdf, load_manifest, same_value

OUTCOMES = ("correct", "correct_flagged", "wrong_silent", "wrong_flagged", "invalid", "missed")
CORRECT = ("correct", "correct_flagged")


def outcome(path: str, expected: str, value: str | None, status: str | None) -> str:
    """Outcome of one scored field (same names as ``app/evaluation/value_accuracy.py``)."""
    if status is None or status == "missing":
        return "missed"
    if status == "invalid":
        return "invalid"
    if same_value(path, expected, value):
        return "correct" if status == "ok" else "correct_flagged"
    return "wrong_silent" if status == "ok" else "wrong_flagged"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--root", type=Path, required=True, help="the invoices_dataset_final folder"
    )
    args = parser.parse_args()
    manifest = load_manifest()
    changed = check_files(manifest, args.root)
    if changed:
        raise SystemExit("files differ from the frozen manifest:\n  " + "\n  ".join(changed))

    per_field: dict[str, Counter] = defaultdict(Counter)
    types: Counter = Counter()
    unscored: Counter = Counter()
    seconds: list[float] = []
    for doc in manifest["documents"]:
        pdf = image_to_pdf((args.root / doc["image"]).read_bytes())
        started = time.perf_counter()
        result = run_pipeline(pdf, doc["document_id"]).result
        seconds.append(time.perf_counter() - started)
        types[result.document_type] += 1
        found = dict(flatten(result.document)) if result.document is not None else {}
        errors = []
        for path, expected in doc["expected"].items():
            field = found.get(path)
            value = field.model_dump(mode="json")["value"] if field is not None else None
            status = field.status if field is not None else None
            result_name = outcome(path, expected, value, status)
            per_field[path][result_name] += 1
            if result_name not in CORRECT:
                errors.append(f"   {result_name}: {path}: expected {expected!r}, found {value!r}")
        for path, field in found.items():
            if path not in doc["expected"] and field.status != "missing":
                unscored[generic_path(path)] += 1
        right = len(doc["expected"]) - len(errors)
        print(
            f"{doc['document_id']:<18} type={result.document_type:<20} "
            f"scored {right}/{len(doc['expected'])}  {seconds[-1]:.2f} s"
        )
        for error in errors:
            print(error)

    print()
    header = "".join(f"{name:>16}" for name in OUTCOMES)
    print(f"{'field':<32}{'scored':>7}{'accuracy':>10}{header}")
    total: Counter = Counter()
    for path in sorted(per_field):
        counts = per_field[path]
        total.update(counts)
        print(_row(path, counts))
    print(_row("all scored fields", total))

    excluded = Counter(
        reason.split(":")[0] for doc in manifest["documents"] for reason in doc["excluded"].values()
    )
    print()
    print(f"documents {len(manifest['documents'])}, read as: {dict(types)}")
    print(f"annotated fields not scored: {dict(excluded)}")
    print(f"values given to fields FATURA does not annotate (not scored): {dict(unscored)}")
    print(f"time per document: median {statistics.median(seconds):.2f} s, max {max(seconds):.2f} s")


def _row(name: str, counts: Counter) -> str:
    scored = sum(counts.values())
    right = sum(counts[name] for name in CORRECT)
    rate = f"{100 * right / scored:.1f}%" if scored else "-"
    cells = "".join(f"{counts[o]:>16}" for o in OUTCOMES)
    return f"{name:<32}{scored:>7}{rate:>10}{cells}"


if __name__ == "__main__":
    main()
