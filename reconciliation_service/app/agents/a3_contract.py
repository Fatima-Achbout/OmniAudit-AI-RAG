"""E3-S4-02 — Agent A3 (Contract Auditor): calls rag_service and runs Decimal contract math."""

from __future__ import annotations

from decimal import Decimal, InvalidOperation

from reconciliation_service.app.agents.state import AgentTraceEntry, AuditState
from reconciliation_service.app.clients.rag_client import ContractClient, build_analyze_request
from reconciliation_service.app.schemas.contract import ContractAnalysisItem
from reconciliation_service.app.schemas.report import Finding


def _param_decimal(params: dict[str, str | int | float], *keys: str) -> Decimal | None:
    for key in keys:
        if key in params and params[key] is not None:
            try:
                return Decimal(str(params[key]))
            except InvalidOperation:
                return None
    return None


class ContractAuditorAgent:
    """Enriches A2 findings with rag_service citations and computes contractual caps/penalties in Decimal."""

    name = "A3_contract_auditor"

    def __init__(self, contract_client: ContractClient) -> None:
        self.contract_client = contract_client

    def should_run(self, state: AuditState) -> bool:
        """Skip rag_service when A2 found no contract-checkable discrepancies or missing IDs."""
        rec = state.reconciliation_result
        if rec is None or not rec.findings or not state.contract_id or not state.supplier_id:
            return False
        return bool(build_analyze_request(rec.findings, supplier_id=state.supplier_id).discrepancies)

    def _evaluate_contract_math(self, finding: Finding, analysis: ContractAnalysisItem, state: AuditState) -> None:
        params = analysis.extracted_parameters

        if finding.type == "late_delivery" and "delay_days" in finding.deltas:
            rate = _param_decimal(params, "penalty_rate_percent", "penalty_rate_percent_per_day")
            cap = _param_decimal(params, "penalty_cap_percent")
            if rate is not None:
                delay_days = Decimal(finding.deltas["delay_days"])
                raw_pct = (delay_days * rate).quantize(Decimal("0.01"))
                applied_pct = min(raw_pct, cap.quantize(Decimal("0.01"))) if cap is not None else raw_pct
                state.contract_penalties[finding.discrepancy_id] = {
                    "delay_days": str(delay_days),
                    "rate_percent_per_day": str(rate),
                    "cap_percent": str(cap) if cap is not None else "",
                    "computed_penalty_percent": f"{applied_pct:.2f}",
                    "penalty_applicable": "true" if applied_pct > Decimal("0") else "false",
                }
                if applied_pct > Decimal("0") and analysis.status == "supported_by_clause":
                    analysis.status = "contradicted_by_clause"

        elif finding.type == "price_variance" and "delta_percent" in finding.deltas:
            cap = _param_decimal(params, "price_revision_cap_percent", "annual_cap_percent")
            if cap is not None:
                delta_pct = Decimal(finding.deltas["delta_percent"])
                exceeded = delta_pct > cap
                state.contract_penalties[finding.discrepancy_id] = {
                    "observed_delta_percent": f"{delta_pct:.2f}",
                    "contract_cap_percent": f"{cap:.2f}",
                    "cap_exceeded": "true" if exceeded else "false",
                }
                if exceeded:
                    analysis.status = "contradicted_by_clause"

        elif finding.type == "quantity_over_po" and "delta_quantity" in finding.deltas:
            strict_grn = str(params.get("grn_strict_billing", "")).lower() == "true"
            tol = _param_decimal(params, "qty_tolerance_percent")
            delta_qty = Decimal(finding.deltas["delta_quantity"])
            if strict_grn and delta_qty > Decimal("0"):
                analysis.status = "contradicted_by_clause"
                state.contract_penalties[finding.discrepancy_id] = {
                    "delta_quantity": str(delta_qty),
                    "grn_strict_billing": "true",
                    "tolerance_exceeded": "true",
                }
            elif tol is not None and "ordered_quantity" in finding.deltas:
                ordered = Decimal(finding.deltas["ordered_quantity"])
                if ordered > Decimal("0"):
                    delta_pct = (delta_qty / ordered * Decimal("100")).quantize(Decimal("0.01"))
                    exceeded = delta_pct > tol
                    state.contract_penalties[finding.discrepancy_id] = {
                        "observed_qty_delta_percent": f"{delta_pct:.2f}",
                        "contract_qty_tolerance_percent": f"{tol:.2f}",
                        "tolerance_exceeded": "true" if exceeded else "false",
                    }
                    if exceeded:
                        analysis.status = "contradicted_by_clause"

    def run(self, state: AuditState) -> AuditState:
        rec = state.reconciliation_result
        if rec is None or not rec.findings or not state.contract_id or not state.supplier_id:
            state.trace.append(
                AgentTraceEntry(
                    agent_name=self.name,
                    status="ok",
                    summary="Skipped contract analysis (no findings or missing contract_id/supplier_id).",
                )
            )
            return state

        req = build_analyze_request(rec.findings, supplier_id=state.supplier_id)
        if not req.discrepancies:
            state.trace.append(
                AgentTraceEntry(
                    agent_name=self.name,
                    status="ok",
                    summary="No RAG-eligible discrepancy types to analyze.",
                )
            )
            return state

        resp = self.contract_client.analyze(state.contract_id, req)
        by_id = {item.discrepancy_id: item for item in resp.items}
        by_type = {item.type: item for item in resp.items}

        enriched = 0
        for finding in rec.findings:
            item = by_id.get(finding.discrepancy_id)
            if (item is None or item.type != finding.type) and resp.mock:
                item = by_type.get(finding.type)
            if item is None:
                continue

            item = item.model_copy(update={"discrepancy_id": finding.discrepancy_id})
            self._evaluate_contract_math(finding, item, state)
            finding.contract_analysis = item
            enriched += 1

            if item.status == "ambiguous":
                state.needs_verification = True
                state.limitations.append(
                    f"{finding.discrepancy_id} ({finding.type}): contract clause is ambiguous; human review required."
                )
            elif item.status == "no_relevant_clause":
                for missing in item.missing_evidence or [
                    f"No relevant contract clause found for {finding.discrepancy_id} ({finding.type})."
                ]:
                    if missing not in state.limitations:
                        state.limitations.append(missing)

        state.trace.append(
            AgentTraceEntry(
                agent_name=self.name,
                status="ok",
                summary=f"Enriched {enriched} finding(s) against contract {state.contract_id}.",
            )
        )
        return state
