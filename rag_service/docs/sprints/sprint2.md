# Sprint 2 note

Scope: chunking, embeddings and indexing (B8 Sprint 2). All data is synthetic and anonymized.

## Delivered

- Clause-based chunking with overlap and a page-aware sliding-window fallback for contracts without detected structure (`ingestion/chunking.py`).
- Embedder interface with a deterministic `FakeEmbedder` and an offline, lazily loaded `FastEmbedEmbedder` (`embeddings/`).
- Vector store and keyword index interfaces with in-memory implementations (`retrieval/vector_store.py`, `retrieval/fulltext.py`) and a pgvector store plus SQL schema (`retrieval/pgvector_store.py`, `retrieval/sql/`).
- One ingestion pipeline, `run_ingestion` in `app/indexing.py`: load, normalize, parse clauses, chunk, embed, then delete and re-insert the contract in both indexes. Re-running it gives the same counts. Each chunk stores `model_version` as `<embedder name>|<RETRIEVAL_CONFIG_VERSION>`, and the model fingerprint and summary are logged.
- `index_samples` indexes the manifest contracts through the same pipeline.
- Sample contract indexed and queried through the demo command below.
- Tests: `test_indexing.py` (idempotence in both stores, re-ingestion removes old text, sliding-window fallback, model version, all manifest samples, demo command).

## Demo

Offline, from the repository root:

```
python -m rag_service.app.indexing contract_en_001.txt --query "payment deadline" --output demo.json
python -m rag_service.app.indexing contract_fr_001.txt --query "délai de paiement" --top-k 3
python -m pytest rag_service/tests/test_indexing.py -q -p no:cacheprovider -m "not integration"
```

Expected output shape:

- First command: writes `demo.json` (UTF-8) with `summary` (`contract_id`, `chunks_indexed`, `structure_detected`, `strategy_used`, `language`, `model_version`) and `hits`, a list of up to `--top-k` items with `chunk_id`, `clause_number`, `page`, `vector_score`, best first. `model_version` is `fake-embedder@v1|v1`.
- Second command: the same JSON printed to stdout with 3 hits.
- Third command: a line of dots followed by `N passed in X.XXs`.

Optional, only when the embedding model is already in the local cache: add `--embedder fastembed`. If the model is not cached, the command prints an error to stderr and exits with code 2. It never downloads anything.

## Limitations

- The default embedding model is provisional until the T-027 benchmark. No model comparison has been run yet.
- The fake embedder is a hashing pipeline check and not a model. Its scores show that the pipeline works, not that retrieval is relevant.
- The pgvector path is covered only by integration tests, which need a running PostgreSQL and are not part of the default run.
- The demo uses in-memory stores: nothing is persisted between runs.
- Vector search only. Hybrid fusion, relevance thresholds, `evidence_found` and answer generation are not part of this demo.
- Input is limited to the synthetic text files with page markers. Real PDF contracts and scanned documents are not covered by the demo.
- Retrieval quality, latency and memory have not been measured.
