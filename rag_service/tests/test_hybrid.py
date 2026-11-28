import pytest

from rag_service.app.embeddings.fake import FakeEmbedder
from rag_service.app.indexing import run_ingestion
from rag_service.app.ingestion.loader import SampleSource
from rag_service.app.retrieval.fulltext import InMemoryFullTextIndex
from rag_service.app.retrieval.hybrid import HybridRetriever, RetrievedChunk
from rag_service.app.retrieval.vector_store import InMemoryVectorStore

CONTRACT_ID = "CTR-FR-001"
MODES = ("hybrid", "vector", "keyword")


@pytest.fixture
def retriever(settings_factory, samples_dir):
    settings = settings_factory()
    embedder = FakeEmbedder()
    vs = InMemoryVectorStore()
    ft = InMemoryFullTextIndex(settings)
    run_ingestion(
        CONTRACT_ID, "SUP-001", SampleSource(samples_dir, "contract_fr_001.txt"),
        embedder, vs, ft, settings, language="fr",
    )
    return HybridRetriever(embedder, vs, ft, settings)


def test_exposes_components(retriever):
    assert isinstance(retriever.embedder, FakeEmbedder)
    assert isinstance(retriever.vector_store, InMemoryVectorStore)
    assert isinstance(retriever.fulltext_index, InMemoryFullTextIndex)
    assert retriever.settings.TOP_K == 5


def test_payment_question_hybrid(retriever):
    hits, found = retriever.search(CONTRACT_ID, "Quel est le délai de paiement des factures ?")
    assert found is True
    assert isinstance(hits[0], RetrievedChunk)
    assert hits[0].clause_number == "5.1"
    assert hits[0].page == 2
    for h in hits:
        for score in (h.vector_score, h.keyword_score, h.final_score):
            assert 0.0 <= score <= 1.0
    assert len(hits) <= retriever.settings.TOP_K


def test_clause_number_query_found_by_keyword_and_hybrid(retriever):
    for mode in ("keyword", "hybrid"):
        hits, found = retriever.search(CONTRACT_ID, "5.1", mode=mode)
        assert found is True
        assert hits[0].clause_number == "5.1"
        assert hits[0].keyword_score > 0.0


def test_vector_mode_zeroes_keyword_score(retriever):
    hits, found = retriever.search(
        CONTRACT_ID, "Quel est le délai de paiement des factures ?", mode="vector"
    )
    assert found is True and hits
    assert all(h.keyword_score == 0.0 for h in hits)
    assert hits[0].vector_score > 0.0
    assert hits[0].final_score == hits[0].vector_score


def test_keyword_mode_zeroes_vector_score(retriever):
    hits, found = retriever.search(
        CONTRACT_ID, "délai de paiement des factures", mode="keyword"
    )
    assert found is True and hits
    assert all(h.vector_score == 0.0 for h in hits)
    assert hits[0].keyword_score > 0.0
    assert hits[0].final_score == hits[0].keyword_score


@pytest.mark.parametrize("mode", MODES)
def test_off_topic_query_has_no_evidence(retriever, mode):
    hits, found = retriever.search(CONTRACT_ID, "recette de la tarte aux pommes", mode=mode)
    assert found is False
    assert hits == []


def test_top_k_truncation_and_default(retriever):
    hits, _ = retriever.search(CONTRACT_ID, "paiement des factures livraison prix", top_k=2)
    assert len(hits) <= 2
    more, _ = retriever.search(CONTRACT_ID, "paiement des factures livraison prix", top_k=8)
    assert len(more) >= len(hits)
    assert [h.chunk_id for h in more[: len(hits)]] == [h.chunk_id for h in hits]


def test_category_filter_returns_only_penalty_chunks(retriever):
    hits, found = retriever.search(
        CONTRACT_ID, "pénalités de retard par jour", categories=["penalties"]
    )
    assert found is True and hits
    assert all("penalties" in h.categories for h in hits)
    assert {h.clause_number for h in hits} <= {"8", "8.1", "8.2"}


def test_unknown_contract_and_supplier_filter(retriever):
    hits, found = retriever.search("CTR-NOPE", "paiement")
    assert (hits, found) == ([], False)
    hits, found = retriever.search(CONTRACT_ID, "paiement", supplier_id="SUP-999")
    assert (hits, found) == ([], False)
    hits, found = retriever.search(CONTRACT_ID, "paiement", supplier_id="SUP-001")
    assert found is True


def test_invalid_arguments(retriever):
    with pytest.raises(ValueError):
        retriever.search(CONTRACT_ID, "paiement", mode="bogus")
    with pytest.raises(ValueError):
        retriever.search(CONTRACT_ID, "paiement", top_k=0)


def test_weighted_fusion_setting(settings_factory, samples_dir):
    settings = settings_factory(FUSION_METHOD="weighted")
    embedder = FakeEmbedder()
    vs = InMemoryVectorStore()
    ft = InMemoryFullTextIndex(settings)
    run_ingestion(
        CONTRACT_ID, "SUP-001", SampleSource(samples_dir, "contract_fr_001.txt"),
        embedder, vs, ft, settings, language="fr",
    )
    hits, found = HybridRetriever(embedder, vs, ft, settings).search(
        CONTRACT_ID, "Quel est le délai de paiement des factures ?"
    )
    assert found is True
    assert hits[0].clause_number == "5.1"
    assert hits[0].final_score == hits[0].relevance_score
