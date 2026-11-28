import json
import re

import pytest

from rag_service.app.agent.analysis import (
    REQUIRED_CATEGORIES,
    ContractAnalyzer,
    query_for_discrepancy,
)
from rag_service.app.agent.parameters import extract_parameters
from rag_service.app.api.schemas import AnalysisItem, Discrepancy
from rag_service.app.config import Settings
from rag_service.app.embeddings.fake import FakeEmbedder
from rag_service.app.indexing import run_ingestion
from rag_service.app.ingestion.loader import SampleSource
from rag_service.app.rag.citations import quote_in_chunk
from rag_service.app.rag.llm import FakeLLMClient, LLMClient
from rag_service.app.retrieval.fulltext import InMemoryFullTextIndex
from rag_service.app.retrieval.hybrid import HybridRetriever
from rag_service.app.retrieval.vector_store import InMemoryVectorStore

FR = "CTR-FR-001"
EN = "CTR-EN-001"
NOANS = "CTR-NOANS-001"

_CONTRACTS = [
    (FR, "SUP-001", "contract_fr_001.txt", "fr"),
    (EN, "SUP-002", "contract_en_001.txt", "en"),
    (NOANS, "SUP-004", "contract_noanswer_001.txt", "fr"),
]


@pytest.fixture(scope="module")
def settings():
    return Settings.from_env({})


@pytest.fixture(scope="module")
def retriever(settings, samples_dir_module):
    embedder = FakeEmbedder()
    vs = InMemoryVectorStore()
    ft = InMemoryFullTextIndex(settings)
    for contract_id, supplier_id, file_name, language in _CONTRACTS:
        run_ingestion(
            contract_id, supplier_id, SampleSource(samples_dir_module, file_name),
            embedder, vs, ft, settings, language=language,
        )
    return HybridRetriever(embedder, vs, ft, settings)


@pytest.fixture(scope="module")
def samples_dir_module():
    from pathlib import Path

    return Path(__file__).resolve().parents[1] / "data" / "samples"


@pytest.fixture(scope="module")
def mock_discrepancies(samples_dir_module):
    data = json.loads(
        (samples_dir_module / "mock_discrepancies.json").read_text(encoding="utf-8")
    )
    return {d["type"]: Discrepancy.model_validate(d) for d in data}


@pytest.fixture
def analyzer(retriever, settings):
    return ContractAnalyzer(retriever, None, settings)


class StubLLM(LLMClient):
    def __init__(self, reply):
        self.reply = reply
        self.prompts = []

    @property
    def model_name(self):
        return "stub-llm@v1"

    def _generate(self, prompt, temperature, max_tokens=None):
        self.prompts.append(prompt)
        return self.reply


def _summary_json(text):
    return json.dumps({"reasoning_summary": text})


def _late(mock_discrepancies, **overrides):
    return mock_discrepancies["late_delivery"].model_copy(update=overrides)


# ---------------------------------------------------------------- parameters


def test_extract_payment_term_days():
    text = "Les factures sont payables à quarante-cinq (45) jours à compter de la date de facture."
    assert extract_parameters(text, "payment_terms") == {"payment_term_days": "45"}
    assert extract_parameters(
        "Invoices are payable within sixty (60) days from the invoice date.", "payment_terms"
    ) == {"payment_term_days": "60"}


def test_extract_penalty_rate_with_decimal_comma_keeps_raw():
    text = (
        "le Fournisseur est redevable de pénalités de retard au taux de 0,5 % par jour "
        "de retard, calculées sur la valeur hors taxes."
    )
    params = extract_parameters(text, "late_delivery")
    assert params["penalty_rate_percent"] == "0.5"
    assert params["penalty_rate_percent_raw"] == "0,5 %"
    assert params["penalty_rate_period"] == "jour"


def test_extract_penalty_cap_and_english_rate():
    assert extract_parameters(
        "Le montant total des pénalités de retard est plafonné à 10 % de la valeur.",
        "late_delivery",
    ) == {"penalty_cap_percent": "10"}
    params = extract_parameters(
        "the Supplier owes a late delivery penalty of 0.25 % per day of delay.",
        "late_delivery",
    )
    assert params == {"penalty_rate_percent": "0.25", "penalty_rate_period": "day"}


