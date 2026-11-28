import pytest

from rag_service.app.ingestion import loader
from rag_service.app.ingestion.chunking import (
    Chunk,
    chunk_clauses,
    chunk_document,
    count_tokens,
    sliding_window_chunks,
)
from rag_service.app.ingestion.clauses import Clause, ParsedDocument, parse_clauses
from rag_service.app.ingestion.loader import Page
from rag_service.app.ingestion.normalize import normalize_pages


def _clause(number="5.1", title="Délais", text="Paiement à 45 jours.", p0=2, p1=3, parent="5"):
    return Clause(number, title, text, p0, p1, parent)


def _words(n, prefix="w"):
    return " ".join(f"{prefix}{i}" for i in range(n))


def test_count_tokens():
    assert count_tokens("") == 0
    assert count_tokens("a  b\nc\td") == 4


def test_short_clause_single_chunk_with_metadata():
    clause = _clause()
    chunks = chunk_clauses("C1", "S1", [(clause, ["payment_terms"])], 50, 0.12, True, "fr")
    assert len(chunks) == 1
    c = chunks[0]
    assert isinstance(c, Chunk)
    assert c.chunk_id == "C1-c0000" and c.chunk_index == 0
    assert (c.contract_id, c.supplier_id, c.language) == ("C1", "S1", "fr")
    assert (c.clause_number, c.title, c.parent_clause) == ("5.1", "Délais", "5")
    assert (c.page_start, c.page_end) == (2, 3)
    assert c.categories == ["payment_terms"]
    assert c.text == "5.1 Délais\nPaiement à 45 jours."


def test_prepend_title_false_keeps_title_field():
    chunks = chunk_clauses("C1", None, [(_clause(), ["other"])], 50, 0.12, False)
    assert chunks[0].text == "Paiement à 45 jours."
    assert chunks[0].title == "Délais"
    assert chunks[0].supplier_id is None


def test_long_clause_splits_with_exact_overlap():
    clause = _clause(text=_words(100))
    chunks = chunk_clauses("C1", "S1", [(clause, ["pricing"])], 30, 0.2, False)
    overlap = 6
    assert len(chunks) > 1
    assert all(c.clause_number == "5.1" and (c.page_start, c.page_end) == (2, 3) for c in chunks)
    assert all(c.categories == ["pricing"] and c.parent_clause == "5" for c in chunks)
    assert all(count_tokens(c.text) <= 30 for c in chunks)
    for prev, nxt in zip(chunks, chunks[1:]):
        assert prev.text.split()[-overlap:] == nxt.text.split()[:overlap]
        assert prev.text.split()[-overlap - 1] != nxt.text.split()[0] or overlap == 0


def test_overlap_must_be_smaller_than_max_tokens():
    with pytest.raises(AssertionError):
        chunk_clauses("C1", None, [(_clause(), ["other"])], 10, 1.0, False)


def test_ids_contiguous_unique_and_cover_all_tokens():
    clauses = [
        (_clause("1", "A", _words(70, "a"), 1, 1, None), ["other"]),
        (_clause("1.1", "B", _words(5, "b"), 1, 2, "1"), ["other"]),
        (_clause("2", "C", _words(95, "c"), 2, 2, None), ["other"]),
    ]
    chunks = chunk_clauses("C9", "S", clauses, 30, 0.12, True)
    assert [c.chunk_index for c in chunks] == list(range(len(chunks)))
    ids = [c.chunk_id for c in chunks]
    assert len(set(ids)) == len(ids)
    assert ids == [f"C9-c{i:04d}" for i in range(len(chunks))]
    covered = set()
    for c in chunks:
        covered.update(c.text.split("\n", 1)[1].split())
    source = set()
    for clause, _ in clauses:
        source.update(clause.text.split())
    assert source <= covered


def test_sliding_window_never_crosses_pages():
    pages = [Page(1, _words(45, "p")), Page(2, ""), Page(3, _words(10, "q"))]
    chunks = sliding_window_chunks("C1", "S", pages, 20, 0.1, "en")
    assert {c.clause_number for c in chunks} == {"page-1", "page-3"}
    for c in chunks:
        assert c.page_start == c.page_end == int(c.clause_number.split("-")[1])
        assert c.title is None and c.parent_clause is None and c.language == "en"
        assert c.categories
    assert [c.chunk_index for c in chunks] == list(range(len(chunks)))


def test_chunk_document_headingless_uses_pages(settings_factory):
    pages = [Page(1, "Texte libre sans titre " * 3), Page(2, "Autre page libre " * 3)]
    parsed = parse_clauses(pages)
    assert parsed.structure_detected is False
    chunks = chunk_document("C1", "S", pages, parsed, settings_factory())
    assert [c.clause_number for c in chunks] == ["page-1", "page-2"]
    assert all(c.page_start == c.page_end for c in chunks)
    with pytest.raises(ValueError):
        chunk_document("C1", "S", pages, parsed, settings_factory(), strategy="clause")


def _fr_document(samples_dir):
    name = "contract_fr_001.txt"
    pages = normalize_pages(loader.TextFileSource(samples_dir / name).load(name))
    return pages, parse_clauses(pages)


def test_chunk_document_auto_clause_on_sample(samples_dir, settings_factory):
    pages, parsed = _fr_document(samples_dir)
    assert parsed.structure_detected
    settings = settings_factory()
    chunks = chunk_document("CTR-FR", "SUP", pages, parsed, settings, language="fr")
    numbers = [c.clause_number for c in chunks]
    assert set(numbers) >= {c.clause_number for c in parsed.clauses if c.text}
    assert all(c.categories for c in chunks)
    no_title = chunk_document("CTR-FR", "SUP", pages, parsed, settings, prepend_title=False)
    assert sum(count_tokens(c.text) for c in no_title) <= sum(count_tokens(c.text) for c in chunks)


def test_chunk_document_sliding_window_on_sample(samples_dir, settings_factory):
    pages, parsed = _fr_document(samples_dir)
    chunks = chunk_document(
        "CTR-FR", "SUP", pages, parsed, settings_factory(), strategy="sliding_window"
    )
    assert chunks
    assert all(c.clause_number == f"page-{c.page_start}" and c.page_start == c.page_end for c in chunks)
    assert [c.chunk_id for c in chunks] == [f"CTR-FR-c{i:04d}" for i in range(len(chunks))]


def test_unknown_strategy_rejected(settings_factory):
    with pytest.raises(ValueError):
        chunk_document("C", None, [], ParsedDocument([], False), settings_factory(), strategy="x")
