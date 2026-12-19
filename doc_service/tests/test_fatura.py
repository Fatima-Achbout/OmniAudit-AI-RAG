"""FATURA external check: the rules fixed before the run (no FATURA file needed)."""

import json

import pymupdf
import pytest

from doc_service.tools import fatura
from doc_service.tools.evaluate_fatura import outcome
from doc_service.tools.fatura import (
    check_files,
    image_to_pdf,
    iso_date,
    same_value,
    sample,
    sha256,
    truth_from_annotation,
)


def _annotation(**texts: str) -> dict:
    annotation = {"TABLE": [[{"bbox": [[0, 0], [1, 1]]}]], "INVOICE_INFO": []}
    for key, text in texts.items():
        annotation[key.replace("GST_", "GST(") + (")" if key.startswith("GST_") else "")] = {
            "bbox": [[0, 0], [1, 1]],
            "text": text,
        }
    return annotation


FULL = _annotation(
    NUMBER="INVOICE # INV/30-14/832",
    DATE="Invoice Date: 23-Jan-2002",
    DUE_DATE="Due Date : 06-Dec-2018",
    PO_NUMBER="PO Number :35",
    SELLER_NAME="Richardson-Davis",
    BUYER="Buyer :Alexander Williams\n6479 Smith Causeway\nEast Cameron, AS 38212 US",
    SUB_TOTAL="SUB_TOTAL : 826.86  EUR",
    TAX="TAX:VAT (3.23%):  26.72 EUR",
    TOTAL="TOTAL : 828.69 EUR",
)


def test_reads_every_annotated_field() -> None:
    truth = truth_from_annotation(FULL)
    assert truth.expected == {
        "document.invoice_number": "INV/30-14/832",
        "document.invoice_date": "2002-01-23",
        "document.due_date": "2018-12-06",
        "document.po_reference": "35",
        "document.supplier.name": "Richardson-Davis",
        "document.buyer.name": "Alexander Williams",
        "document.totals.total_excl_tax": "826.86",
        "document.totals.total_tax": "26.72",
        "document.totals.total_incl_tax": "828.69",
        "document.currency": "EUR",
    }
    assert truth.excluded == {}


@pytest.mark.parametrize(
    ("text", "number"),
    [("INVOICE ID 5Y3M7d-590", "5Y3M7d-590"), ("Invoice number 2970-559", "2970-559")],
)
def test_invoice_number_labels(text: str, number: str) -> None:
    truth = truth_from_annotation(_annotation(NUMBER=text))
    assert truth.expected == {"document.invoice_number": number}


def test_bill_to_block_gives_its_second_line() -> None:
    truth = truth_from_annotation(_annotation(BILL_TO="BILL_TO:\nSarah Ross\n073 Ayers Street"))
    assert truth.expected == {"document.buyer.name": "Sarah Ross"}


def test_two_buyer_blocks_are_not_scored() -> None:
    truth = truth_from_annotation(
        _annotation(BUYER="Bill to:Jessica Acevedo\nx", BILL_TO="BILL_TO:\nJoseph Wagner\ny")
    )
    assert truth.expected == {}
    assert "document.buyer.name" in truth.excluded


def test_balance_due_is_not_a_total() -> None:
    truth = truth_from_annotation(_annotation(TOTAL="BALANCE DUE : 677.33 USD"))
    assert "document.totals.total_incl_tax" not in truth.expected
    assert truth.excluded["document.totals.total_incl_tax"].startswith("labelled BALANCE DUE")
    assert truth.expected["document.currency"] == "USD"


def test_subtotal_before_a_discount_is_not_scored() -> None:
    truth = truth_from_annotation(
        _annotation(SUB_TOTAL="SUB_TOTAL : 725.30  EUR", DISCOUNT="DISCOUNT(1.85%): (-)  13.42")
    )
    assert "document.totals.total_excl_tax" not in truth.expected
    assert "document.totals.total_excl_tax" in truth.excluded


def test_vat_next_to_gst_lines_is_not_scored() -> None:
    truth = truth_from_annotation(_annotation(TAX="TAX:VAT (3.00%):  14.52 $", GST_18="GST 9.00"))
    assert "document.totals.total_tax" not in truth.expected
    assert "document.totals.total_tax" in truth.excluded


def test_currency_only_when_one_iso_code_is_printed() -> None:
    dollar = truth_from_annotation(_annotation(TOTAL="TOTAL : 653.95 $"))
    assert dollar.expected == {"document.totals.total_incl_tax": "653.95"}
    assert "document.currency" in dollar.excluded
    mixed = truth_from_annotation(
        _annotation(TOTAL="TOTAL : 10.00 EUR", SUB_TOTAL="SUB_TOTAL : 9.00 USD")
    )
    assert "document.currency" in mixed.excluded
    bare = truth_from_annotation(_annotation(TOTAL="TOTAL : 10.00"))
    assert "document.currency" in bare.excluded


