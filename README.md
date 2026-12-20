# OmniAudit AI — Sovereign Offline AP & Contract Intelligence

**OmniAudit AI** is a 100% local, on-premise Accounts Payable (AP) verification and contract intelligence platform. It combines CPU-first OCR, deterministic `Decimal` 3-way matching (Invoice vs. Purchase Order vs. Goods Received Note), hybrid local Contract RAG, and role-based human-in-the-loop governance (**Analyste**, **Approbateur**, **Admin**).

---

## Core Architectural Invariants

- **100% Offline & Sovereign:** Zero external cloud AI APIs at runtime — all OCR, embeddings, vector search, and LLM inference run locally.
- **Strict Hardware Budget:** Engineered for **4 GB VRAM** (`phi3.5:3.8b` quantized via Ollama) and **16 GB RAM** (CPU `RapidOCR`, CPU `FastEmbed`, single-concurrency Celery).
- **Zero Financial Math in the LLM:** Every unit price, quantity, tax, tolerance cap, and late-delivery penalty is computed deterministically in Python `Decimal`.
- **Mandatory Human-in-the-Loop (`HITL`):** `human_validation_required` is always `true`; AI explains anomalies and drafts supplier disputes, while humans approve or reject.
- **Immutable Audit Trail:** Every dossier mutation, role change, and financial decision is recorded in an append-only PostgreSQL `audit_log` protected by database triggers.

---

## System Architecture

```mermaid
flowchart TB
    UI["frontend (:5173)<br/>React · TypeScript · Three.js 3D Twin<br/>Roles: Analyste · Approbateur · Admin"]
    API["platform_api (:8003)<br/>FastAPI · JWT + RBAC · Dossiers · Versioning · Audit Log"]
    DOC["doc_service (:8001)<br/>PyMuPDF · RapidOCR ONNX (CPU)<br/>BBox · Presidio PII Masking"]
    RAG["rag_service (:8000)<br/>FastEmbed CPU · pgvector + BM25 + RRF<br/>Ollama Phi-3.5-mini · Quote Verifier"]
    REC["reconciliation_service (:8002)<br/>Deterministic Decimal Engine<br/>State-Machine Orchestrator (A1 -> A2 -> [A3] -> A4)"]

    PG[("PostgreSQL + pgvector (:5433)")]
    MINIO[("MinIO Object Storage (:9000)")]
    REDIS[("Redis + Celery (:6379)")]
    OLLAMA["Ollama Local LLM (:11434)"]

    UI <-->|"REST API (/api/v1, /auth)"| API
    API <--> DOC
    API <--> RAG
    API <--> REC
    REC <-->|"Clause Verification"| RAG
    API --- PG
    API --- MINIO
    DOC --- REDIS
    RAG --- PG
    RAG --- REDIS
    RAG --- OLLAMA
```

---

## Microservices & Ports

| Service | Port | Responsibility | Documentation |
| :--- | :---: | :--- | :--- |
| **`frontend`** | `:5173` | React + TypeScript UI, 3D Digital Twin (`/`), role-based cockpit (`/cockpit`), Vision flows | [`frontend/README.md`](./frontend/README.md) |
| **`platform_api`** | `:8003` | Central orchestration API, Argon2id/JWT auth, RBAC, PDF storage, versioned reports, immutable `audit_log` | [`platform_api/README.md`](./platform_api/README.md) |
| **`doc_service`** | `:8001` | Native PDF & scanned OCR (`RapidOCR` CPU), layout/column parsing, bounding boxes, PII masking | [`doc_service/README.md`](./doc_service/README.md) |
| **`rag_service`** | `:8000` | Clause-aware contract ingestion, CPU `FastEmbed`, hybrid search (`pgvector` + `tsvector` + RRF), citation & injection guardrails | [`rag_service/README.md`](./rag_service/README.md) |
| **`reconciliation_service`** | `:8002` | Deterministic 3-way matching (`Decimal`), A1–A4 state-machine agents, risk scoring, dispute letter drafts | [`reconciliation_service/README.md`](./reconciliation_service/README.md) |

---

## Deterministic Multi-Agent Pipeline (`A1 -> A2 -> [A3] -> A4`)

Instead of an autonomous LLM loop, `reconciliation_service` runs a **deterministic state-machine orchestrator** with fault isolation (`technical_error` → *Erreur de traitement*), per-step timing (`duration_ms`), and optional Semantic Kernel plugin wiring (`ContractAuditPlugin`):

