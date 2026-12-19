"""E3-S5-02 — Draft supplier-dispute letter generator (always requires human approval)."""

from __future__ import annotations

from reconciliation_service.app.agents.state import DraftDispute
from reconciliation_service.app.reporting.report_builder import AuditReport


def build_dispute_letter(report: AuditReport) -> DraftDispute | None:
    """Build a draft supplier-dispute letter when unjustified discrepancies exist; never auto-sent."""
    unjustified = [
        f
        for f in report.findings
        if f.contract_analysis is None or f.contract_analysis.status != "supported_by_clause"
    ]
    if not unjustified:
        return None

    inv_ref = report.documents.invoice_id or report.dossier_id
    po_ref = report.documents.purchase_order_id or "N/A"
    supplier = report.supplier_name or report.supplier_id or "Fournisseur"

    items: list[str] = []
    for f in report.findings:
        parts = [f"- [{f.discrepancy_id}] {f.explanation}"]
        if f.discrepancy_id in report.contract_penalties:
            pen = report.contract_penalties[f.discrepancy_id]
            if "computed_penalty_percent" in pen:
                parts.append(f"  Pénalité contractuelle calculée (Decimal) : {pen['computed_penalty_percent']} %.")
            if pen.get("cap_exceeded") == "true":
                parts.append(
                    f"  Écart observé ({pen['observed_delta_percent']} %) supérieur au plafond contractuel ({pen['contract_cap_percent']} %)."
                )
        if f.contract_analysis and f.contract_analysis.citations:
            cites = ", ".join(
                f"Clause {c.clause_number} (p.{c.page})" for c in f.contract_analysis.citations
            )
            parts.append(f"  Référence contrat ({report.contract_id}) : {cites}.")
        items.append("\n".join(parts))

    body = (
        f"Bonjour {supplier},\n\n"
        f"Dans le cadre du contrôle du dossier {report.dossier_id} "
        f"(Facture {inv_ref}, Bon de commande {po_ref}), les écarts suivants ont été relevés :\n\n"
        + "\n\n".join(items)
        + "\n\nMerci de bien vouloir nous transmettre un avoir rectificatif ou vos éléments justificatifs.\n\n"
        + "[BROUILLON — VALIDATION HUMAINE OBLIGATOIRE AVANT ENVOI]"
    )
    return DraftDispute(
        requires_human_approval=True,
        subject=f"Réserve sur facture {inv_ref} (Commande {po_ref})",
        body=body,
    )
