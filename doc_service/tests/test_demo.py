"""The end-to-end demo set (``data/demo/``): up to date, extracted exactly, and holding the three
seeded discrepancies it announces to the audit service."""

import json
from datetime import date, timedelta
from decimal import Decimal

import pymupdf
import pytest

from doc_service.app.evaluation.ground_truth import GroundTruth
from doc_service.app.evaluation.value_accuracy import value_accuracy
from doc_service.app.schemas.result import ExtractionResult
from doc_service.tools.make_demo import DEMO_DIR, build

NAMES = ("demo_purchase_order", "demo_goods_received_note", "demo_invoice")


@pytest.fixture(scope="module")
def built():
    return build()


def truth(name: str) -> dict[str, str | None]:
    text = (DEMO_DIR / f"{name}.truth.json").read_text(encoding="utf-8")
    return {v.path: v.value for v in GroundTruth.model_validate_json(text).values}


def result(name: str) -> ExtractionResult:
    text = (DEMO_DIR / f"{name}.result.json").read_text(encoding="utf-8")
    return ExtractionResult.model_validate_json(text)


def test_demo_folder_holds_exactly_the_expected_files():
    expected = {f"{n}{suffix}" for n in NAMES for suffix in (".pdf", ".truth.json", ".result.json")}
    assert {p.name for p in DEMO_DIR.iterdir()} == expected | {"scenario.json"}


def test_committed_demo_is_what_the_generator_produces(built):
    """Fails if the generator or the extraction changed without regenerating the demo."""
    for name, content in built.items():
        path = DEMO_DIR / name
        if name.endswith(".pdf"):
            committed = [page.get_text() for page in pymupdf.open(path)]
            fresh = [page.get_text() for page in pymupdf.open(stream=content, filetype="pdf")]
            assert committed == fresh, name
        else:
            assert path.read_text(encoding="utf-8") == content, (
                f"{name}: run python -m doc_service.tools.make_demo"
            )


@pytest.mark.parametrize("name", NAMES)
def test_every_demo_value_is_extracted_ok(name):
    text = (DEMO_DIR / f"{name}.truth.json").read_text(encoding="utf-8")
    accuracy = value_accuracy(result(name), GroundTruth.model_validate_json(text))

    assert accuracy.errors() == []
    assert accuracy.count("correct_flagged") == 0
    assert result(name).issues == []


def test_the_three_documents_belong_to_one_order_and_one_supplier():
    po, grn, invoice = (truth(n) for n in NAMES)

    assert grn["document.po_reference"] == invoice["document.po_reference"]
    assert invoice["document.po_reference"] == po["document.po_number"]
    names = {t["document.supplier.name"] for t in (po, grn, invoice)}
    assert names == {"Atlas Composants SA"}


def test_the_seeded_discrepancies_are_in_the_documents():
    po, grn, invoice = (truth(n) for n in NAMES)

    # price_variance: ROUL-6204, +5.0 %
    assert invoice["document.lines[0].reference"] == po["document.lines[0].reference"]
    variance = Decimal(invoice["document.lines[0].unit_price"]) / Decimal(
        po["document.lines[0].unit_price"]
    )
    assert round((variance - 1) * 100, 1) == Decimal("5.0")
    # late_delivery: 5 days after the expected date
    late = date.fromisoformat(grn["document.receipt_date"]) - date.fromisoformat(
        po["document.expected_delivery_date"]
    )
    assert late == timedelta(days=5)
    # quantity_over_po: JOINT-T40, 110 invoiced, 100 ordered and received
    assert invoice["document.lines[1].reference"] == "JOINT-T40"
    assert (
        invoice["document.lines[1].quantity"],
        po["document.lines[1].quantity"],
        grn["document.lines[1].quantity_received"],
    ) == ("110", "100", "100")
    # nothing else differs
    assert invoice["document.lines[2].quantity"] == po["document.lines[2].quantity"]
    assert invoice["document.lines[2].unit_price"] == po["document.lines[2].unit_price"]
    due = date.fromisoformat(invoice["document.due_date"])
    assert due - date.fromisoformat(invoice["document.invoice_date"]) == timedelta(days=45)


def test_the_scenario_names_the_discrepancies_of_the_rag_service_mock():
    scenario = json.loads((DEMO_DIR / "scenario.json").read_text(encoding="utf-8"))

    assert (scenario["supplier_id"], scenario["contract_id"]) == ("SUP-001", "CTR-FR-001")
    assert [d["type"] for d in scenario["expected_discrepancies"]] == [
        "price_variance",
        "late_delivery",
        "quantity_over_po",
    ]
    assert set(scenario["documents"].values()) == {result(n).document_id for n in NAMES}
