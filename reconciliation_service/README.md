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
reconciliation_service\.venv\Scripts\python.exe -m pytest reconciliation_service\tests -v
```

---

## Presentation Guide: Multi-Agent Orchestration (`A1 → A2 → [A3] → A4`)

### 1. Core Design Principle
> **"AI explains; business code decides."**  
> We deliberately implemented a **Deterministic State-Machine Orchestrator** (`app/agents/orchestrator.py`) instead of an autonomous ReAct/AutoGen loop. In regulated financial auditing on a 4 GB VRAM budget, a 3.8B local LLM (`Phi-3.5-mini` q4) must **never** decide which check to skip or perform arithmetic.

### 2. Orchestrator Capabilities (`orchestrator.py` & `state.py`)
- **Typed Shared State (`AuditState`):** Passes `invoices`, `purchase_order`, `goods_received_notes`, `reconciliation_result`, `contract_penalties`, `draft_dispute`, `trace`, `technical_error`, and `human_validation_required = True` sequentially.
- **Conditional Routing (`should_run`):** Agent `A3` is automatically skipped (`status="skipped"`) when `A2` finds `0` contract-checkable discrepancies or when no `contract_id` is linked.
- **Fault Isolation & `Erreur de traitement`:** Every step is wrapped in `try/except`. If a downstream service fails (e.g., `rag_service` timeout), the orchestrator records `status="error"` + `duration_ms` in `trace`, sets `state.technical_error`, and stops safely.
- **Per-Step Timing & Traceability:** Every agent logs `AgentTraceEntry(agent_name, status, summary, duration_ms, timestamp)`.
- **Semantic Kernel Ready:** Supports optional `sk_plugins` registration on `Kernel` (`add_plugin`) while keeping offline Python execution deterministic.
- **Hardware & Offline Guardrails (`llm_client.py`):** `OllamaClient` enforces a local-only host allowlist, a sequential `_GENERATION_LOCK` (1 generation at a time for 4 GB VRAM), and bounded context.

### 3. Step-by-Step Breakdown (What Each Agent Does)

1. **Step 1 — Agent A1: Document Analyst (`a1_document.py`)**
   - **Input:** `ExtractionResult` JSONs from `doc_service` (`:8001`).
   - **Action:** Validates document presence (Invoice, PO, GRN), checks `uncertain` / `missing` fields and confidence scores against `min_confidence` (`0.80`), and flags `needs_verification = True` (`À vérifier`) if critical fields are unreliable.
2. **Step 2 — Agent A2: Deterministic 3-Way Reconciliation (`a2_reconcile.py` & `engine.py`)**
   - **Input:** Normalized documents + versioned `ToleranceConfig` (`rules_version`).
   - **Action:** Runs **100% Python `Decimal`** checks (zero `float`, zero LLM math):
     - Header & supplier resolution (`supplier_map.py` by ICE / normalized name)
     - Line-item matching across multiple partial GRNs (`line_match.py`)
     - Unit price & quantity deltas against configurable tolerances (`price_qty.py`)
     - Line/subtotal/TVA/grand-total arithmetic verification (`tax_totals.py`)
     - Exact & near-duplicate invoice detection (`duplicates.py`)
3. **Step 3 — Agent A3: Contract Auditor (`a3_contract.py` & `rag_client.py`)**
   - **Condition (`should_run`):** Runs **only** when `A2` found contract-checkable findings and `contract_id` is present.
   - **Action:** Calls `rag_service` (`POST /contracts/{id}/analyze`) to retrieve verbatim clause quotes + 1-based page numbers, then executes deterministic `Decimal` contract math:
     - `price_variance`: compares `delta_percent` vs `price_revision_cap_percent`; overrides to `contradicted_by_clause` if exceeded.
     - `late_delivery`: computes `delay_days × penalty_rate_percent` capped at `penalty_cap_percent`; overrides `supported_by_clause` → `contradicted_by_clause` when a penalty applies.
     - `quantity_over_po`: checks `grn_strict_billing` and `qty_tolerance_percent`.
4. **Step 4 — Agent A4: Synthesis & Dispute Drafter (`a4_synthesis.py` & `llm_client.py`)**
   - **Input:** Complete `AuditState` (A1–A3 findings, `Decimal` deltas, contract citations).
   - **Action:** Uses local `Phi-3.5-mini` (via `OllamaClient` / `FakeLLMClient`) to generate an explainable executive summary (`synthesis_summary`) and, when unjustified discrepancies exist, a draft supplier dispute letter (`DraftDispute` with `requires_human_approval = True`, never auto-sent).

### 4. One-Sentence Jury Pitch
> *"We implemented **Deterministic State-Machine Multi-Agent Orchestration** (`A1 → A2 → [A3] → A4`) backed by **Microsoft Semantic Kernel** plugins and local Ollama (`Phi-3.5-mini` q4)—deliberately avoiding autonomous ReAct loops so financial `Decimal` checks can never be skipped, every step is fault-isolated and timed, and `human_validation_required` is enforced at every state transition."*
