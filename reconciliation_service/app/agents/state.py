"""E3-S4-01 — Shared AuditState contract passed across agents A1 -> A2 -> A3 -> A4."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Literal

from pydantic import BaseModel, Field

from reconciliation_service.app.schemas.inputs import ExtractionResult
from reconciliation_service.app.schemas.report import ReconciliationResult


class AgentTraceEntry(BaseModel):
    """Execution record for a single agent step."""

    agent_name: str
    status: Literal["ok", "skipped", "warning", "error"] = "ok"
    summary: str
    duration_ms: float = 0.0
    timestamp: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    )


class DraftDispute(BaseModel):
    """Draft supplier dispute letter requiring explicit human approval."""

    requires_human_approval: bool = True
    subject: str
    body: str


class AuditState(BaseModel):
    """Shared state passed sequentially through A1, A2, A3, and A4."""

    dossier_id: str
    supplier_id: str | None = None
    contract_id: str | None = None
    purchase_order: ExtractionResult | None = None
    goods_received_notes: list[ExtractionResult] = Field(default_factory=list)
    invoices: list[ExtractionResult] = Field(default_factory=list)
    historical_invoices: list[ExtractionResult] = Field(default_factory=list)

    document_issues: list[str] = Field(default_factory=list)
    reconciliation_result: ReconciliationResult | None = None
    contract_penalties: dict[str, dict[str, str]] = Field(default_factory=dict)
    synthesis_summary: str = ""
    draft_dispute: DraftDispute | None = None

    needs_verification: bool = False
    technical_error: str | None = None
    limitations: list[str] = Field(default_factory=list)
    trace: list[AgentTraceEntry] = Field(default_factory=list)
    human_validation_required: bool = True
