"""Pydantic v2 output models for AuditResult and Finding."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Literal

from pydantic import BaseModel, Field

from reconciliation_service.app.schemas.contract import ContractAnalysisItem

FunctionalStatus = Literal[
    "À traiter",
    "À vérifier",
    "Conforme — à approuver",
    "Écart contractuellement justifié",
    "Écart non justifié détecté",
    "Erreur de traitement",
]
Severity = Literal["low", "medium", "high", "critical"]


class DocumentEvidenceRef(BaseModel):
    """Reference to an evidence location inside a source document."""

    document_id: str
    page: int = Field(ge=1)
    bbox: list[float]


class Finding(BaseModel):
    """Single discrepancy or verification issue found during reconciliation."""

    discrepancy_id: str
    type: str
    severity: Severity
    line_reference: str | None = None
    deltas: dict[str, str] = Field(default_factory=dict)
    rule_applied: str
    document_evidence: list[DocumentEvidenceRef] = Field(default_factory=list)
    contract_analysis: ContractAnalysisItem | None = None
    explanation: str


class DocumentsRef(BaseModel):
    """IDs of the reconciled documents."""

    invoice_id: str | None = None
    purchase_order_id: str | None = None
    goods_received_note_ids: list[str] = Field(default_factory=list)


class AuditMetadata(BaseModel):
    """Version and timing metadata for traceability."""

    rules_version: str = "0.1.0"
    tolerance_config: dict[str, Any] = Field(default_factory=dict)
    generated_at: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    )


class AuditResult(BaseModel):
    """Top-level reconciliation output produced by Engineer 3."""

    schema_version: str = "0.1"
    dossier_id: str
    supplier_name: str | None = None
    functional_status: FunctionalStatus
    risk_level: Severity
    human_validation_required: bool = True
    documents: DocumentsRef
    findings: list[Finding] = Field(default_factory=list)
    limitations: list[str] = Field(default_factory=list)
    metadata: AuditMetadata = Field(default_factory=AuditMetadata)


class ReconciliationResult(BaseModel):
    """Structured reconciliation result combining deterministic findings and contract evidence."""

    dossier_id: str
    supplier_id: str | None = None
    contract_id: str | None = None
    documents: DocumentsRef
    aligned_lines_count: int = 0
    needs_verification: bool = False
    functional_status: FunctionalStatus
    risk_level: Severity
    human_validation_required: bool = True
    findings: list[Finding] = Field(default_factory=list)
    limitations: list[str] = Field(default_factory=list)
    metadata: AuditMetadata = Field(default_factory=AuditMetadata)
