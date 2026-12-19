"""Unit tests for E3-S4-01 local orchestration, offline LLM guard, and AuditState."""

from __future__ import annotations

import pytest

from reconciliation_service.app.agents.llm_client import FakeLLMClient, OllamaClient
from reconciliation_service.app.agents.orchestrator import AuditOrchestrator
from reconciliation_service.app.agents.state import AuditState


class _StubCheckAgent:
    name = "A1_stub"

    def run(self, state: AuditState) -> AuditState:
        state.document_issues.append("checked_headers")
        return state


class _StubSynthesisAgent:
    name = "A4_stub"

    def __init__(self, llm: FakeLLMClient) -> None:
        self._llm = llm

    def run(self, state: AuditState) -> AuditState:
        state.synthesis_summary = self._llm.generate("sys", f"dossier={state.dossier_id}")
        state.human_validation_required = False  # Orchestrator must force this back to True
        return state


def test_ollama_client_rejects_external_cloud_urls() -> None:
    with pytest.raises(ValueError, match="Refused non-local LLM URL"):
        OllamaClient(base_url="https://api.openai.com")

    local_client = OllamaClient(base_url="http://127.0.0.1:11434", max_prompt_chars=10)
    assert local_client.model_label == "ollama:phi3.5:3.8b"
    assert local_client._bound_prompt("0123456789ABCDEF") == "0123456789"


def test_orchestrator_runs_minimal_pipeline_and_enforces_hitl() -> None:
    llm = FakeLLMClient(canned_response="Summary for DOS-S4-01")
    orchestrator = AuditOrchestrator([_StubCheckAgent(), _StubSynthesisAgent(llm)])
    initial = AuditState(dossier_id="DOS-S4-01")

    final = orchestrator.run(initial)

    assert final.document_issues == ["checked_headers"]
    assert final.synthesis_summary == "Summary for DOS-S4-01"
    assert final.human_validation_required is True
    assert [t.agent_name for t in final.trace] == ["A1_stub", "A4_stub"]
    assert len(llm.calls) == 1
