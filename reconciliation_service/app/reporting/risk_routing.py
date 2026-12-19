"""E3-S4-03 — Risk assessment and human-in-the-loop reviewer routing."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

from reconciliation_service.app.agents.state import AuditState
from reconciliation_service.app.reconciliation.engine import resolve_functional_status
from reconciliation_service.app.schemas.report import FunctionalStatus, Severity

ReviewerRole = Literal["ap_analyst", "finance_manager"]


class HumanReviewRouting(BaseModel):
    """Risk assessment and reviewer assignment for a completed audit workflow."""

    functional_status: FunctionalStatus
    risk_level: Severity
    assigned_role: ReviewerRole
    human_validation_required: bool = True
    reasons: list[str] = Field(default_factory=list)


def assess_risk_and_routing(state: AuditState) -> HumanReviewRouting:
    """Compute final risk level, functional status, and reviewer role (always HITL)."""
    rec = state.reconciliation_result
    findings = rec.findings if rec is not None else []
    needs_ver = state.needs_verification or (rec.needs_verification if rec is not None else True)

    status = resolve_functional_status(findings, needs_verification=needs_ver)
    order: dict[Severity, int] = {"low": 1, "medium": 2, "high": 3, "critical": 4}
    risk: Severity = (
        max((f.severity for f in findings), key=lambda s: order[s])
        if findings
        else ("medium" if needs_ver else "low")
    )

    reasons: list[str] = []
    escalate = risk in ("high", "critical")

    if needs_ver:
        reasons.append("Missing or uncertain data requires manual verification.")
    for f in findings:
        if f.type == "duplicate_invoice":
            escalate = True
            reasons.append(f"{f.discrepancy_id}: duplicate invoice detected.")
        elif f.contract_analysis is not None and f.contract_analysis.status in (
            "contradicted_by_clause",
            "no_relevant_clause",
            "ambiguous",
        ):
            escalate = True
            reasons.append(
                f"{f.discrepancy_id} ({f.type}): contract status is {f.contract_analysis.status}."
            )

    if not reasons:
        reasons.append("All deterministic checks passed; standard AP analyst approval required.")

    assigned_role: ReviewerRole = "finance_manager" if escalate else "ap_analyst"
    return HumanReviewRouting(
        functional_status=status,
        risk_level=risk,
        assigned_role=assigned_role,
        human_validation_required=True,
        reasons=reasons,
    )
