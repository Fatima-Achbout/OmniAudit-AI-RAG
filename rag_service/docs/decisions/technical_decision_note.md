# Technical decision note - Sprint 0

Status: Sprint 0 decisions for the contract RAG service (Engineer 2). Every value that needs benchmarking is labeled "to be measured". Decisions marked provisional will be confirmed or changed by the benchmark (Sprint 2) and the evaluation (Sprint 5).

## 1. Clause categories (12)

`pricing`, `discount`, `transport`, `tax`, `price_revision`, `payment_terms`, `penalties`, `delivery`, `quantity`, `termination`, `liability`, `other`.

Classification is multi-label and rule-based (keywords) first. The list lives in `rag_service/app/config.py` (`CATEGORIES`).

## 2. Embedding model

Candidates (FastEmbed/ONNX availability to be verified):

| Candidate | Languages | Dimension | Comment |
|---|---|---|---|
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | multilingual (incl. FR, EN) | 384 | Small, CPU-friendly. Default. |
| `intfloat/multilingual-e5-small` | multilingual (incl. FR, EN) | 384 | Needs `query:` / `passage:` prefixes. Candidate. |
| `BAAI/bge-small-en-v1.5` | English only | 384 | Strong on English, weak on French. Baseline. |

Default: the multilingual MiniLM model, labeled **provisional**. Reason: contracts are French and English (B4), so an English-only model is not acceptable as a default. The choice between the two multilingual candidates is open until the benchmark. Recall@K, MRR, latency and memory are all to be measured.

## 3. Vector store

| Criterion | pgvector (PostgreSQL 16) | Qdrant | Chroma | FAISS |
|---|---|---|---|---|
| Offline / on-prem | Yes, extension of the existing database | Yes, separate server | Yes, embedded or server | Yes, library |
| CPU footprint | Low at this scale (HNSW/IVFFlat on CPU), to be measured | Separate process, to be measured | Embedded process, to be measured | Low, in-process, to be measured |
| Hybrid full-text in the same DB | Yes: `tsvector` + GIN in the same query engine | Sparse vectors or payload filters, no PostgreSQL FTS | Basic, no PostgreSQL FTS | No full-text at all |
| Operational cost given PostgreSQL is already in the stack | None: no new service, same backups and access control | New service to deploy, monitor and back up | New component to operate | No server, but no persistence, filtering or backup management |
| Filtering (contract, supplier, category) | SQL `WHERE`, joins with relational data | Payload filters | Metadata filters | Manual, done outside the index |
| Licence | PostgreSQL licence | Apache-2.0 | Apache-2.0 | MIT |

Choice: **pgvector + PostgreSQL full-text search**. One database holds vectors, keyword index and metadata, so hybrid retrieval and filters run in SQL, and no new service is added to an on-premise stack that already runs PostgreSQL 16. Qdrant, Chroma and FAISS remain swappable behind a vector-store interface. Index type (HNSW or IVFFlat) and its parameters: to be measured.

## 4. Chunking intent

- One chunk per clause or sub-clause, with `clause_number`, `title`, `page_start`, `page_end` and `parent_clause` kept on every chunk.
- Long clauses are split with overlap. Defaults in `Settings`: `CHUNK_MAX_TOKENS` 350, `CHUNK_OVERLAP_RATIO` 0.12, title prepended. The final values (200 vs 400 tokens, overlap) are to be measured in the T-027 comparison. `contract_fr_001.txt` contains a delivery article of more than 450 tokens so both variants give different chunk counts.
- Fallback without detected structure: page-aware sliding window.

## 5. Hybrid retrieval and score semantics

- Two channels: vector (cosine) and keyword (PostgreSQL full-text), fused by Reciprocal Rank Fusion (`RRF_K` = 60, to be measured) or a weighted sum.
- Every channel score and every `final_score` is in [0, 1]. `vector_score = max(0, cosine)`. `keyword_score = raw / (raw + saturation)`, with a backend-specific saturation constant.
- In `rrf` mode the RRF sum is divided by its maximum `2 / (RRF_K + 1)`. The evidence threshold applies to `relevance_score`, which equals `final_score` except in `rrf` mode, where it is the weighted absolute score (RRF alone is rank-only).
- The threshold depends on the mode (`RELEVANCE_THRESHOLD_VECTOR`, `_KEYWORD`, `_HYBRID`). Below it the answer is `evidence_found: false`. All threshold values are provisional and to be measured on the gold set.

## 6. Text-search configuration

The PostgreSQL text-search configuration follows the contract language: `french` for `fr`, `english` for `en`, `simple` as fallback for any other or unknown language (`FTS_CONFIG_FR`, `FTS_CONFIG_EN`, `FTS_CONFIG_DEFAULT`). Arabic is not covered in Sprint 0.

## 7. Shared citation and page metadata

A citation carries `clause_number`, `page` (1-based), `quote` (exact text taken from the clause) and, for `/ask`, `chunk_id` and `final_score`. The quote must appear verbatim in the cited chunk, otherwise the citation is dropped or flagged. Sample contracts mark pages with a line `<<<PAGE n>>>`. Example payload: `rag_service/data/samples/contract_evidence_example.json`. Mock shapes are proposed and subject to the joint schema meeting.

## 8. Error convention

Every error body is `{"error_code": str, "message": str, "detail": object | null}` (`ErrorResponse` in `rag_service/app/api/errors.py`). Codes are stable machine-readable strings such as `contract_not_found`.

## 9. Rules carried by every decision

Contract text is untrusted data and never obeyed. The LLM does no arithmetic. Everything runs offline, and every interpretation requires human validation.
