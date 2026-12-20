"""Compare 5-10 CPU-only OCR models on the same invoice set and write a Markdown leaderboard.

Every candidate implements ``doc_service``'s ``OcrEngine`` interface (``recognize(image) ->
list[list[OcrWord]]``) so all models are evaluated end-to-end through the exact same
classification, field extraction, and validation pipeline.

Usage (from repository root):
    python -m doc_service.tools.benchmark_ocr --dataset fatura --limit 25
    python -m doc_service.tools.benchmark_ocr --dataset scanned --limit 20
    python -m doc_service.tools.benchmark_ocr --list
"""

from __future__ import annotations

import argparse
import json
import statistics
import threading
import time
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

import numpy as np

from doc_service.app.evaluation.value_accuracy import flatten
from doc_service.app.extraction.engines import _bounds, _line_words, split_line
from doc_service.app.extraction.ocr import OcrWord
from doc_service.app.pipeline import run_pipeline
from doc_service.tools.fatura import image_to_pdf, same_value, truth_from_annotation
from doc_service.tools.fatura_dev import load_split, resolve_fatura_root

DEFAULT_BENCHMARK_MD = Path(__file__).resolve().parents[1] / "docs" / "ocr_benchmark_latest.md"
SCANNED_EVAL_ROOT = Path(__file__).resolve().parents[1] / "data"
CORRECT = ("correct", "correct_flagged")


class ConfigurableRapidOcrEngine:
    """RapidOCR ONNX CPU adapter parameterized by (ocr_version, model_type, lang_type)."""

    def __init__(self, name: str, ocr_version: str, model_type: str, lang_type: str = "ch") -> None:
        from rapidocr import LangRec, ModelType, OCRVersion, RapidOCR

        self.name = name
        version = OCRVersion(ocr_version)
        mtype = ModelType(model_type)
        lang = LangRec(lang_type)
        self._ocr = RapidOCR(
            params={
                "Global.log_level": "error",
                "Det.ocr_version": version,
                "Det.model_type": mtype,
                "Rec.ocr_version": version,
                "Rec.model_type": mtype,
                "Rec.lang_type": lang,
            }
        )
        self._lock = threading.Lock()

    def recognize(self, image: np.ndarray) -> list[list[OcrWord]]:
        with self._lock:
            result = self._ocr(image, return_word_box=True)
        if not result.txts:
            return []
        lines = []
        for text, line_quad, score, words in zip(
            result.txts, result.boxes, result.scores, result.word_results, strict=True
        ):
            lines.append(_line_words(text, _bounds(line_quad), float(score), words))
        return lines


class TesseractCpuEngine:
    """Tesseract CPU adapter using pytesseract word-level bounding boxes."""

    name = "tesseract_eng_fra"

    def __init__(self, lang: str = "eng+fra") -> None:
        import pytesseract

        self._pytesseract = pytesseract
        self._lang = lang
        pytesseract.get_tesseract_version()

    def recognize(self, image: np.ndarray) -> list[list[OcrWord]]:
        data = self._pytesseract.image_to_data(
            image,
            lang=self._lang,
            output_type=self._pytesseract.Output.DICT,
        )
        grouped: dict[tuple[int, int, int], list[OcrWord]] = {}
        n = len(data["text"])
        for i in range(n):
            txt = (data["text"][i] or "").strip()
            if not txt:
                continue
            conf_raw = float(data["conf"][i])
            conf = max(0.0, min(1.0, conf_raw / 100.0)) if conf_raw >= 0 else 0.5
            x, y, w, h = (
                float(data["left"][i]),
                float(data["top"][i]),
                float(data["width"][i]),
                float(data["height"][i]),
            )
            key = (int(data["block_num"][i]), int(data["par_num"][i]), int(data["line_num"][i]))
            grouped.setdefault(key, []).append(OcrWord(txt, (x, y, x + w, y + h), conf))
        return list(grouped.values())


