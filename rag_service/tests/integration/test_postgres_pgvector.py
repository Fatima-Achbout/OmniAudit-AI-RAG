"""PostgreSQL <-> pgvector: PgVectorStore and PgFullTextIndex on a temporary schema."""

import pytest

_FR = "CTR-IT-FR"
_EN = "CTR-IT-EN"


@pytest.fixture
def pg_env(pg_schema, samples_dir):
    """Production Pg adapters on the temporary schema plus an ingestion helper."""
    from rag_service.app.config import Settings
    from rag_service.app.embeddings.fake import FakeEmbedder
    from rag_service.app.indexing import run_ingestion
    from rag_service.app.ingestion.loader import SampleSource
    from rag_service.app.retrieval.pg_fulltext import PgFullTextIndex
    from rag_service.app.retrieval.pgvector_store import PgVectorStore

    settings = Settings.from_env({})
    embedder = FakeEmbedder(dim=settings.EMBEDDING_DIM)
    store = PgVectorStore(pg_schema.dsn, settings)
    fulltext = PgFullTextIndex(pg_schema.dsn, settings)

    class Env:
        schema = pg_schema
        vector_store = store
        fulltext_index = fulltext
        embedder_ = embedder
        settings_ = settings

        @staticmethod
        def ingest(contract_id, file_name, language, supplier_id="SUP-IT"):
            return run_ingestion(
                contract_id,
                supplier_id,
                SampleSource(samples_dir, file_name),
                embedder,
                store,
                fulltext,
                settings,
                language=language,
            )

    return Env


@pytest.mark.integration
def test_upsert_round_trip_matches_in_memory_ingestion(pg_env, samples_dir):
    from rag_service.app.indexing import run_ingestion
    from rag_service.app.ingestion.loader import SampleSource
    from rag_service.app.retrieval.fulltext import InMemoryFullTextIndex
    from rag_service.app.retrieval.vector_store import InMemoryVectorStore

    summary = pg_env.ingest(_FR, "contract_fr_001.txt", "fr")
    assert summary["chunks_indexed"] > 0
    assert pg_env.vector_store.has_contract(_FR)
    assert pg_env.schema.count(_FR) == summary["chunks_indexed"]

    reference = InMemoryVectorStore()
    run_ingestion(
        _FR, "SUP-IT", SampleSource(samples_dir, "contract_fr_001.txt"),
        pg_env.embedder_, reference, InMemoryFullTextIndex(pg_env.settings_),
        pg_env.settings_, language="fr",
    )
    stored = pg_env.vector_store.get_clauses(_FR)
    expected = reference.get_clauses(_FR)
    assert [c.chunk_id for c in stored] == [c.chunk_id for c in expected]
    for got, want in zip(stored, expected):
        assert (got.clause_number, got.page_start, got.page_end, got.text) == (
            want.clause_number, want.page_start, want.page_end, want.text,
        )
        assert sorted(got.categories) == sorted(want.categories)
        assert got.supplier_id == "SUP-IT" and got.language == "fr"
        assert len(got.embedding) == len(want.embedding)
        assert max(abs(a - b) for a, b in zip(got.embedding, want.embedding)) < 1e-5

    configs = pg_env.schema.fetch_all(
        "SELECT DISTINCT fts_config::text FROM contract_chunks WHERE contract_id = %(c)s",
        {"c": _FR},
    )
    assert configs == [("french",)]


@pytest.mark.integration
def test_vector_search_returns_the_closest_chunk_first(pg_env):
    pg_env.ingest(_EN, "contract_en_001.txt", "en")
    target = next(
        c for c in pg_env.vector_store.get_clauses(_EN) if c.clause_number == "5.1"
    )
    hits = pg_env.vector_store.search(_EN, pg_env.embedder_.embed_query(target.text), 3)
    assert 1 <= len(hits) <= 3
    assert hits[0].chunk_id == target.chunk_id
    assert hits[0].vector_score == pytest.approx(1.0, abs=1e-4)
    assert all(0.0 <= h.vector_score <= 1.0 for h in hits)
    scores = [h.vector_score for h in hits]
    assert scores == sorted(scores, reverse=True)

    filtered = pg_env.vector_store.search(
        _EN, pg_env.embedder_.embed_query("payment deadline"), 5, categories=["payment_terms"]
    )
    assert filtered and all("payment_terms" in h.categories for h in filtered)
    assert pg_env.vector_store.search("CTR-IT-OTHER", pg_env.embedder_.embed_query("x"), 3) == []


