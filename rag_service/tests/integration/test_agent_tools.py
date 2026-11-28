"""Agent <-> tools: ContractTools and the Semantic Kernel plugin with a real Ollama LLM.

The analyzer's statuses, parameters and citations are deterministic; the LLM may only
rephrase the reasoning summary. These tests check that the real model is called and
that the structured, verified output is unaffected.
"""

import json

import pytest

_FR = "CTR-IT-AGENT-FR"
_NOANS = "CTR-IT-AGENT-NOANS"


@pytest.fixture
def agent_env(ollama_service, samples_dir):
    """Tools backed by in-memory stores and a counting wrapper around the real OllamaClient."""
    from rag_service.app.agent.analysis import ContractAnalyzer
    from rag_service.app.agent.tools import ContractTools
    from rag_service.app.embeddings.fake import FakeEmbedder
    from rag_service.app.indexing import run_ingestion
    from rag_service.app.ingestion.loader import SampleSource
    from rag_service.app.rag.ollama_client import OllamaClient
    from rag_service.app.retrieval.fulltext import InMemoryFullTextIndex
    from rag_service.app.retrieval.hybrid import HybridRetriever
    from rag_service.app.retrieval.vector_store import InMemoryVectorStore

    class CountingOllama(OllamaClient):
        calls = 0

        def _generate(self, prompt, temperature, max_tokens=None):
            type(self).calls += 1
            return super()._generate(prompt, temperature, max_tokens)

    settings = ollama_service.settings
    embedder = FakeEmbedder(dim=settings.EMBEDDING_DIM)
    vector_store = InMemoryVectorStore()
    fulltext = InMemoryFullTextIndex(settings)
    for contract_id, supplier, file_name in (
        (_FR, "SUP-001", "contract_fr_001.txt"),
        (_NOANS, "SUP-004", "contract_noanswer_001.txt"),
    ):
        run_ingestion(
            contract_id, supplier, SampleSource(samples_dir, file_name),
            embedder, vector_store, fulltext, settings, language="fr",
        )
    retriever = HybridRetriever(embedder, vector_store, fulltext, settings)
    llm = CountingOllama(ollama_service.url, settings=settings)
    tools = ContractTools(retriever, ContractAnalyzer(retriever, llm, settings))

    class Env:
        pass

    env = Env()
    env.tools = tools
    env.llm = CountingOllama
    env.vector_store = vector_store
    try:
        yield env
    finally:
        for contract_id in (_FR, _NOANS):
            vector_store.delete_contract(contract_id)
            fulltext.delete_contract(contract_id)


@pytest.fixture
def discrepancies(samples_dir):
    return json.loads((samples_dir / "mock_discrepancies.json").read_text(encoding="utf-8"))


def _chunk_texts(env, contract_id):
    return {c.chunk_id: c for c in env.vector_store.get_clauses(contract_id)}


@pytest.mark.integration
def test_analyze_with_real_ollama_gives_supported_statuses_and_verified_citations(
    agent_env, discrepancies
):
    from rag_service.app.api.schemas import AnalyzeResponse
    from rag_service.app.rag.citations import quote_in_chunk

    out = agent_env.tools.analyze_discrepancies(_FR, discrepancies)
    response = AnalyzeResponse.model_validate(out)
    assert agent_env.llm.calls == len(discrepancies)  # one real generation per summary

    by_type = {item.type: item for item in response.items}
    assert {i.status for i in response.items} == {"supported_by_clause"}
    assert by_type["late_delivery"].extracted_parameters["penalty_rate_percent"] == "0.5"
    assert "tolerance_percent" in by_type["quantity_over_po"].extracted_parameters

    chunks = _chunk_texts(agent_env, _FR)
    for item in response.items:
        assert item.human_validation_required is True
        assert item.missing_evidence == []
        assert item.reasoning_summary.strip()
        assert item.citations
        for citation in item.citations:
            chunk = chunks[citation.chunk_id]
            assert quote_in_chunk(citation.quote, chunk.text)
            assert citation.clause_number == chunk.clause_number
            assert chunk.page_start <= citation.page <= chunk.page_end


@pytest.mark.integration
def test_missing_evidence_is_reported_with_real_ollama(agent_env, discrepancies):
    late = next(d for d in discrepancies if d["type"] == "late_delivery")
    out = agent_env.tools.analyze_discrepancies(_NOANS, [late])
    [item] = out["items"]
    assert item["status"] == "no_relevant_clause"
    assert item["citations"] == []
    assert item["extracted_parameters"] == {}
    assert item["missing_evidence"]
    assert item["human_validation_required"] is True
    assert item["reasoning_summary"].strip()


@pytest.mark.integration
def test_search_and_get_clause_tools_return_verifiable_clauses(agent_env):
    from rag_service.app.api.schemas import ClauseOut, SearchResponse

    search = SearchResponse.model_validate(
        agent_env.tools.search_clauses(_FR, "délai de paiement des factures", top_k=3)
    )
    assert search.evidence_found is True
    chunks = _chunk_texts(agent_env, _FR)
    for hit in search.results:
        assert hit.text == chunks[hit.chunk_id].text
        assert hit.page == chunks[hit.chunk_id].page_start

    clause = ClauseOut.model_validate(agent_env.tools.get_clause(_FR, "5.1"))
    assert clause.page_start == 2
    assert "quarante-cinq (45) jours" in clause.text
    params = agent_env.tools.extract_clause_parameters(clause.text, "payment_terms")
    assert params["parameters"]["payment_term_days"] == "45"


@pytest.mark.integration
def test_semantic_kernel_plugin_invokes_tools_with_real_ollama(agent_env, discrepancies):
    pytest.importorskip("semantic_kernel")
    import asyncio

    from semantic_kernel import Kernel
    from semantic_kernel.functions import KernelArguments

    from rag_service.app.agent.sk_plugin import DEFAULT_PLUGIN_NAME, register_plugin
    from rag_service.app.api.schemas import AnalyzeResponse
    from rag_service.app.rag.citations import quote_in_chunk

    kernel = Kernel()
    register_plugin(kernel, agent_env.tools)

    async def invoke(function_name, **arguments):
        result = await kernel.invoke(
            plugin_name=DEFAULT_PLUGIN_NAME,
            function_name=function_name,
            arguments=KernelArguments(**arguments),
        )
        return json.loads(str(result))

    analysis = AnalyzeResponse.model_validate(
        asyncio.run(
            invoke(
                "analyze_discrepancies",
                contract_id=_FR,
                discrepancies=json.dumps(discrepancies),
            )
        )
    )
    assert agent_env.llm.calls == len(discrepancies)
    assert {i.status for i in analysis.items} == {"supported_by_clause"}
    chunks = _chunk_texts(agent_env, _FR)
    for item in analysis.items:
        assert item.human_validation_required is True
        assert item.citations
        for citation in item.citations:
            assert quote_in_chunk(citation.quote, chunks[citation.chunk_id].text)

    clause = asyncio.run(invoke("get_clause", contract_id=_FR, clause_number="5.1"))
    assert clause["clause_number"] == "5.1"
    assert asyncio.run(invoke("get_clause", contract_id=_FR, clause_number="99.9")) is None
    failure = asyncio.run(
        invoke("analyze_discrepancies", contract_id=_FR, discrepancies="not json")
    )
    assert "error" in failure
