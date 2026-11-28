"""Retrieval evaluation on the gold dataset and retrieval-mode comparison (B5.7, B9).

Results computed with the fake embedder are labeled 'embedder: fake (not a model
benchmark)': the fake vectors are hash based, so only the keyword channel and the
plumbing are meaningful.

Gold file semantics (see gold_dataset.json):

* ``expected_evidence_found``: the contract really contains the answer. Used for the
  retrieval evidence accuracy and for the category-gated /analyze engine.
* ``expected_answer_evidence_found``: the explicit expected outcome of
  ``RagPipeline.answer`` (the /ask engine, which has no category gate) with the local
  fake components. For no-answer questions that share words with the contract
  (``lexical_overlap`` true) BM25 still returns a clause, so this value is the one the
  local pipeline actually produces. The category-gated refusal for those cases is the
  job of ``ContractAnalyzer.analyze`` (/analyze).
"""

import argparse
import dataclasses
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, Union

from rag_service.app import config
from rag_service.app.config import Settings, get_settings
from rag_service.app.embeddings.base import Embedder
from rag_service.app.embeddings.fake import FakeEmbedder
from rag_service.app.indexing import _build_embedder, index_samples
from rag_service.app.rag.llm import FakeLLMClient
from rag_service.app.rag.pipeline import RagError, RagPipeline
from rag_service.app.retrieval.fulltext import InMemoryFullTextIndex
from rag_service.app.retrieval.hybrid import HybridRetriever
from rag_service.app.retrieval.vector_store import InMemoryVectorStore
from rag_service.eval import metrics

EVAL_DIR = Path(__file__).resolve().parent
GOLD_PATH = EVAL_DIR / "gold_dataset.json"
RESULTS_DIR = EVAL_DIR / "results"
FAKE_EMBEDDER_LABEL = "embedder: fake (not a model benchmark)"
MODES = ("vector", "keyword", "hybrid")
# Never written to result files (credentials and connection string).
_SECRET_SETTINGS = ("MINIO_ACCESS_KEY", "MINIO_SECRET_KEY", "PG_DSN")

Gold = Union[Sequence[Mapping[str, Any]], Mapping[str, Any]]


def load_gold(path: Optional[Union[str, Path]] = None) -> List[Dict[str, Any]]:
    data = json.loads(Path(path or GOLD_PATH).read_text(encoding="utf-8"))
    return list(data["questions"])


def _questions(gold: Gold) -> List[Mapping[str, Any]]:
    if isinstance(gold, Mapping):
        return list(gold["questions"])
    return list(gold)


def embedder_label(embedder: Embedder) -> str:
    if isinstance(embedder, FakeEmbedder):
        return FAKE_EMBEDDER_LABEL
    return f"embedder: {embedder.model_name}"


def build_local_retriever(
    settings: Settings, embedder: Optional[Embedder] = None
) -> HybridRetriever:
    """Index every manifest contract into in-memory stores and return the retriever."""
    if embedder is None:
        embedder = FakeEmbedder(dim=settings.EMBEDDING_DIM)
    vector_store = InMemoryVectorStore()
    fulltext_index = InMemoryFullTextIndex(settings)
    index_samples(settings.SAMPLES_DIR, embedder, vector_store, fulltext_index, settings)
    return HybridRetriever(embedder, vector_store, fulltext_index, settings)


def build_local_pipeline(settings: Settings, retriever: HybridRetriever) -> RagPipeline:
    return RagPipeline(retriever, FakeLLMClient(), settings)


def _dedupe(clause_numbers: Sequence[str]) -> List[str]:
    seen: List[str] = []
    for clause_number in clause_numbers:
        if clause_number not in seen:
            seen.append(clause_number)
    return seen


