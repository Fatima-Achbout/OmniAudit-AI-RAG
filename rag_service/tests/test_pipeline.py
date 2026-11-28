import json
import logging

import pytest

from rag_service.app.api.schemas import AskResponse
from rag_service.app.embeddings.fake import FakeEmbedder
from rag_service.app.indexing import run_ingestion
from rag_service.app.ingestion.loader import SampleSource
from rag_service.app.rag.llm import FakeLLMClient, LLMClient
from rag_service.app.rag.pipeline import (
    LIMITATIONS,
    NOT_FOUND_ANSWER,
    RagError,
    RagPipeline,
    build_pipeline,
    main,
)
from rag_service.app.retrieval.fulltext import InMemoryFullTextIndex
from rag_service.app.retrieval.hybrid import HybridRetriever
from rag_service.app.retrieval.vector_store import InMemoryVectorStore

CONTRACT_ID = "CTR-EN-001"
PAYMENT_Q = "What is the payment deadline?"


@pytest.fixture
def settings(settings_factory):
    return settings_factory()


@pytest.fixture
def retriever(settings, samples_dir):
    embedder = FakeEmbedder()
    vs = InMemoryVectorStore()
    ft = InMemoryFullTextIndex(settings)
    run_ingestion(
        CONTRACT_ID, "SUP-002", SampleSource(samples_dir, "contract_en_001.txt"),
        embedder, vs, ft, settings, language="en",
    )
    return HybridRetriever(embedder, vs, ft, settings)


class SpyLLM(LLMClient):
    """Returns scripted replies (the last one repeats) and counts calls."""

    def __init__(self, replies, name="spy-llm@v1"):
        self.replies = list(replies)
        self.calls = 0
        self._name = name

    @property
    def model_name(self):
        return self._name

    def _generate(self, prompt, temperature, max_tokens=None):
        reply = self.replies[min(self.calls, len(self.replies) - 1)]
        self.calls += 1
        return reply(prompt) if callable(reply) else reply


def _fake_reply(prompt):
    return FakeLLMClient()._generate(prompt, 0.0)


def test_payment_question_is_grounded(retriever, settings):
    pipeline = build_pipeline(settings, retriever, FakeLLMClient())
    assert isinstance(pipeline, RagPipeline)
    response = pipeline.answer(CONTRACT_ID, PAYMENT_Q)
    AskResponse.model_validate(response.model_dump())
    assert response.evidence_found is True
    assert response.contract_id == CONTRACT_ID
    assert response.question == PAYMENT_Q
    assert response.limitations == LIMITATIONS
    citation = response.citations[0]
    chunks, _ = retriever.search(CONTRACT_ID, PAYMENT_Q)
    chunk = next(c for c in chunks if c.chunk_id == citation.chunk_id)
    assert citation.quote in chunk.text
    assert citation.page == chunk.page
    assert citation.clause_number == chunk.clause_number
    assert response.confidence <= citation.final_score <= 1.0


def test_model_info_names_models_actually_used(retriever, settings):
    info = RagPipeline(retriever, FakeLLMClient(), settings).answer(
        CONTRACT_ID, PAYMENT_Q
    ).model_info
    assert info.embedding == "fake-embedder@v1"
    assert info.llm == "fake-llm@v1"
    assert info.retrieval_config == settings.RETRIEVAL_CONFIG_VERSION

    stub = SpyLLM([_fake_reply], name=settings.LLM_OLLAMA_TAG)
    info = RagPipeline(retriever, stub, settings).answer(CONTRACT_ID, PAYMENT_Q).model_info
    assert info.llm == "phi-3.5-mini-q4"


def test_off_topic_question_does_not_call_llm(retriever, settings):
    spy = SpyLLM([_fake_reply])
    response = RagPipeline(retriever, spy, settings).answer(
        CONTRACT_ID, "zxqv wblorp quuxfrob"
    )
    assert spy.calls == 0
    assert response.evidence_found is False
    assert response.citations == []
    assert response.confidence == 0.0
    assert response.answer == NOT_FOUND_ANSWER
    assert response.limitations == "Interpretation requires human validation."


def test_fenced_json_is_repaired(retriever, settings):
    def fenced(prompt):
        return "Here you go:\n```json\n" + _fake_reply(prompt) + "\n```\nDone."

    spy = SpyLLM([fenced])
    response = RagPipeline(retriever, spy, settings).answer(CONTRACT_ID, PAYMENT_Q)
    assert spy.calls == 1
    assert response.evidence_found is True
    assert response.citations


