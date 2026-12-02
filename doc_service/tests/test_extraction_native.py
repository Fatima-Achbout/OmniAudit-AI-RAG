import pymupdf
import pytest

from doc_service.app.evaluation.ground_truth import GroundTruth
from doc_service.app.evaluation.text_recall import raw_text_recall
from doc_service.app.extraction.errors import ExtractionError
from doc_service.app.extraction.native import MAX_PAGES, clean_word, read_pdf
from doc_service.tools.make_samples import SAMPLES_DIR

NATIVE = ("invoice_001", "purchase_order_001", "goods_received_note_001", "invoice_002")
SCANNED = ("invoice_001_scan", "goods_received_note_001_scan")


def sample(name):
    content = read_pdf((SAMPLES_DIR / f"{name}.pdf").read_bytes())
    truth = GroundTruth.model_validate_json(
        (SAMPLES_DIR / f"{name}.truth.json").read_text(encoding="utf-8")
    )
    return content, truth


def make_pdf(build) -> bytes:
    document = pymupdf.open()
    build(document)
    return document.tobytes()


# --------------------------------------------------------------------------- samples


@pytest.mark.parametrize("name", NATIVE)
def test_native_samples_recover_every_printed_value_at_its_place(name):
    content, truth = sample(name)
    result = raw_text_recall(content, truth)

    assert result.missed == []
    assert result.misplaced == []
    assert result.recall == 1.0
    assert all(page.kind == "native" for page in content.pages)
    assert not content.needs_ocr


def test_recall_detects_wrong_text_and_wrong_place():
    content, truth = sample("invoice_001")
    values = list(truth.values)
    present = [i for i, item in enumerate(values) if item.value is not None]
    wrong_text, wrong_place = present[0], present[1]
    values[wrong_text] = values[wrong_text].model_copy(update={"raw_text": "something else"})
    x0, y0, x1, y1 = values[wrong_place].bbox
    values[wrong_place] = values[wrong_place].model_copy(
        update={"bbox": (x0, y0 + 200, x1, y1 + 200)}
    )
    result = raw_text_recall(content, truth.model_copy(update={"values": values}))

    # Shifted 200 pt down, the box covers other words: the text read there is wrong.
    assert result.missed == [values[wrong_text].path, values[wrong_place].path]
    assert result.misplaced == []
    assert result.found == result.total - 2


def test_recall_separates_wrong_box_from_wrong_text():
    content, truth = sample("invoice_001")
    values = list(truth.values)
    index = next(i for i, item in enumerate(values) if item.value is not None)
    x0, y0, x1, y1 = values[index].bbox
    # A box 20 pt too wide still holds only the right words, but no longer matches.
    values[index] = values[index].model_copy(update={"bbox": (x0, y0, x1 + 20, y1)})
    result = raw_text_recall(content, truth.model_copy(update={"values": values}))

    assert result.missed == []
    assert result.misplaced == [values[index].path]
    assert result.text_recall == 1.0
    assert result.recall == (result.total - 1) / result.total


def test_recall_refuses_a_page_count_mismatch():
    content, _ = sample("invoice_001")
    _, truth = sample("invoice_002")
    with pytest.raises(ValueError, match="page count"):
        raw_text_recall(content, truth)


@pytest.mark.parametrize("name", SCANNED)
def test_scanned_samples_are_detected_and_hold_no_text(name):
    content, truth = sample(name)

    assert [page.kind for page in content.pages] == ["scanned"] * truth.page_count
    assert content.needs_ocr
    assert all(page.image_coverage > 0.99 and page.lines == [] for page in content.pages)
    assert raw_text_recall(content, truth).recall == 0.0


def test_page_geometry_and_reading_order():
    content, _ = sample("invoice_002")

    assert content.page_count == 2
    first = content.pages[0]
    assert (first.number, first.width, first.height) == (1, 595.28, 841.89)
    # The large title and the supplier name share the top band; lines are ordered by bottom edge.
    assert set(first.text.splitlines()[:2]) == {"Facture", "Rif Équipements SARL"}
    assert "Date d'émission : 5 décembre 2026" in first.text.splitlines()
    assert "Total TTC" in content.pages[1].text
    for page in content.pages:
        for word in page.words:
            x0, y0, x1, y1 = word.bbox
            assert 0 <= x0 <= x1 <= page.width and 0 <= y0 <= y1 <= page.height


