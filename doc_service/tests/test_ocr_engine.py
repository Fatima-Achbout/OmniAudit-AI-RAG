"""RapidOCR adapter and the reading entry point.

The unit tests need no model. Tests marked ``integration`` run the real engine on the scanned
samples (a few seconds each): ``python -m pytest -m integration``.
"""

import pytest

from doc_service.app.evaluation.ground_truth import GroundTruth
from doc_service.app.evaluation.text_recall import raw_text_recall
from doc_service.app.extraction.document import read_document
from doc_service.app.extraction.engines import _line_words, split_line
from doc_service.app.extraction.ocr import OcrWord
from doc_service.tools.make_samples import SAMPLES_DIR


def load(name):
    data = (SAMPLES_DIR / f"{name}.pdf").read_bytes()
    truth = GroundTruth.model_validate_json(
        (SAMPLES_DIR / f"{name}.truth.json").read_text(encoding="utf-8")
    )
    return data, truth


# --------------------------------------------------------------------------- unit


def test_engine_word_boxes_are_used_when_present():
    quad = [[10, 5], [40, 5], [40, 20], [10, 20]]
    words = (("Total", 0.99, quad), ("TTC", 0.97, [[45, 6], [60, 6], [60, 19], [45, 19]]))

    assert _line_words("Total TTC", (10, 5, 60, 20), 0.98, words) == [
        OcrWord("Total", (10.0, 5.0, 40.0, 20.0), 0.99),
        OcrWord("TTC", (45.0, 6.0, 60.0, 19.0), 0.97),
    ]


@pytest.mark.parametrize("words", [None, (), (("Total", 0.9, None), ("TTC", 0.9, None))])
def test_line_box_is_split_when_word_boxes_are_missing(words):
    assert _line_words("Total TTC", (0, 0, 90, 10), 0.8, words) == split_line(
        "Total TTC", (0, 0, 90, 10), 0.8
    )


def test_split_line_follows_character_positions():
    words = split_line("ab  cdef", (100, 0, 180, 10), 0.7)

    # 8 characters over 80 px: 10 px each; the double space is kept as a gap.
    assert words == [
        OcrWord("ab", (100.0, 0, 120.0, 10), 0.7),
        OcrWord("cdef", (140.0, 0, 180.0, 10), 0.7),
    ]
    assert split_line("   ", (0, 0, 10, 10), 0.5) == []


class CountingEngine:
    name = "counting"

    def __init__(self):
        self.calls = 0

    def recognize(self, image):
        self.calls += 1
        return [[OcrWord("Facture", (10, 10, 100, 40), 0.95)]]


def test_native_pdf_never_loads_an_engine(monkeypatch):
    def fail():
        raise AssertionError("the OCR engine must not be loaded for a native PDF")

    monkeypatch.setattr("doc_service.app.extraction.engines.default_engine", fail)
    data, _ = load("invoice_001")

    assert read_document(data).pages[0].text_source == "native_text"


def test_scanned_pdf_uses_the_given_engine():
    data, _ = load("goods_received_note_001_scan")
    engine = CountingEngine()
    content = read_document(data, engine=engine)

    assert engine.calls == 1
    assert (content.pages[0].text_source, content.pages[0].text) == ("ocr", "Facture")


# --------------------------------------------------------------------------- integration

# Result recorded when the engine was chosen (docs/decisions/ocr_engine.md). This guards
# against regressions after an upgrade; it is not a quality target for real documents. Since
# scans are straightened before OCR (app/extraction/deskew.py), the two VAT rates of
# invoice_001_scan are no longer misplaced.
BASELINE = {
    "invoice_001_scan": {
        "missed": ["document.supplier.tax_id", "document.buyer.tax_id"],
        "misplaced": [],
    },
    "goods_received_note_001_scan": {
        "missed": ["document.supplier.tax_id"],
        "misplaced": [],
    },
}


@pytest.mark.integration
@pytest.mark.parametrize("name", sorted(BASELINE))
def test_real_engine_on_scanned_samples(name):
    data, truth = load(name)
    content = read_document(data)
    result = raw_text_recall(content, truth)

    assert [page.text_source for page in content.pages] == ["ocr"] * truth.page_count
    assert {"missed": result.missed, "misplaced": result.misplaced} == BASELINE[name]
    assert all(0 <= word.confidence <= 1 for page in content.pages for word in page.words)
