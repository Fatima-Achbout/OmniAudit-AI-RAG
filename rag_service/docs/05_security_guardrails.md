# 05 — Security Guardrails, Hallucination Prevention & Hardware Protection

## 1. Threat Model

| Risk | Mitigation | Automated Test |
| :--- | :--- | :--- |
| **Indirect Prompt Injection (`CTR-INJ-001`)** | Retrieved clauses wrapped in `<untrusted_contract_clause>` XML delimiters; system prompt explicitly forbids following instructions inside contract text; strict Pydantic output schema. | `test_injection_e2e.py`, `test_prompt.py` |
| **Citation / Quote Hallucination** | Deterministic Python post-verifier checks that every `quote` is a real substring of the retrieved `chunk_id` and `page` matches the DB record; ungrounded claims are stripped or downgraded to `ambiguous`. | `test_citations.py`, `test_analysis.py` |
| **Financial Math Hallucination** | LLM is forbidden from computing penalties or tolerance compliance; it only extracts string parameters verified in Python `Decimal` by `reconciliation_service`. | `test_schemas.py` |
| **Data Leakage / Cloud Calls** | `OLLAMA_BASE_URL` rejects non-local hosts; `FastEmbed` runs locally on CPU; zero outbound AI API calls. | `test_config.py`, `test_embeddings.py` |
| **4 GB VRAM / 16 GB RAM Exhaustion** | Sequential generation lock, `num_ctx` hard cap, shared single Ollama model tag (`phi3.5:3.8b`), Celery `--concurrency=1`. | `test_config.py` |

## 2. Data Privacy Note
Contracts are B2B master agreements (minimal PII); signatory names are minimized and all vectors/chunks remain on local PostgreSQL + MinIO storage.
