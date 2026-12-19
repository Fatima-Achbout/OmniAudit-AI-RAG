# Engineer 3 — Financial Audit & Multi-Agent System: Sprint Plan & Tickets

> **Role:** Engineer 3 — Financial Audit & Multi-Agent System  
> **Primary Outcome:** An audit intelligence service that combines structured document data (from Engineer 1) and contract evidence (from Engineer 2) into explainable findings, risk levels, evidence references, and human-review status.  
> **Sources:** `OmniAudit_AI_Team_Sprint_Plan (1).pdf`, `Cahier_des_charges_OmniAudit_AI (1).pdf`, `project.txt`, and `ENGINEER2_RAG_GUIDE.md`.

---

## 1. Scope & Non-Negotiable Rules

### What Engineer 3 Owns
- **Deterministic Financial Audit Engine (A2 — Reconciliation):**
  - 3-way matching (`Invoice ↔ PO ↔ GRN`), supplier/reference matching, line-item matching.
  - Quantity, unit price, discount, transport, tax, and total validation.
  - Duplicate invoice detection, configurable tolerances, and discrepancy severity/risk classification.
- **Multi-Agent Orchestration (Semantic Kernel + Ollama / Phi-3.5-mini q4):**
  - Coordinating Document Analysis (A1), Reconciliation (A2), Contract Analysis (A3, calling Engineer 2's RAG service), Risk Assessment, Evidence Aggregation, and Synthesis/Reporting (A4).
- **Explainable Audit Output & Human-in-the-Loop (HITL) Readiness:**
  - Structured audit report, discrepancy explanations, draft supplier-dispute letters, and explicit `human_validation_required` / functional status.

### Hard Rules
1. **AI explains; code decides:** All financial calculations (price variances, quantity variances, taxes, totals, penalties, tolerance checks) MUST use Python `Decimal` in deterministic business code — **never** `float` and **never** computed by the LLM.
2. **Never invent evidence or auto-approve:** Missing PO/GRN, non-comparable units, unknown currencies, or unverified clauses MUST result in `"À vérifier"` / `human_validation_required: true`, never implicit approval.
3. **No autonomous financial actions:** Never trigger payments, rejections, or dispute sends automatically; draft dispute letters require human approval.
4. **Offline / local runtime:** No external cloud AI APIs at runtime. Use local Ollama (`Phi-3.5-mini` 4-bit) with sequential generation / bounded context (respecting 4 GB VRAM / 16 GB RAM).
5. **Mock first, integrate incrementally:** Do not block on Engineer 1 or Engineer 2. Start with agreed mock JSON (`rag_service/data/samples/mock_discrepancies.json` / `mock_analysis_response.json` and synthetic invoice/PO/GRN JSON) and swap in real services at integration checkpoints.

---

## 2. Sprint Overview

| Sprint | Focus | Key Deliverable |
|---|---|---|
| **Sprint 0** | Research, scope & shared contracts | Audit workflow map, matching/tolerance/severity rules, agreed JSON schemas |
| **Sprint 1** | Basic ingestion & prototypes | Synthetic invoice/PO/GRN dataset + basic matching prototype |
| **Sprint 2** | Audit foundations | Supplier/reference matching, line-item comparison, contract-evidence requirements, reconciliation result schema |
| **Sprint 3** | Deterministic reconciliation | Full 3-way match (`Invoice↔PO↔GRN`), `Decimal` price/qty/tax/total checks, duplicate detection, configurable tolerances & unit tests |
| **Sprint 4** | Multi-agent workflow | Orchestrator + A1/A2/A3/A4 agents (Semantic Kernel + Ollama), connected to Engineer 2's `/analyze` & `/ask`, evidence aggregation |
| **Sprint 5** | Evaluation, reporting & release | Structured audit reports, dispute drafts, human-review status, E2E tests, performance tuning & demo |

---

## 3. Detailed Sprints & Tickets

---

### Sprint 0 — Research, Scope, and Shared Contracts
**Sprint Goal:** Remove ambiguity so all three engineers can build independently in parallel.

#### `E3-S0-01` — Map End-to-End Audit Workflow & Functional Statuses
- **Description:** Document the audit state machine from dossier creation through extraction, 3-way match, contract check, synthesis, and human review.
- **Tasks:**
  - Map the 8-step nominal flow (Creation → Import → Extraction → Validation → Reconciliation → Contract Search → Synthesis → Human Review).
  - Define functional statuses: `À traiter`, `À vérifier`, `Conforme — à approuver`, `Écart contractuellement justifié`, `Écart non justifié détecté`, `Erreur de traitement`.
- **Acceptance Criteria:**
  - Workflow diagram/spec documented and shared with Engineers 1 & 2.

#### `E3-S0-02` — Define Matching, Tolerance, and Discrepancy Rules
- **Description:** Specify the exact deterministic business rules for 3-way reconciliation before writing engine code.
- **Tasks:**
  - Define `Invoice ↔ PO` and `PO ↔ GRN` matching keys (supplier ID/name, PO number, line item reference, unit, currency).
  - Define formulas: `Δ price = invoiced_price - ordered_price`, `Δ qty = invoiced_qty - admissible_received_qty`.
  - Define configurable tolerance thresholds (percentage & absolute amount) and discrepancy categories (`price_variance`, `late_delivery`, `quantity_over_po`, `discount`, `transport`, `tax`, `payment_terms`, `duplicate_invoice`, `missing_document`).
  - Define severity/risk levels (`low`, `medium`, `high`, `critical`) and escalation rules.
- **Acceptance Criteria:**
  - Rules specification reviewed and agreed with the team; covers edge cases (missing PO/GRN, unknown currency, unit mismatch).

#### `E3-S0-03` — Joint Schema Meeting & Shared Data Contracts
- **Description:** Align with Engineer 1 and Engineer 2 on all input/output JSON contracts and identifiers.
- **Tasks:**
  - Agree on shared IDs: `contract_id` (`^[A-Za-z0-9_-]{1,64}$`), `supplier_id`, `chunk_id`, 1-based `page`, `discrepancy_id` (e.g., `D-001`).
  - Define required fields from Engineer 1 (Invoice/PO/GRN JSON, normalized values, confidence scores, page-level evidence).
  - Align on Engineer 2's `/analyze` and `/ask` request/response shapes and error conventions.
  - Define the `AuditResult` JSON schema (findings, risk levels, evidence references, limitations, `human_validation_required`).
- **Acceptance Criteria:**
  - Example JSON files exist for Document JSON, Contract-Evidence JSON, and Audit-Result JSON.
  - Technical decision note written for orchestration & audit engine stack.

---

### Sprint 1 — Basic Ingestion and Prototypes
**Sprint Goal:** Prove the audit lane can process structured inputs and return a usable first reconciliation result independently.

#### `E3-S1-01` — Build Synthetic Invoice / PO / GRN Test Dataset
- **Description:** Create a realistic synthetic dataset of financial document JSONs to test matching without waiting for Engineer 1.
- **Tasks:**
  - Create compliant cases (exact 3-way match).
  - Create mismatch cases: price higher than PO, quantity over GRN, partial delivery, duplicate invoice, missing PO/GRN, tax/total arithmetic error.
  - Include page-level evidence stubs and confidence scores matching the Sprint 0 schema.
- **Acceptance Criteria:**
  - At least 5–8 synthetic JSON test cases stored in fixtures covering nominal and anomaly scenarios.

#### `E3-S1-02` — Implement Basic 3-Way Matching Prototype
- **Description:** Build a minimal runnable Python prototype that reads synthetic Invoice/PO/GRN JSON and outputs a basic discrepancy list.
- **Tasks:**
  - Implement Pydantic v2 input/output models for the Sprint 0 schemas.
  - Implement basic header and total comparison using `Decimal`.
  - Add unit tests verifying that nominal cases pass and seeded mismatches are flagged.
- **Acceptance Criteria:**
  - Runnable CLI/script or function processes a synthetic case and outputs valid `AuditResult` JSON.
  - Basic pytest suite passes.

#### `E3-S1-03` — Sprint 1 Integration Checkpoint
- **Description:** Verify interface compatibility with Engineer 1 and Engineer 2 prototypes.
- **Tasks:**
  - Run one synthetic reconciliation case through the audit prototype and confirm schema alignment with sample outputs from Lanes A and B.
- **Acceptance Criteria:**
  - End-to-end dry run demonstrated with zero dependency on full implementations of other lanes.

---

### Sprint 2 — Audit Foundations
**Sprint Goal:** Establish the technical foundations for supplier/reference matching, line-item comparison, contract-evidence requests, and reconciliation result structure.

#### `E3-S2-01` — Supplier & Document Reference Matching
- **Description:** Implement deterministic matching between Invoice, PO, and GRN headers.
- **Tasks:**
  - Match `supplier_id` / normalized supplier names across Invoice, PO, and GRN.
  - Match PO reference numbers and GRN references; flag missing or mismatched references as `"À vérifier"`.
  - Validate currency consistency across linked documents (reject implicit conversion on unknown currency).
- **Acceptance Criteria:**
  - Header matching handles exact matches, missing PO/GRN, supplier mismatch, and currency mismatch with unit tests.

#### `E3-S2-02` — Line-Item Comparison Foundation
- **Description:** Build line-by-line alignment between Invoice lines, PO lines, and GRN lines.
- **Tasks:**
  - Match line items by SKU/article reference (with fallback handling for unmapped lines).
  - Check unit comparability (e.g., unit vs box); flag non-comparable units as `"À vérifier"`.
  - Prepare line-level comparison records ready for tolerance and arithmetic checks.
- **Acceptance Criteria:**
  - Line-item matcher handles 1-to-1, partial delivery (multiple GRNs), extra un-ordered invoice lines, and unit mismatches.

#### `E3-S2-03` — Contract-Evidence Request Builder & Reconciliation Result Structure
- **Description:** Define how discrepancies map to Engineer 2's contract analysis API and finalize the internal reconciliation result structure.
- **Tasks:**
  - Map internal discrepancy types to Engineer 2's supported `type` values (`price_variance`, `late_delivery`, `quantity_over_po`, `discount`, `transport`, `tax`, `payment_terms`).
  - Build a client/adapter interface that can switch between mock JSON (`mock_analysis_response.json`) and Engineer 2's HTTP API (`POST /contracts/{contract_id}/analyze`).
  - Finalize the `ReconciliationResult` and `Finding` Pydantic models (including `discrepancy_id`, severity, `Decimal` deltas, document evidence, and contract evidence slots).
- **Acceptance Criteria:**
  - Adapter works against mock contract-evidence JSON.
  - Sprint 2 integration checkpoint passes using Engineer 1's fixed fixture JSON as input.

---

### Sprint 3 — Core Deterministic Reconciliation
**Sprint Goal:** Deliver reliable, 100% deterministic, rule-based discrepancy detection before adding multi-agent complexity.

#### `E3-S3-01` — Quantity & Unit Price Reconciliation (`Decimal`)
- **Description:** Implement exact arithmetic checks for `Invoice ↔ PO` and `PO ↔ GRN`.
- **Tasks:**
  - Compare invoiced quantity against PO ordered quantity and GRN admissible received quantity.
  - Compare invoiced unit price against PO unit price.
  - Compute exact `Decimal` deltas (`Δ price`, `Δ qty`, line amount impact).
- **Acceptance Criteria:**
  - 100% arithmetic accuracy on deterministic test cases; zero `float` usage in financial math.

#### `E3-S3-02` — Subtotal, Discount, Tax & Total Recalculation
- **Description:** Independently recalculate invoice arithmetic to catch internal calculation errors.
- **Tasks:**
  - Recalculate `line_total = qty * unit_price - discount`.
  - Recalculate invoice subtotal, tax amounts (per tax rate), and grand total.
  - Flag any rounding or arithmetic discrepancy beyond configured precision.
- **Acceptance Criteria:**
  - Arithmetic validator catches manipulated or miscalculated totals, discounts, and taxes.

#### `E3-S3-03` — Duplicate Invoice Detection
- **Description:** Detect potential duplicate invoices before approval.
- **Tasks:**
  - Check for duplicate `(supplier_id, invoice_number)` and suspicious near-duplicates (same supplier, same amount, same date/PO).
  - Emit a `duplicate_invoice` finding with high/critical risk and reference to the colliding invoice ID.
- **Acceptance Criteria:**
  - Exact and near-duplicate test cases are reliably flagged.

#### `E3-S3-04` — Configurable Tolerances, Severity Rules & Comprehensive Test Suite
- **Description:** Make tolerances configurable and lock down the deterministic engine with thorough tests.
- **Tasks:**
  - Externalize tolerance config (price %, price absolute, quantity %, rounding epsilon) into settings/config schema.
  - Apply severity rules based on delta magnitude, tolerance breach, and missing documents.
  - Write comprehensive unit & functional tests covering all rules, boundary values (at tolerance vs over tolerance), and missing/ambiguous data.
- **Acceptance Criteria:**
  - All deterministic reconciliation tests pass (100% accuracy target on reference suite).
  - **Sprint 3 Integration Checkpoint:** Run one end-to-end fixture set (Invoice/PO/GRN JSON + contract question) and verify findings cite document evidence and accept contract evidence.

---

### Sprint 4 — Contract Analysis & Multi-Agent Workflow
**Sprint Goal:** Connect the deterministic engine, document data, and Engineer 2's contract RAG into an explainable multi-agent audit workflow.

#### `E3-S4-01` — Select & Configure Local Orchestration Framework
- **Description:** Set up Semantic Kernel + local Ollama (`Phi-3.5-mini` 4-bit) orchestration respecting hardware constraints.
- **Tasks:**
  - Configure Semantic Kernel with local Ollama client (offline-only, bounded context, sequential generation lock for 4 GB VRAM).
  - Define the shared `AuditState` / agent I/O contract passed between agents.
- **Acceptance Criteria:**
  - Orchestrator runs locally without external API calls and executes a minimal agent pipeline.

#### `E3-S4-02` — Implement Agent Roles (A1, A2, A3, A4)
- **Description:** Wire the four specialized agents in the orchestration pipeline.
- **Tasks:**
  - **A1 (Document Analyst):** Validates/consumes Engineer 1's structured JSON, flags low-confidence fields and missing mandatory fields.
  - **A2 (Reconciliation Agent):** Invokes the Sprint 3 deterministic reconciliation engine (tool/function calling; no LLM math).
  - **A3 (Contract Auditor):** Calls Engineer 2's `/analyze` (or Semantic Kernel plugin `contract_audit`) for each discrepancy, converts returned string parameters (`"0.5"`, `"10"`) via `Decimal`, and computes any contractual penalty/tolerance math in Python. Branches on `status` (`supported_by_clause`, `contradicted_by_clause`, `ambiguous`, `no_relevant_clause`).
  - **A4 (Synthesis Agent):** Prepares structured findings summary and draft explanations from A1–A3 outputs.
- **Acceptance Criteria:**
  - Each agent respects the "AI explains, code decides" rule and preserves `page` / `chunk_id` / `clause_number` citations.

#### `E3-S4-03` — Evidence Aggregation, Risk Assessment & Human-Review Routing
- **Description:** Combine document evidence, reconciliation deltas, and contract citations into a unified risk assessment.
- **Tasks:**
  - Aggregate all evidence links (invoice/PO/GRN page refs + contract clause citations).
  - Compute final dossier functional status (`Conforme — à approuver`, `Écart contractuellement justifié`, `Écart non justifié détecté`, `À vérifier`).
  - Enforce `human_validation_required: true` on all findings, especially high-risk, ambiguous, or `no_relevant_clause` cases.
- **Acceptance Criteria:**
  - **Sprint 4 Integration Checkpoint:** Connected to Engineer 2's contract agent via stable interface (mock fallback tested); workflow preserves all evidence links and returns risk assessment + human-review status.

---

### Sprint 5 — Evaluation, Reporting, Integration, and Release
**Sprint Goal:** Turn the prototypes into a demonstrable integrated service, generate explainable reports, and verify quality end-to-end.

#### `E3-S5-01` — Structured Audit Report & Discrepancy Explanations
- **Description:** Generate the complete, explainable audit report for the HITL workbench and API consumers.
- **Tasks:**
  - Format the final `AuditReport` JSON (and optional readable summary) with: dossier metadata, executive summary, itemized discrepancies, applied rules, `Decimal` deltas, document + contract citations, confidence/limitations, and functional status.
  - Ensure 100% of alerts link to observable evidence or are explicitly marked unverified (`no_relevant_clause` / missing data).
- **Acceptance Criteria:**
  - Audit report schema validated and consumable by frontend/API.

#### `E3-S5-02` — Draft Supplier-Dispute Explanations & Human-Review Decisions
- **Description:** Support human reviewers with actionable dispute drafts and decision recording.
- **Tasks:**
  - Generate a draft supplier-dispute letter/email for unjustified discrepancies (citing invoice/PO refs, exact `Decimal` amounts, and contract clauses), clearly marked as **draft requiring human approval**.
  - Implement human-review decision recording (approve / reject / request verification, field corrections, reviewer notes, timestamp, rule & model version).
- **Acceptance Criteria:**
  - Dispute drafts are generated only when discrepancies exist and never auto-sent; review decisions persist in the audit journal.

#### `E3-S5-03` — Service API Exposure (FastAPI + Celery/Async)
- **Description:** Expose the audit orchestration service via clean REST endpoints.
- **Tasks:**
  - Expose endpoints to trigger an audit run, poll status, retrieve the audit report, and submit human-review decisions.
  - Integrate with Celery/Redis async worker queue if long-running LLM steps are executed asynchronously.
  - Document endpoints in OpenAPI.
- **Acceptance Criteria:**
  - FastAPI service starts cleanly, exposes OpenAPI docs, and integrates with Engineer 1 and Engineer 2 services.

#### `E3-S5-04` — End-to-End Integration, Performance & Offline Verification
- **Description:** Run the full team end-to-end test suite, measure hardware limits, and prepare the final demo.
- **Tasks:**
  - Run the minimum end-to-end demo scenario: 1 Invoice + 1 PO + 1 GRN + 1 Supplier Contract → extraction → contract question/analysis → 3-way match with ≥ 1 seeded mismatch → explainable audit report with citations and human-review status.
  - Measure end-to-end latency, RAM/VRAM usage (target: `< 10 min/dossier`, fits in 4 GB VRAM / 16 GB RAM).
  - Verify zero outbound external AI API calls in offline mode.
  - Document known limitations, setup steps, and demo script.
- **Acceptance Criteria:**
  - **Sprint 5 Integration Checkpoint:** Full E2E test set passes across all 3 engineers' services; demo scenario and quality/performance metrics recorded.
