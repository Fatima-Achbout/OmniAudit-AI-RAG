# 🛡️ OmniAudit AI — Sovereign Financial Reconciliation & Contract RAG Platform

> **Domain:** Accounts Payable (AP) & Procurement Verification (Local / On-Premise)  
> **Architecture:** 3-Service Event & REST Pipeline (`doc_service` + `rag_service` + `reconciliation_service`)  
> **Tech Stack:** Python 3.11 / 3.12, FastAPI, Pydantic v2, PyMuPDF, RapidOCR, Microsoft Presidio, FastEmbed (CPU), PostgreSQL 16 + `pgvector`, Ollama (`Phi-3.5-mini` 4-bit), Semantic Kernel, Celery + Redis, MinIO  
> **Core Principle:** *AI interprets and explains; business code calculates and decides.* All financial math uses Python `Decimal` — never `float` or LLM arithmetic — with mandatory human validation (`human_validation_required: true`).

![Python](https://img.shields.io/badge/Python-3.11%20%7C%203.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Pydantic%20v2-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL%2016-pgvector-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-Phi--3.5--mini%20q4-7C3AED?style=for-the-badge)
![Deployment](https://img.shields.io/badge/Runtime-100%25%20Offline%20%2F%20On--Premise-0F766E?style=for-the-badge)

---

## 📌 Project Overview

**OmniAudit AI** is a sovereign, 100% local multi-agent platform for **financial document verification and contract reconciliation**. It extracts structured data from supplier PDFs, performs deterministic **3-way matching** (`Invoice ↔ Purchase Order ↔ Goods Received Note`), verifies discrepancies against **supplier contracts** using Hybrid RAG, and produces an **explainable, evidence-backed report** for human review.

### ✨ Key Guarantees & Constraints

- **100% Offline / On-Premise:** Zero external AI API calls at runtime; 0 € in commercial licenses.
- **Hardware-Conscious:** Engineered for **4 GB VRAM** (4-bit quantized `Phi-3.5-mini` via Ollama, sequential generation) and **16 GB RAM** (CPU embeddings, OCR, and database).
- **Privacy First:** Automatic PII detection and masking (Microsoft Presidio + spaCy) before LLM inference or page-text sharing.
- **Full Traceability:** Every extracted field and contract citation links back to a `document_id`, 1-based `page` number, bounding box (`bbox`), or `chunk_id`.

---

## 🏗️ Project Architecture

### 1. How It Works (Simple Overview)

Think of **OmniAudit AI** as a 4-step assistant for checking supplier invoices—everything runs privately on your own computer/server, and a human always makes the final decision:

```mermaid
flowchart LR
    U["1. Upload Documents<br/>Invoice, Purchase Order,<br/>Delivery Note & Contract"] --> R["2. Read & Extract<br/>Turns PDFs & scans<br/>into clean numbers"]
    R --> C["3. Check the Math<br/>Compares prices, quantities,<br/>taxes & delivery dates"]
    C -->|If something looks wrong| K["4. Check the Contract<br/>Finds the exact contract clause<br/>and page number"]
    C -->|If everything matches| H["5. Human Review<br/>Clear report + proof.<br/>Human approves or disputes"]
    K --> H
```

- **Step 1 — Read the paperwork:** You upload the invoice, purchase order (PO), delivery note (GRN), and supplier contract (even scanned PDFs). Personal details (names, phones, bank info) are automatically hidden.
- **Step 2 — Check the numbers:** The system compares what was **ordered**, what was **delivered**, and what was **billed** using exact financial math (no AI guessing).
- **Step 3 — Check the contract:** If there is a difference (for example, a higher price or a late delivery), the AI reads the supplier contract and brings back the **exact rule and page number**—or tells you honestly if no rule was found.
- **Step 4 — Human decision:** You get a clear report with proof from every document (plus a draft dispute email if needed) to approve, reject, or investigate.

---

### 2. Technical Architecture (For Developers & IT)

```mermaid
flowchart TB
    subgraph CLIENT["User / HITL Workbench"]
        UI["AP Analyst / Finance Reviewer<br/>Upload PDFs & Review Decisions"]
    end

    subgraph SERVICES["Three-Service Architecture (HTTP + JSON)"]
        E1["doc_service (Port 8001)<br/>Document Intelligence<br/>PyMuPDF + RapidOCR + Presidio PII<br/>Classification + Field/Table Extraction"]
        E2["rag_service (Port 8000)<br/>Contract RAG<br/>Clause Splitting + FastEmbed CPU<br/>pgvector + Full-Text Hybrid Search<br/>Grounded Citations (/ask, /analyze)"]
        E3["reconciliation_service (Port 8002)<br/>Financial Reconciliation & Agents<br/>Deterministic Decimal 3-Way Match (A2)<br/>Multi-Agent Orchestration (A1, A3, A4)<br/>Evidence Aggregation & Dispute Drafts"]
    end

    subgraph INFRA["Shared Local Infrastructure (docker-compose.yml)"]
        PG[("PostgreSQL 16 + pgvector<br/>Port 5433")]
        RD[("Redis<br/>Port 6379")]
        MN[("MinIO S3 Storage<br/>Ports 9000 / 9001")]
        OL["Ollama (Phi-3.5-mini q4)<br/>Port 11434"]
    end

    UI -->|1. Upload Invoice, PO, GRN PDFs| E1
    UI -->|2. Upload Contract PDF| E2
    E1 -->|Optional: masked contract pages| E2
    E1 -->|3. Structured JSON + bbox evidence| E3
    E3 -->|4. Discrepancies| E2
    E2 -->|5. Clauses, citations & parameters| E3
    E3 -->|6. Explainable report + draft dispute| UI

    E1 --- MN
    E1 --- RD
    E2 --- PG
    E2 --- RD
    E2 --- MN
    E2 --- OL
    E3 --- OL
```

### End-to-End Audit Flow
1. **Extract (`doc_service :8001`):** Reads native or scanned PDFs (PyMuPDF / RapidOCR), masks PII, classifies (`invoice`, `purchase_order`, `goods_received_note`, `contract`), and outputs typed JSON with `confidence`, `status` (`ok`, `uncertain`, `missing`, `invalid`), and page/box coordinates.
2. **Reconcile (`reconciliation_service :8002`):** Validates required fields, checks arithmetic (`Decimal`), detects duplicate invoices, and runs a 3-way match (`Invoice ↔ PO ↔ GRN`) for price, quantity, tax, and delivery delays.
3. **Verify Against Contract (`rag_service :8000`):** Sends detected discrepancies to `POST /contracts/{contract_id}/analyze`, which retrieves relevant contract clauses via hybrid search (`pgvector` + PostgreSQL full-text) and returns verbatim citations and raw parameter strings.
4. **Synthesize & Human Review (`reconciliation_service :8002`):** Computes contractual penalties in Python `Decimal`, assigns a functional status (`Conforme — à approuver`, `Écart contractuellement justifié`, `Écart non justifié détecté`, `À vérifier`), drafts a dispute letter if needed, and leaves final approval to a human reviewer.

---

## 🧩 Core Modules

| Service | Port | Responsibility |
|---|---|---|
| `doc_service/` | `8001` | PDF/OCR extraction, PII masking, classification, field/table extraction, and evaluation suite (`doc_service/README.md`) |
| `rag_service/` | `8000` | Contract ingestion, clause chunking, CPU embeddings, hybrid search, grounded RAG & `/analyze` API (`rag_service/docs/openapi.json`) |
| `reconciliation_service/` | `8002` | Deterministic `Decimal` 3-way matching, multi-agent orchestration, evidence aggregation, and reporting (`reconciliation_service/docs/`) |

---

## 📁 Repository Structure

```text
OmniAudit-AI-RAG/
├── docker-compose.yml          # Shared PostgreSQL/pgvector, Redis, MinIO, Ollama
├── README.md                   # Project overview & full architecture (this file)
│
├── doc_service/                # Document Intelligence & OCR (:8001)
├── rag_service/                # Contract RAG & Analysis (:8000)
├── reconciliation_service/     # 3-Way Match & Multi-Agent System (:8002)
│   ├── app/
│   │   ├── schemas/            # Pydantic v2 input/output contracts
│   │   ├── reconciliation/     # Deterministic Decimal 3-way match prototype
│   │   └── cli.py              # Runnable CLI for fixture testing
│   ├── data/
│   │   ├── examples/           # Example AuditResult JSON
│   │   └── fixtures/           # 7 synthetic Invoice/PO/GRN test cases
│   ├── docs/                   # Workflow, matching rules, contracts & tech decisions
│   ├── tools/                  # Synthetic fixture generator
│   └── tests/                  # Pytest unit & Sprint 1 checkpoint tests
│
└── scripts/                    # Shared startup, smoke, and orchestration scripts
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **API & Validation** | Python 3.11 / 3.12, FastAPI, Pydantic v2 |
| **Document & OCR** | PyMuPDF, RapidOCR (PaddleOCR models) |
| **Privacy** | Microsoft Presidio + spaCy + custom rules |
| **Contract RAG** | FastEmbed (`paraphrase-multilingual-MiniLM-L12-v2`, CPU), PostgreSQL 16 + `pgvector` + Full-Text Search |
| **Local LLM & Agents** | Ollama (`phi3.5:3.8b` 4-bit), Semantic Kernel |
| **Async & Storage** | Celery + Redis, MinIO (S3-compatible) |
| **Financial Math** | Pure Python `decimal.Decimal` |

---

## 🚀 Quick Start

### 1. Start Shared Infrastructure
```powershell
docker compose up -d
```
*(Starts PostgreSQL/pgvector on `5433`, Redis on `6379`, MinIO on `9000`/`9001`, and Ollama on `11434`.)*

### 2. Run Each Service & Its Tests

- **Document Service (`doc_service` — port `8001`):**
  ```powershell
  cd doc_service
  .\.venv\Scripts\python.exe -m pytest
  .\.venv\Scripts\python.exe -m uvicorn doc_service.app.main:app --port 8001
  ```

- **Contract RAG Service (`rag_service` — port `8000`):**
  ```powershell
  powershell -ExecutionPolicy Bypass -File scripts\run-production.ps1
  ```

- **Reconciliation Service (`reconciliation_service` — port `8002`):**
  ```powershell
  cd reconciliation_service
  .\.venv\Scripts\python.exe -m pytest -v
  .\.venv\Scripts\python.exe -m reconciliation_service.app.cli data\fixtures\case_02_price_higher.json
  ```
