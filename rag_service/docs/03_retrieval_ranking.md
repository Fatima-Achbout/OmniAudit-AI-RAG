# 03 — Hybrid Retrieval, RRF Fusion & Abstention Logic

## 1. Bilingual Query Expansion
Each `reconciliation_service` discrepancy `type` (`price_variance`, `late_delivery`, `quantity_over_po`, `discount`, `transport`, `tax`, `payment_terms`) expands into bilingual (FR + EN) search queries and optional category filters so French queries retrieve English clauses (`CTR-EN-001`, `CTR-MA-004`) and vice versa.

## 2. Hybrid Scoring & Reciprocal Rank Fusion (RRF)
1. **Dense Vector Search (`pgvector`):** `vector_score = max(0, cosine_similarity)`.
2. **Sparse Full-Text Search (`tsvector`):** `ts_rank_cd` saturated via `keyword_score = raw / (raw + saturation)` (`KEYWORD_SCORE_SATURATION_PG=0.1`).
3. **Reciprocal Rank Fusion (RRF):**

$$\text{RRF}(d) = \frac{w_v}{k + r_v(d)} + \frac{w_t}{k + r_t(d)}$$

- Default parameters: `k = 60` (`RRF_K`), `VECTOR_WEIGHT = 0.5`, `KEYWORD_WEIGHT = 0.5`, `TOP_K = 5`.
- `final_score` is normalized to `[0, 1]` by dividing by `2 / (RRF_K + 1)`.

## 3. Abstention / Score Cutoff Gate
- Because RRF is rank-only, the abstention gate evaluates **`relevance_score`** (the weighted absolute score).
- If `max(relevance_score) < RELEVANCE_THRESHOLD_HYBRID` (`0.15`), the pipeline **short-circuits before calling Ollama** and returns:
  - `status: "no_relevant_clause"`
  - `evidence_found: false`
  - `citations: []`
- Verified against `CTR-NOANS-001` and `CTR-MA-005` (contracts intentionally missing penalty/discount/tolerance clauses).