@pytest.mark.integration
def test_fulltext_search_uses_the_fts_config_of_each_language(pg_env):
    pg_env.ingest(_FR, "contract_fr_001.txt", "fr")
    pg_env.ingest(_EN, "contract_en_001.txt", "en")
    languages = dict(
        pg_env.schema.fetch_all(
            "SELECT contract_id, min(fts_config::text) FROM contract_chunks GROUP BY contract_id"
        )
    )
    assert languages == {_FR: "french", _EN: "english"}

    # Singular query terms match the plural words of the text only through stemming.
    fr_hits = pg_env.fulltext_index.search(_FR, "facture paiement", 5)
    assert fr_hits and fr_hits[0].clause_number == "5.1"
    assert all(0.0 < h.keyword_score < 1.0 for h in fr_hits)

    en_hits = pg_env.fulltext_index.search(_EN, "invoice payable", 5)
    assert en_hits and en_hits[0].clause_number == "5.1"
    assert all(0.0 < h.keyword_score < 1.0 for h in en_hits)

    capped = pg_env.fulltext_index.search(_EN, "revision cap", 3)
    assert capped and capped[0].clause_number == "4.2"

    assert pg_env.fulltext_index.search(_EN, "xylophone zeppelin", 5) == []
    assert pg_env.fulltext_index.search("CTR-IT-OTHER", "invoice", 5) == []


@pytest.mark.integration
def test_hybrid_retriever_on_postgres_returns_scored_evidence(pg_env):
    from rag_service.app.retrieval.hybrid import HybridRetriever

    pg_env.ingest(_EN, "contract_en_001.txt", "en")
    retriever = HybridRetriever(
        pg_env.embedder_, pg_env.vector_store, pg_env.fulltext_index, pg_env.settings_
    )
    results, evidence_found = retriever.search(_EN, "invoices payable within sixty days", top_k=3)
    assert evidence_found is True
    assert "5.1" in [r.clause_number for r in results]
    top = results[0]
    assert 0.0 < top.final_score <= 1.0
    assert top.page >= 1 and top.text.strip()


@pytest.mark.integration
def test_delete_contract_counts_are_consistent_across_both_indexes(pg_env):
    fr = pg_env.ingest(_FR, "contract_fr_001.txt", "fr")["chunks_indexed"]
    en = pg_env.ingest(_EN, "contract_en_001.txt", "en")["chunks_indexed"]
    assert pg_env.schema.count(_FR) == fr and pg_env.schema.count(_EN) == en

    # Both adapters share one table: whichever deletes first removes every row, the other 0.
    assert pg_env.vector_store.delete_contract(_FR) == fr
    assert pg_env.fulltext_index.delete_contract(_FR) == 0
    assert not pg_env.vector_store.has_contract(_FR)
    assert pg_env.fulltext_index.search(_FR, "facture paiement", 5) == []

    assert pg_env.fulltext_index.delete_contract(_EN) == en
    assert pg_env.vector_store.delete_contract(_EN) == 0
    assert pg_env.schema.count(_EN) == 0
    assert pg_env.vector_store.delete_contract("CTR-IT-OTHER") == 0


@pytest.mark.integration
def test_reingest_is_idempotent(pg_env):
    first = pg_env.ingest(_EN, "contract_en_001.txt", "en")
    ids_first = [c.chunk_id for c in pg_env.vector_store.get_clauses(_EN)]
    second = pg_env.ingest(_EN, "contract_en_001.txt", "en")
    ids_second = [c.chunk_id for c in pg_env.vector_store.get_clauses(_EN)]

    assert first["chunks_indexed"] == second["chunks_indexed"] > 0
    assert ids_first == ids_second
    assert len(set(ids_second)) == len(ids_second)
    assert pg_env.schema.count(_EN) == first["chunks_indexed"]
    hits = pg_env.fulltext_index.search(_EN, "invoice payable", 5)
    assert len({h.chunk_id for h in hits}) == len(hits)
