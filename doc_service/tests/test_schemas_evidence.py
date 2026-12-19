import pytest
from pydantic import ValidationError

from doc_service.app.schemas import Evidence


def test_valid_evidence_with_box():
    evidence = Evidence(document_id="DOC-1", page=2, bbox=(10, 20, 110, 32), source="ocr")

    assert evidence.page == 2
    assert evidence.bbox == (10.0, 20.0, 110.0, 32.0)


def test_box_is_optional():
    assert Evidence(document_id="DOC-1", page=1, source="native_text").bbox is None


@pytest.mark.parametrize("page", [0, -1])
def test_pages_are_one_based(page):
    with pytest.raises(ValidationError):
        Evidence(document_id="DOC-1", page=page, source="native_text")


@pytest.mark.parametrize(
    "bbox",
    [(100, 20, 10, 32), (10, 40, 110, 32), (-1, 20, 110, 32), (10, 20, float("nan"), 32)],
)
def test_invalid_boxes_are_rejected(bbox):
    with pytest.raises(ValidationError):
        Evidence(document_id="DOC-1", page=1, bbox=bbox, source="native_text")


@pytest.mark.parametrize("document_id", ["", "DOC 1", "../etc", "x" * 65])
def test_document_id_format(document_id):
    with pytest.raises(ValidationError):
        Evidence(document_id=document_id, page=1, source="native_text")


def test_unknown_source_and_extra_keys_are_rejected():
    with pytest.raises(ValidationError):
        Evidence(document_id="DOC-1", page=1, source="guess")
    with pytest.raises(ValidationError):
        Evidence.model_validate({"document_id": "DOC-1", "page": 1, "source": "ocr", "zone": "top"})
