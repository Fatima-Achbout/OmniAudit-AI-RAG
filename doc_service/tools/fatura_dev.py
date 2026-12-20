"""Development loader and runner for the external FATURA invoice dataset.

Use this tool during development on FATURA (``strat1_train.csv``, ``strat1_dev.csv``,
``strat1_test.csv``) while keeping ``doc_service/data/`` (109 Moroccan/FR/EN invoices,
POs, and GRNs) reserved for final testing and regression evaluation.

Usage (from repository root):
    python -m doc_service.tools.fatura_dev info
    python -m doc_service.tools.fatura_dev export-pdfs --split dev --limit 20
    python -m doc_service.tools.fatura_dev run --split dev --limit 25
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import random
import re
import statistics
import time
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import UTC
from pathlib import Path

from doc_service.tools.fatura import (
    ANNOTATIONS,
    DATASET_DIR,
    IMAGES,
    image_to_pdf,
    same_value,
    truth_from_annotation,
)

DEFAULT_FATURA_ROOT = Path(
    os.environ.get(
        "DOC_SERVICE_FATURA_ROOT",
        str(Path(__file__).resolve().parents[3] / "FATURA" / "invoices_dataset_final"),
    )
)
DEFAULT_EXPORT_DIR = Path(__file__).resolve().parents[1] / "data" / "fatura_dev"
DEFAULT_LATEST_MD = Path(__file__).resolve().parents[1] / "docs" / "fatura_dev_latest.md"

SPLIT_FILES = {
    "train": "strat1_train.csv",
    "dev": "strat1_dev.csv",
    "test": "strat1_test.csv",
}

_STEM_RE = re.compile(r"^Template(\d+)_Instance(\d+)$")
OUTCOMES = ("correct", "correct_flagged", "wrong_silent", "wrong_flagged", "invalid", "missed")
CORRECT = ("correct", "correct_flagged")


@dataclass(frozen=True)
class FaturaRecord:
    """One FATURA invoice image paired with its annotation JSON."""

    document_id: str
    template: int
    instance: int
    image_path: Path
    annotation_path: Path


def resolve_fatura_root() -> Path:
    """Accepte le dossier FATURA ou son parent via la variable d’environnement."""
    raw = os.environ.get("DOC_SERVICE_FATURA_ROOT", "").strip()
    if not raw:
        raise SystemExit(
            "Définissez DOC_SERVICE_FATURA_ROOT vers invoices_dataset_final ou son parent."
        )
    candidate = Path(raw)
    if (candidate / DATASET_DIR).is_dir():
        return candidate / DATASET_DIR
    return candidate


def load_split(
    root: Path,
    split: str = "dev",
    *,
    templates: set[int] | None = None,
    limit: int | None = None,
    seed: int = 42,
) -> list[FaturaRecord]:
    """Charger les données FATURA avec filtrage et échantillonnage facultatifs."""
    if split not in SPLIT_FILES:
        raise ValueError(f"Unknown split {split!r}; expected one of {tuple(SPLIT_FILES)}")

    csv_path = root / SPLIT_FILES[split]
    if not csv_path.is_file():
        raise FileNotFoundError(f"FATURA split file not found: {csv_path}")

    records: list[FaturaRecord] = []
    with csv_path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            img_name = (row.get("img_path") or "").strip()
            ann_name = (row.get("annot_path") or "").strip()
            if not img_name or not ann_name:
                continue
            stem = Path(img_name).stem
            match = _STEM_RE.match(stem)
            if not match:
                continue
            template_num = int(match.group(1))
            instance_num = int(match.group(2))
            if templates is not None and template_num not in templates:
                continue
            img_path = root / IMAGES / img_name
            ann_path = root / ANNOTATIONS / ann_name
            if not img_path.is_file() or not ann_path.is_file():
                continue
            records.append(
                FaturaRecord(
                    document_id=f"FATURA-T{template_num:02d}-I{instance_num:03d}",
                    template=template_num,
                    instance=instance_num,
                    image_path=img_path,
                    annotation_path=ann_path,
                )
            )

    if limit is not None and limit > 0 and limit < len(records):
        rng = random.Random(seed)
        records = rng.sample(records, limit)
        records.sort(key=lambda r: (r.template, r.instance))
    return records


def parse_templates_arg(raw: str | None) -> set[int] | None:
    """Parse template selector like ``'1-10,15,20'`` into a set of template numbers."""
    if not raw:
        return None
    selected: set[int] = set()
    for part in raw.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            start_s, end_s = part.split("-", 1)
            selected.update(range(int(start_s), int(end_s) + 1))
        else:
            selected.add(int(part))
    return selected


def cmd_info(root: Path) -> None:
    if not root.is_dir():
        raise SystemExit(f"FATURA folder does not exist: {root}")

    images_count = len(list((root / IMAGES).glob("*.jpg")))
    ann_count = len(list((root / ANNOTATIONS).glob("*.json")))
    print(f"Total images: {images_count} | Total annotations: {ann_count}")
    for split_name in ("train", "dev", "test"):
        recs = load_split(root, split_name)
        tpls = len({r.template for r in recs})
        print(f"  split={split_name:<5}  documents={len(recs):<5}  templates={tpls}")


def cmd_export_pdfs(
    root: Path, split: str, limit: int, seed: int, templates: set[int] | None, out_dir: Path
) -> None:
    records = load_split(root, split, templates=templates, limit=limit, seed=seed)
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest_entries = []

    for rec in records:
        pdf_bytes = image_to_pdf(rec.image_path.read_bytes())
        annotation = json.loads(rec.annotation_path.read_text(encoding="utf-8"))
        truth = truth_from_annotation(annotation)

        pdf_out = out_dir / f"{rec.document_id}.pdf"
        truth_out = out_dir / f"{rec.document_id}.truth.json"
        pdf_out.write_bytes(pdf_bytes)
        truth_payload = {
            "document_id": rec.document_id,
            "source": "FATURA",
            "split": split,
            "template": rec.template,
            "instance": rec.instance,
            "file": pdf_out.name,
            "document_type": "invoice",
            "expected": dict(sorted(truth.expected.items())),
            "excluded": dict(sorted(truth.excluded.items())),
        }
        truth_out.write_text(
            json.dumps(truth_payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        manifest_entries.append(truth_payload)

    manifest_path = out_dir / f"fatura_{split}_manifest.json"
    manifest_path.write_text(
        json.dumps(
            {"split": split, "count": len(manifest_entries), "documents": manifest_entries},
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"Exported {len(records)} FATURA ({split}) PDFs + truth JSONs to {out_dir}")


def _outcome(path: str, expected: str, value: str | None, status: str | None) -> str:
    if status is None or status == "missing":
        return "missed"
    if status == "invalid":
        return "invalid"
    if same_value(path, expected, value):
        return "correct" if status == "ok" else "correct_flagged"
    return "wrong_silent" if status == "ok" else "wrong_flagged"


def cmd_run(
    root: Path,
    split: str,
    limit: int,
    seed: int,
    templates: set[int] | None,
    report_out: Path | None,
    md_out: Path | None = None,
) -> None:
    if md_out is None:
        md_out = Path(__file__).resolve().parents[1] / "docs" / f"fatura_{split}_latest.md"
    from datetime import datetime, timezone

    from doc_service.app.evaluation.value_accuracy import flatten
    from doc_service.app.pipeline import run_pipeline

    records = load_split(root, split, templates=templates, limit=limit, seed=seed)
    if not records:
        raise SystemExit("No FATURA records matched the given split/template filter.")

    per_field: dict[str, Counter] = defaultdict(Counter)
    types: Counter = Counter()
    seconds: list[float] = []
    failures: list[dict] = []
    doc_lines: list[str] = []

    try:
        for rec in records:
            annotation = json.loads(rec.annotation_path.read_text(encoding="utf-8"))
            truth = truth_from_annotation(annotation)
            pdf_bytes = image_to_pdf(rec.image_path.read_bytes())

            started = time.perf_counter()
            result = run_pipeline(pdf_bytes, rec.document_id).result
            elapsed = time.perf_counter() - started
            seconds.append(elapsed)
            types[result.document_type] += 1

            found = dict(flatten(result.document)) if result.document is not None else {}
            doc_errors = []
            for path, expected in truth.expected.items():
                field = found.get(path)
                value = field.model_dump(mode="json")["value"] if field is not None else None
                status = field.status if field is not None else None
                res_name = _outcome(path, expected, value, status)
                per_field[path][res_name] += 1
                if res_name not in CORRECT:
                    doc_errors.append(
                        {"document_id": rec.document_id, "field": path, "outcome": res_name, "expected": expected, "found": value}
                    )
            failures.extend(doc_errors)
            right = len(truth.expected) - len(doc_errors)
            line = f"{rec.document_id:<18} type={result.document_type:<18} scored {right}/{len(truth.expected)}  {elapsed:.2f}s"
            doc_lines.append(line)
            print(line)
    except KeyboardInterrupt:
        print("\n[Interrupted by user — writing partial results to report...]")

    print()
    header = "".join(f"{name:>15}" for name in OUTCOMES)
    print(f"{'field':<30}{'scored':>7}{'acc':>8}{header}")
    total: Counter = Counter()
    for path in sorted(per_field):
        counts = per_field[path]
        total.update(counts)
        print(_format_row(path, counts))
    print(_format_row("ALL SCORED FIELDS", total))
    print()
    print(f"Split={split} | docs={len(records)} | types={dict(types)}")
    print(f"Latency: median={statistics.median(seconds):.2f}s  max={max(seconds):.2f}s")

    _write_latest_markdown(
        md_out=md_out,
        split=split,
        doc_count=len(records),
        types=dict(types),
        seconds=seconds,
        per_field=per_field,
        total=total,
        doc_lines=doc_lines,
        failures=failures,
        timestamp=datetime.now(UTC).strftime("%Y-%m-%d %H:%M:%S UTC"),
    )
    print(f"Updated latest report (overwritten): {md_out}")

    if report_out is not None:
        report_out.parent.mkdir(parents=True, exist_ok=True)
        summary = {
            "split": split,
            "documents": len(records),
            "types": dict(types),
            "median_seconds": round(statistics.median(seconds), 3),
            "per_field": {k: dict(v) for k, v in sorted(per_field.items())},
            "total": dict(total),
            "failures": failures,
        }
        report_out.write_text(
            json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        print(f"Saved JSON report to {report_out}")


def _write_latest_markdown(
    *,
    md_out: Path,
    split: str,
    doc_count: int,
    types: dict,
    seconds: list[float],
    per_field: dict[str, Counter],
    total: Counter,
    doc_lines: list[str],
    failures: list[dict],
    timestamp: str,
) -> None:
    md_out.parent.mkdir(parents=True, exist_ok=True)
    scored_all = sum(total.values())
    right_all = sum(total[k] for k in CORRECT)
    acc_all = f"{100 * right_all / scored_all:.1f}%" if scored_all else "-"

    lines = [
        f"# FATURA — données de développement (`{split}`, {doc_count} factures)",
        "",
        "> Ce score de développement ne mesure pas la performance sur un test indépendant.",
        "",
        f"- **Updated:** `{timestamp}` *(overwritten automatically on every run)*",
        f"- **Documents:** `{doc_count}` (`types={types}`)",
        f"- **Overall Accuracy:** **`{acc_all}`** (`{right_all} / {scored_all}`)",
        f"- **Latency:** median **`{statistics.median(seconds):.2f} s`**, "
        f"max **`{max(seconds):.2f} s`**",
        "",
        "## Per-Field Accuracy",
        "",
        "| Field | Scored | Accuracy | Correct | Correct (Flagged) | "
        "Wrong (Silent) | Wrong (Flagged) | Invalid | Missed |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for path in sorted(per_field):
        c = per_field[path]
        sc = sum(c.values())
        rt = sum(c[k] for k in CORRECT)
        acc = f"{100 * rt / sc:.1f}%" if sc else "-"
        lines.append(
            f"| `{path}` | {sc} | **{acc}** | {c['correct']} | {c['correct_flagged']} | "
            f"{c['wrong_silent']} | {c['wrong_flagged']} | {c['invalid']} | {c['missed']} |"
        )
    lines.append(
        f"| **ALL SCORED FIELDS** | **{scored_all}** | **{acc_all}** | **{total['correct']}** | "
        f"**{total['correct_flagged']}** | **{total['wrong_silent']}** | "
        f"**{total['wrong_flagged']}** | "
        f"**{total['invalid']}** | **{total['missed']}** |"
    )
    lines.extend(["", "## Per-Document Results", "", "```text", *doc_lines, "```"])

    if failures:
        lines.extend(
            [
                "",
                f"## Failure Details ({len(failures)} fields)",
                "",
                "| Document | Field | Outcome | Expected | Found |",
                "| :--- | :--- | :--- | :--- | :--- |",
            ]
        )
        for f in failures:
            lines.append(
                f"| `{f['document_id']}` | `{f['field']}` | `{f['outcome']}` | "
                f"`{f['expected']}` | `{f['found']}` |"
            )

    md_out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def _format_row(name: str, counts: Counter) -> str:
    scored = sum(counts.values())
    right = sum(counts[k] for k in CORRECT)
    acc = f"{100 * right / scored:.1f}%" if scored else "-"
    cells = "".join(f"{counts[o]:>15}" for o in OUTCOMES)
    return f"{name:<30}{scored:>7}{acc:>8}{cells}"


def main() -> None:
    parser = argparse.ArgumentParser(description="FATURA development dataset loader and runner.")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("info", help="Show FATURA split counts and verify dataset paths")

    exp = sub.add_parser("export-pdfs", help="Convert a FATURA dev sample to PDFs + truth JSONs")
    exp.add_argument("--split", choices=tuple(SPLIT_FILES), default="dev")
    exp.add_argument("--limit", type=int, default=20)
    exp.add_argument("--seed", type=int, default=42)
    exp.add_argument("--templates", type=str, default=None, help="Optional filter e.g. '1-10,15'")
    exp.add_argument("--out", type=Path, default=DEFAULT_EXPORT_DIR)

    run = sub.add_parser(
        "run", help="Run doc_service extraction pipeline on a FATURA dev/train sample"
    )
    run.add_argument("--split", choices=tuple(SPLIT_FILES), default="dev")
    run.add_argument("--limit", type=int, default=0)
    run.add_argument("--seed", type=int, default=42)
    run.add_argument("--templates", type=str, default=None, help="Optional filter e.g. '1-10,15'")
    run.add_argument("--report", type=Path, default=None, help="Optional JSON report output path")

    args = parser.parse_args()
    root = resolve_fatura_root()
    if args.command == "info":
        cmd_info(root)
    elif args.command == "export-pdfs":
        cmd_export_pdfs(
            root, args.split, args.limit, args.seed, parse_templates_arg(args.templates), args.out
        )
    elif args.command == "run":
        cmd_run(
            root,
            args.split,
            args.limit,
            args.seed,
            parse_templates_arg(args.templates),
            args.report,
        )


if __name__ == "__main__":
    main()
