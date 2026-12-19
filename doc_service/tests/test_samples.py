"""The sample PDFs and their ground truth must be exact: every later step is measured on them."""

import json
import typing
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import pymupdf
import pytest

from doc_service.app.evaluation.ground_truth import GroundTruth
from doc_service.app.schemas import GoodsReceivedNote, Invoice, PurchaseOrder
from doc_service.app.schemas.field import ExtractedField
from doc_service.tools.make_samples import SAMPLES_DIR, SCANS, build_samples, truth_json

NATIVE = ("invoice_001", "purchase_order_001", "goods_received_note_001", "invoice_002")
ALL = NATIVE + tuple(SCANS)
MODELS = {
    "invoice": Invoice,
    "purchase_order": PurchaseOrder,
    "goods_received_note": GoodsReceivedNote,
}
CENT = Decimal("0.01")


@pytest.fixture(scope="module")
def built():
    return {sample.name: sample for sample in build_samples()}


def truth(name: str) -> GroundTruth:
    text = (SAMPLES_DIR / f"{name}.truth.json").read_text(encoding="utf-8")
    return GroundTruth.model_validate_json(text)


def pdf(name: str) -> pymupdf.Document:
    return pymupdf.open(SAMPLES_DIR / f"{name}.pdf")


def test_sample_folder_holds_exactly_the_expected_files():
    files = {path.name for path in Path(SAMPLES_DIR).iterdir()}
    expected = {f"{name}.pdf" for name in ALL} | {f"{name}.truth.json" for name in ALL}
    assert files == expected


@pytest.mark.parametrize("name", ALL)
def test_committed_truth_is_what_the_generator_produces(name, built):
    """Fails if the generator changed without regenerating the samples."""
    committed = (SAMPLES_DIR / f"{name}.truth.json").read_text(encoding="utf-8")
    assert committed == truth_json(built[name].truth), (
        "Run: python -m doc_service.tools.make_samples"
    )
    assert truth(name).file == f"{name}.pdf"


@pytest.mark.parametrize("name", NATIVE)
def test_committed_native_pdf_text_is_what_the_generator_produces(name, built):
    fresh = pymupdf.open(stream=built[name].pdf, filetype="pdf")
    assert [p.get_text() for p in pdf(name)] == [p.get_text() for p in fresh]


@pytest.mark.parametrize("name", ALL)
def test_page_count_matches_the_pdf(name):
    assert truth(name).page_count == pdf(name).page_count


@pytest.mark.parametrize("name", ALL)
def test_truth_lists_every_field_of_the_document(name):
    expected = truth(name)
    lines = {
        item.path.split("]")[0]
        for item in expected.values
        if item.path.startswith("document.lines[")
    }
    paths = _field_paths(MODELS[expected.document_type], "document", len(lines))
    assert [item.path for item in expected.values] != []
    assert {item.path for item in expected.values} == paths


@pytest.mark.parametrize("name", NATIVE)
def test_native_values_are_printed_exactly_inside_their_box(name):
    expected = truth(name)
    document = pdf(name)
    assert expected.text_source == "native_text"
    for item in expected.values:
        if item.value is None:
            continue
        words = document[item.page - 1].get_text("words")
        found = [w for w in words if _center_inside(w[:4], item.bbox, tolerance=0.5)]
        found.sort(key=lambda w: (w[5], w[6], w[7]))
        assert " ".join(w[4] for w in found) == item.raw_text, item.path
        assert _close(_union(found), item.bbox, 0.05), item.path


@pytest.mark.parametrize("name", list(SCANS))
def test_scans_are_images_without_text_layer(name):
    for page in pdf(name):
        assert page.get_text().strip() == ""
        images = page.get_images(full=True)
        assert len(images) == 1
        assert _close(tuple(page.get_image_rects(images[0][0])[0]), tuple(page.rect), 0.01)


