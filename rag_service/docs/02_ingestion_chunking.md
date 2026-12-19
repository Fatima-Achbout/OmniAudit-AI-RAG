# 02 — Document Ingestion, Chunking & Schema Specification

## 1. Supported Input Formats
- **Native PDF (`PyMuPDF`):** Extracts text page-by-page with 1-based page numbers.
- **Plain Text (`.txt`):** Supports `<<<PAGE N>>>` markers used in benchmark fixtures.
- **OCR-Noisy PDFs (`CTR-OCR-001`):** Handled via normalization before chunking.

## 2. Text Normalization Rules
- **OCR Hyphenation Repair:** Joins split words across line breaks (`Fournis-seur` $\rightarrow$ `Fournisseur`).
- **Artifact Stripping:** Removes repeated OCR noise (`|||`, `~`, stray box characters) and repeated page headers/footers (`Page X sur Y`).
- **Preservation:** Keeps French/English accents (`é, è, à, ç`) and decimal/percentage formatting (`0,5 %`, `2.5 %`, `20 %`).

## 3. Clause-Aware Chunking Specification
- **Multi-Template Parsing:**
  - **Template A:** `Article 4 - ...`, `4.2 ...` (`CTR-FR-001`, `CTR-EN-001`)
  - **Template B:** `4. ...`, `4.3 ...`, `Annexe 1 — Grille Tarifaire` (`CTR-MA-001`..`005`)
  - **Fallback:** Sliding-window chunker (`CHUNK_MAX_TOKENS=350`, `CHUNK_MIN_TOKENS=50`, `CHUNK_OVERLAP_RATIO=0.12`) for unstructured text.
- **Page-Tracking Invariant:** Every chunk preserves its 1-based `page` number even when a clause spans multiple pages (e.g., Article 7 spanning pages 3–4 of `CTR-FR-001`).
- **Deterministic `chunk_id`:** `<contract_id>-c<0000>` (e.g., `CTR-FR-001-c0004`). Re-ingesting a `contract_id` atomically replaces its previous chunks without leaving duplicate vectors.

## 4. Clause Category Taxonomy
`pricing`, `discount`, `transport`, `tax`, `price_revision`, `payment_terms`, `penalties`, `delivery`, `quantity`, `termination`, `liability`, `other`.

## 5. PostgreSQL Schema Summary
- **`contracts`:** `contract_id` (PK), `supplier_id`, `language`, `page_count`, `model_version`, `ingested_at`.
- **`contract_chunks`:** `chunk_id` (PK), `contract_id` (FK), `clause_number`, `title`, `category`, `page`, `text`, `embedding` (`vector(384)`), `tsv` (`tsvector` with `GIN` index).
- **Re-indexing:** Re-running `POST /contracts/ingest` for a `contract_id` deletes old rows and re-embeds with the active `EMBEDDING_MODEL`.