def test_garbage_is_retried_then_raises(retriever, settings_factory, samples_dir):
    settings = settings_factory(LLM_MAX_RETRIES=2)
    retriever.settings = settings
    spy = SpyLLM(["not json at all {"])
    with pytest.raises(RagError):
        RagPipeline(retriever, spy, settings).answer(CONTRACT_ID, PAYMENT_Q)
    assert spy.calls == 1 + settings.LLM_MAX_RETRIES


def test_retry_recovers_after_garbage(retriever, settings):
    spy = SpyLLM(["garbage", _fake_reply])
    response = RagPipeline(retriever, spy, settings).answer(CONTRACT_ID, PAYMENT_Q)
    assert spy.calls == 2
    assert response.evidence_found is True


def test_schema_invalid_json_is_not_returned(retriever, settings):
    bad = json.dumps({"answer": "x", "evidence_found": True, "confidence": 7, "citations": []})
    spy = SpyLLM([bad])
    with pytest.raises(RagError):
        RagPipeline(retriever, spy, settings).answer(CONTRACT_ID, PAYMENT_Q)
    assert spy.calls == 1 + settings.LLM_MAX_RETRIES


def test_fabricated_citation_is_dropped(retriever, settings):
    def fabricated(prompt):
        data = json.loads(_fake_reply(prompt))
        data["citations"][0]["quote"] = "Late payments incur a penalty of twenty percent."
        return json.dumps(data)

    response = RagPipeline(retriever, SpyLLM([fabricated]), settings).answer(
        CONTRACT_ID, PAYMENT_Q
    )
    assert response.evidence_found is False
    assert response.citations == []
    assert response.confidence == 0.0
    assert response.answer == NOT_FOUND_ANSWER


def test_wrong_page_citation_is_dropped(retriever, settings):
    def wrong_page(prompt):
        data = json.loads(_fake_reply(prompt))
        data["citations"][0]["page"] = 99
        return json.dumps(data)

    response = RagPipeline(retriever, SpyLLM([wrong_page]), settings).answer(
        CONTRACT_ID, PAYMENT_Q
    )
    assert response.evidence_found is False


def test_confidence_is_clamped_to_best_cited_score(retriever, settings):
    def overconfident(prompt):
        data = json.loads(_fake_reply(prompt))
        data["confidence"] = 1.0
        return json.dumps(data)

    response = RagPipeline(retriever, SpyLLM([overconfident]), settings).answer(
        CONTRACT_ID, PAYMENT_Q
    )
    assert response.evidence_found is True
    assert response.confidence <= max(c.final_score for c in response.citations)
    assert response.confidence == min(1.0, max(c.final_score for c in response.citations))


def test_server_values_override_llm_values(retriever, settings):
    def tampered(prompt):
        data = json.loads(_fake_reply(prompt))
        data.update(
            contract_id="OTHER", question="other", limitations="Certain.",
            model_info={"embedding": "x", "llm": "y", "retrieval_config": "z"},
        )
        return json.dumps(data)

    response = RagPipeline(retriever, SpyLLM([tampered]), settings).answer(
        CONTRACT_ID, PAYMENT_Q
    )
    assert response.contract_id == CONTRACT_ID
    assert response.question == PAYMENT_Q
    assert response.limitations == LIMITATIONS
    assert response.model_info.llm == "spy-llm@v1"


def test_answer_is_logged(retriever, settings, caplog):
    with caplog.at_level(logging.INFO, logger="rag_service.app.rag.pipeline"):
        RagPipeline(retriever, FakeLLMClient(), settings).answer(CONTRACT_ID, PAYMENT_Q)
    text = caplog.text
    assert "model_fingerprint=embedding=fake-embedder@v1" in text
    assert CONTRACT_ID in text
    assert "evidence_found=True" in text
    assert "5.1" in text


def test_main_writes_valid_response(tmp_path):
    out = tmp_path / "a.json"
    code = main(["contract_en_001.txt", "--question", PAYMENT_Q, "--output", str(out)])
    assert code == 0
    response = AskResponse.model_validate(json.loads(out.read_text(encoding="utf-8")))
    assert response.evidence_found is True
    assert response.contract_id == CONTRACT_ID


def test_main_rejects_unknown_sample(tmp_path, capsys):
    code = main(["missing_file.txt", "--question", "x", "--output", str(tmp_path / "b.json")])
    assert code != 0
    assert not (tmp_path / "b.json").exists()
