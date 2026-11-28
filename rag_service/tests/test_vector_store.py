import importlib
import sys
from pathlib import Path

import pytest

from rag_service.app.embeddings.fake import FakeEmbedder
from rag_service.app.ingestion.chunking import Chunk
from rag_service.app.retrieval.models import StoredChunk
from rag_service.app.retrieval.pgvector_store import (
    build_delete_sql,
    build_search_sql,
    build_upsert_sql,
)
from rag_service.app.retrieval.vector_store import InMemoryVectorStore

SQL_DIR = Path(__file__).resolve().parents[1] / "app" / "retrieval" / "sql"
MODEL = "fake-embedder@v1"

TEXTS = {
    0: ("Payment", "Invoices are payable within forty five days of invoice date", ["payment_terms"]),
    1: ("Penalties", "Late delivery penalty of one percent per week capped at ten percent", ["penalties", "delivery"]),
    2: ("Transport", "Transport costs are borne by the supplier for shipments", ["transport"]),
}


def _chunks(contract_id="C1", supplier_id="S1", language="en"):
    return [
        Chunk(
            chunk_id=f"{contract_id}-c{i}",
            contract_id=contract_id,
            supplier_id=supplier_id,
            clause_number=f"{i + 1}.1",
            title=title,
            text=text,
            page_start=i + 1,
            page_end=i + 1,
            categories=list(cats),
            chunk_index=i,
            language=language,
        )
        for i, (title, text, cats) in TEXTS.items()
    ]


@pytest.fixture
def embedder():
    return FakeEmbedder()


def _stored(embedder, chunks):
    vecs = embedder.embed_documents([c.text for c in chunks])
    return [StoredChunk.from_chunk(c, v, MODEL) for c, v in zip(chunks, vecs)]


@pytest.fixture
def store(embedder):
    s = InMemoryVectorStore()
    s.upsert(_stored(embedder, _chunks()))
    s.upsert(_stored(embedder, _chunks("C2", "S2")))
    return s


def test_from_chunk_copies_fields(embedder):
    chunk = _chunks()[1]
    sc = StoredChunk.from_chunk(chunk, [1, 2], "m@1")
    assert sc.chunk_id == chunk.chunk_id and sc.text == chunk.text
    assert sc.embedding == [1.0, 2.0] and sc.model_version == "m@1"
    assert sc.vector_score is None and sc.keyword_score is None
    sc.categories.append("x")
    assert "x" not in chunk.categories


def test_most_similar_first(store, embedder):
    q = embedder.embed_query(TEXTS[1][1])
    res = store.search("C1", q, 3)
    assert res[0].chunk_id == "C1-c1"
    assert res[0].vector_score == pytest.approx(1.0)
    scores = [r.vector_score for r in res]
    assert scores == sorted(scores, reverse=True)
    assert all(0.0 <= s <= 1.0 for s in scores)


def test_top_k_limits(store, embedder):
    assert len(store.search("C1", embedder.embed_query("payable"), 2)) == 2


def test_contract_filter(store, embedder):
    res = store.search("C2", embedder.embed_query("payment"), 10)
    assert {r.contract_id for r in res} == {"C2"}
    assert store.search("nope", embedder.embed_query("payment"), 10) == []


def test_category_filter_any_overlap(store, embedder):
    q = embedder.embed_query("delivery")
    res = store.search("C1", q, 10, categories=["delivery", "transport"])
    assert {r.chunk_id for r in res} == {"C1-c1", "C1-c2"}
    assert store.search("C1", q, 10, categories=["tax"]) == []


def test_supplier_filter(store, embedder):
    q = embedder.embed_query("payment")
    assert store.search("C1", q, 10, supplier_id="S2") == []
    assert len(store.search("C1", q, 10, supplier_id="S1")) == 3


def test_reupsert_keeps_count_and_replaces(store, embedder):
    before = len(store.get_clauses("C1"))
    changed = _chunks()
    changed[0].text = "Payment within sixty days"
    store.upsert(_stored(embedder, changed))
    clauses = store.get_clauses("C1")
    assert len(clauses) == before
    assert clauses[0].text == "Payment within sixty days"


def test_delete_contract_returns_count(store):
    assert store.has_contract("C1")
    assert store.delete_contract("C1") == 3
    assert not store.has_contract("C1")
    assert store.has_contract("C2")
    assert store.delete_contract("C1") == 0


def test_get_clauses_ordered_by_chunk_index(embedder):
    s = InMemoryVectorStore()
    s.upsert(list(reversed(_stored(embedder, _chunks()))))
    assert [c.chunk_index for c in s.get_clauses("C1")] == [0, 1, 2]


