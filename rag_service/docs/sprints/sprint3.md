# Sprint 3 note

Scope: hybrid retrieval and RAG answers with verified citations (B8 Sprint 3). All data is synthetic and anonymized.

## Delivered

- `RagPipeline.answer(contract_id, question, top_k=None)` in `app/rag/pipeline.py`, built with `build_pipeline(settings, retriever, llm)`.
- Hybrid retrieval first. When no chunk reaches the relevance threshold, the pipeline returns `evidence_found` false, no citations, confidence 0.0 and a "no supporting clause was found" answer, without calling the LLM.
- Otherwise the injection-defended prompt is built from at most `LLM_MAX_CONTEXT_CHUNKS` chunks and sent to the LLM at `LLM_TEMPERATURE`.
- The reply is validated as `AskResponse` after `contract_id`, `question`, `model_info` and `limitations` are overridden with server values. Invalid replies get one local repair (strip code fences, take the first balanced `{...}`), then up to `LLM_MAX_RETRIES` extra LLM calls. If all fail, `RagError` is raised. Unvalidated data is never returned.
- Citation verification against the original chunk text, clause number and page range. Unverified citations are dropped. If none remain, the answer becomes the not-found message with confidence 0.0. Confidence is clamped to the best `final_score` of the cited chunks.
- `model_info` names the models actually used. The llm field is `phi-3.5-mini-q4` only when the Ollama tag answered, and `fake-llm@v1` with the fake client. The model fingerprint, contract id, `evidence_found` and cited clause numbers are logged.
- Demo command (`python -m rag_service.app.rag.pipeline`) with in-memory stores.
- Tests: `test_pipeline.py` (grounded answer, model_info, no LLM call without evidence, fence repair, bounded retries, fabricated and wrong-page citations, confidence clamp, server overrides, logging, demo command).

## Demo

Offline, from the repository root:

```
python -m rag_service.app.rag.pipeline contract_en_001.txt --question "What is the payment deadline?" --output demo_answer.json
python -m rag_service.app.rag.pipeline contract_fr_001.txt --question "Quel est le délai de paiement ?"
python -m pytest rag_service/tests/test_pipeline.py -q -p no:cacheprovider -m "not integration"
```

Expected output shape:

- First command: writes `demo_answer.json` (UTF-8), an `AskResponse` with `contract_id` `CTR-EN-001`, `evidence_found` true, a `citations` list (`clause_number`, `page`, `quote`, `chunk_id`, `final_score`), `confidence` not above the best cited `final_score`, `limitations` "Interpretation requires human validation." and `model_info` (`embedding` `fake-embedder@v1`, `llm` `fake-llm@v1`, `retrieval_config` `v1`).
- Second command: the same JSON printed to stdout.
- Third command: a line of dots followed by `N passed in X.XXs`.

Optional, only with a local Ollama server running: add `--llm ollama`. If the server cannot be reached, the command prints an error to stderr and exits with code 2.

## Limitations

- Fake-LLM answers only exercise the pipeline: the fake client quotes the first sentence of the first clause and does not reason about the question.
- Relevance thresholds and fusion weights are provisional and have not been calibrated on a gold set.
- The Ollama path with Phi-3.5-mini is not exercised by the default tests. Answer quality, latency, RAM and VRAM are not measured.
- The demo uses the fake embedder and in-memory stores, so nothing is persisted and retrieval relevance is not representative.
- Citation checking confirms the quote is in the cited chunk. It does not judge whether the clause really answers the question.
- Contract-condition analysis (`/analyze`) and the REST endpoints are not part of this sprint.
- Retrieval metrics (Recall@K, MRR, citation accuracy) have not been measured.
