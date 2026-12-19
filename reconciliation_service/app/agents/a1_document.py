"""E3-S4-02 — Agent A1 (Document Analyst): validates doc_service outputs and confidence."""

from __future__ import annotations

from reconciliation_service.app.agents.state import AgentTraceEntry, AuditState
from reconciliation_service.app.schemas.inputs import ExtractedField, ExtractionResult


class DocumentAnalystAgent:
    """Validates mandatory fields, status flags, and confidence scores from doc_service JSON."""

    name = "A1_document_analyst"

    def __init__(self, min_confidence: float = 0.80) -> None:
        self.min_confidence = min_confidence

    def _check_field(
        self,
        doc_id: str,
        label: str,
        field_obj: ExtractedField,
        issues: list[str],
    ) -> bool:
        if field_obj.status in ("missing", "invalid", "uncertain"):
            issues.append(f"{doc_id}.{label}: status={field_obj.status}")
            return True
        if field_obj.confidence < self.min_confidence:
            issues.append(f"{doc_id}.{label}: low_confidence={field_obj.confidence:.2f}")
            return True
        return False

    def _inspect_invoice(self, inv: ExtractionResult, issues: list[str]) -> bool:
        flagged = False
        doc = inv.document
        for label, fld in (
            ("invoice_number", doc.invoice_number),
            ("invoice_date", doc.invoice_date),
            ("po_reference", doc.po_reference),
            ("supplier.name", doc.supplier.name),
            ("currency", doc.currency),
        ):
            flagged = self._check_field(inv.document_id, label, fld, issues) or flagged
        if doc.totals is not None:
            flagged = self._check_field(inv.document_id, "totals.total_incl_tax", doc.totals.total_incl_tax, issues) or flagged
        return flagged

    def run(self, state: AuditState) -> AuditState:
        issues: list[str] = []
        flagged = False

        if not state.invoices:
            issues.append("No invoice document provided.")
            flagged = True
        else:
            flagged = self._inspect_invoice(state.invoices[0], issues) or flagged

        if state.purchase_order is None:
            issues.append("No purchase order document provided.")
            flagged = True
        else:
            flagged = (
                self._check_field(
                    state.purchase_order.document_id,
                    "po_number",
                    state.purchase_order.document.po_number,
                    issues,
                )
                or flagged
            )

        if not state.goods_received_notes:
            issues.append("No goods received note document provided.")
            flagged = True

        state.document_issues.extend(issues)
        if flagged:
            state.needs_verification = True
            state.limitations.extend(issues)

        state.trace.append(
            AgentTraceEntry(
                agent_name=self.name,
                status="warning" if flagged else "ok",
                summary=f"Checked documents; {len(issues)} issue(s) flagged.",
            )
        )
        return state
