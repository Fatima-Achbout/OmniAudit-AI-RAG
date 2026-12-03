"""The evaluation set must be exact and reproducible: it measures the pipeline (see
docs/evaluation.md). These tests check the set itself; they never run the extraction on it."""

from decimal import Decimal
from pathlib import Path

import pymupdf
import pytest

from doc_service.app.evaluation.ground_truth import GroundTruth
from doc_service.app.fields.models import field_paths
from doc_service.tools.make_eval_set import EVAL_DIR, build_eval_set
from doc_service.tools.make_samples import truth_json

NAMES = sorted(path.name.removesuffix(".truth.json") for path in EVAL_DIR.glob("*.truth.json"))
NATIVE = [name for name in NAMES if not name.endswith("_scan")]
SCANS = [name for name in NAMES if name.endswith("_scan")]
CENT = Decimal("0.01")


@pytest.fixture(scope="module")
def built():
    return {item.name: item for item in build_eval_set()}


def truth(name: str) -> GroundTruth:
    return GroundTruth.model_validate_json(
        (EVAL_DIR / f"{name}.truth.json").read_text(encoding="utf-8")
    )


def test_folder_holds_exactly_the_generated_documents(built):
    files = {path.name for path in Path(EVAL_DIR).iterdir()}
    assert files == {f"{n}.pdf" for n in built} | {f"{n}.truth.json" for n in built}
    assert (len(NATIVE), len(SCANS)) == (30, 8)


@pytest.mark.parametrize("name", NAMES)
def test_committed_truth_is_what_the_generator_produces(name, built):
    committed = (EVAL_DIR / f"{name}.truth.json").read_text(encoding="utf-8")
    assert committed == truth_json(built[name].truth), (
        "Run: python -m doc_service.tools.make_eval_set"
    )


@pytest.mark.parametrize("name", NATIVE)
def test_committed_native_pdf_text_is_what_the_generator_produces(name, built):
    fresh = pymupdf.open(stream=built[name].pdf, filetype="pdf")
    committed = pymupdf.open(EVAL_DIR / f"{name}.pdf")
    assert [p.get_text() for p in committed] == [p.get_text() for p in fresh]


@pytest.mark.parametrize("name", NAMES)
def test_truth_lists_every_field_once(name):
    expected = truth(name)
    lines = {i.path.split("]")[0] for i in expected.values if i.path.startswith("document.lines[")}
    paths = field_paths(expected.document_type, len(lines))
    assert [item.path for item in expected.values] == paths
    with pymupdf.open(EVAL_DIR / expected.file) as document:
        assert document.page_count == expected.page_count


@pytest.mark.parametrize("name", NATIVE)
def test_native_values_are_printed_exactly_inside_their_box(name):
    expected = truth(name)
    document = pymupdf.open(EVAL_DIR / expected.file)
    for item in expected.values:
        if item.value is None:
            continue
        words = document[item.page - 1].get_text("words")
        inside = sorted(
            (w for w in words if _centre_inside(w[:4], item.bbox)), key=lambda w: w[5:8]
        )
        assert " ".join(w[4] for w in inside) == item.raw_text, item.path


@pytest.mark.parametrize("name", SCANS)
def test_scans_have_no_text_layer(name):
    for page in pymupdf.open(EVAL_DIR / f"{name}.pdf"):
        assert page.get_text().strip() == ""
        assert len(page.get_images()) == 1


@pytest.mark.parametrize("name", [n for n in NAMES if "goods_received_note" not in n])
def test_priced_documents_are_arithmetically_exact(name):
    values = truth(name).value_map()

    def amount(path):
        value = values[f"document.{path}"].value
        return None if value is None else Decimal(value)

    index, subtotal = 0, Decimal(0)
    while f"document.lines[{index}].line_total_excl_tax" in values:
        quantity, price, total = (
            amount(f"lines[{index}].{key}")
            for key in ("quantity", "unit_price", "line_total_excl_tax")
        )
        assert (quantity * price).quantize(CENT) == total
        subtotal += total
        index += 1
    assert amount("totals.total_excl_tax") == subtotal
    tax = amount("totals.total_tax")
    if tax is not None:
        assert subtotal + tax == amount("totals.total_incl_tax")


def test_the_set_covers_the_announced_variations():
    truths = [truth(name) for name in NAMES]
    assert {t.document_type for t in truths} == {
        "invoice",
        "purchase_order",
        "goods_received_note",
    }
    assert max(t.page_count for t in truths) >= 3  # table over pages, blank last page
    absent = {i.path for t in truths for i in t.values if i.value is None}
    assert {"document.due_date", "document.buyer.tax_id", "document.totals.total_tax"} <= absent
    printed = [i.raw_text for t in truths for i in t.values if i.raw_text]
    assert any("décembre" in text or "octobre" in text or "novembre" in text for text in printed)
    assert any("," in text and "." in text for text in printed)  # 1.890,00 or 6,190.00


def _centre_inside(word, bbox, tolerance=0.5):
    cx, cy = (word[0] + word[2]) / 2, (word[1] + word[3]) / 2
    return (
        bbox[0] - tolerance <= cx <= bbox[2] + tolerance
        and bbox[1] - tolerance <= cy <= bbox[3] + tolerance
    )
