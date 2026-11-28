"""Offline embedding-model benchmark (B5.3, B5.7).

Only models already in the local cache are measured. Nothing is downloaded and no
number is invented: a model that is not cached yields a 'not_measured' row.
"""

import argparse
import dataclasses
import os
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Union

from rag_service.app import config
from rag_service.app.config import Settings, get_settings
from rag_service.app.embeddings import fastembed_adapter
from rag_service.app.indexing import index_samples
from rag_service.app.retrieval.fulltext import InMemoryFullTextIndex
from rag_service.app.retrieval.hybrid import HybridRetriever
from rag_service.app.retrieval.vector_store import InMemoryVectorStore
from rag_service.eval import run_eval

RESULTS_FILE = "embedding_benchmark.json"
NOT_MEASURED = "not_measured"
NOT_CACHED_REASON = "model not in local cache; download during setup"
_METRIC_FIELDS = (
    "recall@1",
    "recall@3",
    "recall@5",
    "precision@1",
    "precision@3",
    "precision@5",
    "mrr",
    "index_latency_s",
    "query_latency_ms_mean",
    "query_latency_ms_max",
    "rss_delta_mb",
)


def _not_measured_row(model: str, reason: str) -> Dict[str, Any]:
    row: Dict[str, Any] = {"model": model, "status": NOT_MEASURED, "reason": reason}
    for name in _METRIC_FIELDS:
        row[name] = NOT_MEASURED
    return row


def _rss_bytes() -> Optional[int]:
    try:
        import psutil  # lazy: optional dependency
    except ImportError:
        return None
    return int(psutil.Process(os.getpid()).memory_info().rss)


def _measure(model: str, gold: Any, settings: Settings, cache_dir: Optional[str]) -> Dict[str, Any]:
    os.environ["HF_HUB_OFFLINE"] = "1"
    model_settings = dataclasses.replace(settings, EMBEDDING_MODEL=model)
    rss_before = _rss_bytes()
    embedder = fastembed_adapter.FastEmbedEmbedder(
        model,
        model_settings.EMBEDDING_DIM,
        cache_dir=cache_dir,
        local_files_only=True,
    )
    vector_store = InMemoryVectorStore()
    fulltext_index = InMemoryFullTextIndex(model_settings)
    start = time.perf_counter()
    index_samples(
        model_settings.SAMPLES_DIR, embedder, vector_store, fulltext_index, model_settings
    )
    index_latency = time.perf_counter() - start
    rss_after = _rss_bytes()

    retriever = HybridRetriever(embedder, vector_store, fulltext_index, model_settings)
    questions = gold["questions"] if isinstance(gold, dict) else list(gold)
    query_ms: List[float] = []
    for entry in questions:
        t0 = time.perf_counter()
        embedder.embed_query(entry["question"])
        query_ms.append((time.perf_counter() - t0) * 1000.0)

    result = run_eval.evaluate(retriever, gold, mode="hybrid")
    row: Dict[str, Any] = {"model": model, "status": "measured", "reason": ""}
    for name in _METRIC_FIELDS:
        row[name] = result.get(name, NOT_MEASURED)
    row["index_latency_s"] = index_latency
    row["query_latency_ms_mean"] = sum(query_ms) / len(query_ms) if query_ms else 0.0
    row["query_latency_ms_max"] = max(query_ms) if query_ms else 0.0
    if rss_before is None or rss_after is None:
        row["rss_delta_mb"] = NOT_MEASURED
    else:
        row["rss_delta_mb"] = (rss_after - rss_before) / (1024.0 * 1024.0)
    return row


def benchmark(
    models: Optional[Sequence[str]],
    gold: Any,
    settings: Settings,
    cache_dir: Optional[Union[str, Path]] = None,
) -> List[Dict[str, Any]]:
    """One row per model; uncached models are reported, never downloaded."""
    candidates = list(models) if models is not None else list(config.EMBEDDING_CANDIDATES)
    cache = str(cache_dir) if cache_dir else None
    rows: List[Dict[str, Any]] = []
    for model in candidates:
        if not fastembed_adapter.is_model_cached(model, cache):
            rows.append(_not_measured_row(model, NOT_CACHED_REASON))
            continue
        try:
            rows.append(_measure(model, gold, settings, cache))
        except (RuntimeError, ImportError, OSError, ValueError) as exc:
            rows.append(_not_measured_row(model, f"model could not be run offline: {exc}"))
    return rows


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m rag_service.eval.benchmark_embeddings",
        description="Benchmark locally cached embedding models (never downloads).",
    )
    parser.add_argument("--cache-dir", default=None)
    parser.add_argument("--output-dir", default=None)
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code) if isinstance(exc.code, int) else 2

    settings = get_settings()
    cache_dir = args.cache_dir or settings.EMBEDDING_CACHE_DIR or None
    try:
        rows = benchmark(config.EMBEDDING_CANDIDATES, run_eval.load_gold(), settings, cache_dir)
        out_dir = Path(args.output_dir) if args.output_dir else run_eval.RESULTS_DIR
        run_eval._write_json(
            out_dir / RESULTS_FILE,
            {
                "candidates": rows,
                "config": {"retrieval_config": settings.RETRIEVAL_CONFIG_VERSION},
            },
        )
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(f"wrote {out_dir / RESULTS_FILE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
