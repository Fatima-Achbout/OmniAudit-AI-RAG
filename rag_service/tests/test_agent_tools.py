import json
import sys
import types

import pytest

from rag_service.app.agent import sk_plugin, tools
from rag_service.app.agent.tools import TOOL_SPECS, ContractTools, build_tools, main
from rag_service.app.api.schemas import AnalyzeResponse, ClauseOut, SearchResponse
from rag_service.app.config import Settings
from rag_service.app.embeddings.fake import FakeEmbedder
from rag_service.app.indexing import run_ingestion
from rag_service.app.ingestion.loader import SampleSource
from rag_service.app.retrieval.fulltext import InMemoryFullTextIndex
from rag_service.app.retrieval.hybrid import HybridRetriever
from rag_service.app.retrieval.vector_store import InMemoryVectorStore

FR = "CTR-FR-001"


@pytest.fixture(scope="module")
def tool_set(samples_dir_mod):
    settings = Settings.from_env({})
    embedder = FakeEmbedder()
    vs = InMemoryVectorStore()
    ft = InMemoryFullTextIndex(settings)
    run_ingestion(
        FR, "SUP-001", SampleSource(samples_dir_mod, "contract_fr_001.txt"),
        embedder, vs, ft, settings, language="fr",
    )
    return build_tools(HybridRetriever(embedder, vs, ft, settings), settings)


@pytest.fixture(scope="module")
def samples_dir_mod():
    from pathlib import Path

    return Path(__file__).resolve().parents[1] / "data" / "samples"


@pytest.fixture(scope="module")
def discrepancies(samples_dir_mod):
    return json.loads(
        (samples_dir_mod / "mock_discrepancies.json").read_text(encoding="utf-8")
    )


def test_search_clauses_schema_valid(tool_set):
    out = tool_set.search_clauses(FR, "délai de paiement", top_k=3)
    response = SearchResponse.model_validate(out)
    assert response.contract_id == FR
    assert response.mode == "hybrid"
    assert 1 <= len(response.results) <= 3
    assert response.evidence_found is True


def test_search_clauses_modes_and_categories(tool_set):
    out = tool_set.search_clauses(FR, "paiement", mode="keyword", categories=["payment_terms"])
    assert SearchResponse.model_validate(out).mode == "keyword"


def test_search_clauses_rejects_invalid_input(tool_set):
    with pytest.raises(ValueError):
        tool_set.search_clauses(FR, "x", top_k=0)
    with pytest.raises(ValueError):
        tool_set.search_clauses(FR, "x", categories=["nope"])
    with pytest.raises(ValueError):
        tool_set.search_clauses(FR, "   ")


def test_get_clause_returns_clause_5_1(tool_set):
    out = tool_set.get_clause(FR, "5.1")
    clause = ClauseOut.model_validate(out)
    assert clause.clause_number == "5.1"
    assert clause.text.strip()


def test_get_clause_missing_is_none(tool_set):
    assert tool_set.get_clause(FR, "99.9") is None
    assert tool_set.get_clause("UNKNOWN", "5.1") is None


def test_extract_clause_parameters(tool_set):
    text = "Les factures sont payables à quarante-cinq (45) jours à compter de la date de facture."
    out = tool_set.extract_clause_parameters(text, "payment_terms")
    assert out["dtype"] == "payment_terms"
    assert isinstance(out["parameters"], dict)
    assert out["parameters"].get("payment_term_days") == "45"
    assert tool_set.extract_clause_parameters("Texte sans chiffres.", "unknown")["parameters"] == {}


def test_analyze_discrepancies_validates(tool_set, discrepancies):
    out = tool_set.analyze_discrepancies(FR, discrepancies)
    response = AnalyzeResponse.model_validate(out)
    assert response.contract_id == FR
    assert len(response.items) == len(discrepancies)
    assert all(i.human_validation_required for i in response.items)
    json.dumps(out)


def test_analyze_discrepancies_rejects_invalid(tool_set):
    with pytest.raises(ValueError):
        tool_set.analyze_discrepancies(FR, [])
    with pytest.raises(ValueError):
        tool_set.analyze_discrepancies(FR, [{"type": "tax"}])


def test_tool_specs_match_methods():
    names = [spec["name"] for spec in TOOL_SPECS]
    assert names == [
        "search_clauses", "get_clause", "extract_clause_parameters", "analyze_discrepancies",
    ]
    for spec in TOOL_SPECS:
        assert callable(getattr(ContractTools, spec["name"]))
        assert spec["description"]
        assert spec["parameters"]["type"] == "object"
        assert set(spec["parameters"]["required"]) <= set(spec["parameters"]["properties"])
    json.dumps(TOOL_SPECS)


