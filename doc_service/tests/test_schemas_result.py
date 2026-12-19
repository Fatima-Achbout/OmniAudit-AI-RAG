import pytest
from pydantic import ValidationError

from doc_service.app.schemas import ExtractionResult, Invoice
from doc_service.tests.helpers import load_example


def test_example_invoice_is_parsed_into_the_invoice_model():
    result = ExtractionResult.model_validate(load_example("invoice.json"))

    assert isinstance(result.document, Invoice)
    assert result.schema_version == "0.1"


def test_document_type_must_match_extracted_document():
    data = load_example("invoice.json")
    data["document_type"] = "purchase_order"

    with pytest.raises(ValidationError, match="differs"):
        ExtractionResult.model_validate(data)


def test_financial_type_needs_its_document():
    data = load_example("invoice.json")
    data["document"] = None

    with pytest.raises(ValidationError, match="needs its extracted document"):
        ExtractionResult.model_validate(data)


@pytest.mark.parametrize("document_type", ["contract", "unknown"])
def test_contract_and_unknown_have_no_extracted_document(document_type):
    data = load_example("invoice.json")
    data["document_type"] = document_type

    with pytest.raises(ValidationError, match="has no extracted document"):
        ExtractionResult.model_validate(data)

    data["document"] = None
    assert ExtractionResult.model_validate(data).document is None


def test_evidence_must_point_to_this_document():
    data = load_example("invoice.json")
    data["document"]["invoice_number"]["evidence"]["document_id"] = "DOC-OTHER"

    with pytest.raises(ValidationError, match="another document_id"):
        ExtractionResult.model_validate(data)


def test_evidence_page_must_exist():
    data = load_example("invoice.json")
    data["document"]["lines"][2]["unit_price"]["evidence"]["page"] = 2

    with pytest.raises(ValidationError, match="beyond the last page"):
        ExtractionResult.model_validate(data)


def test_pages_are_numbered_from_one_in_order():
    data = load_example("invoice.json")
    data["pages"][0]["number"] = 2

    with pytest.raises(ValidationError, match="numbered 1..n"):
        ExtractionResult.model_validate(data)

    data["pages"] = []
    with pytest.raises(ValidationError):
        ExtractionResult.model_validate(data)


def test_unknown_schema_version_is_rejected():
    data = load_example("invoice.json")
    data["schema_version"] = "9.9"

    with pytest.raises(ValidationError):
        ExtractionResult.model_validate(data)


def test_unknown_keys_are_rejected_at_every_level():
    data = load_example("invoice.json")
    data["document"]["totals"]["discount"] = data["document"]["totals"]["total_tax"]

    with pytest.raises(ValidationError):
        ExtractionResult.model_validate(data)


@pytest.mark.parametrize("code", ["Low_Confidence", "1bad", "bad-code", ""])
def test_issue_codes_are_snake_case(code):
    data = load_example("invoice_scanned_with_issues.json")
    data["issues"][0]["code"] = code

    with pytest.raises(ValidationError):
        ExtractionResult.model_validate(data)
