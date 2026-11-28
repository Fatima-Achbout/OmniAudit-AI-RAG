"""PostgreSQL full-text keyword channel (B5.3/B5.4). psycopg is imported lazily.

Rows are matched with ``tsv @@ websearch_to_tsquery(fts_config, query)`` so each
row is analysed with its own text-search configuration (``french`` for French
rows, ``english`` for English rows). ``build_fts_search_sql`` is a pure builder
returning ``(sql, params)`` with only ``%(name)s`` placeholders; the user query
is never interpolated into the SQL text.
"""

import re
from typing import Any, Dict, List, Optional, Sequence, Tuple

from rag_service.app.config import Settings, get_settings
from rag_service.app.retrieval.fulltext import FullTextIndex
from rag_service.app.retrieval.models import StoredChunk
from rag_service.app.retrieval.pgvector_store import _COLUMNS, _row_to_chunk

# Added to ts_rank when a chunk's clause_number equals a clause-number token of the query.
EXACT_CLAUSE_BOOST = 1.0

_CLAUSE_TOKEN_RE = re.compile(r"(?<![\d.])\d+(?:\.\d+)+(?![\d])")


def _exact_clause_token(query: str) -> Optional[str]:
    match = _CLAUSE_TOKEN_RE.search(query)
    return match.group(0) if match else None


def keyword_score_from_raw(raw: float, saturation: float) -> float:
    """Map a raw rank (>= 0) to [0, 1) as raw / (raw + saturation)."""
    if saturation <= 0:
        raise ValueError("KEYWORD_SCORE_SATURATION_PG must be > 0")
    raw = max(0.0, float(raw))
    return raw / (raw + saturation)


def build_fts_search_sql(
    contract_id: str,
    query: str,
    top_k: int,
    categories: Optional[Sequence[str]] = None,
    supplier_id: Optional[str] = None,
) -> Tuple[str, Dict[str, Any]]:
    params: Dict[str, Any] = {
        "contract_id": contract_id,
        "query": query,
        "top_k": int(top_k),
    }
    where = [
        "contract_id = %(contract_id)s",
        "tsv @@ websearch_to_tsquery(fts_config, %(query)s)",
    ]
    if supplier_id is not None:
        where.append("supplier_id = %(supplier_id)s")
        params["supplier_id"] = supplier_id
    if categories:
        where.append("categories && %(categories)s::text[]")
        params["categories"] = list(categories)
    score = "ts_rank(tsv, websearch_to_tsquery(fts_config, %(query)s))::float8"
    exact = _exact_clause_token(query)
    if exact is not None:
        params["exact"] = exact
        params["exact_boost"] = EXACT_CLAUSE_BOOST
        score += " + CASE WHEN clause_number = %(exact)s THEN %(exact_boost)s ELSE 0.0 END"
    sql = (
        f"SELECT {_COLUMNS}, ({score}) AS score "
        "FROM contract_chunks WHERE " + " AND ".join(where) + " "
        "ORDER BY score DESC, chunk_index, id "
        "LIMIT %(top_k)s"
    )
    return sql, params


class PgFullTextIndex(FullTextIndex):
    def __init__(self, dsn: str, settings: Optional[Settings] = None) -> None:
        self._dsn = dsn
        self._settings = settings or get_settings()
        if self._settings.KEYWORD_SCORE_SATURATION_PG <= 0:
            raise ValueError("KEYWORD_SCORE_SATURATION_PG must be > 0")

    def _connect(self):
        import psycopg  # lazy: optional heavy dependency

        return psycopg.connect(self._dsn)

    def upsert(self, chunks: Sequence[StoredChunk]) -> int:
        """Write nothing: ``tsv`` is a generated column filled when PgVectorStore
        upserts the row. Return how many of the given chunk ids exist in
        ``contract_chunks`` (0 when the vector store has not written them yet).
        """
        ids = list(dict.fromkeys(c.chunk_id for c in chunks))
        if not ids:
            return 0
        sql = "SELECT count(*) FROM contract_chunks WHERE id = ANY(%(ids)s::text[])"
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, {"ids": ids})
                return int(cur.fetchone()[0])

    def delete_contract(self, contract_id: str) -> int:
        """Delete the contract's rows; 0 when the vector store already removed them."""
        sql = "DELETE FROM contract_chunks WHERE contract_id = %(contract_id)s"
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, {"contract_id": contract_id})
                return cur.rowcount

    def search(
        self,
        contract_id: str,
        query: str,
        top_k: int,
        categories: Optional[Sequence[str]] = None,
        supplier_id: Optional[str] = None,
    ) -> List[StoredChunk]:
        if top_k < 0:
            raise ValueError("top_k must be >= 0")
        if top_k == 0 or not query.strip():
            return []
        sql, params = build_fts_search_sql(contract_id, query, top_k, categories, supplier_id)
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, params)
                rows = cur.fetchall()
        saturation = self._settings.KEYWORD_SCORE_SATURATION_PG
        results = []
        for row in rows:
            chunk = _row_to_chunk(row, False)
            chunk.keyword_score = keyword_score_from_raw(row[14], saturation)
            results.append(chunk)
        return results
