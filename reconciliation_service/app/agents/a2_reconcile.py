"""E3-S4-02 — Agent A2 (Reconciliation): wraps the deterministic Decimal engine."""

from __future__ import annotations

from reconciliation_service.app.agents.state import AgentTraceEntry, AuditState
from reconciliation_service.app.clients.supplier_map import DEFAULT_SUPPLIER_REGISTRY, SupplierRegistry
from reconciliation_service.app.config import Settings
from reconciliation_service.app.reconciliation.engine import run_deterministic_reconciliation
from reconciliation_service.app.reconciliation.tolerances import ToleranceConfig


class ReconciliationAgent:
    """Runs Sprint 3 deterministic Decimal 3-way matching with zero LLM arithmetic."""

    name = "A2_reconciliation"

    def __init__(
        self,
        *,
        tolerances: ToleranceConfig | None = None,
        registry: SupplierRegistry = DEFAULT_SUPPLIER_REGISTRY,
        settings: Settings | None = None,
    ) -> None:
        self.tolerances = tolerances
        self.registry = registry
        self.settings = settings

    def run(self, state: AuditState) -> AuditState:
        rec = run_deterministic_reconciliation(
            dossier_id=state.dossier_id,
            purchase_order=state.purchase_order,
            goods_received_notes=state.goods_received_notes,
            invoices=state.invoices,
            historical_invoices=state.historical_invoices,
            tolerances=self.tolerances,
            registry=self.registry,
            contract_client=None,
            settings=self.settings,
        )
        state.reconciliation_result = rec
        state.supplier_id = state.supplier_id or rec.supplier_id
        state.contract_id = state.contract_id or rec.contract_id
        if rec.needs_verification:
            state.needs_verification = True
        for lim in rec.limitations:
            if lim not in state.limitations:
                state.limitations.append(lim)

        state.trace.append(
            AgentTraceEntry(
                agent_name=self.name,
                status="ok",
                summary=f"Deterministic 3-way match produced {len(rec.findings)} finding(s).",
            )
        )
        return state
