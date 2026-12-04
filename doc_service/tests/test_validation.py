"""Typed fields, statuses, consistency checks and issues (``build_result``)."""

from datetime import date
from decimal import Decimal

import pytest

from doc_service.app.classification.classifier import Classification
from doc_service.app.extraction.models import DocumentContent, PageContent
from doc_service.app.fields.models import FieldCandidate, FieldExtraction, Note, field_types
from doc_service.app.validation.build import build_result
from doc_service.app.validation.checks import tax_amounts
from doc_service.app.validation.rules import REQUIRED, describe, generic_path, is_required

BOX = (100.0, 100.0, 150.0, 112.0)

CLEAN_INVOICE = {
    "invoice_number": "F-1",
    "invoice_date": "20/11/2026",
    "due_date": "04/01/2027",
    "po_reference": "PO-1",
    "supplier.name": "Atlas SARL",
    "supplier.tax_id": "001234567000089",
    "supplier.address": "12 rue des Orangers, Tanger",
    "buyer.name": "OmniDemo SA",
    "buyer.tax_id": "002345678000012",
    "buyer.address": "45 avenue Mohammed V, Tétouan",
    "currency": "MAD",
    "lines[0].reference": "A-1",
    "lines[0].description": "Ramette papier",
    "lines[0].quantity": "50",
    "lines[0].unit": "ramette",
    "lines[0].unit_price": "45,00",
    "lines[0].tax_rate_percent": "20 %",
    "lines[0].line_total_excl_tax": "2 250,00",
    "lines[1].reference": "B-2",
    "lines[1].description": "Cartouche",
    "lines[1].quantity": "10",
    "lines[1].unit": "unité",
    "lines[1].unit_price": "320,00",
    "lines[1].tax_rate_percent": "10 %",
    "lines[1].line_total_excl_tax": "3 200,00",
    "totals.total_excl_tax": "5 450,00",
    "totals.total_tax": "770,00",
    "totals.total_incl_tax": "6 220,00",
}


def build(
    printed,
    *,
    kind="invoice",
    line_count=2,
    source="native_text",
    confidence=1.0,
    confidences=None,
    methods=None,
    type_confidence=0.95,
    notes=(),
):
    """Result for fields given as {path below 'document.': printed text}."""
    confidences = confidences or {}
    methods = methods or {}
    scanned = source == "ocr"
    page = PageContent(
        number=1,
        width=595,
        height=842,
        kind="scanned" if scanned else "blank",
        text_source=source,
        lines=[],
        image_coverage=1.0 if scanned else 0.0,
    )
    fields = {
        f"document.{path}": FieldCandidate(
            raw_text=text,
            page=1,
            bbox=BOX,
            source=source,
            confidence=confidences.get(path, confidence),
            method=methods.get(path, "label_right"),
        )
        for path, text in printed.items()
    }
    extraction = FieldExtraction(
        document_type=kind, fields=fields, line_count=line_count, notes=list(notes)
    )
    classification = Classification(
        document_type=kind, confidence=type_confidence, reason="test", title=None, labels=[]
    )
    return build_result("DOC-1", DocumentContent(pages=[page]), classification, extraction)


def field(result, path):
    node = result.document
    for part in path.split("."):
        name, _, index = part.partition("[")
        node = getattr(node, name)
        if index:
            node = node[int(index.rstrip("]"))]
    return node


def codes(result):
    return [(issue.code, issue.field_path) for issue in result.issues]


def changed(changes):
    """CLEAN_INVOICE with some paths replaced (text) or removed (None)."""
    printed = dict(CLEAN_INVOICE)
    for path, text in changes.items():
        if text is None:
            printed.pop(path)
        else:
            printed[path] = text
    return printed


# ------------------------------------------------------------------ typed values and statuses


