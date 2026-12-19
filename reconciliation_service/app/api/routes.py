"""E3-S5-03 — FastAPI endpoints for reconciliation, reports, and human-review decisions."""

from __future__ import annotations

import os
from typing import Any

from fastapi import APIRouter, Depends, Header, HTTPException
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel, Field

from reconciliation_service.app.agents.llm_client import FakeLLMClient, LLMClient, OllamaClient
from reconciliation_service.app.clients.rag_client import (
    ContractClient,
    HttpContractClient,
    MockContractClient,
)
from reconciliation_service.app.config import Settings
from reconciliation_service.app.pipeline import run_audit_workflow
from reconciliation_service.app.reporting.dispute_draft import build_dispute_letter
from reconciliation_service.app.reporting.report_builder import (
    AuditReport,
    build_audit_report,
    render_markdown_report,
)
from reconciliation_service.app.reporting.review_store import (
    ReviewDecisionRecord,
    ReviewDecisionRequest,
    ReviewJournalStore,
)
from reconciliation_service.app.schemas.inputs import ExtractionResult


class ReconcileRequest(BaseModel):
    """Input payload to run a full multi-agent reconciliation audit."""

    dossier_id: str
    purchase_order: ExtractionResult | None = None
    goods_received_notes: list[ExtractionResult] = Field(default_factory=list)
    invoices: list[ExtractionResult] = Field(default_factory=list)
    historical_invoices: list[ExtractionResult] = Field(default_factory=list)


class ServiceState:
    """In-memory report & review store wired by profile (local vs production)."""

    def __init__(
        self,
        *,
        profile: str = "local",
        settings: Settings | None = None,
        contract_client: ContractClient | None = None,
        llm_client: LLMClient | None = None,
        review_store: ReviewJournalStore | None = None,
    ) -> None:
        self.profile = profile
        self.settings = settings or Settings()
        if contract_client is not None:
            self.contract_client = contract_client
        elif profile == "production":
            self.contract_client = HttpContractClient(base_url=self.settings.rag_service_url)
        else:
            self.contract_client = MockContractClient()

        if llm_client is not None:
            self.llm_client = llm_client
        elif profile == "production":
            self.llm_client = OllamaClient(
                base_url=self.settings.ollama_url,
                model=self.settings.ollama_model,
            )
        else:
            self.llm_client = FakeLLMClient()

        # REVISE: Persist reports in PostgreSQL in production deployment.
        self.reports: dict[str, AuditReport] = {}
        self.review_store = review_store or ReviewJournalStore()


def _error(status_code: int, code: str, message: str, detail: Any = None) -> HTTPException:
    return HTTPException(
        status_code=status_code,
        detail={"error_code": code, "message": message, "detail": detail},
    )


def _require_api_key(x_api_key: str | None = Header(default=None)) -> None:
    expected = os.getenv("RECON_API_KEY", "").strip()
    if expected and x_api_key != expected:
        raise _error(401, "UNAUTHORIZED", "Missing or invalid X-API-Key header.")


def build_router(state: ServiceState) -> APIRouter:
    router = APIRouter()

    @router.get("/health")
    def health() -> dict[str, str]:
        return {
            "status": "ok",
            "service": "reconciliation_service",
            "profile": state.profile,
            "rules_version": state.settings.rules_version,
        }

    @router.post("/reconcile", response_model=AuditReport, dependencies=[Depends(_require_api_key)])
    def trigger_reconcile(payload: ReconcileRequest) -> AuditReport:
        workflow = run_audit_workflow(
            dossier_id=payload.dossier_id,
            purchase_order=payload.purchase_order,
            goods_received_notes=payload.goods_received_notes,
            invoices=payload.invoices,
            historical_invoices=payload.historical_invoices,
            contract_client=state.contract_client,
            llm_client=state.llm_client,
            settings=state.settings,
        )
        report = build_audit_report(workflow, model_info=state.llm_client.model_label)
        report.draft_dispute = build_dispute_letter(report)
        state.reports[payload.dossier_id] = report
        return report

    @router.get("/reconcile/{dossier_id}", response_model=AuditReport, dependencies=[Depends(_require_api_key)])
    def get_report(dossier_id: str) -> AuditReport:
        report = state.reports.get(dossier_id)
        if report is None:
            raise _error(404, "DOSSIER_NOT_FOUND", f"No audit report found for dossier '{dossier_id}'.")
        return report

    @router.get("/reconcile/{dossier_id}/markdown", response_class=PlainTextResponse, dependencies=[Depends(_require_api_key)])
    def get_report_markdown(dossier_id: str) -> str:
        report = state.reports.get(dossier_id)
        if report is None:
            raise _error(404, "DOSSIER_NOT_FOUND", f"No audit report found for dossier '{dossier_id}'.")
        return render_markdown_report(report)

    @router.post(
        "/reconcile/{dossier_id}/review",
        response_model=ReviewDecisionRecord,
        dependencies=[Depends(_require_api_key)],
    )
    def submit_review(dossier_id: str, req: ReviewDecisionRequest) -> ReviewDecisionRecord:
        if dossier_id not in state.reports:
            raise _error(404, "DOSSIER_NOT_FOUND", f"No audit report found for dossier '{dossier_id}'.")
        if req.dossier_id != dossier_id:
            raise _error(400, "DOSSIER_ID_MISMATCH", "Path dossier_id does not match request body.")
        return state.review_store.record(
            req,
            rules_version=state.settings.rules_version,
            model_info=state.llm_client.model_label,
        )

    @router.get(
        "/reconcile/{dossier_id}/reviews",
        response_model=list[ReviewDecisionRecord],
        dependencies=[Depends(_require_api_key)],
    )
    def list_reviews(dossier_id: str) -> list[ReviewDecisionRecord]:
        return state.review_store.list_for_dossier(dossier_id)

    return router
