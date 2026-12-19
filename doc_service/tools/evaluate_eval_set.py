"""Evaluate the full pipeline on a frozen evaluation set (``data/eval`` to ``eval5``).

The metric was fixed before the first run (see ``docs/evaluation.md``):

- **mandatory-field accuracy**: over the required fields of each document (``REQUIRED`` in
  ``app/validation/rules.py``, every line of the truth included), a field is correct when its
  final value equals the truth (JSON form), whatever its status (``ok`` or ``uncertain``), or
  when it is absent from the document and reported ``missing``. Target of the specification:
  at least 95 %;
- **silent errors**: fields of any kind with a wrong value reported ``ok``;
- **invented** values, flagged and missed values, document type, and time per document;
- the mandatory-field accuracy split into line items and header fields with totals (added
  before set 5 was run);
- with ``--model``, the values the local model added (``docs/assist.md``): how many, how many
  correct, wrong or invented, the reasons of the refused proposals, and the model's time.

Usage, from the repository root (OCR of the scanned documents takes about a minute)::

    python -m doc_service.tools.evaluate_eval_set eval2
    python -m doc_service.tools.evaluate_eval_set eval2 --model phi3.5:3.8b

Each set is run once for its reported result (see the protocol in ``docs/evaluation.md``).
"""

import argparse
import statistics
import time
from collections import Counter, defaultdict
from typing import get_args

from doc_service.app.assist.fallback import FallbackReport, ModelFallback
from doc_service.app.assist.ollama import OllamaClient
from doc_service.app.evaluation.ground_truth import GroundTruth
from doc_service.app.evaluation.value_accuracy import ValueOutcome, ValueResult, value_accuracy
from doc_service.app.pipeline import run_pipeline
from doc_service.app.privacy.detector import default_detector
from doc_service.app.validation.rules import is_required
from doc_service.tools.make_eval_set import SETS

OUTCOMES = get_args(ValueOutcome)
CORRECT = ("correct", "correct_flagged")
MODEL_OUTCOMES = {
    "correct": "correct",
    "correct_flagged": "correct",
    "wrong_flagged": "wrong",
    "wrong_silent": "wrong",
    "invented": "invented",
}
"""Outcome of a value the model added (always flagged ``uncertain``, so never silent)."""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("set", choices=sorted(SETS), help="evaluation set to run")
    parser.add_argument("--model", help="also ask this local Ollama model (e.g. phi3.5:3.8b)")
    parser.add_argument("--ollama-url", default="http://localhost:11434", help="local Ollama")
    parser.add_argument("--timeout", type=float, default=300.0, help="seconds per answer")
    args = parser.parse_args()
    directory = SETS[args.set].directory
    assistant = None
    if args.model:
        client = OllamaClient(args.ollama_url, args.model, args.timeout)
        assistant = ModelFallback(client, default_detector())
    model = {"kept": Counter(), "refused": Counter(), "seconds": [], "failed": 0, "asked": 0}
    groups: dict[tuple[str, str], dict] = defaultdict(
        lambda: (
            {
                "docs": 0,
                "type_ok": 0,
                "mandatory": 0,
                "mandatory_ok": 0,
                "line_items": 0,
                "line_items_ok": 0,
                "seconds": 0.0,
            }
            | dict.fromkeys(OUTCOMES, 0)
        )
    )
    for truth_path in sorted(directory.glob("*.truth.json")):
        truth = GroundTruth.model_validate_json(truth_path.read_text(encoding="utf-8"))
        data = (directory / truth.file).read_bytes()
        started = time.perf_counter()
        processed = run_pipeline(data, truth.document_id, assistant=assistant)
        seconds = time.perf_counter() - started
        result = processed.result
        accuracy = value_accuracy(result, truth)
        report = processed.assist
        outcomes = {r.path: r for r in accuracy.results}
        if report is not None and report.asked:
            model["asked"] += len(report.asked)
            model["seconds"].append(report.seconds)
            model["failed"] += report.error is not None
            model["refused"].update(report.refused.values())
            for path in report.kept:
                model["kept"][MODEL_OUTCOMES[outcomes[path].outcome]] += 1

        group = groups[(truth.document_type, truth.text_source)]
        group["docs"] += 1
        group["seconds"] += seconds
        group["type_ok"] += result.document_type == truth.document_type
        mandatory = [
            r for r in accuracy.results if r.path in truth.value_map() and _required(truth, r.path)
        ]
        group["mandatory"] += len(mandatory)
        group["mandatory_ok"] += sum(r.outcome in CORRECT for r in mandatory)
        items = [r for r in mandatory if ".lines[" in r.path]
        group["line_items"] += len(items)
        group["line_items_ok"] += sum(r.outcome in CORRECT for r in items)
        for outcome in OUTCOMES:
            group[outcome] += accuracy.count(outcome)

        wrong_mandatory = [r for r in mandatory if r.outcome not in CORRECT]
        print(
            f"{truth.document_id:<24} type={result.document_type:<20} "
            f"mandatory {len(mandatory) - len(wrong_mandatory)}/{len(mandatory)}  "
            f"silent={accuracy.count('wrong_silent')} invented={accuracy.count('invented')}  "
            f"{seconds:.2f} s{_model_line(report, outcomes)}"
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
    print()
    every: Counter = Counter()
    for g in groups.values():
        for key in ("mandatory", "mandatory_ok", "line_items", "line_items_ok"):
            every[key] += g[key]
    header = every["mandatory"] - every["line_items"]
    header_ok = every["mandatory_ok"] - every["line_items_ok"]
    print(f"mandatory line-item fields: {_rate(every['line_items_ok'], every['line_items'])}")
    print(f"mandatory header and total fields: {_rate(header_ok, header)}")
    if assistant is not None:
        _model_summary(args.model, model)


def _model_line(report: FallbackReport | None, outcomes: dict[str, ValueResult]) -> str:
    if report is None or not report.asked:
        return ""
    if report.error is not None:
        return f"  model failed: {report.error}"
    kept = Counter(MODEL_OUTCOMES[outcomes[path].outcome] for path in report.kept)
    shown = ", ".join(f"{n} {name}" for name, n in sorted(kept.items())) or "none"
    return f"  model {report.seconds:.1f} s, asked {len(report.asked)}, kept: {shown}"


def _model_summary(name: str, model: dict) -> None:
    kept, seconds = model["kept"], model["seconds"]
    total = sum(kept.values())
    print()
    print(f"local model {name}: {len(seconds)} call(s), {model['failed']} failed")
    print(
        f"  fields asked {model['asked']}, values kept {total}: {kept['correct']} correct, "
        f"{kept['wrong']} wrong, {kept['invented']} invented"
    )
    refused = ", ".join(f"{why} {n}" for why, n in model["refused"].most_common())
    print(f"  proposals refused: {refused or 'none'}")
    if seconds:
        print(
            f"  model time per call: median {statistics.median(seconds):.1f} s, "
            f"max {max(seconds):.1f} s"
        )


def _required(truth: GroundTruth, path: str) -> bool:
    return is_required(truth.document_type, path)


def _rate(correct: int, total: int) -> str:
    return f"{correct}/{total} {100 * correct / total:5.1f}%" if total else "-"


if __name__ == "__main__":
    main()