def test_clean_invoice_is_all_ok_typed_and_anchored():
    result = build(CLEAN_INVOICE)

    assert result.issues == []
    document = result.document
    assert document.invoice_date.value == date(2026, 11, 20)
    assert document.due_date.value == date(2027, 1, 4)
    assert document.currency.value == "MAD"
    assert document.buyer.address.value == "45 avenue Mohammed V, Tétouan"
    assert [line.line_number for line in document.lines] == [1, 2]
    assert document.lines[0].unit_price.value == Decimal("45.00")
    assert document.lines[1].tax_rate_percent.value == Decimal("10.00")
    assert document.totals.total_incl_tax.value == Decimal("6220.00")
    quantity = document.lines[0].quantity
    assert (quantity.status, quantity.raw_text, quantity.confidence) == ("ok", "50", 1.0)
    evidence = quantity.evidence
    assert (evidence.document_id, evidence.page, evidence.bbox, evidence.source) == (
        "DOC-1",
        1,
        BOX,
        "native_text",
    )
    assert result.pages[0].model_dump() == {
        "number": 1,
        "width": 595,
        "height": 842,
        "text_source": "native_text",
    }
    assert (result.document_type, result.type_confidence) == ("invoice", 0.95)


def test_absent_fields_are_missing_never_zero():
    result = build(changed({"due_date": None, "buyer.tax_id": None, "lines[1].unit": None}))

    for path in ("due_date", "buyer.tax_id", "lines[1].unit"):
        missing = field(result, path)
        assert (missing.status, missing.value, missing.raw_text, missing.evidence) == (
            "missing",
            None,
            None,
            None,
        )
        assert missing.confidence == 0.0
    severities = {issue.field_path: issue.severity for issue in result.issues}
    assert severities == {
        "document.due_date": "warning",  # required
        "document.buyer.tax_id": "info",
        "document.lines[1].unit": "info",
    }
    assert result.issues[0].message == "Due date not found on the document."


@pytest.mark.parametrize(
    ("path", "text", "code"),
    [
        ("totals.total_incl_tax", "7 42B,00", "unparsable_amount"),
        ("lines[0].quantity", "cinquante", "unparsable_amount"),
        ("invoice_date", "31/02/2026", "unparsable_date"),
        ("currency", "XYZ", "unknown_currency"),
    ],
)
def test_unreadable_text_is_invalid_and_kept(path, text, code):
    result = build(changed({path: text}))

    invalid = field(result, path)
    assert (invalid.status, invalid.value, invalid.raw_text) == ("invalid", None, text)
    assert invalid.evidence.bbox == BOX
    (issue,) = [i for i in result.issues if i.field_path == f"document.{path}"]
    assert (issue.code, issue.severity) == (code, "error")
    assert f"'{text}'" in issue.message


def test_ocr_letters_are_repaired_only_on_ocr_text_and_flagged():
    native = build(changed({"lines[1].quantity": "1O"}))
    assert field(native, "lines[1].quantity").status == "invalid"

    scanned = build(changed({"lines[1].quantity": "1O"}), source="ocr")
    quantity = field(scanned, "lines[1].quantity")
    assert (quantity.status, quantity.value, quantity.raw_text) == ("uncertain", Decimal(10), "1O")
    assert codes(scanned) == [("ocr_correction", "document.lines[1].quantity")]
    assert scanned.issues[0].message == (
        "Line 2 quantity read as '1O' by OCR, interpreted as 10; please check."
    )


def test_ambiguous_values_are_uncertain():
    result = build(changed({"currency": "$", "lines[0].quantity": "1,500"}))

    assert field(result, "currency").status == "uncertain"
    assert field(result, "lines[0].quantity").status == "uncertain"
    assert ("ambiguous_value", "document.currency") in codes(result)
    assert ("ambiguous_value", "document.lines[0].quantity") in codes(result)


@pytest.mark.parametrize(
    ("confidence", "status"), [(0.79, "uncertain"), (0.7951, "ok"), (0.80, "ok"), (0.95, "ok")]
)
def test_confidence_threshold_on_the_reported_value(confidence, status):
    """0.7951 is reported as 0.80, so it is ok: the status agrees with the number shown."""
    result = build(CLEAN_INVOICE, confidences={"invoice_number": confidence})
    number = field(result, "invoice_number")
    assert number.status == status
    assert number.confidence == round(confidence, 2)
    expected = [("low_confidence", "document.invoice_number")] if status == "uncertain" else []
    assert codes(result) == expected


def test_low_confidence_and_interpretation_are_both_reported():
    result = build(
        changed({"lines[1].quantity": "1O"}),
        source="ocr",
        confidences={"lines[1].quantity": 0.62},
    )
    assert codes(result) == [
        ("ocr_correction", "document.lines[1].quantity"),
        ("low_confidence", "document.lines[1].quantity"),
    ]