@pytest.mark.parametrize("name", list(SCANS))
def test_scan_truth_is_the_native_truth_moved_by_the_rotation(name):
    scanned = truth(name)
    native = truth(SCANS[name][0])
    assert scanned.text_source == "ocr"
    assert scanned.document_id == native.document_id + "-SCAN"
    assert scanned.bbox_tolerance > 0
    assert len(scanned.values) == len(native.values)
    width, height = pdf(name)[0].rect.br
    for moved, original in zip(scanned.values, native.values, strict=True):
        assert (moved.path, moved.value, moved.raw_text, moved.page) == (
            original.path,
            original.value,
            original.raw_text,
            original.page,
        )
        if moved.bbox is not None:
            x0, y0, x1, y1 = moved.bbox
            assert 0 <= x0 <= x1 <= width and 0 <= y0 <= y1 <= height
            assert _close(moved.bbox, original.bbox, 8.0)


@pytest.mark.parametrize("name", ["invoice_001", "purchase_order_001", "invoice_002"])
def test_priced_documents_are_arithmetically_exact(name):
    values = {item.path: item.value for item in truth(name).values}
    count = len({p.split("]")[0] for p in values if p.startswith("document.lines[")})
    excl = tax = Decimal("0")
    for i in range(count):
        line = f"document.lines[{i}]"
        quantity = Decimal(values[f"{line}.quantity"])
        total = Decimal(values[f"{line}.line_total_excl_tax"])
        assert (quantity * Decimal(values[f"{line}.unit_price"])).quantize(CENT) == total
        excl += total
        tax += total * Decimal(values[f"{line}.tax_rate_percent"]) / 100
    assert Decimal(values["document.totals.total_excl_tax"]) == excl
    assert Decimal(values["document.totals.total_tax"]) == tax.quantize(CENT, ROUND_HALF_UP)
    assert Decimal(values["document.totals.total_incl_tax"]) == excl + tax.quantize(
        CENT, ROUND_HALF_UP
    )


def test_second_invoice_covers_the_harder_cases():
    expected = truth("invoice_002")
    values = expected.value_map()
    assert expected.page_count == 2
    assert {item.page for item in expected.values if item.path.startswith("document.lines")} == {
        1,
        2,
    }
    assert values["document.totals.total_incl_tax"].page == 2
    assert values["document.buyer.tax_id"].value is None
    assert values["document.invoice_date"].raw_text == "5 décembre 2026"
    assert {values[f"document.lines[{i}].tax_rate_percent"].value for i in range(26)} == {
        "10.00",
        "20.00",
    }
    assert any("." in values[f"document.lines[{i}].quantity"].value for i in range(26))


def test_truth_json_is_stable_and_readable():
    text = (SAMPLES_DIR / "invoice_001.truth.json").read_text(encoding="utf-8")
    assert "Tétouan" in text
    assert json.loads(text)["values"][0]["path"].startswith("document.")


# --------------------------------------------------------------------------- helpers


def _field_paths(model, prefix: str, line_count: int) -> set[str]:
    """Every ExtractedField path of a document model, lines expanded to ``line_count``."""
    paths = set()
    for name, info in model.model_fields.items():
        annotation = info.annotation
        if isinstance(annotation, type) and issubclass(annotation, ExtractedField):
            paths.add(f"{prefix}.{name}")
        elif typing.get_origin(annotation) is list:
            (item_model,) = typing.get_args(annotation)
            for index in range(line_count):
                paths |= _field_paths(item_model, f"{prefix}.{name}[{index}]", line_count)
        elif isinstance(annotation, type) and hasattr(annotation, "model_fields"):
            paths |= _field_paths(annotation, f"{prefix}.{name}", line_count)
    return paths


def _center_inside(box, bbox, tolerance: float) -> bool:
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    x0, y0, x1, y1 = bbox
    return x0 - tolerance <= cx <= x1 + tolerance and y0 - tolerance <= cy <= y1 + tolerance


def _union(words):
    return (
        min(w[0] for w in words),
        min(w[1] for w in words),
        max(w[2] for w in words),
        max(w[3] for w in words),
    )


def _close(a, b, tolerance: float) -> bool:
    return all(abs(x - y) <= tolerance for x, y in zip(a, b, strict=True))
