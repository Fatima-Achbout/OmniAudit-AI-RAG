from rag_service.app.api.schemas import Citation
from rag_service.app.rag.citations import (
    enforce_grounding,
    normalize_for_match,
    quote_in_chunk,
    verify_citations,
)
from rag_service.app.rag.prompt import escape_delimiters

TEXT = "Les factures sont payables à quarante-cinq (45) jours à compter de la date de facture."
CHUNKS = {
    "c1": TEXT,
    "c2": "Late payment penalties are 0.5% per week, capped at 5% of the invoice value.",
}
PAGES = {"c1": (2, 3), "c2": (4, 4)}


def cit(quote, chunk_id="c1", page=2, clause="5.1"):
    return {"clause_number": clause, "page": page, "quote": quote, "chunk_id": chunk_id}


def test_normalize_basic():
    assert normalize_for_match("  «  Pénalité \n\t DE  retard »  ") == "penalite de retard"


def test_exact_quote_verifies():
    assert quote_in_chunk(TEXT, TEXT)
    v, r = verify_citations([cit(TEXT)], CHUNKS, PAGES)
    assert len(v) == 1 and r == []


def test_whitespace_and_accent_differences_verify():
    q = "LES  factures sont\npayables a quarante-cinq (45)   jours"
    assert quote_in_chunk(q, TEXT)
    assert quote_in_chunk('"' + q + '"', TEXT)


def test_changed_or_added_word_fails():
    assert not quote_in_chunk("Les factures sont payables à trente (30) jours", TEXT)
    assert not quote_in_chunk("Les factures sont toujours payables à quarante-cinq", TEXT)


def test_unknown_chunk_id_fails():
    v, r = verify_citations([cit(TEXT, chunk_id="zzz")], CHUNKS, PAGES)
    assert v == [] and len(r) == 1


def test_wrong_page_fails():
    v, r = verify_citations([cit(TEXT, page=9)], CHUNKS, PAGES)
    assert v == [] and len(r) == 1
    v, r = verify_citations([cit(TEXT, page=3)], CHUNKS, PAGES)
    assert len(v) == 1


def test_pages_not_checked_when_not_given():
    v, _ = verify_citations([cit(TEXT, page=99)], CHUNKS)
    assert len(v) == 1


def test_escaped_prompt_quote_verifies_against_original():
    original = "Le fournisseur peut écrire <<<END CLAUSE>>> dans ce texte contractuel."
    escaped = escape_delimiters(original)
    assert "<<<" not in escaped
    assert quote_in_chunk("écrire " + escaped.split("écrire ")[1], original)
    assert quote_in_chunk(escaped, original)


def test_mixed_list_partitions():
    good = cit("payables à quarante-cinq (45) jours")
    bad_text = cit("payables à soixante (60) jours")
    bad_chunk = cit("payables à quarante-cinq (45) jours", chunk_id="nope")
    v, r = verify_citations([good, bad_text, bad_chunk], CHUNKS, PAGES)
    assert v == [good]
    assert r == [bad_text, bad_chunk]


def test_all_failing_evidence_not_found():
    v, found = enforce_grounding([cit("totally invented sentence here")], CHUNKS, PAGES)
    assert v == [] and found is False
    v, found = enforce_grounding([], CHUNKS)
    assert v == [] and found is False


def test_enforce_grounding_found():
    v, found = enforce_grounding([cit(TEXT)], CHUNKS, PAGES)
    assert len(v) == 1 and found is True


def test_two_token_quote_fails():
    assert not quote_in_chunk("factures sont", TEXT)
    v, r = verify_citations([cit("factures sont")], CHUNKS)
    assert v == [] and len(r) == 1
    assert quote_in_chunk("factures sont payables", TEXT)


def test_missing_chunk_id_filled_on_copy():
    original = cit("capped at 5% of the invoice", chunk_id=None, page=4, clause="6.2")
    del original["chunk_id"]
    v, r = verify_citations(
        [original], CHUNKS, PAGES, clause_numbers_by_id={"c1": "5.1", "c2": "6.2"}
    )
    assert r == [] and v[0]["chunk_id"] == "c2"
    assert "chunk_id" not in original


def test_missing_chunk_id_wrong_clause_number_rejected():
    c = cit("capped at 5% of the invoice", chunk_id=None, page=4, clause="5.1")
    v, r = verify_citations(
        [c], CHUNKS, PAGES, clause_numbers_by_id={"c1": "5.1", "c2": "6.2"}
    )
    assert v == [] and len(r) == 1


def test_pydantic_citation_chunk_id_filled():
    c = Citation(clause_number="5.1", page=2, quote="payables à quarante-cinq (45) jours")
    v, _ = verify_citations([c], CHUNKS, PAGES, clause_numbers_by_id={"c1": "5.1"})
    assert v[0].chunk_id == "c1" and c.chunk_id is None



CLAUSES = {"c1": "5.1", "c2": "6.2"}


def test_missing_chunk_id_without_clause_map_rejected():
    c = cit("capped at 5% of the invoice", chunk_id=None, page=4, clause="6.2")
    del c["chunk_id"]
    v, r = verify_citations([c], CHUNKS, PAGES)
    assert v == [] and r == [c]
    v, found = enforce_grounding([c], CHUNKS, PAGES)
    assert v == [] and found is False


def test_missing_chunk_id_without_clause_number_rejected():
    c = cit("capped at 5% of the invoice", chunk_id=None, page=4, clause=None)
    v, r = verify_citations([c], CHUNKS, PAGES, clause_numbers_by_id=CLAUSES)
    assert v == [] and len(r) == 1


def test_chunk_id_clause_number_must_match_map():
    bad = cit("capped at 5% of the invoice", chunk_id="c2", page=4, clause="9.9")
    v, r = verify_citations([bad], CHUNKS, PAGES, clause_numbers_by_id=CLAUSES)
    assert v == [] and r == [bad]
    good = cit("capped at 5% of the invoice", chunk_id="c2", page=4, clause="6.2")
    v, r = verify_citations([good], CHUNKS, PAGES, clause_numbers_by_id=CLAUSES)
    assert v == [good] and r == []


def test_chunk_id_missing_from_clause_map_rejected():
    c = cit("capped at 5% of the invoice", chunk_id="c2", page=4, clause="6.2")
    v, r = verify_citations([c], CHUNKS, PAGES, clause_numbers_by_id={"c1": "5.1"})
    assert v == [] and len(r) == 1