def test_words_of_a_line_share_its_box():
    content, _ = sample("invoice_001")
    for line in content.pages[0].lines:
        x0, y0, x1, y1 = line.bbox
        for word in line.words:
            wx0, wy0, wx1, wy1 = word.bbox
            assert x0 <= wx0 and y0 <= wy0 and wx1 <= x1 and wy1 <= y1


# --------------------------------------------------------------------------- robustness


@pytest.mark.parametrize(
    "data",
    [b"", b"hello", b"\x89PNG\r\n\x1a\n" + b"\x00" * 64, b"%PDF-1.7\n garbage without objects"],
)
def test_unreadable_files_are_refused_with_a_clear_code(data):
    with pytest.raises(ExtractionError) as error:
        read_pdf(data)
    assert error.value.code == "invalid_pdf"


def test_truncated_pdf_is_refused_or_repaired_but_never_crashes():
    data = (SAMPLES_DIR / "invoice_001.pdf").read_bytes()
    try:
        content = read_pdf(data[: len(data) // 2])
    except ExtractionError as error:
        assert error.code == "invalid_pdf"
    else:
        assert content.page_count >= 1


def test_password_protected_pdf_is_refused():
    def build(document):
        document.new_page().insert_text((50, 100), "Secret invoice")

    document = pymupdf.open()
    build(document)
    data = document.tobytes(
        encryption=pymupdf.PDF_ENCRYPT_AES_256, user_pw="user", owner_pw="owner"
    )
    with pytest.raises(ExtractionError) as error:
        read_pdf(data)
    assert error.value.code == "encrypted_pdf"


def test_too_many_pages_is_refused():
    data = make_pdf(lambda d: [d.new_page() for _ in range(3)])
    with pytest.raises(ExtractionError) as error:
        read_pdf(data, max_pages=2)
    assert error.value.code == "too_many_pages"
    assert MAX_PAGES >= 20


def test_blank_page_is_reported_as_blank():
    content = read_pdf(make_pdf(lambda d: d.new_page()))

    assert content.pages[0].kind == "blank"
    assert content.pages[0].text == ""


def test_short_text_page_without_image_stays_native():
    content = read_pdf(make_pdf(lambda d: d.new_page().insert_text((50, 800), "Page 2/2")))

    assert content.pages[0].kind == "native"
    assert content.pages[0].text == "Page 2/2"


def test_rotated_page_boxes_are_in_displayed_coordinates():
    def build(document):
        page = document.new_page(width=595, height=842)
        page.insert_text((50, 100), "Facture rotated sample text", fontsize=12)
        page.set_rotation(90)

    page = read_pdf(make_pdf(build)).pages[0]

    assert (page.width, page.height) == (842, 595)
    assert page.text == "Facture rotated sample text"
    for word in page.words:
        x0, y0, x1, y1 = word.bbox
        assert 0 <= x0 <= x1 <= 842 and 0 <= y0 <= y1 <= 595
    # Text written near the top-left before rotation is shown on the right after 90 degrees.
    assert page.words[0].bbox[0] > 700


def test_ligatures_are_expanded():
    # The base-14 fonts have no ligature glyphs; the bundled Droid Sans Fallback has them.
    def build(document):
        page = document.new_page()
        page.insert_font(fontname="F1", fontbuffer=pymupdf.Font("cjk").buffer)
        page.insert_text((50, 100), "conﬁrmation de la ﬂotte", fontname="F1")

    data = make_pdf(build)
    with pymupdf.open(stream=data, filetype="pdf") as document:
        assert "ﬁ" in document[0].get_text("text")  # the PDF really holds ligatures

    assert read_pdf(data).pages[0].text == "confirmation de la flotte"


@pytest.mark.parametrize(
    ("raw", "clean"),
    [
        ("6 190,00", "6 190,00"),
        ("1 234", "1 234"),
        ("fac­ture", "facture"),
        ("﻿Total​", "Total"),
        ("été", "été"),
        ("\x07", ""),
    ],
)
def test_word_cleanup(raw, clean):
    assert clean_word(raw) == clean
