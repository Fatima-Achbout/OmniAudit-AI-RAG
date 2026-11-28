import json
from pathlib import Path

import pytest

from rag_service.app.agent.analysis import ContractAnalyzer
from rag_service.app.api.schemas import Discrepancy
from rag_service.app.config import Settings
from rag_service.app.ingestion.loader import SampleSource, load_manifest, load_pages
from rag_service.app.ingestion.normalize import normalize_pages
from rag_service.app.text_utils import tokenize
from rag_service.eval import metrics, run_eval

K_VALUES = (1, 3, 5)
NOANS = "CTR-NOANS-001"
INJ = "CTR-INJ-001"


@pytest.fixture(scope="module")
def settings():
    return Settings.from_env({})


@pytest.fixture(scope="module")
def gold():
    return run_eval.load_gold()


@pytest.fixture(scope="module")
def retriever(settings):
    return run_eval.build_local_retriever(settings)


@pytest.fixture(scope="module")
def pipeline(settings, retriever):
    return run_eval.build_local_pipeline(settings, retriever)


# --- metrics (hand-computed) -------------------------------------------------------

RANKED = ["a", "b", "c", "d"]
RELEVANT = ["b", "d", "z"]


def test_recall_at_k_hand_computed():
    assert metrics.recall_at_k(RANKED, RELEVANT, 1) == 0.0
    assert metrics.recall_at_k(RANKED, RELEVANT, 2) == pytest.approx(1 / 3)
    assert metrics.recall_at_k(RANKED, RELEVANT, 4) == pytest.approx(2 / 3)
    assert metrics.recall_at_k(RANKED, [], 3) == 0.0
    with pytest.raises(ValueError):
        metrics.recall_at_k(RANKED, RELEVANT, 0)


def test_precision_at_k_hand_computed():
    assert metrics.precision_at_k(RANKED, RELEVANT, 1) == 0.0
    assert metrics.precision_at_k(RANKED, RELEVANT, 2) == pytest.approx(0.5)
    assert metrics.precision_at_k(RANKED, RELEVANT, 4) == pytest.approx(0.5)
    # Fixed denominator k even when fewer clauses were retrieved.
    assert metrics.precision_at_k(["b"], ["b"], 5) == pytest.approx(0.2)


def test_mrr_hand_computed():
    assert metrics.mrr(RANKED, RELEVANT) == pytest.approx(0.5)
    assert metrics.mrr(["b"], ["b"]) == 1.0
    assert metrics.mrr(["x", "y", "d"], ["d"]) == pytest.approx(1 / 3)
    assert metrics.mrr(["x"], ["d"]) == 0.0
    assert metrics.mrr([], ["d"]) == 0.0


def test_citation_accuracy_hand_computed():
    assert metrics.citation_accuracy(["5.1", "5.1", "8"], ["5.1"]) == pytest.approx(2 / 3)
    assert metrics.citation_accuracy(["5.1"], ["5.1", "8"]) == 1.0
    assert metrics.citation_accuracy(["8"], ["5.1"]) == 0.0
    assert metrics.citation_accuracy([], ["5.1"]) == 0.0


def test_evidence_accuracy_and_aggregate():
    assert metrics.evidence_accuracy([True, False, True, False], [True, True, True, False]) == 0.75
    assert metrics.evidence_accuracy([], []) == 0.0
    with pytest.raises(ValueError):
        metrics.evidence_accuracy([True], [True, False])
    assert metrics.aggregate([{"mrr": 1.0, "r": 0.0}, {"mrr": 0.5, "r": 1.0}]) == {
        "mrr": 0.75,
        "r": 0.5,
    }
    assert metrics.aggregate([]) == {}


# --- gold dataset -------------------------------------------------------------------


def test_gold_parses_with_expected_size_and_fields(gold):
    assert 30 <= len(gold) <= 50
    fields = {
        "id", "contract_id", "question", "language", "categories",
        "relevant_clause_numbers", "expected_evidence_found",
        "expected_answer_evidence_found", "lexical_overlap",
    }
    for entry in gold:
        assert set(entry) == fields
        assert entry["language"] in ("fr", "en")
        assert entry["categories"]
    assert len({e["id"] for e in gold}) == len(gold)
    assert {e["language"] for e in gold} == {"fr", "en"}