def test_extract_tolerance_discount_and_revision():
    assert extract_parameters(
        "La quantité livrée peut différer dans une tolérance de plus ou moins 5 %.",
        "quantity_over_po",
    ) == {"tolerance_percent": "5"}
    assert extract_parameters("Une remise de 4 % est appliquée.", "discount") == {
        "discount_percent": "4"
    }
    revision = extract_parameters(
        "Les prix peuvent être révisés à la date anniversaire, sur la base de l'indice "
        "sectoriel PRIX-IND. La hausse de la révision des prix est plafonnée à 3,5 %.",
        "price_variance",
    )
    assert revision["price_revision_index"] == "PRIX-IND"
    assert revision["price_revision_date"] == "date anniversaire"
    assert revision["price_revision_cap_percent"] == "3.5"
    assert revision["price_revision_cap_percent_raw"] == "3,5 %"


def test_extract_ignores_unrelated_text_and_types():
    text = "Les marchandises sont livrées DAP sur le site de l'Acheteur."
    assert extract_parameters(text, "late_delivery") == {}
    assert extract_parameters(text, "transport") == {}
    assert extract_parameters("", None) == {}
    # A cap is attributed to its own context only.
    cap = "La hausse annuelle de la révision des prix est plafonnée à 3 %."
    assert extract_parameters(cap, "late_delivery") == {}
    assert extract_parameters(cap, "price_variance") == {"price_revision_cap_percent": "3"}


# -------------------------------------------------------------------- queries


def test_query_for_discrepancy_covers_types(mock_discrepancies):
    def cats(d):
        return {c for _, categories in query_for_discrepancy(d) for c in (categories or [])}

    assert cats(mock_discrepancies["price_variance"]) == {
        "pricing", "price_revision", "discount",
    }
    assert cats(mock_discrepancies["late_delivery"]) == {"penalties", "delivery"}
    assert cats(mock_discrepancies["quantity_over_po"]) == {"quantity"}
    for dtype in ("discount", "transport", "tax", "payment_terms"):
        d = Discrepancy(discrepancy_id="X", type=dtype, description="x")
        assert cats(d) == {dtype}
    unknown = Discrepancy(discrepancy_id="X", type="weird", description="some odd thing")
    assert query_for_discrepancy(unknown) == [("some odd thing", None)]


def test_required_categories_mapping():
    assert REQUIRED_CATEGORIES == {
        "price_variance": ["pricing", "price_revision", "discount"],
        "late_delivery": ["penalties"],
        "quantity_over_po": ["quantity"],
        "discount": ["discount"],
        "transport": ["transport"],
        "tax": ["tax"],
        "payment_terms": ["payment_terms"],
    }


# ------------------------------------------------------------------- analysis


def test_late_delivery_supported_with_verified_citation(analyzer, retriever, mock_discrepancies):
    [item] = analyzer.analyze(FR, [mock_discrepancies["late_delivery"]])
    AnalysisItem.model_validate(item.model_dump())
    assert item.status == "supported_by_clause"
    assert item.extracted_parameters["penalty_rate_percent"] == "0.5"
    assert item.extracted_parameters["penalty_rate_percent_raw"] == "0,5 %"
    assert item.extracted_parameters["penalty_cap_percent"] == "10"
    assert item.missing_evidence == []
    assert item.citations
    chunks = {
        h.chunk_id: h
        for h in retriever.search(FR, "pénalités de retard de livraison", top_k=20)[0]
    }
    for citation in item.citations:
        assert citation.chunk_id in chunks
        assert quote_in_chunk(citation.quote, chunks[citation.chunk_id].text)
        assert "penalties" in chunks[citation.chunk_id].categories
        assert citation.page >= 1
    assert "audit engine must compute" in item.reasoning_summary
    assert "8.1" in item.reasoning_summary


def test_delivery_clause_alone_is_not_evidence(analyzer, mock_discrepancies):
    [item] = analyzer.analyze(NOANS, [mock_discrepancies["late_delivery"]])
    assert item.status == "no_relevant_clause"
    assert item.citations == []
    assert item.extracted_parameters == {}
    assert item.missing_evidence == ["No clause found covering late-delivery penalties"]
    assert "delivery clause 3" in item.reasoning_summary  # context only
    assert item.human_validation_required is True


