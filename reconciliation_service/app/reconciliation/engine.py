"""E3-S3-04 — Unified deterministic reconciliation engine (A2)."""

from __future__ import annotations

from reconciliation_service.app.clients.rag_client import ContractClient, build_analyze_request
from reconciliation_service.app.clients.supplier_map import DEFAULT_SUPPLIER_REGISTRY, SupplierRegistry
from reconciliation_service.app.config import Settings
from reconciliation_service.app.reconciliation.duplicates import detect_duplicate_invoices
from reconciliation_service.app.reconciliation.header_match import match_headers
from reconciliation_service.app.reconciliation.line_match import match_lines
from reconciliation_service.app.reconciliation.price_qty import check_price_and_quantity
from reconciliation_service.app.reconciliation.tax_totals import check_invoice_arithmetic
from reconciliation_service.app.reconciliation.tolerances import ToleranceConfig
from reconciliation_service.app.schemas.inputs import ExtractionResult
from reconciliation_service.app.schemas.report import (
    AuditMetadata,
    DocumentsRef,
    Finding,
    FunctionalStatus,
    ReconciliationResult,
    Severity,
)


def _highest_severity(findings: list[Finding]) -> Severity:
    order: dict[Severity, int] = {"low": 1, "medium": 2, "high": 3, "critical": 4}
    if not findings:
        return "low"
    return max((f.severity for f in findings), key=lambda s: order[s])


def resolve_functional_status(
    findings: list[Finding],
    *,
    needs_verification: bool,
) -> FunctionalStatus:
    """Resolve dossier functional status using the Sprint 0 priority rules."""
    if needs_verification:
        return "À vérifier"
    if not findings:
        return "Conforme — à approuver"

    all_supported = all(
        f.contract_analysis is not None and f.contract_analysis.status == "supported_by_clause"
        for f in findings
    )
    if all_supported:
        return "Écart contractuellement justifié"

    if any(f.contract_analysis is not None and f.contract_analysis.status == "ambiguous" for f in findings):
        return "À vérifier"

    return "Écart non justifié détecté"


def run_deterministic_reconciliation(
    dossier_id: str,
    purchase_order: ExtractionResult | None,
    goods_received_notes: list[ExtractionResult],
    invoices: list[ExtractionResult],
    *,
    historical_invoices: list[ExtractionResult] | None = None,
    tolerances: ToleranceConfig | None = None,
    registry: SupplierRegistry = DEFAULT_SUPPLIER_REGISTRY,
    contract_client: ContractClient | None = None,
    settings: Settings | None = None,
) -> ReconciliationResult:
    """Run all deterministic Sprint 2-3 checks and optionally enrich with ContractClient."""
    cfg = settings or Settings()
    tol = tolerances or cfg.tolerances
    primary_inv = invoices[0] if invoices else None

    findings: list[Finding] = []
    limitations: list[str] = []
    needs_verification = False

    header_res = match_headers(
        primary_inv,
        purchase_order,
        goods_received_notes,
        registry=registry,
        start_index=1,
    )
    findings.extend(header_res.findings)
    limitations.extend(header_res.limitations)
    if header_res.needs_verification:
        needs_verification = True

    aligned_lines_count = 0

    if primary_inv is not None and purchase_order is not None and goods_received_notes:
        if primary_inv.document.invoice_number.status in ("uncertain", "missing", "invalid"):
            needs_verification = True
            limitations.append("Primary invoice_number extraction is uncertain or missing.")

        dup_findings = detect_duplicate_invoices(
            invoices,
            historical_invoices=historical_invoices,
            start_index=len(findings) + 1,
        )
        findings.extend(dup_findings)

        arith_findings = check_invoice_arithmetic(
            primary_inv,
            tolerances=tol,
            start_index=len(findings) + 1,
        )
        findings.extend(arith_findings)

        line_res = match_lines(
            primary_inv,
            purchase_order,
            goods_received_notes,
            start_index=len(findings) + 1,
        )
        aligned_lines_count = len(line_res.aligned_lines)
        findings.extend(line_res.findings)
        limitations.extend(line_res.limitations)
        if line_res.needs_verification:
            needs_verification = True

        pq_findings = check_price_and_quantity(
            line_res.aligned_lines,
            purchase_order=purchase_order,
            goods_received_notes=goods_received_notes,
            tolerances=tol,
            start_index=len(findings) + 1,
        )
        findings.extend(pq_findings)

    if contract_client is not None and header_res.contract_id and header_res.supplier_id and findings:
        req = build_analyze_request(findings, supplier_id=header_res.supplier_id)
        if req.discrepancies:
            resp = contract_client.analyze(header_res.contract_id, req)
            by_id = {item.discrepancy_id: item for item in resp.items}
            for f in findings:
                if f.discrepancy_id in by_id:
                    f.contract_analysis = by_id[f.discrepancy_id]

    status = resolve_functional_status(findings, needs_verification=needs_verification)
    risk = _highest_severity(findings)

    return ReconciliationResult(
        dossier_id=dossier_id,
        supplier_id=header_res.supplier_id,
        contract_id=header_res.contract_id,
        documents=DocumentsRef(
            invoice_id=primary_inv.document_id if primary_inv else None,
            purchase_order_id=purchase_order.document_id if purchase_order else None,
            goods_received_note_ids=[g.document_id for g in goods_received_notes],
        ),
        aligned_lines_count=aligned_lines_count,
        needs_verification=needs_verification,
        functional_status=status,
        risk_level=risk,
        human_validation_required=True,
        findings=findings,
        limitations=limitations,
        metadata=AuditMetadata(
            rules_version=cfg.rules_version,
            tolerance_config=tol.model_dump(mode="json"),
        ),
    )