1. **A1 — Document Validation Agent:** Normalizes OCR payloads (Invoice, PO, GRN) and flags missing documents or low-confidence OCR fields (*À vérifier*).
2. **A2 — 3-Way Reconciliation Agent:** Computes exact `Decimal` unit price variances, over-billed quantities against single or multi-GRN deliveries, arithmetic/tax mismatches, and duplicate invoices.
3. **A3 — Contract Evidence Agent *(Conditional)*:** Skipped automatically when `A2` finds 0 RAG-eligible discrepancies. Retrieves verbatim contract clauses + 1-based page numbers from `rag_service` and applies fail-closed `Decimal` cap/penalty overrides (`contradicted_by_clause` vs. `supported_by_clause`).
4. **A4 — Synthesis & Dispute Agent:** Summarizes findings, assigns risk (`low` / `medium` / `high` / `critical`), and drafts supplier dispute letters (strictly suppressed for internal `missing_document` cases).

---

## Quickstart (Windows PowerShell)

### 1. Start Infrastructure (PostgreSQL, Redis, MinIO)
```powershell
docker compose up -d postgres redis minio
```

### 2. Configure Local Environment & Database (First Time Only)
Copy `.env.example` to `.env`, then run migrations and seed the 3 demo accounts (`analyste@omniaudit.local`, `approbateur@omniaudit.local`, `admin@omniaudit.local`):
```powershell
. .\scripts\load-env.ps1
python -m alembic -c platform_api\alembic.ini upgrade head
$env:PLATFORM_SEED_PASSWORD = "OmniAudit2026!"
python -m platform_api.seed
Remove-Item Env:PLATFORM_SEED_PASSWORD
```

### 3. Launch All 6 Services in One Command
```powershell
powershell -ExecutionPolicy Bypass -File scripts\start-all.ps1 -Minimized
```
Open **http://localhost:5173** in your browser.

To stop all services cleanly:
```powershell
powershell -ExecutionPolicy Bypass -File scripts\stop-all.ps1
```

### 4. Seed Live Company Dossiers (Optional)
Organizes real company PDF bundles (`doc_service` + `rag_service`) into `data/dossiers/` and runs them through the live pipeline (`:8003` → `:8001` → `:8002` → `:8000`):
```powershell
python scripts\seed_live_dossiers.py --limit 10   # seed 10 live dossiers
python scripts\seed_live_dossiers.py --all        # seed all 87 discovered bundles
```

---

## Evaluation, Benchmarks & Testing

### Automated Test Suites
Run all unit/service suites + live E2E report generation:
```powershell
powershell -ExecutionPolicy Bypass -File scripts\run-all-tests.ps1 -Notify
```

| Layer | Automated Tests | Key Measured Benchmarks |
| :--- | :---: | :--- |
| **OCR (`doc_service`)** | **2,203 passed** | FATURA `dev`: **92.0%** accuracy (`2.02s` median) · FATURA `test`: **90.7%** accuracy (`2.39s` median, `0` silent errors) |
| **Contract RAG (`rag_service`)** | **506 passed** | 47-question gold set (`FastEmbed`): Hybrid RRF **Recall@1 = 95.0%**, **Recall@3 = 100%**, **Recall@5 = 100%**, **MRR = 0.975** |
| **Agents & Math (`reconciliation_service`)** | **55 passed** | 7 deterministic edge cases (`case_01`–`case_07`), prompt-injection (`CTR-INJ-001`) & abstention (`CTR-NOANS-001`) guards |

---

## Repository Structure

```text
OmniAudit-AI-RAG/
├── doc_service/              # OCR, PDF parsing, PII masking & FATURA benchmarks (:8001)
├── rag_service/              # Hybrid pgvector + BM25 + RRF contract RAG (:8000)
├── reconciliation_service/   # Deterministic Decimal matching & A1–A4 agents (:8002)
├── platform_api/             # Auth/RBAC, dossiers, PostgreSQL & audit_log (:8003)
├── frontend/                 # React + TypeScript + Three.js application (:5173)
├── scripts/                  # start-all.ps1, stop-all.ps1, seed_live_dossiers.py, run-all-tests.ps1
├── docs/                     # Unified system test reports
├── docker-compose.yml        # PostgreSQL (pgvector), Redis, MinIO, Ollama
└── .env.example              # Local environment template
```