def evaluate(
    retriever: HybridRetriever,
    gold: Gold,
    k_values: Sequence[int] = (1, 3, 5),
    mode: str = "hybrid",
) -> Dict[str, Any]:
    """Recall@k, Precision@k, MRR over answerable questions; evidence accuracy over all.

    Retrieved chunks are mapped to clause numbers (duplicates dropped, order kept).
    """
    questions = _questions(gold)
    top_k = max(k_values)
    per_query: List[Dict[str, float]] = []
    predicted: List[bool] = []
    expected: List[bool] = []
    for entry in questions:
        chunks, evidence_found = retriever.search(
            entry["contract_id"], entry["question"], top_k=top_k, mode=mode
        )
        predicted.append(evidence_found)
        expected.append(bool(entry["expected_evidence_found"]))
        relevant = entry["relevant_clause_numbers"]
        if not relevant:
            continue
        ranked = _dedupe([c.clause_number for c in chunks])
        row: Dict[str, float] = {"mrr": metrics.mrr(ranked, relevant)}
        for k in k_values:
            row[f"recall@{k}"] = metrics.recall_at_k(ranked, relevant, k)
            row[f"precision@{k}"] = metrics.precision_at_k(ranked, relevant, k)
        per_query.append(row)

    means = metrics.aggregate(per_query)
    result: Dict[str, Any] = {"mode": mode, "n": len(questions), "n_answerable": len(per_query)}
    for k in k_values:
        result[f"recall@{k}"] = means.get(f"recall@{k}", 0.0)
        result[f"precision@{k}"] = means.get(f"precision@{k}", 0.0)
    result["mrr"] = means.get("mrr", 0.0)
    result["evidence_accuracy"] = metrics.evidence_accuracy(predicted, expected)
    return result


def evaluate_answers(pipeline: RagPipeline, gold: Gold) -> Dict[str, Any]:
    """Run ``pipeline.answer`` on every question and score citations and evidence."""
    questions = _questions(gold)
    per_question: List[Dict[str, Any]] = []
    citation_scores: List[float] = []
    predicted: List[bool] = []
    expected: List[bool] = []
    for entry in questions:
        response = pipeline.answer(entry["contract_id"], entry["question"])
        cited = [c.clause_number for c in response.citations]
        predicted.append(bool(response.evidence_found))
        expected.append(bool(entry["expected_evidence_found"]))
        if entry["relevant_clause_numbers"]:
            citation_scores.append(
                metrics.citation_accuracy(cited, entry["relevant_clause_numbers"])
            )
        per_question.append(
            {
                "id": entry["id"],
                "expected_evidence_found": bool(entry["expected_evidence_found"]),
                "expected_answer_evidence_found": bool(
                    entry["expected_answer_evidence_found"]
                ),
                "lexical_overlap": bool(entry["lexical_overlap"]),
                "predicted_evidence_found": bool(response.evidence_found),
                "cited_clause_numbers": cited,
            }
        )
    return {
        "citation_accuracy": (
            sum(citation_scores) / len(citation_scores) if citation_scores else 0.0
        ),
        "answer_evidence_accuracy": metrics.evidence_accuracy(predicted, expected),
        "per_question": per_question,
        "n": len(questions),
    }


def _settings_snapshot(settings: Settings) -> Dict[str, Any]:
    return {
        key: value
        for key, value in dataclasses.asdict(settings).items()
        if key not in _SECRET_SETTINGS
    }


def compare_modes(retriever: HybridRetriever, gold: Gold) -> Dict[str, Any]:
    """Vector-only vs keyword-only vs hybrid on the gold set (B5.7, B9)."""
    results: Dict[str, Any] = {mode: evaluate(retriever, gold, mode=mode) for mode in MODES}
    # max() keeps the first maximum, so ties go to hybrid, then keyword, then vector.
    best_mode = max(("hybrid", "keyword", "vector"), key=lambda m: results[m]["mrr"])
    best_single = max(results["vector"]["mrr"], results["keyword"]["mrr"])
    settings = retriever.settings
    embedder_name = retriever.embedder.model_name
    results["best_mode"] = best_mode
    results["hybrid_ge_best_single"] = results["hybrid"]["mrr"] >= best_single
    results["label"] = embedder_label(retriever.embedder)
    results["config"] = {
        "settings": _settings_snapshot(settings),
        "model_fingerprint": config.model_fingerprint(settings, embedder_name),
    }
    return results


def _write_json(path: Path, payload: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m rag_service.eval.run_eval",
        description="Compare retrieval modes and evaluate answers on the gold dataset.",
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
        gold = load_gold()
        retriever = build_local_retriever(settings, embedder)
        comparison = compare_modes(retriever, gold)
        answers = evaluate_answers(build_local_pipeline(settings, retriever), gold)
        answers["label"] = comparison["label"]
        out_dir = Path(args.output_dir) if args.output_dir else RESULTS_DIR
        _write_json(out_dir / "mode_comparison.json", comparison)
        _write_json(out_dir / "answer_eval.json", answers)
    except (ValueError, OSError, ImportError, RuntimeError, RagError) as exc:
        # RuntimeError covers ModelNotAvailableError (model not cached, no downloads).
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    summary = {"label": comparison["label"], "mode_comparison": comparison}
    summary["answer_eval"] = {k: v for k, v in answers.items() if k != "per_question"}
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
