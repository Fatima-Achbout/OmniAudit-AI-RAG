"""PostgreSQL + pgvector adapter. psycopg is imported lazily inside methods.

SQL builders are pure functions returning ``(sql, params)`` with only
``%(name)s`` placeholders; values are never interpolated into the SQL text.
"""

import json
from typing import Any, Dict, List, Optional, Sequence, Tuple

from rag_service.app.config import Settings, fts_config_for, get_settings
from rag_service.app.retrieval.models import StoredChunk
from rag_service.app.retrieval.vector_store import VectorStore

_COLUMNS = (
    "id, contract_id, supplier_id, clause_number, title, text, page_start, "
    "page_end, categories, embedding::text AS embedding, language, "
    "parent_clause, chunk_index, model_version"
)


def _vector_literal(embedding: Sequence[float]) -> str:
    return "[" + ",".join(repr(float(v)) for v in embedding) + "]"


def build_upsert_sql(
    chunks: Sequence[StoredChunk], settings: Optional[Settings] = None
) -> Tuple[str, List[Dict[str, Any]]]:
    """One INSERT ... ON CONFLICT statement and one parameter dict per chunk."""
    settings = settings or get_settings()
    sql = (
        "INSERT INTO contract_chunks (id, contract_id, supplier_id, clause_number, "
        "title, text, page_start, page_end, categories, embedding, language, "
        "fts_config, parent_clause, chunk_index, model_version) VALUES ("
        "%(id)s, %(contract_id)s, %(supplier_id)s, %(clause_number)s, %(title)s, "
        "%(text)s, %(page_start)s, %(page_end)s, %(categories)s, "
        "%(embedding)s::vector, %(language)s, %(fts_config)s::regconfig, "
        "%(parent_clause)s, %(chunk_index)s, %(model_version)s) "
        "ON CONFLICT (id) DO UPDATE SET "
        "contract_id = EXCLUDED.contract_id, supplier_id = EXCLUDED.supplier_id, "
        "clause_number = EXCLUDED.clause_number, title = EXCLUDED.title, "
        "text = EXCLUDED.text, page_start = EXCLUDED.page_start, "
        "page_end = EXCLUDED.page_end, categories = EXCLUDED.categories, "
        "embedding = EXCLUDED.embedding, language = EXCLUDED.language, "
        "fts_config = EXCLUDED.fts_config, parent_clause = EXCLUDED.parent_clause, "
        "chunk_index = EXCLUDED.chunk_index, model_version = EXCLUDED.model_version"
    )
    params = [
        {
            "id": c.chunk_id,
            "contract_id": c.contract_id,
            "supplier_id": c.supplier_id,
            "clause_number": c.clause_number,
            "title": c.title,
            "text": c.text,
            "page_start": c.page_start,
            "page_end": c.page_end,
            "categories": list(c.categories),
            "embedding": _vector_literal(c.embedding),
            "language": c.language,
            "fts_config": fts_config_for(settings, c.language),
            "parent_clause": c.parent_clause,
            "chunk_index": c.chunk_index,
            "model_version": c.model_version,
        }
        for c in chunks
    ]
    return sql, params


def build_search_sql(
    contract_id: str,
    embedding: Sequence[float],
    top_k: int,
    categories: Optional[Sequence[str]] = None,
    supplier_id: Optional[str] = None,
) -> Tuple[str, Dict[str, Any]]:
    params: Dict[str, Any] = {
        "contract_id": contract_id,
        "embedding": _vector_literal(embedding),
        "top_k": int(top_k),
    }
    where = ["contract_id = %(contract_id)s"]
    if supplier_id is not None:
        where.append("supplier_id = %(supplier_id)s")
        params["supplier_id"] = supplier_id
    if categories:
        where.append("categories && %(categories)s::text[]")
        params["categories"] = list(categories)
    sql = (
        f"SELECT {_COLUMNS}, "
        "GREATEST(0.0, LEAST(1.0, 1 - (embedding <=> %(embedding)s::vector))) "
        "AS vector_score "
        "FROM contract_chunks WHERE " + " AND ".join(where) + " "
        "ORDER BY embedding <=> %(embedding)s::vector, chunk_index, id "
        "LIMIT %(top_k)s"
    )
    return sql, params


def build_delete_sql(contract_id: str) -> Tuple[str, Dict[str, Any]]:
    return (
        "DELETE FROM contract_chunks WHERE contract_id = %(contract_id)s",
        {"contract_id": contract_id},
    )


def build_get_clauses_sql(contract_id: str) -> Tuple[str, Dict[str, Any]]:
    return (
        f"SELECT {_COLUMNS} FROM contract_chunks "
        "WHERE contract_id = %(contract_id)s ORDER BY chunk_index, id",
        {"contract_id": contract_id},
    )


def build_has_contract_sql(contract_id: str) -> Tuple[str, Dict[str, Any]]:
    return (
        "SELECT EXISTS (SELECT 1 FROM contract_chunks "
        "WHERE contract_id = %(contract_id)s)",
        {"contract_id": contract_id},
    )


def _row_to_chunk(row: Sequence[Any], with_score: bool) -> StoredChunk:
    chunk = StoredChunk(
        chunk_id=row[0],
        contract_id=row[1],
        supplier_id=row[2],
        clause_number=row[3],
        title=row[4],
        text=row[5],
        page_start=row[6],
        page_end=row[7],
        categories=list(row[8] or []),
        embedding=[float(v) for v in json.loads(row[9])],
        language=row[10],
        parent_clause=row[11],
        chunk_index=row[12],
        model_version=row[13],
    )
    if with_score:
        chunk.vector_score = min(1.0, max(0.0, float(row[14])))
    return chunk


class PgVectorStore(VectorStore):
    def __init__(self, dsn: str, settings: Optional[Settings] = None) -> None:
        self._dsn = dsn
        self._settings = settings

    def _connect(self):
        import psycopg  # lazy: optional heavy dependency

        return psycopg.connect(self._dsn)

    def upsert(self, chunks: Sequence[StoredChunk]) -> int:
        if not chunks:
            return 0
        sql, params = build_upsert_sql(chunks, self._settings)
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.executemany(sql, params)
        return len(params)

    def search(
        self,
        contract_id: str,
        query_embedding: Sequence[float],
        top_k: int,
        categories: Optional[Sequence[str]] = None,
        supplier_id: Optional[str] = None,
    ) -> List[StoredChunk]:
        if top_k < 0:
            raise ValueError("top_k must be >= 0")
        sql, params = build_search_sql(
            contract_id, query_embedding, top_k, categories, supplier_id
        )
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, params)
                rows = cur.fetchall()
        return [_row_to_chunk(r, True) for r in rows]

    def delete_contract(self, contract_id: str) -> int:
        sql, params = build_delete_sql(contract_id)
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, params)
                return cur.rowcount

    def get_clauses(self, contract_id: str) -> List[StoredChunk]:
        sql, params = build_get_clauses_sql(contract_id)
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, params)
                rows = cur.fetchall()
        return [_row_to_chunk(r, False) for r in rows]

    def has_contract(self, contract_id: str) -> bool:
        sql, params = build_has_contract_sql(contract_id)
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, params)
                return bool(cur.fetchone()[0])