def test_currency_not_scored_when_the_lines_print_another_one() -> None:
    lines = _annotation(TOTAL="TOTAL : 643.17 EUR", OTHER="Method war. 2.00 $40.53 $81.06")
    truth = truth_from_annotation(lines)
    assert truth.excluded["document.currency"] == "another currency printed elsewhere ($)"
    same = _annotation(TOTAL="TOTAL : 643.17 EUR", OTHER="SUB_TOTAL : 624.18 EUR")
    assert truth_from_annotation(same).expected["document.currency"] == "EUR"


def test_unread_annotation_is_excluded_not_guessed() -> None:
    truth = truth_from_annotation(_annotation(DATE="Date: 2008/03/20", PO_NUMBER="PO Number :"))
    assert truth.expected == {}
    assert set(truth.excluded) == {"document.invoice_date", "document.po_reference"}


def test_unread_buyer_block_excludes_the_other_one() -> None:
    truth = truth_from_annotation(_annotation(BUYER="Client\nx", BILL_TO="BILL_TO:\nSarah Ross"))
    assert "document.buyer.name" not in truth.expected
    assert "document.buyer.name" in truth.excluded


def test_empty_classes_are_ignored() -> None:
    annotation = {"TITLE": {"bbox": [[0, 0], [1, 1]]}, "NUMBER": [], "DATE": {"text": "  "}}
    assert truth_from_annotation(annotation) == fatura.Truth({}, {})


def test_iso_date() -> None:
    assert iso_date("06", "Dec", "2018") == "2018-12-06"
    assert iso_date("06", "Dez", "2018") is None


def test_same_value() -> None:
    assert same_value("document.totals.total_tax", "14.8", "14.80")
    assert not same_value("document.totals.total_tax", "14.8", "14.08")
    assert not same_value("document.totals.total_tax", "14.8", "abc")
    assert not same_value("document.totals.total_tax", "14.8", None)
    assert same_value("document.buyer.name", "Sarah  Ross", "Sarah Ross")
    assert not same_value("document.buyer.name", "Sarah Ross", "sarah ross")
    assert not same_value("document.invoice_number", "0160-748", "160-748")


@pytest.mark.parametrize(
    ("value", "status", "expected"),
    [
        ("10.00", "ok", "correct"),
        ("10.00", "uncertain", "correct_flagged"),
        ("11.00", "ok", "wrong_silent"),
        ("11.00", "uncertain", "wrong_flagged"),
        (None, "invalid", "invalid"),
        (None, "missing", "missed"),
        (None, None, "missed"),
    ],
)
def test_outcome(value: str | None, status: str | None, expected: str) -> None:
    assert outcome("document.totals.total_incl_tax", "10", value, status) == expected


def test_sample_is_fixed_and_balanced() -> None:
    pairs = sample()
    assert pairs == sample()
    assert len(pairs) == len(set(pairs)) == 100
    for template in fatura.TEMPLATES:
        instances = [i for t, i in pairs if t == template]
        assert len(instances) == fatura.PER_TEMPLATE
        assert all(0 <= i < fatura.INSTANCES for i in instances)


def test_image_becomes_one_image_only_page() -> None:
    pixmap = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, 595, 841), False)
    pixmap.clear_with(255)
    pdf = image_to_pdf(pixmap.tobytes("jpeg"))
    with pymupdf.open(stream=pdf, filetype="pdf") as document:
        assert document.page_count == 1
        page = document[0]
        assert (page.rect.width, page.rect.height) == (595, 841)
        assert page.get_text().strip() == ""
        assert len(page.get_images()) == 1


def test_check_files_reports_changed_and_missing(tmp_path) -> None:
    (tmp_path / "a.jpg").write_bytes(b"image")
    (tmp_path / "a.json").write_bytes(b"{}")
    manifest = {
        "documents": [
            {
                "document_id": "FATURA-T01-I000",
                "image": "a.jpg",
                "image_sha256": sha256(tmp_path / "a.jpg"),
                "annotation": "a.json",
                "annotation_sha256": "0" * 64,
            },
            {
                "document_id": "FATURA-T01-I001",
                "image": "b.jpg",
                "image_sha256": "0" * 64,
                "annotation": "a.json",
                "annotation_sha256": sha256(tmp_path / "a.json"),
            },
        ]
    }
    assert check_files(manifest, tmp_path) == [
        "FATURA-T01-I000: a.json",
        "FATURA-T01-I001: b.jpg",
    ]


def test_frozen_manifest_matches_the_rules() -> None:
    manifest = json.loads(fatura.MANIFEST.read_text(encoding="utf-8"))
    assert manifest["source"] == fatura.SOURCE
    assert manifest["sample"] == {"templates": 50, "per_template": 2, "seed": fatura.SEED}
    documents = manifest["documents"]
    assert [(d["template"], d["instance"]) for d in documents] == sample()
    for doc in documents:
        assert doc["document_id"] == fatura.document_id(doc["template"], doc["instance"])
        stem = fatura.file_stem(doc["template"], doc["instance"])
        assert doc["image"] == f"images/{stem}.jpg"
        assert doc["annotation"] == f"Annotations/Original_Format/{stem}.json"
        assert len(doc["image_sha256"]) == len(doc["annotation_sha256"]) == 64
        assert not set(doc["expected"]) & set(doc["excluded"])
