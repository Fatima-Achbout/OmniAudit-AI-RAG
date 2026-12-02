"""The published examples are what the other engineers code against: valid and exact."""

from decimal import ROUND_HALF_UP, Decimal

import pytest

from doc_service.app.schemas import ExtractionResult
from doc_service.tests.helpers import EXAMPLE_FILES, EXAMPLES_DIR, load_example

CENT = Decimal("0.01")
CLEAN_PRICED = ("invoice.json", "purchase_order.json")


def parsed(name):
    return ExtractionResult.model_validate(load_example(name))


def test_every_example_file_is_listed():
    assert sorted(p.name for p in EXAMPLES_DIR.glob("*.json")) == sorted(EXAMPLE_FILES)


@pytest.mark.parametrize("name", EXAMPLE_FILES)
def test_example_is_valid_and_canonical(name):
    """Loading then dumping gives back the file exactly (no silent coercion)."""
    assert parsed(name).model_dump(mode="json") == load_example(name)


@pytest.mark.parametrize("name", CLEAN_PRICED)
def test_clean_examples_are_arithmetically_exact(name):
    document = parsed(name).document
    excl = Decimal("0")
    tax = Decimal("0")
    for line in document.lines:
        line_total = line.line_total_excl_tax.value
        assert line.quantity.value * line.unit_price.value == line_total
        excl += line_total
        tax += line_total * line.tax_rate_percent.value / 100

    totals = document.totals
    assert totals.total_excl_tax.value == excl
    assert totals.total_tax.value == tax.quantize(CENT, rounding=ROUND_HALF_UP)
    assert totals.total_incl_tax.value == totals.total_excl_tax.value + totals.total_tax.value


@pytest.mark.parametrize("name", CLEAN_PRICED + ("goods_received_note.json",))
def test_clean_examples_have_only_ok_fields_and_no_issues(name):
    data = load_example(name)
    assert data["issues"] == []
    assert all(status == "ok" for status in _statuses(data["document"]))


def test_the_three_clean_documents_form_one_matching_case():
    invoice = parsed("invoice.json").document
    order = parsed("purchase_order.json").document
    receipt = parsed("goods_received_note.json").document

    assert invoice.po_reference.value == order.po_number.value == receipt.po_reference.value
    assert (
        invoice.supplier.tax_id.value
        == order.supplier.tax_id.value
        == receipt.supplier.tax_id.value
    )
    assert invoice.currency.value == order.currency.value
    for inv_line, po_line, grn_line in zip(invoice.lines, order.lines, receipt.lines, strict=True):
        assert inv_line.reference.value == po_line.reference.value == grn_line.reference.value
        assert inv_line.unit_price.value == po_line.unit_price.value
        assert inv_line.quantity.value == po_line.quantity.value == grn_line.quantity_received.value
    assert order.po_date.value <= receipt.receipt_date.value <= order.expected_delivery_date.value
    assert receipt.receipt_date.value <= invoice.invoice_date.value < invoice.due_date.value


def test_scanned_example_shows_each_non_ok_status_with_an_issue():
    data = load_example("invoice_scanned_with_issues.json")
    statuses = set(_statuses(data["document"]))

    assert {"ok", "uncertain", "missing", "invalid"} <= statuses
    assert all(page["text_source"] == "ocr" for page in data["pages"])
    for issue in data["issues"]:
        assert _resolve(data, issue["field_path"])["status"] != "ok"


def _statuses(node):
    if isinstance(node, dict):
        if "status" in node and "confidence" in node:
            yield node["status"]
        else:
            for value in node.values():
                yield from _statuses(value)
    elif isinstance(node, list):
        for item in node:
            yield from _statuses(item)


def _resolve(data, path):
    """Follow a path such as 'document.lines[1].quantity'."""
    node = data
    for part in path.split("."):
        name, _, index = part.partition("[")
        node = node[name]
        if index:
            node = node[int(index.rstrip("]"))]
    return node
