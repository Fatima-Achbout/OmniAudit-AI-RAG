"""Evaluate the full pipeline on a frozen evaluation set (``data/eval``, ``eval2``, ``eval3``).

The metric was fixed before the first run (see ``docs/evaluation.md``):

- **mandatory-field accuracy**: over the required fields of each document (``REQUIRED`` in
  ``app/validation/rules.py``, every line of the truth included), a field is correct when its
  final value equals the truth (JSON form), whatever its status (``ok`` or ``uncertain``), or
  when it is absent from the document and reported ``missing``. Target of the specification:
  at least 95 %;
- **silent errors**: fields of any kind with a wrong value reported ``ok``;
- **invented** values, flagged and missed values, document type, and time per document.

Usage, from the repository root (OCR of the scanned documents takes about a minute)::

    python -m doc_service.tools.evaluate_eval_set eval2

Each set is run once for its reported result (see the protocol in ``docs/evaluation.md``).
"""

import argparse
import time
from collections import defaultdict
from typing import get_args

from doc_service.app.evaluation.ground_truth import GroundTruth
from doc_service.app.evaluation.value_accuracy import ValueOutcome, value_accuracy
from doc_service.app.pipeline import process_pdf
from doc_service.app.validation.rules import is_required
from doc_service.tools.make_eval_set import SETS

OUTCOMES = get_args(ValueOutcome)
CORRECT = ("correct", "correct_flagged")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("set", choices=sorted(SETS), help="evaluation set to run")
    directory = SETS[parser.parse_args().set].directory
    groups: dict[tuple[str, str], dict] = defaultdict(
        lambda: (
            {"docs": 0, "type_ok": 0, "mandatory": 0, "mandatory_ok": 0, "seconds": 0.0}
            | dict.fromkeys(OUTCOMES, 0)
        )
    )
    for truth_path in sorted(directory.glob("*.truth.json")):
        truth = GroundTruth.model_validate_json(truth_path.read_text(encoding="utf-8"))
        data = (directory / truth.file).read_bytes()
        started = time.perf_counter()
        result = process_pdf(data, truth.document_id)
        seconds = time.perf_counter() - started
        accuracy = value_accuracy(result, truth)

        group = groups[(truth.document_type, truth.text_source)]
        group["docs"] += 1
        group["seconds"] += seconds
        group["type_ok"] += result.document_type == truth.document_type
        mandatory = [
            r for r in accuracy.results if r.path in truth.value_map() and _required(truth, r.path)
        ]
        group["mandatory"] += len(mandatory)
        group["mandatory_ok"] += sum(r.outcome in CORRECT for r in mandatory)
        for outcome in OUTCOMES:
            group[outcome] += accuracy.count(outcome)

        wrong_mandatory = [r for r in mandatory if r.outcome not in CORRECT]
        print(
            f"{truth.document_id:<24} type={result.document_type:<20} "
            f"mandatory {len(mandatory) - len(wrong_mandatory)}/{len(mandatory)}  "
            f"silent={accuracy.count('wrong_silent')} invented={accuracy.count('invented')}  "
            f"{seconds:.2f} s"
        )
        for error in accuracy.errors():
            if error.outcome == "correct_flagged":
                continue
            star = "*" if error in wrong_mandatory else " "
            print(
                f"   {star}{error.outcome}: {error.path}: expected {error.expected!r}, "
                f"found {error.found!r} ({error.status})"
            )

    print()
    print(
        f"{'type':<20} {'source':<12} {'docs':>4} {'type ok':>7} {'mandatory':>14} "
        f"{'silent':>6} {'invented':>8} {'flagged ok':>10} {'s/doc':>6}"
    )
    totals = defaultdict(lambda: defaultdict(float))
    for (kind, source), g in sorted(groups.items()):
        print(
            f"{kind:<20} {source:<12} {g['docs']:>4} {g['type_ok']:>7} "
            f"{_rate(g['mandatory_ok'], g['mandatory']):>14} {g['wrong_silent']:>6} "
            f"{g['invented']:>8} {g['correct_flagged']:>10} {g['seconds'] / g['docs']:>6.2f}"
        )
        for key, value in g.items():
            totals[source][key] += value
    for source, g in sorted(totals.items()):
        print(
            f"{'all':<20} {source:<12} {int(g['docs']):>4} {int(g['type_ok']):>7} "
            f"{_rate(int(g['mandatory_ok']), int(g['mandatory'])):>14} "
            f"{int(g['wrong_silent']):>6} {int(g['invented']):>8} {int(g['correct_flagged']):>10} "
            f"{g['seconds'] / g['docs']:>6.2f}"
        )


def _required(truth: GroundTruth, path: str) -> bool:
    return is_required(truth.document_type, path)


def _rate(correct: int, total: int) -> str:
    return f"{correct}/{total} {100 * correct / total:5.1f}%" if total else "-"


if __name__ == "__main__":
    main()
