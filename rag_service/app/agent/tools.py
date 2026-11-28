"""Agent tools for the contract analysis agent (B8 Sprint 4, B5.6, B6).

``ContractTools`` exposes JSON-friendly functions (plain dicts in, plain dicts
out) that an agent can call. All outputs are validated with the schemas of
``app/api/schemas.py``. The tools never compute money: parameters are parsed
from clause text and ``human_validation_required`` is passed through unchanged.

Demo: ``python -m rag_service.app.agent.tools <sample_file_name> [--discrepancies PATH] [--output PATH]``
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

from rag_service.app.agent.analysis import ContractAnalyzer
from rag_service.app.agent.parameters import extract_parameters
from rag_service.app.api.schemas import (
    AnalyzeRequest,
    AnalyzeResponse,
    ClauseOut,
    RankedChunk,
    SearchRequest,
    SearchResponse,
)

_SEARCH_MODES = ["hybrid", "vector", "keyword"]

TOOL_SPECS: List[Dict[str, Any]] = [
    {
        "name": "search_clauses",
        "description": (
            "Search the clauses of a contract and return ranked chunks with scores. "
            "evidence_found is false when nothing reaches the relevance threshold."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "contract_id": {"type": "string", "description": "Contract identifier."},
                "query": {"type": "string", "description": "Search query text."},
                "top_k": {"type": "integer", "minimum": 1, "maximum": 50, "default": 5},
                "mode": {"type": "string", "enum": _SEARCH_MODES, "default": "hybrid"},
                "categories": {
                    "type": ["array", "null"],
                    "items": {"type": "string"},
                    "description": "Optional clause category filter.",
                },
            },
            "required": ["contract_id", "query"],
        },
    },
    {
        "name": "get_clause",
        "description": "Return one clause of a contract by clause number, or null if absent.",
        "parameters": {
            "type": "object",
            "properties": {
                "contract_id": {"type": "string", "description": "Contract identifier."},
                "clause_number": {"type": "string", "description": "Clause number, e.g. '5.1'."},
            },
            "required": ["contract_id", "clause_number"],
        },
    },
    {
        "name": "extract_clause_parameters",
        "description": (
            "Parse contractual parameters (days, rates, caps, tolerances) from clause "
            "text. Values are parsed literals, never computed amounts."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "text": {"type": "string", "description": "Clause text."},
                "dtype": {
                    "type": "string",
                    "description": "Discrepancy type, e.g. 'late_delivery'.",
                },
            },
            "required": ["text", "dtype"],
        },
    },
    {
        "name": "analyze_discrepancies",
        "description": (
            "Analyze discrepancies against a contract. Returns one item per discrepancy "
            "with status, parameters, citations and missing evidence. "
            "human_validation_required is always true."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "contract_id": {"type": "string", "description": "Contract identifier."},
                "discrepancies": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "discrepancy_id": {"type": "string"},
                            "type": {"type": "string"},
                            "description": {"type": "string"},
                            "supplier_id": {"type": ["string", "null"]},
                        },
                        "required": ["discrepancy_id", "type", "description"],
                    },
                },
            },
            "required": ["contract_id", "discrepancies"],
        },
    },
]


def _clamp01(value: Optional[float]) -> float:
    return min(1.0, max(0.0, float(value or 0.0)))


class ContractTools:
    def __init__(self, retriever: Any, analyzer: ContractAnalyzer) -> None:
        self.retriever = retriever
        self.analyzer = analyzer

    def search_clauses(
        self,
        contract_id: str,
        query: str,
        top_k: int = 5,
        mode: str = "hybrid",
        categories: Optional[Sequence[str]] = None,
    ) -> Dict[str, Any]:
        """Return a ``SearchResponse``-shaped dict. Invalid input raises ValueError."""
        request = SearchRequest(
            query=query,
            top_k=top_k,
            mode=mode,
            categories=list(categories) if categories else None,
        )
        results, evidence_found = self.retriever.search(
            contract_id,
            request.query,
            top_k=request.top_k,
            mode=request.mode,
            categories=request.categories,
        )
        response = SearchResponse(
            contract_id=contract_id,
            mode=request.mode,
            results=[
                RankedChunk(
                    chunk_id=r.chunk_id,
                    clause_number=r.clause_number,
                    page=r.page,
                    text=r.text,
                    vector_score=_clamp01(r.vector_score),
                    keyword_score=_clamp01(r.keyword_score),
                    final_score=_clamp01(r.final_score),
                )
                for r in results
            ],
            evidence_found=bool(evidence_found),
        )
        return response.model_dump()

    def get_clause(self, contract_id: str, clause_number: str) -> Optional[Dict[str, Any]]:
        """Return the first chunk of the clause as a ``ClauseOut`` dict, or None."""
        wanted = clause_number.strip()
        for chunk in self.retriever.vector_store.get_clauses(contract_id):
            if chunk.clause_number == wanted:
                return ClauseOut(
                    clause_number=chunk.clause_number,
                    title=chunk.title,
                    text=chunk.text,
                    page_start=chunk.page_start,
                    page_end=chunk.page_end,
                    categories=list(chunk.categories),
                    parent_clause=chunk.parent_clause,
                    chunk_id=chunk.chunk_id,
                    chunk_index=chunk.chunk_index,
                ).model_dump()
        return None

    def extract_clause_parameters(self, text: str, dtype: str) -> Dict[str, Any]:
        """Return ``{"dtype", "parameters"}`` with parameters parsed from the text."""
        return {"dtype": dtype, "parameters": dict(extract_parameters(text, dtype))}

    def analyze_discrepancies(
        self, contract_id: str, discrepancies: Sequence[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Return an ``AnalyzeResponse``-shaped dict. Invalid input raises ValueError."""
        request = AnalyzeRequest(discrepancies=list(discrepancies))
        items = self.analyzer.analyze(contract_id, request.discrepancies)
        return AnalyzeResponse(contract_id=contract_id, items=items).model_dump()


