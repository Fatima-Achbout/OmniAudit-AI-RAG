# Evaluation report: contract RAG service

Status: **methodology and tooling are delivered, model and hardware measurements are not.** Every cell that needs a real model or the reference hardware reads `NOT MEASURED - run rag_service/eval/<script>.py on the reference hardware`. Nothing in this report is estimated. The only numbers shown come from the fake embedder and are labeled as pipeline checks.

## Reference hardware

Target of every measurement in this report:

- GPU with 4 GB VRAM (4-bit quantized LLM, one generation at a time)
- 16 GB RAM
- Multi-core CPU (embeddings, PostgreSQL and search run on the CPU)

The development machine that produced the pipeline checks below is not this hardware. No latency or memory value was taken from it.

## Methodology

Gold dataset: `rag_service/eval/gold_dataset.json`, 47 questions over the five synthetic contracts of `data/samples/manifest.json` (French and English, a prompt-injection contract, a no-answer contract and a noisy OCR contract). Each question lists the relevant clause numbers, whether the contract really contains the answer (`expected_evidence_found`), and whether the question shares words with the contract (`lexical_overlap`).

Metrics (`rag_service/eval/metrics.py`):

- **Recall@K and Precision@K** for K = 1, 3, 5, computed over answerable questions. Retrieved chunks are mapped to clause numbers, duplicates dropped, order kept.
- **MRR**: mean reciprocal rank of the first relevant clause.
- **Citation accuracy**: share of the clauses cited by `/ask` that belong to the relevant clauses of the question, on answerable questions (`run_eval.evaluate_answers`). The quote check against the cited chunk is done by the pipeline itself before the answer is returned.
- **Evidence accuracy**: agreement of `evidence_found` with the label. Reported for retrieval (`run_eval.evaluate`) and for answers (`answer_evidence_accuracy`, below).
- **Latency**: retrieval and end-to-end `/ask`, p50, p95, mean and max in milliseconds (`measure_latency.py`).
- **RAM / VRAM**: process memory, GPU memory and Ollama model memory (`measure_resources.py`).

Comparisons: vector vs keyword vs hybrid (`run_eval.compare_modes`), chunking variants (`compare_chunking.py`), embedding models (`benchmark_embeddings.py`). Embedding models are only measured when they are already in the local cache: the scripts never download anything.

Commands, from the repository root:

```
python -m rag_service.eval.run_eval --embedder fastembed
python -m rag_service.eval.compare_chunking --embedder fastembed
python -m rag_service.eval.benchmark_embeddings
python -m rag_service.eval.measure_latency --profile production
python -m rag_service.eval.measure_resources
```

Results are written as JSON to `rag_service/eval/results/`. The same scripts run offline with the fake embedder (the default of `run_eval` and `compare_chunking`) as a pipeline check.

## Retrieval modes: vector, keyword, hybrid

Real embedding model (`EMBEDDING_MODEL`, provisional):

| Metric | Vector | Keyword | Hybrid |
|---|---|---|---|
| Recall@1 | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware |
| Recall@3 | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware |
| Recall@5 | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware |
| Precision@1 | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware |
| Precision@3 | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware |
| Precision@5 | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware |
| MRR | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware |
| Evidence accuracy | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware |

Pipeline check with the fake embedder (`python -m rag_service.eval.run_eval`, label `embedder: fake (not a model benchmark)`). **These are not model results.** The fake vectors are hash based, so only the keyword channel and the plumbing carry meaning. The numbers show that the evaluation code, fusion and thresholds run end to end:

| Metric | Vector (fake) | Keyword | Hybrid (fake vector + keyword) |
|---|---|---|---|
| Recall@1 | 0.950 | 0.975 | 0.975 |
| Recall@3 | 0.950 | 1.000 | 1.000 |
| Recall@5 | 0.950 | 1.000 | 1.000 |
| Precision@1 | 0.950 | 0.975 | 0.975 |
| Precision@3 | 0.317 | 0.333 | 0.333 |
| Precision@5 | 0.190 | 0.200 | 0.200 |
| MRR | 0.950 | 0.988 | 0.988 |
| Evidence accuracy | 0.957 | 0.936 | 0.936 |

### hybrid_ge_best_single

B9 requires hybrid to be at least as good as the best single mode on the gold set, or a documented reason why not. `compare_modes` reports it as `hybrid_ge_best_single`, true when the hybrid MRR is greater than or equal to the better of the vector-only and keyword-only MRR (ties go to hybrid).

