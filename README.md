# OmniAudit AI — Offline Sovereign AP & Contract Control

**OmniAudit AI** is a 100% local, on-premise Accounts Payable (AP) and Contract Verification platform combining CPU OCR, deterministic 3-way matching, local Contract RAG, and role-based audit workflows (**Analyst**, **Approver**, **Admin**).

## System Architecture

```mermaid
flowchart LR
    UI["frontend_html/ (RBAC UI: Analyst · Approver · Admin)"] --> API["reconciliation_service (FastAPI + A1-A4 Agents)"]
    API --> DOC["doc_service (CPU OCR & Field Extraction)"]
    API --> RAG["rag_service (Local Contract RAG & Citations)"]
```

## Multi-Agent Audit Pipeline (A1–A4)

- **A1 (Document Agent):** Normalizes OCR outputs (Invoice, PO, GRN) and flags missing documents or low-confidence fields.
- **A2 (Reconciliation Agent):** Executes deterministic 3-way matching (price, quantity, tax totals, duplicates) with `Decimal` precision.
- **A3 (Contract Evidence Agent):** Retrieves exact supplier contract clauses and page citations via `rag_service`.
- **A4 (Synthesis & Routing Agent):** Computes overall risk (`LOW` / `MEDIUM` / `HIGH` / `CRITICAL`), routes approvals, and drafts dispute letters.

## Services & Documentation

- **[`doc_service/README.md`](./doc_service/README.md)** — Offline OCR, layout/column parsing, PII detection, and schema validation.
- **[`rag_service/README.md`](./rag_service/README.md)** — Local contract indexing, clause retrieval, and security guardrails.
- **[`reconciliation_service/README.md`](./reconciliation_service/README.md)** — Deterministic 3-way matching, A1–A4 audit agents, risk routing, and dispute letters.
- **`frontend_html/`** — Interactive RBAC web interface for Analyst, Approver, and Admin.
