"""Chunking-variant comparison with hybrid retrieval metrics (B5.7).

Every variant re-indexes all manifest contracts into fresh in-memory stores with
``indexing.run_ingestion`` and is scored by ``run_eval.evaluate`` in hybrid mode.
With the fake embedder the numbers are labeled as not being a model benchmark.
"""

import argparse
import dataclasses
import sys
from pathlib import Path
from typing import Any, Dict, Optional, Sequence, Tuple

from rag_service.app import config
from rag_service.app.config import Settings, get_settings
from rag_service.app.embeddings.base import Embedder
from rag_service.app.indexing import _build_embedder, run_ingestion
from rag_service.app.ingestion.loader import SampleSource, load_manifest
from rag_service.app.retrieval.fulltext import InMemoryFullTextIndex
from rag_service.app.retrieval.hybrid import HybridRetriever
from rag_service.app.retrieval.vector_store import InMemoryVectorStore
from rag_service.eval import run_eval

RESULTS_FILE = "chunking_comparison.json"

# name -> ingestion strategy, prepend_title, CHUNK_MAX_TOKENS override (None = settings)
VARIANTS: Dict[str, Dict[str, Any]] = {
    "clause_title": {"strategy": "clause", "prepend_title": True, "max_tokens": None},
    "clause_no_title": {"strategy": "clause", "prepend_title": False, "max_tokens": None},
    "clause_title_200": {"strategy": "clause", "prepend_title": True, "max_tokens": 200},
    "clause_title_400": {"strategy": "clause", "prepend_title": True, "max_tokens": 400},
    "sliding_window": {"strategy": "sliding_window", "prepend_title": True, "max_tokens": None},
}


def _index_variant(
    variant: Dict[str, Any], settings: Settings, embedder: Embedder
) -> Tuple[HybridRetriever, int]:
    variant_settings = settings
    if variant["max_tokens"] is not None:
        variant_settings = dataclasses.replace(settings, CHUNK_MAX_TOKENS=variant["max_tokens"])
    vector_store = InMemoryVectorStore()
    fulltext_index = InMemoryFullTextIndex(variant_settings)
    chunk_count = 0
    for entry in load_manifest(settings.SAMPLES_DIR):
        summary = run_ingestion(
            entry["contract_id"],
            entry.get("supplier_id"),
            SampleSource(settings.SAMPLES_DIR, entry["file"]),
            embedder,
            vector_store,
            fulltext_index,
            variant_settings,
            language=entry.get("language"),
            strategy=variant["strategy"],
            prepend_title=variant["prepend_title"],
        )
        chunk_count += summary["chunks_indexed"]
    retriever = HybridRetriever(embedder, vector_store, fulltext_index, variant_settings)
    return retriever, chunk_count


def compare_chunking(gold: Any, settings: Settings, embedder: Embedder) -> Dict[str, Any]:
    """Return hybrid metrics and chunk counts for every variant in ``VARIANTS``."""
    variants: Dict[str, Any] = {}
    for name, variant in VARIANTS.items():
        retriever, chunk_count = _index_variant(variant, settings, embedder)
        metrics = run_eval.evaluate(retriever, gold, mode="hybrid")
        variants[name] = {
            "strategy": variant["strategy"],
            "prepend_title": variant["prepend_title"],
            "chunk_max_tokens": (
                variant["max_tokens"]
                if variant["max_tokens"] is not None
                else settings.CHUNK_MAX_TOKENS
            ),
            "chunk_count": chunk_count,
            "metrics": metrics,
        }
        variants[name].update(metrics)
    best = max(variants, key=lambda n: variants[n]["mrr"])
    return {
        "label": run_eval.embedder_label(embedder),
        "best_variant_by_mrr": best,
        "variants": variants,
        "config": {
            "model_fingerprint": config.model_fingerprint(settings, embedder.model_name),
            "retrieval_config": settings.RETRIEVAL_CONFIG_VERSION,
        },
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m rag_service.eval.compare_chunking",
        description="Compare chunking variants with hybrid retrieval on the gold dataset.",
    )
    parser.add_argument("--embedder", choices=("fake", "fastembed"), default="fake")
    parser.add_argument("--output-dir", default=None)
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code) if isinstance(exc.code, int) else 2

    settings = get_settings()
    try:
        embedder = _build_embedder(args.embedder, settings)
        result = compare_chunking(run_eval.load_gold(), settings, embedder)
        out_dir = Path(args.output_dir) if args.output_dir else run_eval.RESULTS_DIR
        run_eval._write_json(out_dir / RESULTS_FILE, result)
    except (ValueError, OSError, ImportError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(f"wrote {out_dir / RESULTS_FILE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