- Fake embedder (pipeline check, not a model result): `hybrid_ge_best_single` is `true`, `best_mode` is `hybrid`. The hybrid MRR equals the keyword MRR (0.988), so the outcome is a tie, which says nothing about real embeddings.
- Real model: `hybrid_ge_best_single` is NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware (command: `python -m rag_service.eval.run_eval --embedder fastembed`, after the model is cached and `EMBEDDING_CACHE_DIR` is set). If the value is false on real embeddings, the reason must be documented here from the per-mode tables before the configuration is frozen. No such reason exists yet because no real measurement exists.

## Answers: citation accuracy and answer evidence accuracy

`run_eval.evaluate_answers` runs `RagPipeline.answer` on every gold question and reports:

- citation accuracy, over answerable questions;
- `answer_evidence_accuracy`: agreement of the `/ask` `evidence_found` with `expected_evidence_found`;
- one row per question (`per_question`) with the expected and predicted outcome and the cited clause numbers.

| Metric | Real embedding model | Fake components (pipeline check, not model results) |
|---|---|---|
| citation accuracy | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware | 0.975 |
| answer_evidence_accuracy | NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware | 0.936 |

The fake LLM quotes the first sentence of the first retrieved clause, so the fake column only shows that citation verification and scoring work. `run_eval` always builds its pipeline with `FakeLLMClient` (`build_local_pipeline`), so even the real-embedding column is retrieval-driven and says nothing about Phi-3.5-mini. Answer quality with the Ollama LLM is NOT MEASURED - run rag_service/eval/run_eval.py on the reference hardware, and needs a real LLM client wired into `build_local_pipeline` first.

### What the labels mean

The gold file has two evidence labels per question:

- `expected_evidence_found`: the contract really contains the answer. This is the ground truth.
- `expected_answer_evidence_found`: the outcome the local `/ask` pipeline produces. For no-answer questions that share words with the contract (`lexical_overlap` true), BM25 still returns a clause, so this label was copied from the local pipeline output.

Agreement of the pipeline with `expected_answer_evidence_found` is therefore a regression check that cannot fail by construction on those questions: it only detects that the pipeline changed, not that it is right. The honest `/ask` metric is `answer_evidence_accuracy`, measured against `expected_evidence_found`. Where the two labels differ, `/ask` has no category gate and can return evidence for a question the contract does not answer. The category-gated refusal for those cases is done by `ContractAnalyzer.analyze` (`/analyze`).

## Chunking variants

Variants of `compare_chunking.py`, all scored in hybrid mode with `run_eval.evaluate`:

| Variant | Recall@3 | MRR |
|---|---|---|
| Clause chunks with title (default) | NOT MEASURED - run rag_service/eval/compare_chunking.py on the reference hardware | NOT MEASURED - run rag_service/eval/compare_chunking.py on the reference hardware |
| Clause chunks without title | NOT MEASURED - run rag_service/eval/compare_chunking.py on the reference hardware | NOT MEASURED - run rag_service/eval/compare_chunking.py on the reference hardware |
| Clause chunks, 200 tokens maximum | NOT MEASURED - run rag_service/eval/compare_chunking.py on the reference hardware | NOT MEASURED - run rag_service/eval/compare_chunking.py on the reference hardware |
| Clause chunks, 400 tokens maximum | NOT MEASURED - run rag_service/eval/compare_chunking.py on the reference hardware | NOT MEASURED - run rag_service/eval/compare_chunking.py on the reference hardware |
| Page-aware sliding window | NOT MEASURED - run rag_service/eval/compare_chunking.py on the reference hardware | NOT MEASURED - run rag_service/eval/compare_chunking.py on the reference hardware |

## Embedding models

Candidates (`config.EMBEDDING_CANDIDATES`; availability in FastEmbed is verified by the benchmark itself). A model that is not cached yields a `not_measured` row.