def test_sk_plugin_import_error_without_semantic_kernel(monkeypatch, tool_set):
    monkeypatch.setitem(sys.modules, "semantic_kernel", None)
    monkeypatch.delitem(sys.modules, "semantic_kernel.functions", raising=False)
    with pytest.raises(ImportError, match="pip install semantic-kernel"):
        sk_plugin.build_sk_plugin(tool_set)


def _install_fake_sk(monkeypatch):
    """Minimal stand-in for semantic_kernel.functions.kernel_function."""
    sk = types.ModuleType("semantic_kernel")
    functions = types.ModuleType("semantic_kernel.functions")

    def kernel_function(name=None, description=None):
        def decorate(fn):
            fn.__kernel_function__ = True
            fn.__kernel_function_name__ = name
            return fn

        return decorate

    functions.kernel_function = kernel_function
    sk.functions = functions
    monkeypatch.setitem(sys.modules, "semantic_kernel", sk)
    monkeypatch.setitem(sys.modules, "semantic_kernel.functions", functions)


def test_plugin_delegates_with_stand_in_decorator(monkeypatch, tool_set, discrepancies):
    _install_fake_sk(monkeypatch)
    plugin = sk_plugin.build_sk_plugin(tool_set)
    for name in (s["name"] for s in TOOL_SPECS):
        assert getattr(plugin, name).__kernel_function__ is True
    search = json.loads(plugin.search_clauses(FR, "délai de paiement", 3, "hybrid", "payment_terms"))
    SearchResponse.model_validate(search)
    assert json.loads(plugin.get_clause(FR, "99.9")) is None
    assert json.loads(plugin.get_clause(FR, "5.1"))["clause_number"] == "5.1"
    analysis = AnalyzeResponse.model_validate(
        json.loads(plugin.analyze_discrepancies(FR, json.dumps(discrepancies)))
    )
    assert all(i.human_validation_required for i in analysis.items)
    assert "error" in json.loads(plugin.analyze_discrepancies(FR, "not json"))
    assert "error" in json.loads(plugin.search_clauses(FR, "x", 0))
    assert "parameters" in json.loads(plugin.extract_clause_parameters("délai de 30 jours", "payment_terms"))


def test_register_plugin_uses_kernel(monkeypatch, tool_set):
    _install_fake_sk(monkeypatch)

    class FakeKernel:
        def __init__(self):
            self.added = []

        def add_plugin(self, plugin, plugin_name=None):
            self.added.append((plugin, plugin_name))

    kernel = FakeKernel()
    plugin = sk_plugin.register_plugin(kernel, tool_set)
    assert kernel.added == [(plugin, "contract_audit")]
    sk_plugin.register_plugin(kernel, tool_set, name="other")
    assert kernel.added[-1][1] == "other"


def test_real_semantic_kernel_plugin(tool_set):
    pytest.importorskip("semantic_kernel")
    plugin = sk_plugin.build_sk_plugin(tool_set)
    SearchResponse.model_validate(json.loads(plugin.search_clauses(FR, "délai de paiement")))


def test_main_writes_valid_analysis(tmp_path):
    out = tmp_path / "sub" / "an.json"
    assert main(["contract_fr_001.txt", "--output", str(out)]) == 0
    response = AnalyzeResponse.model_validate(json.loads(out.read_text(encoding="utf-8")))
    assert response.items
    assert all(i.human_validation_required for i in response.items)


def test_main_custom_discrepancies_and_errors(tmp_path, capsys):
    custom = tmp_path / "d.json"
    custom.write_text(
        json.dumps([{"discrepancy_id": "D-9", "type": "tax", "description": "TVA incorrecte"}]),
        encoding="utf-8",
    )
    out = tmp_path / "o.json"
    assert main(["contract_fr_001.txt", "--discrepancies", str(custom), "--output", str(out)]) == 0
    assert [i["discrepancy_id"] for i in json.loads(out.read_text(encoding="utf-8"))["items"]] == ["D-9"]
    assert main(["../evil.txt"]) == 2
    assert main(["contract_fr_001.txt", "--discrepancies", str(tmp_path / "missing.json")]) == 2
    assert "error" in capsys.readouterr().err
    assert main([]) == 2


def test_module_exports():
    assert tools.main is main