class OnnxtrCpuEngine:
    """OnnxTR (DocTR ONNX CPU) adapter with native word-level bounding boxes."""

    name = "onnxtr_cpu"

    def __init__(self) -> None:
        from onnxtr.models import ocr_predictor

        self._predictor = ocr_predictor(
            det_arch="db_resnet34",
            reco_arch="crnn_vgg16_bn",
        )

    def recognize(self, image: np.ndarray) -> list[list[OcrWord]]:
        h, w = image.shape[:2]
        result = self._predictor([image])
        lines: list[list[OcrWord]] = []
        for page in result.pages:
            for block in page.blocks:
                for line in block.lines:
                    words: list[OcrWord] = []
                    for word in line.words:
                        (x0, y0), (x1, y1) = word.geometry
                        words.append(
                            OcrWord(
                                word.value,
                                (x0 * w, y0 * h, x1 * w, y1 * h),
                                float(word.confidence),
                            )
                        )
                    if words:
                        lines.append(words)
        return lines


class EasyOcrCpuEngine:
    """EasyOCR CPU adapter (English + French)."""

    name = "easyocr_cpu"

    def __init__(self) -> None:
        import easyocr

        self._reader = easyocr.Reader(["en", "fr"], gpu=False, verbose=False)

    def recognize(self, image: np.ndarray) -> list[list[OcrWord]]:
        results = self._reader.readtext(image)
        lines: list[list[OcrWord]] = []
        for quad, text, score in results:
            if text and text.strip():
                lines.append(split_line(text, _bounds(quad), float(score)))
        return lines


@dataclass(frozen=True)
class ModelSpec:
    model_id: str
    family: str
    description: str
    install_hint: str
    factory: Callable[[], object]


CANDIDATES: tuple[ModelSpec, ...] = (
    ModelSpec(
        "rapidocr_v6_small_ch",
        "RapidOCR (ONNX CPU)",
        "PP-OCRv6 small multilingual (current default)",
        "included in rapidocr",
        lambda: ConfigurableRapidOcrEngine("rapidocr_v6_small_ch", "PP-OCRv6", "small", "ch"),
    ),
    ModelSpec(
        "rapidocr_v6_tiny_ch",
        "RapidOCR (ONNX CPU)",
        "PP-OCRv6 tiny multilingual (fastest)",
        "included in rapidocr",
        lambda: ConfigurableRapidOcrEngine("rapidocr_v6_tiny_ch", "PP-OCRv6", "tiny", "ch"),
    ),
    ModelSpec(
        "rapidocr_v6_medium_ch",
        "RapidOCR (ONNX CPU)",
        "PP-OCRv6 medium multilingual (higher accuracy)",
        "included in rapidocr",
        lambda: ConfigurableRapidOcrEngine("rapidocr_v6_medium_ch", "PP-OCRv6", "medium", "ch"),
    ),
    ModelSpec(
        "rapidocr_v5_mobile_ch",
        "RapidOCR (ONNX CPU)",
        "PP-OCRv5 mobile multilingual",
        "included in rapidocr",
        lambda: ConfigurableRapidOcrEngine("rapidocr_v5_mobile_ch", "PP-OCRv5", "mobile", "ch"),
    ),
    ModelSpec(
        "rapidocr_v5_server_ch",
        "RapidOCR (ONNX CPU)",
        "PP-OCRv5 server multilingual (heavy CPU)",
        "included in rapidocr",
        lambda: ConfigurableRapidOcrEngine("rapidocr_v5_server_ch", "PP-OCRv5", "server", "ch"),
    ),
    ModelSpec(
        "rapidocr_v4_mobile_en",
        "RapidOCR (ONNX CPU)",
        "PP-OCRv4 mobile English-tuned",
        "included in rapidocr",
        lambda: ConfigurableRapidOcrEngine("rapidocr_v4_mobile_en", "PP-OCRv4", "mobile", "en"),
    ),
    ModelSpec(
        "rapidocr_v4_mobile_latin",
        "RapidOCR (ONNX CPU)",
        "PP-OCRv4 mobile Latin/French accents",
        "included in rapidocr",
        lambda: ConfigurableRapidOcrEngine(
            "rapidocr_v4_mobile_latin", "PP-OCRv4", "mobile", "latin"
        ),
    ),
    ModelSpec(
        "tesseract_eng_fra",
        "Tesseract 5.5 (CPU)",
        "Classic CPU baseline (eng+fra)",
        "pip install pytesseract (+ Tesseract binary in PATH)",
        lambda: TesseractCpuEngine("eng+fra"),
    ),
    ModelSpec(
        "onnxtr_cpu",
        "OnnxTR / DocTR (ONNX CPU)",
        "Mindee DocTR ONNX CPU (db_resnet34 + crnn_vgg16_bn)",
        "pip install onnxtr[cpu]",
        lambda: OnnxtrCpuEngine(),
    ),
    ModelSpec(
        "easyocr_cpu",
        "EasyOCR (PyTorch CPU)",
        "EasyOCR en+fr CPU baseline",
        "pip install easyocr",
        lambda: EasyOcrCpuEngine(),
    ),
)


