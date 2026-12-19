"""Straightening of skewed scans before OCR (app/extraction/deskew.py). No OCR model needed."""

import io

import numpy as np
import pymupdf
import pytest
from PIL import Image

from doc_service.app.extraction.deskew import MIN_SKEW, estimate_skew, straighten
from doc_service.app.extraction.native import read_pdf
from doc_service.app.extraction.ocr import OCR_DPI, OcrWord, apply_ocr


def text_like(width=1000, height=1300) -> Image.Image:
    """White page with rows of black "words", like lines of text."""
    pixels = np.full((height, width), 255, dtype=np.uint8)
    for top in range(150, height - 150, 40):
        for left in range(100, width - 150, 90):
            pixels[top : top + 9, left : left + 70] = 0
    return Image.fromarray(pixels).convert("RGB")


def rotated(angle: float) -> np.ndarray:
    """The page rotated counter-clockwise by ``angle`` degrees, as a scanner would."""
    image = text_like().rotate(angle, resample=Image.Resampling.BICUBIC, fillcolor="white")
    return np.asarray(image)


@pytest.mark.parametrize("angle", [-2.5, -1.2, 0.6, 2.0, 3.0])
def test_skew_is_estimated_with_its_sign(angle):
    assert estimate_skew(rotated(angle)) == pytest.approx(angle, abs=0.1)


def test_straight_and_blank_pages_are_left_unchanged():
    straight = straighten(rotated(0.0))
    assert straight.skew == 0.0
    assert straight.to_original((10, 20, 30, 40)) == (10, 20, 30, 40)

    blank = np.full((500, 400, 3), 255, dtype=np.uint8)
    assert estimate_skew(blank) == 0.0


def test_straightened_image_has_no_skew_left():
    straight = straighten(rotated(2.0))

    assert straight.skew == pytest.approx(2.0, abs=0.1)
    assert abs(estimate_skew(straight.image)) < MIN_SKEW


def test_boxes_are_mapped_back_onto_the_page_as_scanned():
    straight = straighten(rotated(2.0))
    height, width = straight.image.shape[:2]
    # Near the centre of rotation, a box keeps its centre and grows a little (its envelope).
    box = (width / 2 - 100, height / 2 - 5, width / 2 + 100, height / 2 + 5)
    x0, y0, x1, y1 = straight.to_original(box)
    assert ((x0 + x1) / 2, (y0 + y1) / 2) == pytest.approx((width / 2, height / 2), abs=0.5)
    assert y1 - y0 > 10 + 200 * np.sin(np.deg2rad(1.5))
    # On the right side, a counter-clockwise skew puts the text higher on the scan.
    right = (width - 200, height / 2 - 5, width - 100, height / 2 + 5)
    assert straight.to_original(right)[1] < right[1]


def scanned_pdf(image: Image.Image) -> bytes:
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    document = pymupdf.open()
    page = document.new_page(width=595, height=842)
    page.insert_image(page.rect, stream=buffer.getvalue(), keep_proportion=False)
    return document.tobytes()


class FakeEngine:
    name = "fake"

    def __init__(self, lines):
        self.lines = lines
        self.images = []

    def recognize(self, image):
        self.images.append(image)
        return self.lines


def test_ocr_reads_the_straightened_page_and_keeps_both_boxes():
    px = OCR_DPI / 72
    centre = (297.5 * px, 421 * px)
    box = (centre[0] - 100 * px, centre[1] - 6 * px, centre[0] + 100 * px, centre[1] + 6 * px)
    engine = FakeEngine([[OcrWord("Total", box, 0.9)]])
    image = text_like().rotate(2.0, resample=Image.Resampling.BICUBIC, fillcolor="white")
    data = scanned_pdf(image)

    word = apply_ocr(data, read_pdf(data), engine).pages[0].words[0]

    assert abs(estimate_skew(engine.images[0])) < 0.2  # the engine saw a straight page
    assert word.layout_bbox == pytest.approx((197.5, 415, 397.5, 427), abs=0.1)
    x0, y0, x1, y1 = word.bbox  # on the page as scanned: same centre, taller envelope
    assert ((x0 + x1) / 2, (y0 + y1) / 2) == pytest.approx((297.5, 421), abs=0.5)
    assert y1 - y0 > 12 + 200 * np.sin(np.deg2rad(1.5))


def test_ocr_of_a_straight_scan_has_no_layout_box():
    engine = FakeEngine([[OcrWord("Total", (10, 10, 50, 20), 0.9)]])
    data = scanned_pdf(text_like())

    word = apply_ocr(data, read_pdf(data), engine).pages[0].words[0]

    assert word.layout_bbox is None
    assert word.layout_box == word.bbox