def build_tools(retriever: Any, settings: Any) -> ContractTools:
    """Build ContractTools with a deterministic analyzer (no LLM)."""
    return ContractTools(retriever, ContractAnalyzer(retriever, None, settings))


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m rag_service.app.agent.tools",
        description="Index a sample contract and analyze discrepancies against it.",
    )
    parser.add_argument("sample_file_name")
    parser.add_argument("--discrepancies", default=None)
    parser.add_argument("--output", default=None)
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code) if isinstance(exc.code, int) else 2

    from rag_service.app.config import get_settings
    from rag_service.app.embeddings.fake import FakeEmbedder
    from rag_service.app.indexing import run_ingestion
    from rag_service.app.ingestion.loader import (
        SampleSource,
        load_manifest,
        resolve_sample_path,
    )
    from rag_service.app.retrieval.fulltext import InMemoryFullTextIndex
    from rag_service.app.retrieval.hybrid import HybridRetriever
    from rag_service.app.retrieval.vector_store import InMemoryVectorStore

    settings = get_settings()
    try:
        path = resolve_sample_path(settings.SAMPLES_DIR, args.sample_file_name)
        entries = [e for e in load_manifest(settings.SAMPLES_DIR) if e["file"] == path.name]
        entry = entries[0] if entries else {}
        contract_id = entry.get("contract_id") or path.stem.upper().replace("_", "-")
        disc_path = (
            Path(args.discrepancies)
            if args.discrepancies
            else Path(settings.SAMPLES_DIR) / "mock_discrepancies.json"
        )
        discrepancies = json.loads(disc_path.read_text(encoding="utf-8"))
        if not isinstance(discrepancies, list):
            raise ValueError("discrepancies file must contain a JSON list")

        embedder = FakeEmbedder()
        vector_store = InMemoryVectorStore()
        fulltext_index = InMemoryFullTextIndex(settings)
        run_ingestion(
            contract_id,
            entry.get("supplier_id"),
            SampleSource(settings.SAMPLES_DIR, path.name),
            embedder,
            vector_store,
            fulltext_index,
            settings,
            language=entry.get("language"),
        )
        retriever = HybridRetriever(embedder, vector_store, fulltext_index, settings)
        tools = build_tools(retriever, settings)
        result = tools.analyze_discrepancies(contract_id, discrepancies)
    except (ValueError, OSError, ImportError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    payload = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output:
        out = Path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(payload + "\n", encoding="utf-8")
    else:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")
        print(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