def test_results_are_copies(store, embedder):
    q = embedder.embed_query(TEXTS[0][1])
    first = store.search("C1", q, 3)
    first[0].text = "tampered"
    first[0].vector_score = 0.0
    first[0].categories.append("zzz")
    first[0].embedding[0] = 99.0
    second = store.search("C1", embedder.embed_query("unrelated words"), 3)
    stored = {c.chunk_id: c for c in store.get_clauses("C1")}
    assert stored["C1-c0"].text == TEXTS[0][1]
    assert "zzz" not in stored["C1-c0"].categories
    assert stored["C1-c0"].embedding[0] != 99.0
    assert stored["C1-c0"].vector_score is None
    assert all(r.text != "tampered" for r in second)
    again = store.search("C1", q, 3)
    assert again[0].vector_score == pytest.approx(1.0)


def test_input_chunks_not_aliased(embedder):
    s = InMemoryVectorStore()
    items = _stored(embedder, _chunks())
    s.upsert(items)
    items[0].text = "changed after upsert"
    assert s.get_clauses("C1")[0].text == TEXTS[0][1]


def test_model_version_preserved(embedder):
    s = InMemoryVectorStore()
    chunks = _chunks()
    s.upsert(
        [StoredChunk.from_chunk(c, embedder.embed_query(c.text), "m@7") for c in chunks]
    )
    assert {c.model_version for c in s.get_clauses("C1")} == {"m@7"}
    res = s.search("C1", embedder.embed_query("payment"), 3)
    assert {c.model_version for c in res} == {"m@7"}


def test_negative_cosine_clamped_to_zero():
    s = InMemoryVectorStore()
    s.upsert(
        [
            StoredChunk(
                chunk_id="a", contract_id="C", supplier_id=None, clause_number="1",
                title=None, text="t", page_start=1, page_end=1,
                embedding=[-1.0, 0.0], model_version="m",
            )
        ]
    )
    assert s.search("C", [1.0, 0.0], 1)[0].vector_score == 0.0


def test_dimension_mismatch_raises(store):
    with pytest.raises(ValueError):
        store.search("C1", [1.0, 0.0], 3)


# ---- SQL schema and builders ------------------------------------------------


def test_schema_content():
    text = (SQL_DIR / "schema.sql").read_text(encoding="utf-8")
    low = text.lower()
    assert "vector(384)" in text
    assert "GENERATED ALWAYS AS (to_tsvector(fts_config" in text
    assert "using gin (tsv)" in low
    assert "vector_cosine_ops" in text
    assert "using hnsw" in low
    assert "'french'" in text and "'english'" in text and "'simple'" in text


def test_migration_identical_to_schema():
    assert (SQL_DIR / "schema.sql").read_bytes() == (SQL_DIR / "0001_init.sql").read_bytes()


def test_search_sql_has_no_literal_values():
    emb = [0.123456, 0.654321]
    sql, params = build_search_sql("SECRET-CONTRACT", emb, 7, ["penalties"], "SUP-9")
    assert "<=>" in sql
    for literal in ("SECRET-CONTRACT", "SUP-9", "penalties", "0.123456", "0.654321"):
        assert literal not in sql
    assert params["contract_id"] == "SECRET-CONTRACT"
    assert params["supplier_id"] == "SUP-9"
    assert params["categories"] == ["penalties"]
    assert params["top_k"] == 7
    assert "%(embedding)s" in sql and "&&" in sql


def test_search_sql_optional_filters_omitted():
    sql, params = build_search_sql("C", [0.1], 3)
    assert "supplier_id" not in params and "categories" not in params
    assert "&&" not in sql


def test_upsert_sql(embedder):
    chunks = _stored(embedder, _chunks(language="fr"))
    sql, params = build_upsert_sql(chunks)
    assert "ON CONFLICT (id) DO UPDATE" in sql
    assert "model_version" in sql and "fts_config" in sql
    assert len(params) == 3
    assert {p["fts_config"] for p in params} == {"french"}
    assert params[0]["model_version"] == MODEL
    assert "C1-c0" not in sql
    en, _ = None, None
    _, params_en = build_upsert_sql(_stored(embedder, _chunks(language="en")))
    assert {p["fts_config"] for p in params_en} == {"english"}
    _, params_other = build_upsert_sql(_stored(embedder, _chunks(language=None)))
    assert {p["fts_config"] for p in params_other} == {"simple"}


def test_delete_sql():
    sql, params = build_delete_sql("C-77")
    assert "C-77" not in sql and params == {"contract_id": "C-77"}
    assert sql.startswith("DELETE FROM contract_chunks")


def test_module_imports_without_psycopg(monkeypatch):
    monkeypatch.setitem(sys.modules, "psycopg", None)
    monkeypatch.setitem(sys.modules, "pgvector", None)
    sys.modules.pop("rag_service.app.retrieval.pgvector_store", None)
    mod = importlib.import_module("rag_service.app.retrieval.pgvector_store")
    assert mod.PgVectorStore("postgresql://x/y") is not None
    with pytest.raises(ImportError):
        mod.PgVectorStore("postgresql://x/y").has_contract("C")
