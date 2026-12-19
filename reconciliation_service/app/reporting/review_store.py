"""E3-S5-02 — Human-in-the-loop review decision models and append-only audit journal store."""

from __future__ import annotations

import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

from reconciliation_service.app.reporting.risk_routing import ReviewerRole

DecisionAction = Literal["approve", "reject", "request_verification"]


class FieldCorrection(BaseModel):
    """Manual field correction recorded by a human reviewer."""

    field_path: str
    old_value: str | None = None
    new_value: str | None = None
    reason: str = ""


class ReviewDecisionRequest(BaseModel):
    """Input payload submitted by a human reviewer."""

    dossier_id: str
    reviewer_id: str
    reviewer_role: ReviewerRole = "ap_analyst"
    decision: DecisionAction
    note: str = ""
    corrections: list[FieldCorrection] = Field(default_factory=list)
    approve_dispute_draft: bool = False


class ReviewDecisionRecord(BaseModel):
    """Immutable audit-journal entry for a human review decision."""

    decision_id: str = Field(default_factory=lambda: f"REV-{uuid.uuid4().hex[:8].upper()}")
    dossier_id: str
    reviewer_id: str
    reviewer_role: ReviewerRole
    decision: DecisionAction
    note: str
    corrections: list[FieldCorrection] = Field(default_factory=list)
    approve_dispute_draft: bool = False
    rules_version: str = "0.2.0"
    model_info: str = "deterministic-v0.2"
    recorded_at: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    )


# REVISE: Replace JSONL file persistence with PostgreSQL audit_logs table in production deployment.
class ReviewJournalStore:
    """Append-only store for human-review decisions (in-memory + optional JSONL file)."""

    def __init__(self, journal_path: Path | None = None) -> None:
        self._journal_path = journal_path
        self._records: list[ReviewDecisionRecord] = []
        if self._journal_path is not None and self._journal_path.exists():
            for line in self._journal_path.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    self._records.append(ReviewDecisionRecord.model_validate_json(line))

    def record(
        self,
        request: ReviewDecisionRequest,
        *,
        rules_version: str = "0.2.0",
        model_info: str = "deterministic-v0.2",
    ) -> ReviewDecisionRecord:
        entry = ReviewDecisionRecord(
            dossier_id=request.dossier_id,
            reviewer_id=request.reviewer_id,
            reviewer_role=request.reviewer_role,
            decision=request.decision,
            note=request.note,
            corrections=request.corrections,
            approve_dispute_draft=request.approve_dispute_draft,
            rules_version=rules_version,
            model_info=model_info,
        )
        self._records.append(entry)
        if self._journal_path is not None:
            self._journal_path.parent.mkdir(parents=True, exist_ok=True)
            with self._journal_path.open("a", encoding="utf-8") as fh:
                fh.write(entry.model_dump_json() + "\n")
        return entry

    def list_for_dossier(self, dossier_id: str) -> list[ReviewDecisionRecord]:
        return [r for r in self._records if r.dossier_id == dossier_id]

    def list_all(self) -> list[ReviewDecisionRecord]:
        return list(self._records)
