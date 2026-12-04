"""Evaluate personal-data masking on an annotated set (``data/pii_dev``, ``pii_test``, ...).

The metric was fixed before the first run (see docs/privacy.md):

- **masked**: a true personal value (gold span) is masked when every one of its characters is
  inside a detected span, whatever the detected type; **partly** when only some are (part of
  the value leaks); **missed** when none are. The masking recall is masked / all values;
- **type correct**: masked by a span of the right type (the placeholder name is right);
- **over-masking**: detected spans that touch no true value (text hidden from the analysis for
  nothing); precision = detected spans touching a true value / all detected spans;
- **inserted values only** (added before ``pii_test2`` was frozen): the masking recall without the
  three values the documents themselves carry (``KNOWN_VALUES``), which repeat on many pages.

Usage, from the repository root (the spaCy models load in about 2 s)::

    python -m doc_service.tools.evaluate_pii pii_dev

Each test set (``pii_test``, ``pii_test2``) is run once for its reported result.
"""

import argparse
import json
import time
from collections import Counter

from doc_service.app.privacy.detector import PII_TYPES, PiiDetector
from doc_service.tools.make_pii_eval import KNOWN_VALUES, SETS

OUTCOMES = ("masked", "partly", "missed")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("set", choices=sorted(SETS), help="annotated set to run")
    parser.add_argument("--show", action="store_true", help="print every miss and over-mask")
    args = parser.parse_args()
    pages = json.loads(SETS[args.set].path.read_text(encoding="utf-8"))

    detector = PiiDetector()
    started = time.perf_counter()
    detector.load()
    load_s = time.perf_counter() - started

    known = {value for _, value in KNOWN_VALUES}
    outcomes: Counter[tuple[str, str]] = Counter()
    inserted: Counter[str] = Counter()
    typed: Counter[str] = Counter()
    over: Counter[str] = Counter()
    detected_total = 0
    details: list[str] = []
    started = time.perf_counter()
    for page in pages:
        text = page["text"]
        detected = detector.detect(text)
        detected_total += len(detected)
        covered = [False] * len(text)
        for span in detected:
            covered[span.start : span.end] = [True] * (span.end - span.start)
        for gold in page["spans"]:
            inside = covered[gold["start"] : gold["end"]]
            outcome = "masked" if all(inside) else "partly" if any(inside) else "missed"
            outcomes[(gold["type"], outcome)] += 1
            if text[gold["start"] : gold["end"]] not in known:
                inserted[outcome] += 1
            if outcome == "masked" and any(
                d.type == gold["type"] and d.start <= gold["start"] and d.end >= gold["end"]
                for d in detected
            ):
                typed[gold["type"]] += 1
            if outcome != "masked":
                details.append(
                    f"  {outcome:6} {gold['type']:12} {text[gold['start'] : gold['end']]!r}"
                    f"  in {_line(text, gold['start'])!r}"
                )
        for span in detected:
            if not any(g["start"] < span.end and span.start < g["end"] for g in page["spans"]):
                over[span.type] += 1
                details.append(
                    f"  over   {span.type:12} {text[span.start : span.end]!r}"
                    f"  in {_line(text, span.start)!r}"
                )
    elapsed = time.perf_counter() - started

    print(f"set {args.set}: {len(pages)} pages, {sum(len(p['spans']) for p in pages)} values")
    print(
        f"{'type':14}{'values':>7}{'masked':>8}{'partly':>8}{'missed':>8}{'typed':>7}"
        f"{'recall':>9}{'over':>6}"
    )
    for pii_type in PII_TYPES:
        row = [outcomes[(pii_type, o)] for o in OUTCOMES]
        total = sum(row)
        recall = f"{100 * row[0] / total:.1f} %" if total else "-"
        print(
            f"{pii_type:14}{total:>7}{row[0]:>8}{row[1]:>8}{row[2]:>8}{typed[pii_type]:>7}"
            f"{recall:>9}{over[pii_type]:>6}"
        )
    values = sum(outcomes.values())
    masked = sum(n for (_, o), n in outcomes.items() if o == "masked")
    touching = detected_total - sum(over.values())
    print(f"masking recall: {masked}/{values} = {100 * masked / values:.1f} %")
    total_inserted = sum(inserted.values())
    if total_inserted:
        print(
            f"inserted values only: {inserted['masked']}/{total_inserted} = "
            f"{100 * inserted['masked'] / total_inserted:.1f} %"
        )
    precision = 100 * touching / detected_total if detected_total else 0.0
    print(
        f"precision: {touching}/{detected_total} = {precision:.1f} % "
        f"({sum(over.values())} over-masked span(s))"
    )
    print(f"time: load {load_s:.1f} s, {1000 * elapsed / len(pages):.0f} ms per page")
    if args.show and details:
        print("details:")
        print("\n".join(details))


def _line(text: str, position: int) -> str:
    start = text.rfind("\n", 0, position) + 1
    end = text.find("\n", position)
    return text[start : len(text) if end < 0 else end]


if __name__ == "__main__":
    main()
