"""E3-S2-03 — Contract-evidence request builder and mock/HTTP client for rag_service."""

from __future__ import annotations

import json
import urllib.request
from pathlib import Path
from typing import Protocol

from reconciliation_service.app.schemas.contract import (
    SUPPORTED_RAG_TYPES,
    ContractAnalyzeRequest,
    ContractAnalyzeResponse,
    ContractDiscrepancyItem,
)
from reconciliation_service.app.schemas.report import Finding

DEFAULT_MOCK_RESPONSE = (
    Path(__file__).resolve().parents[3] / "rag_service" / "data" / "samples" / "mock_analysis_response.json"
)

# REVISE: Keep mapped types aligned with rag_service supported discrepancy types.
_TYPE_ALIASES: dict[str, str] = {
    "price_variance": "price_variance",
    "late_delivery": "late_delivery",
    "quantity_over_po": "quantity_over_po",
    "discount": "discount",
    "transport": "transport",
    "tax": "tax",
    "payment_terms": "payment_terms",
}


def map_discrepancy_type_for_rag(finding_type: str) -> str | None:
    """Map an internal finding type to a supported rag_service /analyze type, or None if deterministic-only."""
    mapped = _TYPE_ALIASES.get(finding_type)
    if mapped in SUPPORTED_RAG_TYPES:
        return mapped
    return None


def build_analyze_request(findings: list[Finding], supplier_id: str) -> ContractAnalyzeRequest:
    """Build a ContractAnalyzeRequest from reconciliation findings."""
    items: list[ContractDiscrepancyItem] = []
    for f in findings:
        rag_type = map_discrepancy_type_for_rag(f.type)
        if rag_type is None:
            continue
        items.append(
            ContractDiscrepancyItem(
                discrepancy_id=f.discrepancy_id,
                type=rag_type,
                description=f.explanation,
                supplier_id=supplier_id,
            )
        )
    return ContractAnalyzeRequest(supplier_id=supplier_id, discrepancies=items)


class ContractClient(Protocol):
    """Interface for calling Engineer 2's contract analysis service (mock or HTTP)."""

    def analyze(self, contract_id: str, request: ContractAnalyzeRequest) -> ContractAnalyzeResponse: ...


# REVISE: Use HttpContractClient (or Semantic Kernel plugin in Sprint 4) for live rag_service calls.
class MockContractClient:
    """Reads a local mock_analysis_response.json fixture instead of calling HTTP."""

    def __init__(self, response_path: Path = DEFAULT_MOCK_RESPONSE) -> None:
        self._response_path = response_path

    def analyze(self, contract_id: str, request: ContractAnalyzeRequest) -> ContractAnalyzeResponse:
        raw = json.loads(self._response_path.read_text(encoding="utf-8"))
        parsed = ContractAnalyzeResponse.model_validate(raw)
        requested_ids = {d.discrepancy_id for d in request.discrepancies}
        filtered = [item for item in parsed.items if item.discrepancy_id in requested_ids]
        return ContractAnalyzeResponse(contract_id=contract_id, items=filtered, mock=True)


class HttpContractClient:
    """Calls Engineer 2's live FastAPI endpoint POST /contracts/{contract_id}/analyze."""

    def __init__(self, base_url: str = "http://127.0.0.1:8000", timeout: float = 120.0) -> None:
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout

    def analyze(self, contract_id: str, request: ContractAnalyzeRequest) -> ContractAnalyzeResponse:
        url = f"{self._base_url}/contracts/{contract_id}/analyze"
        data = request.model_dump_json().encode("utf-8")
        req = urllib.request.Request(
            url,
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=self._timeout) as resp:
            body = resp.read().decode("utf-8")
        return ContractAnalyzeResponse.model_validate_json(body)
