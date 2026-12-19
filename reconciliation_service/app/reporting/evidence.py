"""E3-S4-03 — Cross-document and contract evidence aggregation."""

from __future__ import annotations

from pydantic import BaseModel, Field

from reconciliation_service.app.schemas.contract import ContractCitation
from reconciliation_service.app.schemas.report import DocumentEvidenceRef, Finding


class AggregatedEvidence(BaseModel):
    """Unified evidence bundle across Invoice/PO/GRN PDFs and supplier contract clauses."""

    document_refs: list[DocumentEvidenceRef] = Field(default_factory=list)
    contract_citations: list[ContractCitation] = Field(default_factory=list)
    unverified_finding_ids: list[str] = Field(default_factory=list)
    traceability_ratio: str = "100.0%"


def aggregate_evidence(findings: list[Finding]) -> AggregatedEvidence:
    """Collect deduplicated document and contract evidence links from all findings."""
    doc_refs: list[DocumentEvidenceRef] = []
    seen_doc: set[tuple[str, int, tuple[float, ...]]] = set()

    citations: list[ContractCitation] = []
    seen_cite: set[tuple[str, int, str]] = set()

    unverified_ids: list[str] = []
    accounted = 0

    for finding in findings:
        has_doc = bool(finding.document_evidence)
        for ref in finding.document_evidence:
            key = (ref.document_id, ref.page, tuple(ref.bbox))
            if key not in seen_doc:
                seen_doc.add(key)
                doc_refs.append(ref)

        has_cite = False
        explicitly_unverified = False
        if finding.contract_analysis is not None:
            for cite in finding.contract_analysis.citations:
                ckey = (cite.clause_number, cite.page, cite.quote)
                if ckey not in seen_cite:
                    seen_cite.add(ckey)
                    citations.append(cite)
                has_cite = True
            if finding.contract_analysis.status in ("no_relevant_clause", "ambiguous"):
                explicitly_unverified = True
                unverified_ids.append(finding.discrepancy_id)

        if has_doc or has_cite or explicitly_unverified or finding.type == "missing_document":
            accounted += 1
        elif finding.discrepancy_id not in unverified_ids:
            unverified_ids.append(finding.discrepancy_id)

    ratio = (100.0 * accounted / len(findings)) if findings else 100.0
    return AggregatedEvidence(
        document_refs=doc_refs,
        contract_citations=citations,
        unverified_finding_ids=unverified_ids,
        traceability_ratio=f"{ratio:.1f}%",
    )
