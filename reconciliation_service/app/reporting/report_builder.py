"""E3-S5-01 — Structured AuditReport JSON builder and human-readable Markdown renderer."""

from __future__ import annotations

from pydantic import BaseModel, Field

from reconciliation_service.app.agents.state import AgentTraceEntry, DraftDispute
from reconciliation_service.app.pipeline import WorkflowOutput
from reconciliation_service.app.reporting.evidence import AggregatedEvidence
from reconciliation_service.app.reporting.risk_routing import ReviewerRole
from reconciliation_service.app.schemas.report import (
    AuditMetadata,
    DocumentsRef,
    Finding,
    FunctionalStatus,
    Severity,
)


class AuditReport(BaseModel):
    """Final structured audit report consumable by frontend/API and human reviewers."""

    schema_version: str = "0.2"
    dossier_id: str
    supplier_id: str | None = None
    supplier_name: str | None = None
    contract_id: str | None = None
    functional_status: FunctionalStatus
    risk_level: Severity
    assigned_role: ReviewerRole
    human_validation_required: bool = True
    executive_summary: str
    documents: DocumentsRef
    findings: list[Finding] = Field(default_factory=list)
    contract_penalties: dict[str, dict[str, str]] = Field(default_factory=dict)
    evidence: AggregatedEvidence
    limitations: list[str] = Field(default_factory=list)
    draft_dispute: DraftDispute | None = None
    trace: list[AgentTraceEntry] = Field(default_factory=list)
    metadata: AuditMetadata = Field(default_factory=AuditMetadata)


def build_audit_report(workflow: WorkflowOutput, *, model_info: str | None = None) -> AuditReport:
    """Build a validated AuditReport from a completed Sprint 4 WorkflowOutput."""
    state = workflow.state
    rec = state.reconciliation_result
    primary_inv = state.invoices[0] if state.invoices else None
    supplier_name = primary_inv.document.supplier.name.value if primary_inv else None

    documents = (
        rec.documents
        if rec is not None
        else DocumentsRef(
            invoice_id=primary_inv.document_id if primary_inv else None,
            purchase_order_id=state.purchase_order.document_id if state.purchase_order else None,
            goods_received_note_ids=[g.document_id for g in state.goods_received_notes],
        )
    )
    findings = rec.findings if rec is not None else []
    metadata = rec.metadata.model_copy() if rec is not None else AuditMetadata()
    if model_info:
        metadata.tolerance_config = {**metadata.tolerance_config, "model_info": model_info}

    limitations = list(dict.fromkeys((rec.limitations if rec else []) + state.limitations))

    return AuditReport(
        dossier_id=state.dossier_id,
        supplier_id=state.supplier_id,
        supplier_name=supplier_name,
        contract_id=state.contract_id,
        functional_status=workflow.review_routing.functional_status,
        risk_level=workflow.review_routing.risk_level,
        assigned_role=workflow.review_routing.assigned_role,
        human_validation_required=True,
        executive_summary=state.synthesis_summary,
        documents=documents,
        findings=findings,
        contract_penalties=state.contract_penalties,
        evidence=workflow.evidence,
        limitations=limitations,
        draft_dispute=state.draft_dispute,
        trace=state.trace,
        metadata=metadata,
    )


def render_markdown_report(report: AuditReport) -> str:
    """Render an AuditReport as a readable Markdown summary for human review."""
    lines = [
        f"# Audit Report — {report.dossier_id}",
        "",
        f"- **Supplier:** {report.supplier_name or 'Unknown'} (`{report.supplier_id or 'N/A'}`)",
        f"- **Contract:** `{report.contract_id or 'N/A'}`",
        f"- **Functional Status:** **{report.functional_status}**",
        f"- **Risk Level:** `{report.risk_level.upper()}` (Assigned to: `{report.assigned_role}`)",
        f"- **Evidence Traceability:** `{report.evidence.traceability_ratio}`",
        f"- **Human Validation Required:** `{report.human_validation_required}`",
        "",
        "## Executive Summary",
        report.executive_summary or "No summary generated.",
        "",
        "## Discrepancies & Findings",
    ]
    if not report.findings:
        lines.append("No discrepancies detected.")
    else:
        for f in report.findings:
            lines.append(f"### {f.discrepancy_id} — `{f.type}` (`{f.severity}`)")
            lines.append(f"- **Explanation:** {f.explanation}")
            lines.append(f"- **Rule Applied:** `{f.rule_applied}`")
            if f.deltas:
                delta_str = ", ".join(f"`{k}={v}`" for k, v in f.deltas.items())
                lines.append(f"- **Decimal Deltas:** {delta_str}")
            if f.contract_analysis is not None:
                cites = "; ".join(
                    f"Clause {c.clause_number} (p.{c.page})" for c in f.contract_analysis.citations
                )
                lines.append(
                    f"- **Contract Analysis:** `{f.contract_analysis.status}`"
                    + (f" — {cites}" if cites else "")
                )
            lines.append("")

    if report.limitations:
        lines.append("## Limitations")
        for lim in report.limitations:
            lines.append(f"- {lim}")
        lines.append("")

    if report.draft_dispute is not None:
        lines.append("## Draft Supplier Dispute (Requires Human Approval)")
        lines.append(f"**Subject:** {report.draft_dispute.subject}")
        lines.append("")
        lines.append(report.draft_dispute.body)
        lines.append("")

    return "\n".join(lines)