| Model | Recall@3 | MRR | Index time | Query time | RAM delta |
|---|---|---|---|---|---|
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | NOT MEASURED - run rag_service/eval/benchmark_embeddings.py on the reference hardware | NOT MEASURED - run rag_service/eval/benchmark_embeddings.py on the reference hardware | NOT MEASURED - run rag_service/eval/benchmark_embeddings.py on the reference hardware | NOT MEASURED - run rag_service/eval/benchmark_embeddings.py on the reference hardware | NOT MEASURED - run rag_service/eval/benchmark_embeddings.py on the reference hardware |
| intfloat/multilingual-e5-small | NOT MEASURED - run rag_service/eval/benchmark_embeddings.py on the reference hardware | NOT MEASURED - run rag_service/eval/benchmark_embeddings.py on the reference hardware | NOT MEASURED - run rag_service/eval/benchmark_embeddings.py on the reference hardware | NOT MEASURED - run rag_service/eval/benchmark_embeddings.py on the reference hardware | NOT MEASURED - run rag_service/eval/benchmark_embeddings.py on the reference hardware |
| BAAI/bge-small-en-v1.5 | NOT MEASURED - run rag_service/eval/benchmark_embeddings.py on the reference hardware | NOT MEASURED - run rag_service/eval/benchmark_embeddings.py on the reference hardware | NOT MEASURED - run rag_service/eval/benchmark_embeddings.py on the reference hardware | NOT MEASURED - run rag_service/eval/benchmark_embeddings.py on the reference hardware | NOT MEASURED - run rag_service/eval/benchmark_embeddings.py on the reference hardware |

`BAAI/bge-small-en-v1.5` is an English model. It is a baseline, not a candidate for French contracts.

## Latency

Retrieval and end-to-end `/ask`, measured by `measure_latency.py` (p50 and p95, in milliseconds). With the fake components the script only measures pipeline overhead and labels it as such. Real latency needs the production profile.

| Stage | p50 | p95 |
|---|---|---|
| Retrieval, vector mode | NOT MEASURED - run rag_service/eval/measure_latency.py on the reference hardware | NOT MEASURED - run rag_service/eval/measure_latency.py on the reference hardware |
| Retrieval, keyword mode | NOT MEASURED - run rag_service/eval/measure_latency.py on the reference hardware | NOT MEASURED - run rag_service/eval/measure_latency.py on the reference hardware |
| Retrieval, hybrid mode | NOT MEASURED - run rag_service/eval/measure_latency.py on the reference hardware | NOT MEASURED - run rag_service/eval/measure_latency.py on the reference hardware |
| End-to-end `/ask` (retrieval, prompt, generation, citation check) | NOT MEASURED - run rag_service/eval/measure_latency.py on the reference hardware | NOT MEASURED - run rag_service/eval/measure_latency.py on the reference hardware |

## Memory

Process RAM, GPU VRAM and the memory of the Ollama model, measured by `measure_resources.py` (psutil, NVML and the local Ollama `/api/ps`). Values that cannot be read are written as `not_measured` with a reason.

| Component | Value |
|---|---|
| API process RAM, local profile | NOT MEASURED - run rag_service/eval/measure_resources.py on the reference hardware |
| API process RAM, production profile with embedding model loaded | NOT MEASURED - run rag_service/eval/measure_resources.py on the reference hardware |
| GPU VRAM with Phi-3.5-mini q4 loaded | NOT MEASURED - run rag_service/eval/measure_resources.py on the reference hardware |
| Embedding model RAM delta | NOT MEASURED - run rag_service/eval/benchmark_embeddings.py on the reference hardware |

## Provisional configuration

The configuration below is the default of `rag_service/app/config.py` (retrieval configuration version `v1`). It is provisional. **The final choice follows the measurements** and is not made by this report.

- Embedding model: `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (384 dimensions, `EMBEDDING_MODEL_STATUS` is `provisional`). It was chosen as a multilingual (French and English) candidate before any benchmark. It stays provisional until `benchmark_embeddings.py` has run on the reference hardware and its result is recorded here.
- Chunking: one chunk per clause, at most 350 tokens, 12 % overlap, clause title prepended.
- Retrieval: `TOP_K` 5, `FUSION_METHOD` `rrf` with `RRF_K` 60, `VECTOR_WEIGHT` and `KEYWORD_WEIGHT` 0.5 for the weighted variant.
- Thresholds to calibrate on the gold set with real embeddings: `RELEVANCE_THRESHOLD_VECTOR` 0.20, `RELEVANCE_THRESHOLD_KEYWORD` 0.20, `RELEVANCE_THRESHOLD_HYBRID` 0.15. They decide `evidence_found`, so they must be calibrated before relying on the no-answer behaviour.
- LLM: Phi-3.5-mini through Ollama (`phi3.5`, reported as `phi-3.5-mini-q4`), temperature 0.1, at most 4 chunks in the prompt.

Open decisions that depend on the measurements: embedding model, chunk size and title prepending, fusion method and weights, the three thresholds, and whether hybrid beats the best single mode on real embeddings.