@dataclass(frozen=True)
class EvalDoc:
    document_id: str
    pdf_bytes: bytes
    expected_type: str
    expected_fields: dict[str, str]


def _load_fatura_docs(root: Path, split: str, limit: int, seed: int) -> list[EvalDoc]:
    records = load_split(root, split, limit=limit, seed=seed)
    docs: list[EvalDoc] = []
    for rec in records:
        ann = json.loads(rec.annotation_path.read_text(encoding="utf-8"))
        truth = truth_from_annotation(ann)
        docs.append(
            EvalDoc(
                document_id=rec.document_id,
                pdf_bytes=image_to_pdf(rec.image_path.read_bytes()),
                expected_type="invoice",
                expected_fields=dict(truth.expected),
            )
        )
    return docs


def _load_scanned_docs(limit: int) -> list[EvalDoc]:
    docs: list[EvalDoc] = []
    for tf in sorted(SCANNED_EVAL_ROOT.rglob("*.truth.json")):
        if "fatura" in tf.parts:
            continue
        data = json.loads(tf.read_text(encoding="utf-8"))
        if data.get("text_source") != "ocr":
            continue
        pdf_path = tf.with_name(data["file"])
        if not pdf_path.is_file():
            continue
        expected = {
            item["path"]: str(item["value"])
            for item in data.get("values", [])
            if item.get("value") is not None and not item["path"].startswith("document.lines[")
        }
        docs.append(
            EvalDoc(
                document_id=data["document_id"],
                pdf_bytes=pdf_path.read_bytes(),
                expected_type=data["document_type"],
                expected_fields=expected,
            )
        )
        if len(docs) >= limit:
            break
    return docs


def _outcome(path: str, expected: str, value: str | None, status: str | None) -> str:
    if status is None or status == "missing":
        return "missed"
    if status == "invalid":
        return "invalid"
    if same_value(path, expected, value):
        return "correct" if status == "ok" else "correct_flagged"
    return "wrong_silent" if status == "ok" else "wrong_flagged"


def evaluate_model(spec: ModelSpec, docs: list[EvalDoc]) -> dict:
    load_start = time.perf_counter()
    try:
        engine = spec.factory()
    except Exception as exc:
        return {
            "model_id": spec.model_id,
            "family": spec.family,
            "description": spec.description,
            "status": "skipped",
            "reason": f"{type(exc).__name__}: {exc}",
            "install_hint": spec.install_hint,
        }
    load_s = time.perf_counter() - load_start

    counts: Counter = Counter()
    type_ok = 0
    latencies: list[float] = []
    errors = 0

    for doc in docs:
        started = time.perf_counter()
        try:
            result = run_pipeline(doc.pdf_bytes, doc.document_id, engine=engine).result
        except Exception:
            errors += 1
            continue
        latencies.append(time.perf_counter() - started)
        if result.document_type == doc.expected_type:
            type_ok += 1
        found = dict(flatten(result.document)) if result.document is not None else {}
        for path, expected in doc.expected_fields.items():
            field = found.get(path)
            value = field.model_dump(mode="json")["value"] if field is not None else None
            status = field.status if field is not None else None
            counts[_outcome(path, expected, value, status)] += 1

    scored = sum(counts.values())
    right = sum(counts[k] for k in CORRECT)
    acc = (100.0 * right / scored) if scored else 0.0
    return {
        "model_id": spec.model_id,
        "family": spec.family,
        "description": spec.description,
        "status": "ok",
        "docs": len(docs),
        "errors": errors,
        "type_acc": round(100.0 * type_ok / len(docs), 1) if docs else 0.0,
        "scored": scored,
        "right": right,
        "accuracy": round(acc, 1),
        "wrong_silent": counts["wrong_silent"],
        "wrong_flagged": counts["wrong_flagged"],
        "invalid": counts["invalid"],
        "missed": counts["missed"],
        "load_s": round(load_s, 2),
        "median_s": round(statistics.median(latencies), 2) if latencies else 0.0,
        "max_s": round(max(latencies), 2) if latencies else 0.0,
    }