def test_a_cell_of_a_guessed_column_is_uncertain_one_named_by_content_is_not():
    result = build(
        CLEAN_INVOICE,
        methods={"lines[0].quantity": "table_guessed", "lines[0].unit_price": "table_content"},
    )

    assert field(result, "lines[0].quantity").status == "uncertain"
    assert field(result, "lines[0].unit_price").status == "ok"
    assert codes(result) == [("column_guessed", "document.lines[0].quantity")]


def test_a_value_under_a_guessed_label_is_uncertain():
    result = build(CLEAN_INVOICE, methods={"invoice_date": "label_guessed"})

    assert field(result, "invoice_date").status == "uncertain"
    assert field(result, "invoice_date").value == date(2026, 11, 20)  # value kept as printed
    assert codes(result) == [("label_guessed", "document.invoice_date")]


# ------------------------------------------------------------------ consistency checks


def statuses(result, *paths):
    return [field(result, path).status for path in paths]


LINE_2 = ("lines[1].quantity", "lines[1].unit_price", "lines[1].line_total_excl_tax")


def test_line_total_mismatch_doubts_the_line_without_changing_values():
    result = build(changed({"lines[1].unit_price": "310,00"}))

    assert statuses(result, *LINE_2) == ["uncertain"] * 3
    assert field(result, "lines[1].unit_price").value == Decimal("310.00")
    assert field(result, "lines[0].quantity").status == "ok"
    (issue,) = result.issues
    assert (issue.code, issue.severity, issue.field_path) == (
        "line_total_mismatch",
        "warning",
        "document.lines[1].line_total_excl_tax",
    )
    assert "3100.00" in issue.message and "3200.00" in issue.message


def test_line_total_is_compared_after_rounding_to_the_cent():
    printed = changed(
        {
            "lines[0].quantity": "3",
            "lines[0].unit_price": "0,333",
            "lines[0].line_total_excl_tax": "1,00",
            "totals.total_excl_tax": "3 201,00",
            "totals.total_tax": "320,20",
            "totals.total_incl_tax": "3 521,20",
        }
    )
    assert build(printed).issues == []


def test_subtotal_mismatch_doubts_the_total_only():
    result = build(
        changed({"totals.total_excl_tax": "5 540,00", "totals.total_incl_tax": "6 310,00"})
    )

    assert codes(result) == [("subtotal_mismatch", "document.totals.total_excl_tax")]
    assert field(result, "totals.total_excl_tax").status == "uncertain"
    assert field(result, "lines[0].line_total_excl_tax").status == "ok"


def test_tax_mismatch():
    result = build(changed({"totals.total_tax": "1 090,00", "totals.total_incl_tax": "6 540,00"}))

    assert codes(result) == [("tax_mismatch", "document.totals.total_tax")]
    assert "770.00" in result.issues[0].message


def test_total_mismatch_doubts_the_three_totals():
    result = build(changed({"totals.total_incl_tax": "6 202,00"}))

    assert codes(result) == [("total_mismatch", "document.totals.total_incl_tax")]
    totals = ("totals.total_excl_tax", "totals.total_tax", "totals.total_incl_tax")
    assert statuses(result, *totals) == ["uncertain"] * 3


def test_date_order():
    result = build(changed({"due_date": "01/11/2026"}))

    assert codes(result) == [("date_order", "document.due_date")]
    assert result.issues[0].message == "Due date 2026-11-01 is before invoice date 2026-11-20."
    assert statuses(result, "invoice_date", "due_date") == ["uncertain", "uncertain"]


def test_same_day_due_date_is_consistent():
    assert build(changed({"due_date": "20/11/2026"})).issues == []


def test_purchase_order_date_order():
    printed = {
        "po_number": "PO-1",
        "po_date": "10/11/2026",
        "expected_delivery_date": "01/11/2026",
    }
    result = build(printed, kind="purchase_order", line_count=0)
    assert ("date_order", "document.expected_delivery_date") in codes(result)