def test_other_types_on_french_contract(analyzer, mock_discrepancies):
    items = analyzer.analyze(
        FR,
        [
            mock_discrepancies["price_variance"],
            mock_discrepancies["quantity_over_po"],
            Discrepancy(discrepancy_id="D-P", type="payment_terms", description="paid late"),
            Discrepancy(discrepancy_id="D-T", type="transport", description="freight"),
        ],
    )
    price, qty, pay, transport = items
    assert price.status == "supported_by_clause"
    assert price.extracted_parameters["price_revision_cap_percent"] == "3"
    assert qty.status == "supported_by_clause"
    assert qty.extracted_parameters == {"tolerance_percent": "5"}
    assert pay.status == "supported_by_clause"
    assert pay.extracted_parameters["payment_term_days"] == "45"
    assert transport.status == "ambiguous"  # clause found, no parameter to rely on
    assert transport.citations


def test_english_contract(analyzer, mock_discrepancies):
    [item] = analyzer.analyze(EN, [mock_discrepancies["late_delivery"]])
    assert item.status == "supported_by_clause"
    assert item.extracted_parameters["penalty_rate_percent"] == "0.25"
    assert item.extracted_parameters["penalty_cap_percent"] == "8"


def test_unknown_type_without_hit_or_with_any_hit(analyzer):
    d = Discrepancy(
        discrepancy_id="D-9", type="mystery", description="zzqx unrelated vwxyz"
    )
    [item] = analyzer.analyze(FR, [d])
    assert item.status == "no_relevant_clause"
    assert item.missing_evidence == ["No clause found relevant to this discrepancy"]
    d2 = Discrepancy(
        discrepancy_id="D-10", type="mystery", description="pénalités de retard de livraison"
    )
    [item2] = analyzer.analyze(FR, [d2])
    assert item2.status == "ambiguous"
    assert item2.citations


def test_contradicted_by_explicit_exclusion(settings):
    class Hit:
        chunk_id = "C-1"
        clause_number = "2.1"
        page = 1
        page_end = 1
        title = None
        text = "Les prix sont fermes et non révisables pendant toute la durée du contrat."
        vector_score = keyword_score = final_score = relevance_score = 0.9
        categories = ["pricing"]
        parent_clause = None

    class Stub:
        def search(self, contract_id, query, **kwargs):
            return ([Hit()] if kwargs["categories"] == ["pricing"] else []), True

    analyzer = ContractAnalyzer(Stub(), None, settings)
    d = Discrepancy(discrepancy_id="D-1", type="price_variance", description="price up")
    [item] = analyzer.analyze("C", [d])
    assert item.status == "contradicted_by_clause"
    assert [c.clause_number for c in item.citations] == ["2.1"]
    assert item.extracted_parameters == {}


# ------------------------------------------------------------- supplier scope


def test_discrepancy_supplier_id_does_not_filter(analyzer, mock_discrepancies):
    other = _late(mock_discrepancies, supplier_id="SUP-OTHER")
    [item] = analyzer.analyze(FR, [other])
    [reference] = analyzer.analyze(FR, [mock_discrepancies["late_delivery"]])
    assert item.status == "supported_by_clause"
    assert item.citations
    assert item.model_dump() == reference.model_dump()


def test_supplier_filter_only_when_explicit(settings, mock_discrepancies):
    class Spy:
        def __init__(self):
            self.kwargs = []

        def search(self, contract_id, query, **kwargs):
            self.kwargs.append(kwargs)
            return [], False

    spy = Spy()
    analyzer = ContractAnalyzer(spy, None, settings)
    other = _late(mock_discrepancies, supplier_id="SUP-OTHER")
    analyzer.analyze(FR, [other])
    assert spy.kwargs and all("supplier_id" not in k for k in spy.kwargs)
    spy.kwargs.clear()
    analyzer.analyze(FR, [other], supplier_id="SUP-001")
    assert spy.kwargs and all(k["supplier_id"] == "SUP-001" for k in spy.kwargs)