def write_leaderboard(
    results: list[dict], *, dataset_label: str, doc_count: int, out_path: Path
) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    ok_rows = sorted(
        [r for r in results if r["status"] == "ok"],
        key=lambda r: (-r["accuracy"], r["wrong_silent"], r["median_s"]),
    )
    skipped = [r for r in results if r["status"] != "ok"]
    ts = datetime.now(UTC).strftime("%Y-%m-%d %H:%M:%S UTC")

    lines = [
        "# CPU OCR Model Comparison Leaderboard",
        "",
        f"- **Updated:** `{ts}` *(overwritten automatically on every run)*",
        f"- **Dataset:** `{dataset_label}` (`{doc_count}` scanned invoices)",
        "- **Hardware Mode:** 100% CPU (0 GB VRAM reserved for Ollama)",
        "",
        "## Leaderboard (Ranked by Accuracy -> Lowest Silent Errors -> Fastest)",
        "",
        "| Rank | Model ID | Family | Field Acc | Type Acc | Silent Err | "
        "Flagged Err | Invalid | Missed | Median s/doc | Load s |",
        "| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for rank, r in enumerate(ok_rows, start=1):
        lines.append(
            f"| {rank} | `{r['model_id']}` | {r['family']} | "
            f"**{r['accuracy']:.1f}%** ({r['right']}/{r['scored']}) | "
            f"{r['type_acc']:.1f}% | {r['wrong_silent']} | {r['wrong_flagged']} | "
            f"{r['invalid']} | {r['missed']} | "
            f"{r['median_s']:.2f}s | {r['load_s']:.2f}s |"
        )

    if skipped:
        lines.extend(
            [
                "",
                "## Skipped Optional Models (Not Installed / Unavailable)",
                "",
                "| Model ID | Family | Reason | How to Enable |",
                "| :--- | :--- | :--- | :--- |",
            ]
        )
        for r in skipped:
            lines.append(
                f"| `{r['model_id']}` | {r['family']} | `{r['reason'][:90]}` | "
                f"`{r['install_hint']}` |"
            )

    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Benchmark 5-10 CPU OCR models on invoices.")
    parser.add_argument(
        "--list", action="store_true", help="List all configured CPU OCR model candidates"
    )
    parser.add_argument("--dataset", choices=("fatura", "scanned"), default="fatura")
    parser.add_argument("--split", choices=("train", "dev", "test"), default="dev")
    parser.add_argument("--limit", type=int, default=20, help="Number of invoices per model")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--models", type=str, default="all", help="Comma-separated model IDs or 'all'"
    )
    parser.add_argument("--out", type=Path, default=DEFAULT_BENCHMARK_MD)
    args = parser.parse_args()

    if args.list:
        for idx, spec in enumerate(CANDIDATES, start=1):
            print(f"{idx:>2}. {spec.model_id:<26} | {spec.family:<25} | {spec.description}")
        return

    wanted = (
        None if args.models == "all" else {m.strip() for m in args.models.split(",") if m.strip()}
    )
    specs = [s for s in CANDIDATES if wanted is None or s.model_id in wanted]
    if not specs:
        raise SystemExit("No matching model IDs. Run with --list to see available models.")

    if args.dataset == "fatura":
        docs = _load_fatura_docs(resolve_fatura_root(), args.split, args.limit, args.seed)
        dataset_label = f"FATURA ({args.split})"
    else:
        docs = _load_scanned_docs(args.limit)
        dataset_label = "doc_service/data (scanned Moroccan/FR/EN)"

    print(
        f"Benchmarking {len(specs)} CPU OCR model(s) on {len(docs)} invoices [{dataset_label}]...\n"
    )
    results = []
    for spec in specs:
        print(f"==> Testing {spec.model_id} ({spec.description}) ...")
        res = evaluate_model(spec, docs)
        results.append(res)
        if res["status"] == "ok":
            print(
                f"    acc={res['accuracy']:.1f}% ({res['right']}/{res['scored']})  "
                f"silent={res['wrong_silent']}  median={res['median_s']:.2f}s  "
                f"load={res['load_s']:.2f}s"
            )
        else:
            print(f"    SKIPPED: {res['reason']}")

    write_leaderboard(results, dataset_label=dataset_label, doc_count=len(docs), out_path=args.out)
    print(f"\nUpdated leaderboard (overwritten): {args.out}")


if __name__ == "__main__":
    main()
