"""Pydantic v2 schemas for Engineer 2's rag_service /analyze interface."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

SUPPORTED_RAG_TYPES = frozenset(
    {
        "price_variance",
        "late_delivery",
        "quantity_over_po",
        "discount",
        "transport",
        "tax",
        "payment_terms",
    }
)

ContractAnalysisStatus = Literal[
    "supported_by_clause",
    "contradicted_by_clause",
    "ambiguous",
    "no_relevant_clause",
]


class ContractCitation(BaseModel):
    """Exact clause citation returned by rag_service."""

    clause_number: str
    page: int = Field(ge=1)
    quote: str
    chunk_id: str | None = None
    final_score: float | None = None


class ContractDiscrepancyItem(BaseModel):
    """Single discrepancy sent to POST /contracts/{contract_id}/analyze."""

    discrepancy_id: str
    type: str
    description: str
    supplier_id: str


class ContractAnalyzeRequest(BaseModel):
    """Request payload for POST /contracts/{contract_id}/analyze."""

    supplier_id: str
    discrepancies: list[ContractDiscrepancyItem] = Field(default_factory=list)


class ContractAnalysisItem(BaseModel):
    """Per-discrepancy analysis returned by rag_service."""

    discrepancy_id: str
    type: str
    status: ContractAnalysisStatus
    extracted_parameters: dict[str, str | int | float] = Field(default_factory=dict)
    citations: list[ContractCitation] = Field(default_factory=list)
    reasoning_summary: str = ""
    missing_evidence: list[str] = Field(default_factory=list)
    human_validation_required: bool = True


class ContractAnalyzeResponse(BaseModel):
    """Response payload from POST /contracts/{contract_id}/analyze."""

    contract_id: str
    items: list[ContractAnalysisItem] = Field(default_factory=list)
    mock: bool = False