# ------------------------------------------------------------------------ LLM


def _template(analyzer, mock_discrepancies):
    [item] = analyzer.analyze(FR, [mock_discrepancies["late_delivery"]])
    return item


def test_llm_rephrasing_with_new_number_is_rejected(retriever, settings, mock_discrepancies):
    base = _template(ContractAnalyzer(retriever, None, settings), mock_discrepancies)
    for bad in (
        base.reasoning_summary + " The penalty is 99 euros.",
        "Clause 8.3 covers the penalty. The audit engine must compute any amount.",
        "not json at all",
        _summary_json("   "),
        json.dumps({"other": "x"}),
        json.dumps({"reasoning_summary": 5}),
    ):
        raw = bad if bad.startswith(("{", "not")) else _summary_json(bad)
        item = ContractAnalyzer(retriever, StubLLM(raw), settings).analyze(
            FR, [mock_discrepancies["late_delivery"]]
        )[0]
        assert item.reasoning_summary == base.reasoning_summary, bad


def test_llm_valid_rephrasing_is_used(retriever, settings, mock_discrepancies):
    base = _template(ContractAnalyzer(retriever, None, settings), mock_discrepancies)
    text = (
        "Clauses 8, 8.1 and 8.2 set the penalty rate at 0.5 per day with a cap of 10. "
        "The audit engine must compute the amount; a human must validate."
    )
    llm = StubLLM("```json\n" + _summary_json(text) + "\n```")
    item = ContractAnalyzer(retriever, llm, settings).analyze(
        FR, [mock_discrepancies["late_delivery"]]
    )[0]
    assert item.reasoning_summary == text
    assert len(llm.prompts) == 1
    assert base.reasoning_summary in llm.prompts[0]
    assert item.model_dump(exclude={"reasoning_summary"}) == base.model_dump(
        exclude={"reasoning_summary"}
    )


def test_llm_error_keeps_template(retriever, settings, mock_discrepancies):
    class Boom(StubLLM):
        def _generate(self, prompt, temperature, max_tokens=None):
            raise RuntimeError("down")

    base = _template(ContractAnalyzer(retriever, None, settings), mock_discrepancies)
    item = ContractAnalyzer(retriever, Boom(""), settings).analyze(
        FR, [mock_discrepancies["late_delivery"]]
    )[0]
    assert item.reasoning_summary == base.reasoning_summary


def test_results_identical_with_and_without_fake_llm(retriever, settings, mock_discrepancies):
    discrepancies = list(mock_discrepancies.values())
    plain = ContractAnalyzer(retriever, None, settings).analyze(FR, discrepancies)
    with_llm = ContractAnalyzer(retriever, FakeLLMClient(), settings).analyze(
        FR, discrepancies
    )
    assert [i.model_dump(exclude={"reasoning_summary"}) for i in plain] == [
        i.model_dump(exclude={"reasoning_summary"}) for i in with_llm
    ]


# ------------------------------------------------------------------ invariants


def test_no_computed_values_and_human_validation(retriever, settings, mock_discrepancies):
    analyzer = ContractAnalyzer(retriever, None, settings)
    types = ["price_variance", "late_delivery", "quantity_over_po", "discount",
             "payment_terms", "transport", "tax"]
    discrepancies = [
        Discrepancy(discrepancy_id=f"D-{t}", type=t, description=f"{t} issue") for t in types
    ]
    for contract_id in (FR, EN, NOANS):
        for item in analyzer.analyze(contract_id, discrepancies):
            assert item.human_validation_required is True
            if item.status == "no_relevant_clause":
                assert item.citations == [] and item.missing_evidence
                continue
            chunk_text = " ".join(
                h.text
                for q, cats in query_for_discrepancy(
                    Discrepancy(discrepancy_id="x", type=item.type, description="x")
                )
                for h in retriever.search(contract_id, q, categories=cats)[0]
            ).replace(",", ".")
            for key, value in item.extracted_parameters.items():
                assert isinstance(value, str)
                assert value.replace(",", ".") in chunk_text, (contract_id, key, value)
            assert not re.search(r"\d{4,}", " ".join(item.extracted_parameters.values()))
            assert item.citations