def test_gold_has_no_answer_and_injection_questions(gold):
    no_answer = [e for e in gold if not e["expected_evidence_found"]]
    assert len(no_answer) >= 4
    assert all(e["relevant_clause_numbers"] == [] for e in no_answer)
    assert sum(1 for e in no_answer if not e["lexical_overlap"]) >= 2
    assert any(e["contract_id"] == NOANS and e["lexical_overlap"] for e in no_answer)
    assert sum(1 for e in gold if e["contract_id"] == INJ) >= 2
    for entry in gold:
        if entry["expected_evidence_found"]:
            assert entry["relevant_clause_numbers"]
            assert entry["expected_answer_evidence_found"] is True
        elif not entry["lexical_overlap"]:
            assert entry["expected_answer_evidence_found"] is False


def test_gold_covers_manifest_contracts_and_main_categories(gold, samples_dir):
    manifest_ids = {e["contract_id"] for e in load_manifest(samples_dir)}
    assert {e["contract_id"] for e in gold} == manifest_ids
    covered = {c for e in gold for c in e["categories"]}
    assert {
        "pricing", "discount", "price_revision", "payment_terms", "penalties",
        "delivery", "quantity", "transport", "tax", "termination", "liability",
    } <= covered


def test_gold_clause_numbers_exist_in_parsed_contracts(gold, retriever, samples_dir):
    manifest_ids = {e["contract_id"] for e in load_manifest(samples_dir)}
    for entry in gold:
        assert entry["contract_id"] in manifest_ids
        parsed = {c.clause_number for c in retriever.vector_store.get_clauses(entry["contract_id"])}
        for clause_number in entry["relevant_clause_numbers"]:
            assert clause_number in parsed, (entry["id"], clause_number)


def test_gold_lexical_overlap_matches_recomputation(gold, samples_dir):
    contract_tokens = {}
    for item in load_manifest(samples_dir):
        pages = normalize_pages(
            load_pages(SampleSource(samples_dir, item["file"]), item["contract_id"])
        )
        contract_tokens[item["contract_id"]] = set(tokenize("\n".join(p.text for p in pages)))
    for entry in gold:
        expected = bool(set(tokenize(entry["question"])) & contract_tokens[entry["contract_id"]])
        assert entry["lexical_overlap"] is expected, entry["id"]


# --- retrieval evaluation ------------------------------------------------------------


def test_evaluate_returns_keys_for_each_k(retriever, gold):
    result = run_eval.evaluate(retriever, gold, k_values=K_VALUES)
    for k in K_VALUES:
        assert 0.0 <= result[f"recall@{k}"] <= 1.0
        assert 0.0 <= result[f"precision@{k}"] <= 1.0
    assert 0.0 <= result["mrr"] <= 1.0
    assert 0.0 <= result["evidence_accuracy"] <= 1.0
    assert result["n"] == len(gold)
    assert result["recall@1"] <= result["recall@3"] <= result["recall@5"]
    assert result["mode"] == "hybrid"


def test_evaluate_accepts_gold_mapping_and_other_modes(retriever, gold):
    result = run_eval.evaluate(retriever, {"questions": gold}, k_values=(1,), mode="keyword")
    assert set(result) >= {"recall@1", "precision@1", "mrr", "evidence_accuracy", "n"}
    assert result["mode"] == "keyword"


def test_compare_modes_structure(retriever, gold):
    result = run_eval.compare_modes(retriever, gold)
    for mode in ("vector", "keyword", "hybrid"):
        assert 0.0 <= result[mode]["mrr"] <= 1.0
    assert result["best_mode"] in ("vector", "keyword", "hybrid")
    assert result["best_mode"] == max(
        ("hybrid", "keyword", "vector"), key=lambda m: result[m]["mrr"]
    )
    assert isinstance(result["hybrid_ge_best_single"], bool)
    assert result["hybrid_ge_best_single"] == (
        result["hybrid"]["mrr"] >= max(result["vector"]["mrr"], result["keyword"]["mrr"])
    )
    assert result["label"] == "embedder: fake (not a model benchmark)"
    assert "model_fingerprint" in result["config"]
    assert "fake-embedder" in result["config"]["model_fingerprint"]
    snapshot = result["config"]["settings"]
    assert snapshot["TOP_K"] == retriever.settings.TOP_K
    for secret in ("MINIO_ACCESS_KEY", "MINIO_SECRET_KEY", "PG_DSN"):
        assert secret not in snapshot


