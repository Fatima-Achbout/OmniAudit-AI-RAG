"""E3-S4-02 — Agent A4 (Synthesis): generates grounded summary and draft dispute letter."""

from __future__ import annotations

from reconciliation_service.app.agents.llm_client import LLMClient
from reconciliation_service.app.agents.prompts import (
    SYNTHESIS_SYSTEM_PROMPT,
    build_synthesis_user_prompt,
)
from reconciliation_service.app.agents.state import AgentTraceEntry, AuditState, DraftDispute
from reconciliation_service.app.reconciliation.engine import resolve_functional_status


class SynthesisAgent:
    """Synthesizes A1-A3 outputs into a grounded summary and draft dispute (always HITL)."""

    name = "A4_synthesis"

    def __init__(self, llm_client: LLMClient) -> None:
        self.llm_client = llm_client

    def _build_draft_dispute(self, state: AuditState) -> DraftDispute | None:
        rec = state.reconciliation_result
        if rec is None or not rec.findings:
            return None

        disputable_types = {
            "price_variance",
            "quantity_over_po",
            "late_delivery",
            "arithmetic_error",
            "duplicate_invoice",
        }
        unjustified = [
            f
            for f in rec.findings
            if f.type in disputable_types
            and (f.contract_analysis is None or f.contract_analysis.status != "supported_by_clause")
        ]
        if not unjustified:
            return None

        inv_ref = rec.documents.invoice_id or state.dossier_id
        po_ref = rec.documents.purchase_order_id or "N/A"
        bullet_lines = []
        for f in rec.findings:
            cite_txt = ""
            if f.contract_analysis and f.contract_analysis.citations:
                c = f.contract_analysis.citations[0]
                cite_txt = f" (Clause {c.clause_number}, p.{c.page})"
            bullet_lines.append(f"- [{f.discrepancy_id}] {f.explanation}{cite_txt}")

        body = (
            f"Bonjour,\n\n"
            f"Suite au contrôle du dossier {state.dossier_id} (Facture {inv_ref}, Commande {po_ref}), "
            f"nous relevons les écarts suivants :\n"
            + "\n".join(bullet_lines)
            + "\n\nMerci de nous transmettre un avoir rectificatif ou vos justificatifs.\n"
            + "[BROUILLON — VALIDATION HUMAINE REQUISE AVANT ENVOI]"
        )
        return DraftDispute(
            requires_human_approval=True,
            subject=f"Réserve sur facture {inv_ref} (Commande {po_ref})",
            body=body,
        )

    def run(self, state: AuditState) -> AuditState:
        rec = state.reconciliation_result
        findings = rec.findings if rec is not None else []

        if rec is not None:
            rec.needs_verification = rec.needs_verification or state.needs_verification
            rec.functional_status = resolve_functional_status(
                findings,
                needs_verification=rec.needs_verification,
            )
            for lim in state.limitations:
                if lim not in rec.limitations:
                    rec.limitations.append(lim)

        user_prompt = build_synthesis_user_prompt(state.dossier_id, findings, state.limitations)
        state.synthesis_summary = self.llm_client.generate(SYNTHESIS_SYSTEM_PROMPT, user_prompt)
        state.draft_dispute = self._build_draft_dispute(state)
        state.human_validation_required = True

        state.trace.append(
            AgentTraceEntry(
                agent_name=self.name,
                status="ok",
                summary=f"Synthesized report with {self.llm_client.model_label}; draft_dispute={'yes' if state.draft_dispute else 'no'}.",
            )
        )
        return state
