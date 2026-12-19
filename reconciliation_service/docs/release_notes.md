# Release Notes — `reconciliation_service` (Sprints 0–5 Complete)

> **Service:** `reconciliation_service` (Port `8002`)  
> **Version:** `0.2.0`  
> **Core Invariant:** *AI explains; business code decides.* 100% Python `Decimal` arithmetic, zero external cloud AI calls, `human_validation_required: true`.

---

## 1. Delivered Capabilities (Sprints 0–5)

- **Sprint 0:** Audit workflow & 6 functional statuses (`audit_workflow.md`), matching/tolerance/severity rules (`matching_rules.md`), shared contracts (`shared_contracts.md`), tech decision (`tech_decision.md`), and `audit_result_example.json`.
- **Sprint 1:** 7 synthetic Invoice/PO/GRN fixtures (`data/fixtures/`), Pydantic v2 schemas (`inputs.py`, `report.py`), basic `Decimal` prototype, CLI, and Sprint 1 checkpoint against `doc_service/data/demo/*.result.json`.
- **Sprint 2:** Supplier normalization & ICE→`SUP-xxx` registry (`supplier_map.py`), header matching (`header_match.py`), line-item alignment + multi-GRN sum + unit comparability (`line_match.py`), and `rag_service` `/analyze` adapter (`rag_client.py`).
- **Sprint 3:** Full deterministic `Decimal` engine (`price_qty.py`, `tax_totals.py`, `duplicates.py`, `tolerances.py`, `engine.py`, `config.py`).
- **Sprint 4:** Offline `OllamaClient` (`phi3.5:3.8b`, 4 GB VRAM sequential lock, host allowlist) + `FakeLLMClient`, `AuditState`, `AuditOrchestrator`, Agents `A1`–`A4`, cross-document evidence aggregation (`evidence.py`), and HITL reviewer routing (`risk_routing.py`).
- **Sprint 5:** Structured `AuditReport` JSON + Markdown renderer (`report_builder.py`), draft supplier-dispute generator (`dispute_draft.py`), append-only review journal (`review_store.py`), FastAPI REST API on port `8002` (`routes.py`, `main.py`), PowerShell run/smoke scripts, and offline + prompt-injection E2E tests.

---

## 2. Quality & Verification Metrics

- **Deterministic Reconciliation Accuracy:** **100%** on all unit, boundary, and fixture test cases (zero `float` arithmetic).
- **Evidence Traceability:** **100.0%** of alerts linked to observable document `page`/`bbox` and/or contract `clause_number`/`page` citations, or explicitly marked unverified.
- **Offline Security:** Verified **0 outbound network calls** in `local` mode (`urllib.request.urlopen` monkeypatched to fail); `OllamaClient` refuses any non-local host URL.
- **Prompt Injection Defense:** Verified that malicious instructions injected into document text cannot alter `Decimal` discrepancies or bypass `human_validation_required: true`.
- **Local Latency:** `< 2 s` end-to-end in `local` mode (live Ollama `phi3.5:3.8b` synthesis latency depends on host GPU/CPU and runs sequentially under `_GENERATION_LOCK`).

---

## 3. Known Limitations

1. **In-Memory / JSONL Persistence:** Reports are held in memory and human-review decisions persist to an optional JSONL file by default; PostgreSQL persistence is marked `# REVISE:` for full production deployment.
2. **Hardcoded Demo Supplier Map:** `DEFAULT_SUPPLIER_REGISTRY` currently maps `Atlas Composants SA` (`001234567000089` → `SUP-001`, `CTR-FR-001`); additional suppliers must be registered in `supplier_map.py` or loaded from DB/config.
3. **Live Ollama & `rag_service` Production Profile:** Full live inference (`RECON_PROFILE=production`) requires `docker compose up -d` (Ollama with `phi3.5` pulled) and `rag_service` running on `:8000`.

---

## 4. Minimum End-to-End Demo Scenario

1. **Start `reconciliation_service` (local offline profile, port `8002`):**
   ```powershell
   powershell -ExecutionPolicy Bypass -File reconciliation_service\scripts\run-reconciliation-service.ps1
   ```
2. **Run the smoke test (in a second terminal):**
   ```powershell
   powershell -ExecutionPolicy Bypass -File reconciliation_service\scripts\smoke-reconciliation-service.ps1
   ```
3. **Inspect Swagger UI:** Open `http://127.0.0.1:8002/docs` to view `POST /reconcile`, `GET /reconcile/SMOKE-DEMO-01`, `GET /reconcile/SMOKE-DEMO-01/markdown`, and `POST /reconcile/SMOKE-DEMO-01/review`.
