"""Retrieval and end-to-end latency measurements (B4, B5.7, B9).

Latencies are wall-clock milliseconds from ``time.perf_counter``. Results obtained with
the fake embedder and fake LLM are labeled 'fake components (pipeline overhead only)'.
In the production profile the script only measures when the local Ollama is reachable
and both the LLM and the embedding model are available; otherwise it writes
'not_measured' with a reason. Nothing is estimated.
"""

import argparse
import dataclasses
import statistics
import sys
import time
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence

from rag_service.app import config
from rag_service.app.config import Settings, get_settings
from rag_service.app.embeddings.fake import FakeEmbedder
from rag_service.app.rag.llm import FakeLLMClient
from rag_service.eval import measure_resources, run_eval

NOT_MEASURED = "not_measured"
RESULTS_FILE = "latency.json"
FAKE_LABEL = "fake components (pipeline overhead only)"
Gold = run_eval.Gold


def _summarize(samples_ms: Sequence[float]) -> Dict[str, Any]:
    """p50/p95/mean/max of latency samples in milliseconds (p50 <= p95 <= max)."""
    ordered = sorted(samples_ms)
    if len(ordered) >= 2:
        p95 = statistics.quantiles(ordered, n=20, method="inclusive")[18]
    else:
        p95 = ordered[0]
    return {
        "p50_ms": statistics.median(ordered),
        "p95_ms": p95,
        "mean_ms": statistics.fmean(ordered),
        "max_ms": ordered[-1],
        "samples": len(ordered),
    }


def _config_snapshot(settings: Settings, embedder_name: str) -> Dict[str, Any]:
    return {
        "model_fingerprint": config.model_fingerprint(settings, embedder_name),
        "profile": settings.RAG_PROFILE,
    }


def _time_calls(calls: Sequence[Callable[[], Any]], repeats: int) -> List[float]:
    samples: List[float] = []
    for _ in range(max(1, repeats)):
        for call in calls:
            start = time.perf_counter()
            call()
            samples.append((time.perf_counter() - start) * 1000.0)
    return samples


def measure_retrieval_latency(
    retriever: Any, gold: Gold, mode: str, repeats: int = 3
) -> Dict[str, Any]:
    """Latency of ``retriever.search`` over every gold question, ``repeats`` times."""
    questions = run_eval._questions(gold)
    settings = retriever.settings
    top_k = settings.TOP_K
    calls = [
        (lambda e=entry: retriever.search(e["contract_id"], e["question"], top_k=top_k, mode=mode))
        for entry in questions
    ]
    result: Dict[str, Any] = {
        "kind": "retrieval",
        "mode": mode,
        "repeats": max(1, repeats),
        "config": _config_snapshot(settings, retriever.embedder.model_name),
    }
    if not calls:
        result.update(status=NOT_MEASURED, reason="gold dataset has no questions", samples=0)
        return result
    result.update(status="measured", **_summarize(_time_calls(calls, repeats)))
    return result


def measure_end_to_end_latency(pipeline: Any, gold: Gold, repeats: int = 1) -> Dict[str, Any]:
    """Latency of ``pipeline.answer`` (retrieval + generation + citation checks)."""
    questions = run_eval._questions(gold)
    settings = pipeline.settings
    calls = [
        (lambda e=entry: pipeline.answer(e["contract_id"], e["question"]))
        for entry in questions
    ]
    result: Dict[str, Any] = {
        "kind": "end_to_end",
        "repeats": max(1, repeats),
        "config": _config_snapshot(settings, pipeline.retriever.embedder.model_name),
    }
    if not calls:
        result.update(status=NOT_MEASURED, reason="gold dataset has no questions", samples=0)
        return result
    result.update(status="measured", **_summarize(_time_calls(calls, repeats)))
    return result


def _production_unavailable_reason(settings: Settings) -> str:
    """Empty string when Ollama and both models are available, else the reason."""
    models, reason = measure_resources.ollama_models(settings.OLLAMA_BASE_URL, settings)
    if models is None:
        return reason
    tag = settings.LLM_OLLAMA_TAG
    if not any(name == tag or name == f"{tag}:latest" for name in models):
        return f"LLM {tag!r} is not installed in Ollama"
    try:
        from rag_service.app.embeddings import fastembed_adapter

        cached = fastembed_adapter.is_model_cached(
            settings.EMBEDDING_MODEL, settings.EMBEDDING_CACHE_DIR or None
        )
    except ImportError as exc:
        return f"fastembed is not available: {exc}"
    if not cached:
        return f"embedding model {settings.EMBEDDING_MODEL!r} is not in the local cache"
    return ""


def run_profile(settings: Settings, profile: str, repeats_retrieval: int = 3) -> Dict[str, Any]:
    """Measure retrieval (all modes) and end-to-end latency for the given profile."""
    settings = dataclasses.replace(settings, RAG_PROFILE=profile)
    gold = run_eval.load_gold()
    if profile == "production":
        reason = _production_unavailable_reason(settings)
        if reason:
            return {
                "profile": profile,
                "status": NOT_MEASURED,
                "reason": reason,
                "config": {"profile": profile},
            }
        from rag_service.app.indexing import _build_embedder
        from rag_service.app.rag.ollama_client import OllamaClient

        embedder = _build_embedder("fastembed", settings)
        llm: Any = OllamaClient(settings.OLLAMA_BASE_URL, settings.LLM_OLLAMA_TAG, settings=settings)
        label = f"real components: {embedder.model_name} + {llm.model_name}"
    else:
        embedder = FakeEmbedder(dim=settings.EMBEDDING_DIM)
        llm = FakeLLMClient()
        label = FAKE_LABEL

    retriever = run_eval.build_local_retriever(settings, embedder)
    pipeline = run_eval.RagPipeline(retriever, llm, settings)
    return {
        "profile": profile,
        "label": label,
        "retrieval": {
            mode: measure_retrieval_latency(retriever, gold, mode, repeats=repeats_retrieval)
            for mode in run_eval.MODES
        },
        "end_to_end": measure_end_to_end_latency(pipeline, gold, repeats=1),
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m rag_service.eval.measure_latency",
        description="Measure retrieval and end-to-end latency (p50/p95/mean/max in ms).",
    )
    parser.add_argument("--profile", choices=("local", "production"), default="local")
    parser.add_argument("--output-dir", default=None)
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code) if isinstance(exc.code, int) else 2

    settings = get_settings()
    try:
        payload = run_profile(settings, args.profile)
        out_dir = Path(args.output_dir) if args.output_dir else run_eval.RESULTS_DIR
        run_eval._write_json(out_dir / RESULTS_FILE, payload)
    except (ValueError, OSError, ImportError, RuntimeError, run_eval.RagError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(f"wrote {out_dir / RESULTS_FILE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
