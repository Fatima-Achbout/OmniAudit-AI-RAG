# 04 — API Contracts & Integration Guide

## 1. Shared Conventions
- **`contract_id` regex:** `^[A-Za-z0-9_-]{1,64}$`
- **Page numbers:** 1-based `int` (`page >= 1`).
- **Numeric parameters:** Always returned as **Decimal strings** (e.g., `"0.5"`, `"3"`, `"10"`) — never `float`.
- **`discrepancy_id` echo:** Every item in `/analyze` echoes the caller's `discrepancy_id`.

## 2. HTTP Endpoints

| Method & Path | Purpose | Primary Caller |
| :--- | :--- | :--- |
| `POST /contracts/ingest` | Ingest & index a contract PDF/TXT (sync or async Celery) | Admin / Ingestion |
| `GET /contracts/{contract_id}/clauses` | List indexed clauses + page numbers | Frontend PDF Workbench |
| `POST /contracts/{contract_id}/search` | Retrieval-only hybrid search (debug & eval) | Eval / Debug |
| `POST /contracts/{contract_id}/analyze` | **Primary audit endpoint:** grounded clause analysis | `reconciliation_service` |
| `POST /contracts/{contract_id}/ask` | Ad-hoc human Q&A on a contract | Frontend Analyst/Approver |
| `GET /health` | Checks PostgreSQL, `pgvector`, and Ollama model tag | Docker / Monitoring |

### `/analyze` Status Enum & `extracted_parameters`
- **`status`:** `supported_by_clause` | `contradicted_by_clause` | `ambiguous` | `no_relevant_clause`
- **Agreed `extracted_parameters` keys (all string values):**
  - `price_revision_cap_percent` (e.g., `"3"`)
  - `penalty_rate_percent` (e.g., `"0.5"`)
  - `penalty_cap_percent` (e.g., `"10"`)
  - `volume_discount_percent` / `volume_discount_threshold`
  - `freight_free_threshold` / `freight_flat_fee`
  - `qty_tolerance_percent` (e.g., `"5"`)
  - `payment_term_days` (e.g., `"45"`)
  - `tax_rate_percent` (e.g., `"20"`)

## 3. Standard Error Envelope & Mock Mode
- **Error Envelope:** `{"error_code": "...", "message": "...", "detail": {...}}` (`404` unknown contract, `422` validation error, `502`/`503` Ollama/DB unavailable).
- **Mock Mode:** `reconciliation_service` tests offline against `rag_service/data/samples/mock_analysis_response.json` via `MockContractClient`.
