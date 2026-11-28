import json
import sys

import pytest

from rag_service.app import config
from rag_service.app.config import Settings
from rag_service.app.embeddings import fastembed_adapter
from rag_service.app.embeddings.fake import FakeEmbedder
from rag_service.eval import benchmark_embeddings, compare_chunking, run_eval

METRIC_KEYS = ("recall@1", "recall@3", "recall@5", "precision@1", "mrr", "evidence_accuracy")


@pytest.fixture(scope="module")
def settings():
    return Settings.from_env({})


@pytest.fixture(scope="module")
def gold():
    return run_eval.load_gold()


@pytest.fixture(scope="module")
def comparison(settings, gold):
    return compare_chunking.compare_chunking(gold, settings, FakeEmbedder(dim=settings.EMBEDDING_DIM))


def test_variants_definition():
    assert set(compare_chunking.VARIANTS) == {
        "clause_title",
        "clause_no_title",
        "clause_title_200",
        "clause_title_400",
        "sliding_window",
    }
    assert compare_chunking.VARIANTS["sliding_window"]["strategy"] == "sliding_window"
    assert compare_chunking.VARIANTS["clause_no_title"]["prepend_title"] is False


def test_compare_chunking_returns_every_variant_with_metrics(comparison):
    assert set(comparison["variants"]) == set(compare_chunking.VARIANTS)
    for row in comparison["variants"].values():
        for key in METRIC_KEYS:
            assert 0.0 <= row[key] <= 1.0
        assert row["chunk_count"] > 0
    assert comparison["best_variant_by_mrr"] in comparison["variants"]
    assert comparison["label"] == run_eval.FAKE_EMBEDDER_LABEL


def test_token_limits_change_chunk_counts(comparison):
    variants = comparison["variants"]
    assert variants["clause_title_200"]["chunk_count"] != variants["clause_title_400"]["chunk_count"]
    assert variants["clause_title_200"]["chunk_count"] > variants["clause_title_400"]["chunk_count"]


def test_compare_chunking_main_writes_json(tmp_path, capsys):
    assert compare_chunking.main(["--output-dir", str(tmp_path)]) == 0
    data = json.loads((tmp_path / "chunking_comparison.json").read_text(encoding="utf-8"))
    assert set(data["variants"]) == set(compare_chunking.VARIANTS)
    assert compare_chunking.main(["--embedder", "nope"]) == 2


def test_benchmark_empty_cache_is_not_measured_and_never_imports_fastembed(
    tmp_path, settings, gold, monkeypatch
):
    monkeypatch.setitem(sys.modules, "fastembed", None)
    rows = benchmark_embeddings.benchmark(config.EMBEDDING_CANDIDATES, gold, settings, tmp_path)
    assert [r["model"] for r in rows] == list(config.EMBEDDING_CANDIDATES)
    for row in rows:
        assert row["status"] == "not_measured"
        assert row["reason"] == "model not in local cache; download during setup"
        for key in ("recall@1", "recall@3", "recall@5", "mrr", "index_latency_s",
                    "query_latency_ms_mean", "rss_delta_mb"):
            assert row[key] == "not_measured"


def test_benchmark_with_cached_models_returns_numeric_rows(tmp_path, settings, gold, monkeypatch):
    monkeypatch.setattr(fastembed_adapter, "is_model_cached", lambda model, cache_dir=None: True)
    monkeypatch.setattr(
        fastembed_adapter,
        "FastEmbedEmbedder",
        lambda model, dim, cache_dir=None, local_files_only=True: FakeEmbedder(
            dim=dim, model_name=model
        ),
    )
    rows = benchmark_embeddings.benchmark(config.EMBEDDING_CANDIDATES, gold, settings, tmp_path)
    assert len(rows) == len(config.EMBEDDING_CANDIDATES)
    for row in rows:
        assert row["status"] == "measured"
        assert isinstance(row["index_latency_s"], float) and row["index_latency_s"] >= 0
        assert isinstance(row["query_latency_ms_mean"], float)
        for key in ("recall@1", "recall@3", "recall@5", "mrr"):
            assert 0.0 <= row[key] <= 1.0
        assert isinstance(row["rss_delta_mb"], (int, float, str))


def test_benchmark_load_failure_is_reported_not_fabricated(tmp_path, settings, gold, monkeypatch):
    def broken(*args, **kwargs):
        raise fastembed_adapter.ModelNotAvailableError("boom")

    monkeypatch.setattr(fastembed_adapter, "is_model_cached", lambda model, cache_dir=None: True)
    monkeypatch.setattr(fastembed_adapter, "FastEmbedEmbedder", broken)
    [row] = benchmark_embeddings.benchmark(["some/model"], gold, settings, tmp_path)
    assert row["status"] == "not_measured"
    assert "boom" in row["reason"]
    assert row["mrr"] == "not_measured"


def test_benchmark_main_writes_json(tmp_path, monkeypatch):
    monkeypatch.setattr(fastembed_adapter, "is_model_cached", lambda model, cache_dir=None: False)
    assert benchmark_embeddings.main(["--output-dir", str(tmp_path)]) == 0
    data = json.loads((tmp_path / "embedding_benchmark.json").read_text(encoding="utf-8"))
    assert len(data["candidates"]) == len(config.EMBEDDING_CANDIDATES)
    assert all(c["status"] == "not_measured" for c in data["candidates"])
