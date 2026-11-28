"""Semantic Kernel plugin wrapping ContractTools (B8 Sprint 4).

``semantic_kernel`` is imported lazily inside ``build_sk_plugin`` so this module
imports without it. Plugin methods take and return strings (JSON) and delegate
to ``ContractTools``. The plugin never computes money and returns
``human_validation_required`` exactly as the tools produce it.
"""

import json
from typing import Any, Dict, List, Optional

from rag_service.app.agent.tools import ContractTools

DEFAULT_PLUGIN_NAME = "contract_audit"


def _dump(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False)


def _error(exc: Exception) -> str:
    return _dump({"error": str(exc)})


def _parse_categories(raw: str) -> Optional[List[str]]:
    """Accept '' (no filter), a JSON list, or a comma-separated string."""
    text = (raw or "").strip()
    if not text:
        return None
    if text.startswith("["):
        value = json.loads(text)
        if not isinstance(value, list) or not all(isinstance(v, str) for v in value):
            raise ValueError("categories must be a JSON list of strings")
        return value or None
    return [part.strip() for part in text.split(",") if part.strip()] or None


def build_sk_plugin(tools: ContractTools) -> Any:
    """Return a ``ContractAuditPlugin`` instance bound to ``tools``."""
    try:
        from semantic_kernel.functions import kernel_function
    except ImportError as exc:
        raise ImportError(
            "semantic-kernel is required for the Semantic Kernel plugin; "
            "install it with: python -m pip install semantic-kernel"
        ) from exc

    class ContractAuditPlugin:
        """Contract audit functions for an agent. All inputs and outputs are strings."""

        def __init__(self, contract_tools: ContractTools) -> None:
            self._tools = contract_tools

        @kernel_function(
            name="search_clauses",
            description="Search contract clauses; returns SearchResponse JSON.",
        )
        def search_clauses(
            self,
            contract_id: str,
            query: str,
            top_k: int = 5,
            mode: str = "hybrid",
            categories: str = "",
        ) -> str:
            try:
                return _dump(
                    self._tools.search_clauses(
                        contract_id, query, int(top_k), mode, _parse_categories(categories)
                    )
                )
            except ValueError as exc:
                return _error(exc)

        @kernel_function(
            name="get_clause",
            description="Get one clause by number; returns clause JSON or null.",
        )
        def get_clause(self, contract_id: str, clause_number: str) -> str:
            try:
                return _dump(self._tools.get_clause(contract_id, clause_number))
            except ValueError as exc:
                return _error(exc)

        @kernel_function(
            name="extract_clause_parameters",
            description="Parse contractual parameters from clause text; never computes amounts.",
        )
        def extract_clause_parameters(self, text: str, dtype: str) -> str:
            try:
                return _dump(self._tools.extract_clause_parameters(text, dtype))
            except ValueError as exc:
                return _error(exc)

        @kernel_function(
            name="analyze_discrepancies",
            description=(
                "Analyze a JSON list of discrepancies against a contract; returns "
                "AnalyzeResponse JSON. Human validation is always required."
            ),
        )
        def analyze_discrepancies(self, contract_id: str, discrepancies: str) -> str:
            try:
                data: Any = json.loads(discrepancies)
                if not isinstance(data, list):
                    raise ValueError("discrepancies must be a JSON list")
                return _dump(self._tools.analyze_discrepancies(contract_id, data))
            except ValueError as exc:  # includes JSON and pydantic validation errors
                return _error(exc)

    return ContractAuditPlugin(tools)


def register_plugin(kernel: Any, tools: ContractTools, name: str = DEFAULT_PLUGIN_NAME) -> Any:
    """Build the plugin and register it on ``kernel`` under ``name``."""
    plugin = build_sk_plugin(tools)
    kernel.add_plugin(plugin, plugin_name=name)
    return plugin
