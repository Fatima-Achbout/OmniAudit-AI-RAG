# `reconciliation_service` — 3-Way Matching & Multi-Agent Audit (A1–A4)

`reconciliation_service` combines **deterministic financial 3-way matching** (Invoice vs. PO vs. GRN) with **A1–A4 local AI audit agents** to detect overbilling, quantity variances, duplicate invoices, and missing GRNs, and routes dossiers by risk (`LOW`, `MEDIUM`, `HIGH`, `CRITICAL`).

## Multi-Agent & Reconciliation Flow

```mermaid
flowchart TD
    IN["Dossier (Invoice + PO + GRN + Contract)"] --> A1["A1: Document Agent"]
    A1 --> A2["A2: Deterministic 3-Way Reconciliation"]
    A2 --> A3["A3: Contract Evidence Agent (RAG)"]
    A3 --> A4["A4: Synthesis & Risk Routing"]
    A4 -->|"LOW / MEDIUM"| AN["Analyst Approval"]
    A4 -->|"HIGH / CRITICAL"| AP["Approver Decision & Dispute Letter"]
```

## Agents (A1–A4) Details

| Agent | File | Responsibility |
| :--- | :--- | :--- |
| **A1 — Document Agent** | `app/agents/a1_document.py` | Normalizes extracted OCR fields (Invoice, PO, GRN), checks missing required documents, and flags low-confidence fields for Analyst review (`À vérifier`). |
| **A2 — Reconciliation Agent** | `app/agents/a2_reconcile.py` | Runs deterministic 3-way matching (`header_match`, `line_match`, `price_qty`, `tax_totals`, `duplicates`) using `Decimal` math and configured tolerances. |
| **A3 — Contract Evidence Agent** | `app/agents/a3_contract.py` | Queries `rag_service` for supplier-specific contractual clauses (price caps, discounts, indexation, payment terms) with exact page citations. |
| **A4 — Synthesis & Routing Agent** | `app/agents/a4_synthesis.py` | Combines A1–A3 findings, assigns risk level (`LOW`, `MEDIUM`, `HIGH`, `CRITICAL`), routes to Analyst or Approver, and drafts dispute letters (`dispute_draft.py`). |

## Key Modules

- `app/reconciliation/` — `header_match.py`, `line_match.py`, `price_qty.py`, `tax_totals.py`, `duplicates.py`, `tolerances.py`, `engine.py`
- `app/agents/` — `a1_document.py`, `a2_reconcile.py`, `a3_contract.py`, `a4_synthesis.py`, `orchestrator.py`, `llm_client.py`
- `app/reporting/` — `report_builder.py`, `risk_routing.py`, `dispute_draft.py`, `review_store.py`
- `app/api/` — FastAPI routes (`routes.py`)

## Running Tests

```powershell
.\reconciliation_service\scripts\run-reconciliation-service.ps1
```
