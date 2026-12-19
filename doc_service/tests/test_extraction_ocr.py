"""OCR layer with a fake engine: rendering, coordinates, cleanup, errors. No model needed."""

import io

import pymupdf
import pytest
from PIL import Image

from doc_service.app.extraction.errors import ExtractionError
from doc_service.app.extraction.native import read_pdf
from doc_service.app.extraction.ocr import OCR_DPI, OcrWord, apply_ocr
from doc_service.tools.make_samples import SAMPLES_DIR


class FakeEngine:
    name = "fake"

    def __init__(self, lines=None, error=None):
        self.lines = lines or []
        self.error = error
        self.images = []

    def recognize(self, image):
        self.images.append(image)
        if self.error:
            raise self.error
        return self.lines


def scanned_pdf(width=595, height=842, rotation=0) -> bytes:
    """A page fully covered by a white image, as a scanner would produce."""
    buffer = io.BytesIO()
    Image.new("RGB", (400, 400), "white").save(buffer, format="PNG")
    document = pymupdf.open()
    page = document.new_page(width=width, height=height)
    page.insert_image(page.rect, stream=buffer.getvalue(), keep_proportion=False)
    if rotation:
        page.set_rotation(rotation)
    return document.tobytes()


def run(data, engine, **kwargs):
    return apply_ocr(data, read_pdf(data), engine, **kwargs)


def test_words_are_converted_from_pixels_to_points():
    px = OCR_DPI / 72
    engine = FakeEngine([[OcrWord("Facture", (100 * px, 50 * px, 160 * px, 64 * px), 0.98)]])
    page = run(scanned_pdf(), engine).pages[0]

    assert (page.kind, page.text_source, page.text) == ("scanned", "ocr", "Facture")
    word = page.words[0]
    assert word.bbox == pytest.approx((100, 50, 160, 64), abs=0.05)
    assert word.confidence == 0.98
    image = engine.images[0]
    assert image.shape == (round(842 * px), round(595 * px), 3)


def test_rotated_scan_is_read_as_displayed():
    engine = FakeEngine([[OcrWord("Total", (10, 10, 50, 20), 0.9)]])
    page = run(scanned_pdf(rotation=90), engine).pages[0]

    height, width, _ = engine.images[0].shape
    assert width > height  # landscape as displayed
    assert (page.width, page.height) == (842, 595)
    x0, y0, x1, y1 = page.words[0].bbox
    assert 0 <= x0 < x1 <= 842 and 0 <= y0 < y1 <= 595


def test_text_is_cleaned_empty_words_dropped_and_lines_sorted():
    engine = FakeEngine(
        [
            [OcrWord("6 190,00", (300, 400, 380, 420), 0.91)],
            [OcrWord("  ", (10, 10, 20, 20), 0.5), OcrWord("​", (30, 10, 40, 20), 0.5)],
            [
                OcrWord("Facture", (100, 100, 200, 130), 0.97),
                OcrWord("n°", (210, 100, 240, 130), 0.9),
            ],
        ]
    )
    page = run(scanned_pdf(), engine).pages[0]

    assert page.text.splitlines() == ["Facture n°", "6 190,00"]
    assert [len(line.words) for line in page.lines] == [2, 1]
    line = page.lines[0]
    assert line.bbox == (
        line.words[0].bbox[0],
        line.words[0].bbox[1],
        line.words[1].bbox[2],
        line.words[1].bbox[3],
    )


def test_boxes_are_clipped_and_scores_clamped():
    engine = FakeEngine([[OcrWord("Bord", (-20, -5, 99999, 30), 1.7)]])
    word = run(scanned_pdf(), engine).pages[0].words[0]

    x0, y0, x1, y1 = word.bbox
    assert (x0, y0, x1) == (0, 0, 595)
    assert word.confidence == 1.0


def test_scan_with_no_text_found_stays_scanned_and_empty():
    page = run(scanned_pdf(), FakeEngine([])).pages[0]

    assert (page.kind, page.text_source, page.lines) == ("scanned", "ocr", [])


def test_engine_failure_is_reported_not_hidden():
    with pytest.raises(ExtractionError) as error:
        run(scanned_pdf(), FakeEngine(error=RuntimeError("model crashed")))
    assert error.value.code == "ocr_failed"


def test_native_document_does_not_call_the_engine():
    data = (SAMPLES_DIR / "invoice_001.pdf").read_bytes()
    content = read_pdf(data)
    engine = FakeEngine([[OcrWord("x", (0, 0, 1, 1), 1.0)]])

    assert apply_ocr(data, content, engine) is content
    assert engine.images == []


def test_only_scanned_pages_are_read_and_only_once():
    document = pymupdf.open()
    document.new_page().insert_text((50, 100), "A native page with enough text to count.")
    document.insert_pdf(pymupdf.open(stream=scanned_pdf(), filetype="pdf"))
    document.new_page()  # blank
    data = document.tobytes()
    engine = FakeEngine([[OcrWord("Scanned", (10, 10, 90, 30), 0.8)]])

    assert read_pdf(data).needs_ocr
    content = run(data, engine)
    assert not content.needs_ocr
    assert [(p.kind, p.text_source) for p in content.pages] == [
        ("native", "native_text"),
        ("scanned", "ocr"),
        ("blank", "native_text"),
    ]
    assert content.pages[0].text == "A native page with enough text to count."
    assert len(engine.images) == 1

    apply_ocr(data, content, engine)
    assert len(engine.images) == 1


def test_content_from_another_pdf_is_refused():
    content = read_pdf(scanned_pdf())
    other = (SAMPLES_DIR / "invoice_002.pdf").read_bytes()
    with pytest.raises(ValueError, match="not read from this PDF"):
        apply_ocr(other, content, FakeEngine())