# --- answer evaluation ---------------------------------------------------------------


def test_evaluate_answers_reports_per_question_outcomes(pipeline, gold):
    result = run_eval.evaluate_answers(pipeline, gold)
    assert 0.0 <= result["citation_accuracy"] <= 1.0
    assert 0.0 <= result["answer_evidence_accuracy"] <= 1.0
    assert result["n"] == len(gold)
    assert len(result["per_question"]) == len(gold)
    keys = {
        "id", "expected_evidence_found", "expected_answer_evidence_found",
        "lexical_overlap", "predicted_evidence_found", "cited_clause_numbers",
    }
    for row in result["per_question"]:
        assert set(row) == keys


def test_predicted_evidence_matches_expected_answer_outcome(pipeline, gold):
    result = run_eval.evaluate_answers(pipeline, gold)
    by_id = {e["id"]: e for e in gold}
    for row in result["per_question"]:
        entry = by_id[row["id"]]
        assert row["predicted_evidence_found"] is entry["expected_answer_evidence_found"], row["id"]


def test_no_answer_without_lexical_overlap_is_not_found(pipeline, gold):
    # Assert only on no-answer questions with lexical_overlap False: with overlap, BM25
    # may legitimately surface a clause (the /analyze category gate handles that case).
    targets = [e for e in gold if not e["expected_evidence_found"] and not e["lexical_overlap"]]
    assert len(targets) >= 2
    for entry in targets:
        response = pipeline.answer(entry["contract_id"], entry["question"])
        assert response.evidence_found is False, entry["id"]
        assert response.citations == []


def test_answerable_questions_get_verified_citations(pipeline, gold):
    result = run_eval.evaluate_answers(pipeline, gold)
    answerable = [r for r in result["per_question"] if r["expected_evidence_found"]]
    assert answerable
    assert all(r["predicted_evidence_found"] and r["cited_clause_numbers"] for r in answerable)
    assert result["citation_accuracy"] > 0.8


def test_category_gated_no_answer_is_handled_by_analyze(retriever, settings):
    # 'late delivery penalties' on CTR noanswer matches its delivery clause through BM25
    # (so /ask may find evidence), but the category gate of /analyze requires 'penalties'.
    analyzer = ContractAnalyzer(retriever, None, settings)
    discrepancy = Discrepancy(
        discrepancy_id="D-LATE",
        type="late_delivery",
        description="Delivery arrived 5 days late",
    )
    [item] = analyzer.analyze(NOANS, [discrepancy])
    assert item.status == "no_relevant_clause"
    assert item.citations == []
    assert item.human_validation_required is True


# --- results directory and CLI -------------------------------------------------------


def test_results_gitignore_ignores_generated_files():
    path = Path(run_eval.__file__).resolve().parent / "results" / ".gitignore"
    lines = path.read_text(encoding="utf-8").splitlines()
    assert "*" in lines
    assert "!.gitignore" in lines


def test_main_writes_valid_json(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(run_eval, "RESULTS_DIR", tmp_path / "results")
    assert run_eval.main([]) == 0
    printed = json.loads(capsys.readouterr().out)
    assert printed["label"] == "embedder: fake (not a model benchmark)"
    comparison = json.loads(
        (tmp_path / "results" / "mode_comparison.json").read_text(encoding="utf-8")
    )
    answers = json.loads((tmp_path / "results" / "answer_eval.json").read_text(encoding="utf-8"))
    assert comparison["best_mode"] in ("vector", "keyword", "hybrid")
    assert comparison["label"] == "embedder: fake (not a model benchmark)"
    assert len(answers["per_question"]) == answers["n"]
    assert answers["label"] == comparison["label"]


def test_main_rejects_unknown_embedder(capsys):
    assert run_eval.main(["--embedder", "nope"]) == 2