def test_checks_are_skipped_when_an_input_is_not_readable():
    """An invalid line total does not trigger the line, subtotal or tax checks."""
    result = build(changed({"lines[1].line_total_excl_tax": "3 2OO,0O"}))

    assert codes(result) == [("unparsable_amount", "document.lines[1].line_total_excl_tax")]
    assert field(result, "totals.total_excl_tax").status == "ok"


def test_uncertain_values_still_enter_the_checks():
    result = build(changed({"lines[1].quantity": "1O"}), source="ocr")
    assert codes(result) == [("ocr_correction", "document.lines[1].quantity")]

    result = build(changed({"lines[1].quantity": "2O"}), source="ocr")
    assert ("line_total_mismatch", "document.lines[1].line_total_excl_tax") in codes(result)


def test_tax_rounding_practices():
    lines = [Decimal("0.03"), Decimal("0.03")]
    rates = [Decimal("20.00"), Decimal("20.00")]
    # 0.006 + 0.006: 0.01 rounded once for the document or the rate, 0.02 line by line
    assert tax_amounts(lines, rates) == [Decimal("0.01"), Decimal("0.01"), Decimal("0.02")]

    per_line = changed(
        {
            "lines[0].unit_price": "0,03",
            "lines[0].quantity": "1",
            "lines[0].line_total_excl_tax": "0,03",
            "lines[1].unit_price": "0,03",
            "lines[1].quantity": "1",
            "lines[1].line_total_excl_tax": "0,03",
            "lines[1].tax_rate_percent": "20 %",
            "totals.total_excl_tax": "0,06",
            "totals.total_tax": "0,02",
            "totals.total_incl_tax": "0,08",
        }
    )
    assert build(per_line).issues == []
    per_line["totals.total_tax"] = "0,03"
    per_line["totals.total_incl_tax"] = "0,09"
    assert codes(build(per_line)) == [("tax_mismatch", "document.totals.total_tax")]


def test_goods_received_note_has_no_price_checks():
    printed = {
        "grn_number": "BR-1",
        "receipt_date": "14/11/2026",
        "po_reference": "PO-1",
        "supplier.name": "Atlas SARL",
        "lines[0].description": "Ramette",
        "lines[0].quantity_received": "50",
    }
    result = build(printed, kind="goods_received_note", line_count=1)
    assert result.document.lines[0].quantity_received.value == Decimal(50)
    assert {issue.severity for issue in result.issues} == {"info"}  # optional fields only


# ------------------------------------------------------------------ document-level issues


def test_no_lines():
    printed = {path: text for path, text in CLEAN_INVOICE.items() if "lines" not in path}
    note = Note(field_path="document.lines", message="No table header row found.")
    result = build(printed, line_count=0, notes=[note])

    assert result.document.lines == []
    assert codes(result) == [
        ("no_lines", "document.lines"),
        ("extraction_note", "document.lines"),
    ]
    assert result.issues[1].message == "No table header row found."


def test_low_type_confidence():
    result = build(CLEAN_INVOICE, type_confidence=0.6)
    assert codes(result) == [("low_type_confidence", None)]


@pytest.mark.parametrize("kind", ["unknown", "contract"])
def test_non_financial_documents_have_no_fields(kind):
    note = Note(field_path=None, message=f"No fields are extracted for a {kind} document.")
    result = build({}, kind=kind, line_count=0, type_confidence=0.0, notes=[note])

    assert result.document is None
    expected = [("extraction_note", None)]
    if kind == "unknown":
        expected.insert(0, ("unknown_document_type", None))
    assert codes(result) == expected


# ------------------------------------------------------------------ rules


@pytest.mark.parametrize("kind", sorted(REQUIRED))
def test_required_paths_exist_in_the_contract(kind):
    paths = {generic_path(path) for path in field_types(kind, 1)}
    assert REQUIRED[kind] <= paths


def test_required_and_names():
    assert is_required("invoice", "document.lines[7].unit_price")
    assert not is_required("invoice", "document.lines[7].unit")
    assert not is_required("contract", "document.invoice_number")
    assert describe("document.lines[1].quantity") == "Line 2 quantity"
    assert describe("document.buyer.tax_id") == "Buyer tax identifier"
    assert describe("document.totals.total_incl_tax") == "Total including tax"
    assert describe("document.due_date") == "Due date"
