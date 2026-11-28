# Sprint 5 note

Scope: evaluation tooling, documentation and release of the REST service (B8 Sprint 5, B11.2). All data is synthetic and anonymized.

## Delivered

- `rag_service/docs/usage_guide.md`: setup (core and optional requirements, models downloaded during setup only with `EMBEDDING_CACHE_DIR`, `sql/schema.sql`), configuration table, `RAG_PROFILE`, how to start `uvicorn rag_service.app.main:app` and a Celery worker with `--concurrency=1` (`--pool=solo` on Windows) next to the in-process `GENERATION_LOCK`, the six endpoints with request and response examples, and the unit and integration test commands.
- `rag_service/docs/evaluation_report.md`: methodology (Recall@K, Precision@K, MRR, citation accuracy, evidence accuracy, latency, RAM and VRAM), tables for vector vs keyword vs hybrid, chunking variants and embedding models, the `hybrid_ge_best_single` outcome, the meaning of the two evidence labels, the reference hardware and the provisional configuration. Cells that need real models or the reference hardware read `NOT MEASURED` with the command that produces them. Fake-embedder numbers are labeled as pipeline checks.
- `rag_service/docs/known_limitations.md`: offline constraints, 4 GB VRAM and 4-bit LLM, no LLM arithmetic, prompt-injection scope, French and English supported with Arabic unverified, OCR noise, human validation, integration layers covered only by integration tests.
- `rag_service/docs/export_openapi.py` and the generated `rag_service/docs/openapi.json` (six paths). `export(path=None)` builds the schema with `create_app().openapi()`. The default target is next to the script, whatever the current directory.
- `rag_service/tests/test_docs.py`: keyword and section checks on the documents, the number-with-unit rule for the latency and memory tables, `export()` to a temporary path and to its default path, and a comparison of the committed `openapi.json` with a fresh export.
- The evaluation scripts of the earlier tasks (`run_eval`, `compare_chunking`, `benchmark_embeddings`, `measure_latency`, `measure_resources`) run offline. With the fake embedder, `run_eval` reports `hybrid_ge_best_single` true as a pipeline check (hybrid MRR ties with keyword).

## Demo

Offline, from the repository root. No command needs a network, a model or an external service.

```
python -m rag_service.eval.run_eval
python -m rag_service.eval.compare_chunking
python -m rag_service.eval.measure_latency
python -m rag_service.eval.measure_resources
python -m rag_service.eval.benchmark_embeddings
python rag_service/docs/export_openapi.py
uvicorn rag_service.app.main:app --host 127.0.0.1 --port 8000
python -m pytest rag_service/tests/test_docs.py -q -p no:cacheprovider -m "not integration"
python -m pytest rag_service/tests -q -p no:cacheprovider -m "not integration"
python -m pytest rag_service/tests/integration -m integration -q -p no:cacheprovider
```

Expected output shape:

- `run_eval`: writes `mode_comparison.json` and `answer_eval.json` to `rag_service/eval/results/` and prints one JSON document with the label `embedder: fake (not a model benchmark)`, the `vector`, `keyword` and `hybrid` metric blocks (`recall@1/3/5`, `precision@1/3/5`, `mrr`, `evidence_accuracy`), `best_mode`, `hybrid_ge_best_single`, and an `answer_eval` block with `citation_accuracy` and `answer_evidence_accuracy`. Exit code 0.
- `compare_chunking`, `measure_latency`, `measure_resources`, `benchmark_embeddings`: each prints `wrote <path>` for `chunking_comparison.json`, `latency.json`, `resources.json` and `embedding_benchmark.json`. Values that need real models or hardware are the string `not_measured` with a reason (for instance a model that is not cached). Exit code 0.
- `export_openapi.py`: prints `wrote 6 paths to .../rag_service/docs/openapi.json`.
- `uvicorn`: starts the local profile (in-memory stores, fake components) and serves `http://127.0.0.1:8000/docs`. Ingestion through the API needs Redis and a Celery worker, see the usage guide.
- Unit tests: a line of dots followed by `N passed in X.XXs`.
- Integration tests: every test is skipped with a reason naming the missing `RAG_IT_*` variable unless the real services are configured.

## Limitations

- No model or hardware measurement exists. Recall@K, Precision@K, MRR, citation accuracy, latency, RAM and VRAM with the real embedding model and Phi-3.5-mini are `NOT MEASURED` and must be produced on the reference hardware (4 GB VRAM GPU, 16 GB RAM).
- `hybrid_ge_best_single` is `true` only with the fake embedder, as a tie with keyword. The real-model outcome is not known.
- The embedding model, thresholds and fusion weights are provisional until the measurements exist.
- `run_eval` answers use the fake LLM. Answer quality with Ollama is not evaluated.
- The `expected_answer_evidence_found` labels of lexical-overlap no-answer questions come from the local pipeline output, so agreement on them is a regression check. `answer_evidence_accuracy` against `expected_evidence_found` is the honest metric.
- The integration tests were not run against real MinIO, Redis, PostgreSQL/pgvector or Ollama in this sprint.
- Arabic is unverified, OCR noise is not corrected, and every result requires human validation.
- The API schemas are still the proposed versions, not agreed in a joint schema meeting. The end-to-end integration demo with the other engineers has not been done.
