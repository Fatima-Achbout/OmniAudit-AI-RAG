import pytest
from pydantic import ValidationError

from rag_service.app.api import schemas
from rag_service.app.api.errors import ErrorResponse, ServiceError, error
from rag_service.app.api.schemas import (
    AnalysisItem,
    AnalyzeRequest,
    AskRequest,
    AskResponse,
    Citation,
    IngestRequest,
    SearchRequest,
)

ASK_EXAMPLE = {
    "contract_id": "CTR-2026-001",
    "question": "What is the payment deadline?",
    "answer": "Invoices are payable within 45 days from the invoice date.",
    "evidence_found": True,
    "confidence": 0.86,
    "citations": [
        {
            "clause_number": "5.1",
            "page": 3,
            "quote": "Les factures sont payables à quarante-cinq (45) jours à compter de la date de facture.",
            "chunk_id": "CTR-2026-001-c0012",
            "final_score": 0.91,
        }
    ],
    "limitations": "Interpretation requires human validation.",
    "model_info": {
        "embedding": "model@1",
        "llm": "phi-3.5-mini-q4",
        "retrieval_config": "v1",
    },
}

ANALYZE_ITEM = {
    "discrepancy_id": "D-001",
    "type": "price_variance",
    "status": "supported_by_clause",
    "extracted_parameters": {"price_revision_clause": "indexation annuelle max 3%"},
    "citations": [{"clause_number": "4.3", "page": 2, "quote": "..."}],
    "reasoning_summary": "Clause 4.3 permits an annual revision capped at 3%.",
    "missing_evidence": [],
    "human_validation_required": True,
}


def test_module_docstring_says_proposed():
    assert "proposed" in schemas.__doc__.lower()


@pytest.mark.parametrize("model", [AskResponse, AnalysisItem])
def test_every_property_has_description(model):
    props = model.model_json_schema()["properties"]
    assert props
    for name, prop in props.items():
        assert prop.get("description"), name


def test_ask_example_validates_and_round_trips():
    parsed = AskResponse.model_validate(ASK_EXAMPLE)
    assert parsed.model_dump() == ASK_EXAMPLE
    again = AskResponse.model_validate_json(parsed.model_dump_json())
    assert again == parsed


def test_analyze_example_item_validates():
    item = AnalysisItem.model_validate(ANALYZE_ITEM)
    assert item.citations[0].chunk_id is None
    assert item.model_dump() == {
        **ANALYZE_ITEM,
        "citations": [
            {
                "clause_number": "4.3",
                "page": 2,
                "quote": "...",
                "chunk_id": None,
                "final_score": None,
            }
        ],
    }


def test_confidence_out_of_range_rejected():
    with pytest.raises(ValidationError):
        AskResponse.model_validate({**ASK_EXAMPLE, "confidence": 1.2})


def test_top_k_bounds():
    for bad in (0, 51):
        with pytest.raises(ValidationError):
            SearchRequest(query="x", top_k=bad)
        with pytest.raises(ValidationError):
            AskRequest(question="x", top_k=bad)
    assert AskRequest(question="x").top_k is None
    assert SearchRequest(query="x", top_k=50).top_k == 50


def test_search_defaults_and_validation():
    req = SearchRequest(query="payment")
    assert req.mode == "hybrid"
    assert req.top_k == 5
    assert req.categories is None
    assert SearchRequest(query="p", categories=["penalties"]).categories == ["penalties"]
    with pytest.raises(ValidationError):
        SearchRequest(query="p", categories=["nonsense"])
    with pytest.raises(ValidationError):
        SearchRequest(query="")
    with pytest.raises(ValidationError):
        SearchRequest(query="p", mode="fuzzy")


def test_human_validation_defaults_true():
    data = {k: v for k, v in ANALYZE_ITEM.items() if k != "human_validation_required"}
    assert AnalysisItem.model_validate(data).human_validation_required is True


def test_invalid_status_rejected():
    with pytest.raises(ValidationError):
        AnalysisItem.model_validate({**ANALYZE_ITEM, "status": "maybe"})


def test_citation_constraints():
    with pytest.raises(ValidationError):
        Citation(clause_number="1", page=0, quote="q")
    with pytest.raises(ValidationError):
        Citation(clause_number="1", page=1, quote="")
    with pytest.raises(ValidationError):
        Citation(clause_number="1", page=1, quote="q", final_score=1.5)


def test_analyze_request_requires_discrepancies():
    with pytest.raises(ValidationError):
        AnalyzeRequest(discrepancies=[])


@pytest.mark.parametrize(
    "source_type,ref",
    [
        ("sample", "../x.txt"),
        ("sample", "a/b.txt"),
        ("sample", "a..b.txt"),
        ("sample", "x.pdf"),
        ("minio", "/etc/x.pdf"),
        ("minio", "a/../b.pdf"),
        ("minio", "a//b.pdf"),
        ("minio", "x.docx"),
    ],
)
def test_ingest_rejects_bad_refs(source_type, ref):
    with pytest.raises(ValidationError):
        IngestRequest(source_type=source_type, source_ref=ref)


@pytest.mark.parametrize(
    "source_type,ref",
    [("sample", "contract_fr_001.txt"), ("minio", "supplier-1/ctr.pdf")],
)
def test_ingest_accepts_good_refs(source_type, ref):
    assert IngestRequest(source_type=source_type, source_ref=ref).source_ref == ref


def test_ingest_rejects_unknown_source_type_and_language():
    with pytest.raises(ValidationError):
        IngestRequest(source_type="ftp", source_ref="a.txt")
    with pytest.raises(ValidationError):
        IngestRequest(source_type="sample", source_ref="a.txt", language="de")


def test_error_helper_and_service_error():
    resp = error("not_found", "missing", {"contract_id": "C1"})
    assert isinstance(resp, ErrorResponse)
    assert resp.model_dump() == {
        "error_code": "not_found",
        "message": "missing",
        "detail": {"contract_id": "C1"},
    }
    assert error("x", "y").detail is None
    exc = ServiceError(404, "not_found", "missing")
    assert (exc.status_code, exc.error_code, exc.message, exc.detail) == (
        404,
        "not_found",
        "missing",
        None,
    )
    assert exc.to_response().error_code == "not_found"
