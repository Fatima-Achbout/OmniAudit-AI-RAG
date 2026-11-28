import json

import pytest

from rag_service.app.embeddings.fake import FakeEmbedder
from rag_service.app.indexing import index_samples, main, run_ingestion
from rag_service.app.ingestion.loader import SampleSource, TextFileSource, load_manifest
from rag_service.app.retrieval.fulltext import InMemoryFullTextIndex
from rag_service.app.retrieval.vector_store import InMemoryVectorStore


@pytest.fixture
def env(settings_factory):
    settings = settings_factory()
    return {
        "settings": settings,
        "embedder": FakeEmbedder(),
        "vs": InMemoryVectorStore(),
        "ft": InMemoryFullTextIndex(settings),
    }


def _ingest(env, contract_id, source, **kwargs):
    return run_ingestion(
        contract_id, "SUP-X", source, env["embedder"], env["vs"], env["ft"],
        env["settings"], **kwargs,
    )


def test_ingests_french_sample(env, samples_dir):
    summary = _ingest(env, "CTR-FR-001", SampleSource(samples_dir, "contract_fr_001.txt"))
    assert summary["structure_detected"] is True
    assert summary["chunks_indexed"] > 0
    assert summary["strategy_used"] == "clause"
    assert summary["language"] == "fr"
    assert set(summary) == {
        "contract_id", "chunks_indexed", "structure_detected",
        "strategy_used", "language", "model_version",
    }
    assert len(env["vs"].get_clauses("CTR-FR-001")) == summary["chunks_indexed"]


def test_model_version_contains_embedder_name(env, samples_dir):
    summary = _ingest(env, "CTR-FR-001", SampleSource(samples_dir, "contract_fr_001.txt"))
    assert env["embedder"].model_name in summary["model_version"]
    assert summary["model_version"].endswith("|" + env["settings"].RETRIEVAL_CONFIG_VERSION)
    assert all(
        c.model_version == summary["model_version"] for c in env["vs"].get_clauses("CTR-FR-001")
    )


def test_idempotent_in_both_stores(env, samples_dir):
    source = SampleSource(samples_dir, "contract_fr_001.txt")
    first = _ingest(env, "CTR-FR-001", source)
    second = _ingest(env, "CTR-FR-001", source)
    assert first == second
    n = first["chunks_indexed"]
    assert len(env["vs"].get_clauses("CTR-FR-001")) == n
    assert len(env["ft"]._chunks) == n
    assert env["ft"].delete_contract("CTR-FR-001") == n
    assert env["vs"].delete_contract("CTR-FR-001") == n


def test_reingest_drops_old_text(env, samples_dir, tmp_path):
    original = (samples_dir / "contract_en_001.txt").read_text(encoding="utf-8")
    assert "indexation" in original
    path = tmp_path / "c.txt"
    path.write_text(original, encoding="utf-8")
    _ingest(env, "CTR-T", TextFileSource(path))
    assert env["ft"].search("CTR-T", "indexation", 5)

    path.write_text(original.replace("indexation", "zebracorn"), encoding="utf-8")
    _ingest(env, "CTR-T", TextFileSource(path))
    assert env["ft"].search("CTR-T", "indexation", 5) == []
    assert env["ft"].search("CTR-T", "zebracorn", 5)
    assert all("indexation" not in c.text for c in env["vs"].get_clauses("CTR-T"))


def test_headingless_contract_uses_sliding_window(env, tmp_path):
    path = tmp_path / "plain.txt"
    path.write_text(
        "<<<PAGE 1>>>\nthis is a plain text without any numbered heading at all. "
        "the supplier delivers goods and the buyer pays later when it feels like it.\n"
        "<<<PAGE 2>>>\nanother page of free flowing prose about delivery of goods.\n",
        encoding="utf-8",
    )
    summary = _ingest(env, "CTR-PLAIN", TextFileSource(path))
    assert summary["structure_detected"] is False
    assert summary["strategy_used"] == "sliding_window"
    assert summary["chunks_indexed"] >= 2


def test_index_samples_indexes_every_manifest_contract(env, samples_dir):
    entries = load_manifest(samples_dir)
    summaries = index_samples(samples_dir, env["embedder"], env["vs"], env["ft"], env["settings"])
    assert [s["contract_id"] for s in summaries] == [e["contract_id"] for e in entries]
    for s in summaries:
        assert s["chunks_indexed"] > 0
        assert env["vs"].has_contract(s["contract_id"])


def test_index_samples_subset_and_unknown(env, samples_dir):
    out = index_samples(
        samples_dir, env["embedder"], env["vs"], env["ft"], env["settings"],
        contract_ids=["CTR-EN-001"],
    )
    assert [s["contract_id"] for s in out] == ["CTR-EN-001"]
    with pytest.raises(ValueError):
        index_samples(
            samples_dir, env["embedder"], env["vs"], env["ft"], env["settings"],
            contract_ids=["NOPE"],
        )


def test_main_writes_hits(tmp_path):
    out = tmp_path / "d.json"
    code = main(["contract_en_001.txt", "--query", "payment deadline", "--output", str(out)])
    assert code == 0
    data = json.loads(out.read_text(encoding="utf-8"))
    assert data["summary"]["chunks_indexed"] > 0
    assert data["hits"]
    assert set(data["hits"][0]) == {"chunk_id", "clause_number", "page", "vector_score"}


def test_main_top_k_and_errors(tmp_path, capsys):
    out = tmp_path / "d.json"
    assert main(["contract_en_001.txt", "--query", "payment", "--top-k", "2",
                 "--output", str(out)]) == 0
    assert len(json.loads(out.read_text(encoding="utf-8"))["hits"]) == 2
    assert main(["../manifest.json", "--query", "x"]) == 2
    assert main(["contract_en_001.txt"]) == 2


def test_main_fastembed_fails_clearly_when_not_cached(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("EMBEDDING_CACHE_DIR", str(tmp_path / "empty"))
    from rag_service.app import config

    config.get_settings.cache_clear()
    try:
        code = main(["contract_en_001.txt", "--query", "payment", "--embedder", "fastembed"])
    finally:
        config.get_settings.cache_clear()
    assert code == 2
    assert "not in the local cache" in capsys.readouterr().err
