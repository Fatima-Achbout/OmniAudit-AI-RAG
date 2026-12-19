# `rag_service` — Contract Hybrid RAG & Clause Analysis Service

`rag_service` owns **contract ingestion, clause-aware chunking, hybrid search (`pgvector` + `tsvector` + RRF), and grounded discrepancy analysis** with verbatim quote verification.  
It **does NOT** perform invoice OCR (`doc_service`), deterministic 3-way `Decimal` math (`reconciliation_service`), or autonomous financial approvals (`human_validation_required` is always `true`).

---

## Hardware & Offline Prerequisites
- **100% Local / Offline:** Zero outbound cloud API calls.
- **PostgreSQL 16 + `pgvector`:** Stores contract metadata, `tsvector` full-text indexes, and `384`-dim `FastEmbed` vectors.
- **Redis:** Celery broker/result backend for async ingestion.
- **Ollama (`phi3.5:3.8b`):** Shared 4-bit quantized local LLM tag across `rag_service` and `reconciliation_service`.
- **Hardware Envelope:** `FastEmbed` + PostgreSQL run on **CPU**; `Phi-3.5-mini` runs sequentially within **4 GB VRAM / 16 GB RAM**.

---

## Key Environment Variables

| Variable | Default | Purpose |
| :--- | :--- | :--- |
| `DATABASE_URL` | *(set in `.env`)* | PostgreSQL + `pgvector` connection string |
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Local Ollama endpoint (non-local hosts rejected) |
| `OLLAMA_MODEL` | `phi3.5:3.8b` | Shared 4-bit quantized local LLM tag |
| `EMBEDDING_MODEL` | `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | CPU `FastEmbed` model (`384` dims) |
| `FUSION_METHOD` | `rrf` | Hybrid fusion mode (`rrf` or `weighted`) |
| `RRF_K` | `60` | Reciprocal Rank Fusion smoothing constant |
| `RELEVANCE_THRESHOLD_HYBRID` | `0.15` | Abstention cutoff before calling Ollama |
| `TOP_K` | `5` | Number of retrieved clauses passed to generation |

---

## Quickstart Commands

```powershell
# 1. Start API (port 8000)
uvicorn rag_service.app.main:app --host 0.0.0.0 --port 8000

# 2. Start Celery worker (16 GB RAM safe)
celery -A rag_service.app.worker.celery_app worker --concurrency=1 --loglevel=info

# 3. Run full pytest suite (offline mock mode, auto-writes rag_service/docs/rag_tests_latest.md)
powershell -ExecutionPolicy Bypass -File rag_service\scripts\run-rag-tests.ps1 -Notify

# 4. Run retrieval & chunking evaluation
python -m rag_service.eval.run_eval --embedder fastembed
```

---

## Documentation Map

| Doc | Scope |
| :--- | :--- |
| [01_architecture_adr.md](docs/01_architecture_adr.md) | System architecture, Mermaid pipelines, invariants & ADRs |
| [02_ingestion_chunking.md](docs/02_ingestion_chunking.md) | Normalization, clause parsing, `chunk_id` & PostgreSQL schema |
| [03_retrieval_ranking.md](docs/03_retrieval_ranking.md) | Hybrid search (`pgvector` + `tsvector` + RRF) & abstention gate |
| [04_api_contracts.md](docs/04_api_contracts.md) | HTTP endpoints, Pydantic schemas, SK plugin & `extracted_parameters` |
| [05_security_guardrails.md](docs/05_security_guardrails.md) | Prompt injection defense, quote grounding & 4 GB VRAM lock |
| [06_evaluation_benchmarks.md](docs/06_evaluation_benchmarks.md) | 10-contract corpus, retrieval ablation, quality gates & live test link |
