CREATE EXTENSION IF NOT EXISTS vector;

-- tsv is populated automatically by the generated column below; never write it.
-- fts_config is chosen per contract language at insert time: 'french' for French
-- contracts, 'english' for English contracts and 'simple' otherwise.
CREATE TABLE IF NOT EXISTS contract_chunks (
    id            text PRIMARY KEY,
    contract_id   text NOT NULL,
    supplier_id   text,
    clause_number text NOT NULL,
    title         text,
    text          text NOT NULL,
    page_start    int NOT NULL,
    page_end      int NOT NULL,
    categories    text[] NOT NULL DEFAULT '{}',
    embedding     vector(384) NOT NULL,
    language      text,
    fts_config    regconfig NOT NULL DEFAULT 'simple',
    tsv           tsvector GENERATED ALWAYS AS (to_tsvector(fts_config, coalesce(title, '') || ' ' || text)) STORED,
    parent_clause text,
    chunk_index   int NOT NULL DEFAULT 0,
    model_version text NOT NULL,
    created_at    timestamptz DEFAULT now()
);

CREATE INDEX IF NOT EXISTS contract_chunks_embedding_hnsw
    ON contract_chunks USING hnsw (embedding vector_cosine_ops);
CREATE INDEX IF NOT EXISTS contract_chunks_tsv_gin
    ON contract_chunks USING gin (tsv);
CREATE INDEX IF NOT EXISTS contract_chunks_contract_id_idx
    ON contract_chunks (contract_id);
CREATE INDEX IF NOT EXISTS contract_chunks_categories_gin
    ON contract_chunks USING gin (categories);
