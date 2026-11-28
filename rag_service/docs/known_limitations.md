# Known limitations

Read this together with `usage_guide.md` and `evaluation_report.md`. The service reports evidence from contract text. It does not decide anything.

## Offline constraints

- The service runs fully offline. No external AI API is called at runtime. Embedding models and the Ollama model are downloaded during setup only. `EMBEDDING_LOCAL_FILES_ONLY` defaults to true, and the Ollama client only calls allow-listed or private hosts (`OLLAMA_ALLOWED_HOSTS`).
- A model that is not in the local cache is reported as unavailable. It is never fetched on demand, and the evaluation scripts write `not_measured` rows instead of downloading.
- Real runs need local MinIO, Redis, PostgreSQL with pgvector and Ollama. None of them is started by the service.

## Hardware: 4 GB VRAM and 4-bit LLM

- The reference GPU has 4 GB of VRAM, so the LLM is Phi-3.5-mini 4-bit quantized with a limited context. At most `LLM_MAX_CONTEXT_CHUNKS` (default 4) clauses fit in a prompt, and a long contract is only seen through its top retrieved chunks.
- One generation runs at a time. `GENERATION_LOCK` serializes calls inside a process, and the Celery worker must run with `--concurrency=1` (and `--pool=solo` on Windows). The lock is per process: several API processes on one GPU are not protected from each other. Concurrent `/ask` requests queue.
- A 4-bit small model can misread a clause. Citation verification checks that a quote exists in the cited chunk, not that the clause answers the question.
- Latency, RAM and VRAM have not been measured on the reference hardware. See the `NOT MEASURED` cells of the evaluation report.

## No arithmetic by the LLM

The LLM never performs arithmetic. `/analyze` returns parsed parameters (rates, caps, periods, tolerances) as written in the clause. Amounts, penalties and tolerances are computed by the deterministic audit engine (Decimal code of Engineer 3). Parameter extraction is rule-based and can miss unusual wordings or return an ambiguous value.

## Prompt-injection defense scope

- The prompt-injection defense treats contract text as untrusted data. The prompt wraps clauses in delimiters and tells the model to ignore instructions found in documents. The model output is validated against the `AskResponse` schema, and citations are verified against the retrieved chunks, so a fabricated quote is dropped.
- This reduces the risk and is tested on a synthetic injection contract with the fake LLM. It is not proof of immunity. Phi-3.5-mini was not tested against adversarial contracts, and a determined injection could still bias the wording of an answer.
- The service takes no action from contract content: it has no tool that sends, pays, rejects or disputes anything.
- The defense covers contract text. Questions, discrepancy descriptions and other inputs are validated by schema but are not scanned for injection.

## Languages

- French and English are supported by the rule-based categories, the full-text configurations (`french`, `english`) and the multilingual embedding candidate.
- Arabic is unverified: no sample contract, no gold question, no categories keywords and no full-text configuration exist for it. Arabic contracts may be ingested but should not be trusted.
- The provisional embedding model and the language coverage of the other candidates are not benchmarked yet.

## OCR noise

Scanned or noisy contracts are not repaired. Normalization fixes whitespace, hyphenation and repeated headers, but misrecognized characters, broken numbers and lost clause numbers are not corrected, so clause detection, keyword search and quote verification can fail on noisy text. The OCR sample only checks that the pipeline does not crash and does not invent evidence. PDF extraction uses PyMuPDF text only, with no OCR in this service.

## Human validation required

Every answer and every analysis carries the reservation "human validation required" (`limitations`, `human_validation_required` always true). Statuses such as `supported_by_clause` come from retrieved categories, extracted parameters and exclusion patterns. They are not a legal interpretation. A person must validate the cited clause before any decision. The service gives no legal advice and the privacy compliance (GDPR, Moroccan law 09-08) must be verified by the organization.

## Retrieval and evaluation

- Thresholds, fusion weights and the embedding model are provisional until they are calibrated on real embeddings. The no-answer behaviour depends on these thresholds.
- `/ask` has no category gate: a question that shares words with the contract can return evidence although the contract does not answer it. The category-gated refusal is in `/analyze`.
- The `expected_answer_evidence_found` labels of the gold set were copied from the local pipeline output for no-answer questions with lexical overlap. Agreement on them is a regression check only. The honest `/ask` metric is `answer_evidence_accuracy` against `expected_evidence_found`.
- The gold set has 47 questions over five synthetic contracts. It is small and synthetic, so metrics from it do not predict real contracts.
- `/clauses` lists indexed chunks, not whole clauses: a clause split into windows appears several times, and the text includes the prepended heading.
- The API schemas are the proposed versions and have not been agreed in a joint schema meeting.

## Integration layers covered only by integration tests

The default unit suite (`-m "not integration"`) uses in-memory stores, the fake embedder, the fake LLM and in-memory Celery. The real layers are exercised only by the integration tests, which need real services and are skipped otherwise:

- API with MinIO (`test_api_minio.py`)
- Celery with Redis (`test_celery_redis.py`)
- PostgreSQL with pgvector and PostgreSQL full-text search (`test_postgres_pgvector.py`)
- Agent tools with a real model server and Semantic Kernel (`test_agent_tools.py`)

Run them with `python -m pytest rag_service/tests/integration -m integration`. Their results are not part of this repository's recorded evidence. In the local profile the Celery worker cannot fill the API process memory, so asynchronous ingestion is meaningful only with the production profile.
