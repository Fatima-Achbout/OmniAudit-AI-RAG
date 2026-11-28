import re
import subprocess
import sys
from pathlib import Path

import pytest

from rag_service.app.config import Settings
from rag_service.app.retrieval import pg_fulltext
from rag_service.app.retrieval.fulltext import FullTextIndex
from rag_service.app.retrieval.pg_fulltext import (
    PgFullTextIndex,
    build_fts_search_sql,
    keyword_score_from_raw,
)

_PLACEHOLDER_RE = re.compile(r"%\(\w+\)s")


def test_sql_core_clauses():
    sql, params = build_fts_search_sql("C1", "paiement", 5)
    assert "websearch_to_tsquery(fts_config, %(query)s)" in sql
    assert "ts_rank(" in sql
    assert "@@ " in sql
    assert "contract_id = %(contract_id)s" in sql
    assert "ORDER BY score DESC" in sql
    assert "LIMIT %(top_k)s" in sql
    assert "&&" not in sql
    assert "supplier_id = " not in sql
    assert params == {"contract_id": "C1", "query": "paiement", "top_k": 5}


def test_only_named_placeholders_and_all_have_params():
    sql, params = build_fts_search_sql("C1", "retard 5.1", 3, ["penalties"], "S1")
    stripped = _PLACEHOLDER_RE.sub("", sql)
    assert "%" not in stripped
    used = {m[2:-2] for m in _PLACEHOLDER_RE.findall(sql)}
    assert used == set(params)


@pytest.mark.parametrize(
    "query",
    ["l'article d'un contrat", "x'; DROP TABLE contract_chunks; --", "a' OR '1'='1"],
)
def test_user_query_only_in_params(query):
    sql, params = build_fts_search_sql("C1", query, 5)
    assert params["query"] == query
    assert "DROP TABLE" not in sql
    assert query not in sql


def test_categories_and_supplier_filters():
    sql, params = build_fts_search_sql("C1", "retard", 5, ["penalties", "delivery"], "S9")
    assert "categories && %(categories)s" in sql
    assert "supplier_id = %(supplier_id)s" in sql
    assert params["categories"] == ["penalties", "delivery"]
    assert params["supplier_id"] == "S9"


def test_exact_clause_token_sets_exact_param():
    sql, params = build_fts_search_sql("C1", "what does clause 5.1 say?", 5)
    assert params["exact"] == "5.1"
    assert "clause_number = %(exact)s" in sql
    assert "5.1" not in sql


def test_no_exact_param_without_clause_token():
    for q in ("payment deadline", "10,5% of 100", "article 5"):
        sql, params = build_fts_search_sql("C1", q, 5)
        assert "exact" not in params
        assert "clause_number = " not in sql


def test_exact_token_not_taken_from_version_like_longer_number():
    _, params = build_fts_search_sql("C1", "see 12.5.3 and 7", 5)
    assert params["exact"] == "12.5.3"


@pytest.mark.parametrize("raw", [0.0, 0.01, 0.1, 1.0, 50.0, 1e9])
def test_score_in_unit_interval(raw):
    score = keyword_score_from_raw(raw, 0.1)
    assert 0.0 <= score < 1.0


def test_score_formula_and_monotonic():
    assert keyword_score_from_raw(0.1, 0.1) == pytest.approx(0.5)
    assert keyword_score_from_raw(0.2, 0.1) > keyword_score_from_raw(0.1, 0.1)
    assert keyword_score_from_raw(-1.0, 0.1) == 0.0
    with pytest.raises(ValueError):
        keyword_score_from_raw(1.0, 0.0)


def test_is_full_text_index_and_validates_settings():
    idx = PgFullTextIndex("postgresql://x/y", Settings())
    assert isinstance(idx, FullTextIndex)
    with pytest.raises(ValueError):
        PgFullTextIndex("postgresql://x/y", Settings(KEYWORD_SCORE_SATURATION_PG=0.0))


def test_trivial_searches_do_not_connect(monkeypatch):
    monkeypatch.setitem(sys.modules, "psycopg", None)
    idx = PgFullTextIndex("postgresql://x/y", Settings())
    assert idx.search("C1", "x", 0) == []
    assert idx.search("C1", "   ", 5) == []
    assert idx.upsert([]) == 0
    with pytest.raises(ValueError):
        idx.search("C1", "x", -1)


def test_module_imports_without_psycopg():
    root = Path(__file__).resolve().parents[2]
    code = (
        "import sys; sys.modules['psycopg'] = None; "
        "import rag_service.app.retrieval.pg_fulltext as m; "
        "assert m.PgFullTextIndex and m.build_fts_search_sql"
    )
    result = subprocess.run(
        [sys.executable, "-c", code], cwd=str(root), capture_output=True, text=True
    )
    assert result.returncode == 0, result.stderr


def test_module_has_no_top_level_psycopg_import():
    source = Path(pg_fulltext.__file__).read_text(encoding="utf-8")
    for line in source.splitlines():
        if line.startswith(("import psycopg", "from psycopg")):
            pytest.fail("psycopg must be imported lazily")
