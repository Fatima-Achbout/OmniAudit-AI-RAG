import dataclasses


import pytest

from rag_service.app.config import Settings
from rag_service.app.retrieval.fulltext import FullTextIndex, InMemoryFullTextIndex
from rag_service.app.retrieval.models import StoredChunk


def _chunk(cid, text, clause="1", contract="C1", supplier="S1", cats=None, idx=0):
    return StoredChunk(
        chunk_id=cid,
        contract_id=contract,
        supplier_id=supplier,
        clause_number=clause,
        title=None,
        text=text,
        page_start=1,
        page_end=1,
        embedding=[0.1, 0.2],
        model_version="m",
        categories=list(cats or []),
        chunk_index=idx,
    )


@pytest.fixture
def index():
    idx = InMemoryFullTextIndex(Settings())
    idx.upsert(
        [
            _chunk("a", "Les factures sont payables à 45 jours.", "5.1", cats=["payment_terms"], idx=0),
            _chunk("b", "Pénalités de retard de livraison: 0,5% par jour.", "6.2", cats=["penalties"], idx=1),
            _chunk("c", "Le transport est à la charge du vendeur.", "7.1", cats=["transport"], supplier="S2", idx=2),
            _chunk("d", "Penalites cap at 10% of the order value.", "6.3", cats=["penalties"], idx=3),
            _chunk("o", "Other contract penalites clause.", "6.2", contract="C2", idx=0),
        ]
    )
    return idx


def test_is_abstract_interface():
    assert issubclass(InMemoryFullTextIndex, FullTextIndex)
    with pytest.raises(TypeError):
        FullTextIndex()


def test_clause_number_query_ranks_clause_first(index):
    res = index.search("C1", "5.1", 5)
    assert res and res[0].clause_number == "5.1"


def test_diacritics_fold_both_ways(index):
    ids = {c.chunk_id for c in index.search("C1", "pénalités", 10)}
    assert ids == {"b", "d"}
    ids2 = {c.chunk_id for c in index.search("C1", "penalites", 10)}
    assert ids2 == {"b", "d"}
    only = InMemoryFullTextIndex(Settings())
    only.upsert([_chunk("x", "penalites de retard"), _chunk("y", "autre sujet")])
    assert [c.chunk_id for c in only.search("C1", "pénalités", 5)] == ["x"]
    only2 = InMemoryFullTextIndex(Settings())
    only2.upsert([_chunk("x", "pénalités de retard"), _chunk("y", "autre sujet")])
    assert [c.chunk_id for c in only2.search("C1", "penalites", 5)] == ["x"]


def test_scores_in_range_and_descending(index):
    res = index.search("C1", "pénalités retard 5.1 45", 10)
    scores = [c.keyword_score for c in res]
    assert scores and all(0.0 <= s < 1.0 for s in scores)
    assert scores == sorted(scores, reverse=True)


def test_amount_and_percentage_boost(index):
    res = index.search("C1", "0,5%", 3)
    assert res[0].chunk_id == "b"


def test_upsert_twice_no_duplicates(index):
    chunk = _chunk("a", "Les factures sont payables à 45 jours.", "5.1")
    assert index.upsert([chunk]) == 1
    assert index.upsert([chunk]) == 1
    res = index.search("C1", "factures", 10)
    assert [c.chunk_id for c in res].count("a") == 1


def test_upsert_replaces_content(index):
    index.upsert([_chunk("a", "completely different words here", "5.1")])
    assert index.search("C1", "factures", 10) == []


def test_delete_contract(index):
    assert index.delete_contract("C1") == 4
    assert index.search("C1", "factures penalites transport", 10) == []
    assert [c.chunk_id for c in index.search("C2", "penalites", 5)] == ["o"]
    assert index.delete_contract("C1") == 0


def test_filters(index):
    res = index.search("C1", "penalites pénalités transport", 10, categories=["transport"])
    assert [c.chunk_id for c in res] == ["c"]
    res = index.search("C1", "transport factures", 10, supplier_id="S1")
    assert [c.chunk_id for c in res] == ["a"]


def test_top_k_limits_and_validation(index):
    assert len(index.search("C1", "penalites pénalités retard", 1)) == 1
    assert index.search("C1", "penalites", 0) == []
    with pytest.raises(ValueError):
        index.search("C1", "penalites", -1)


def test_results_are_copies(index):
    first = index.search("C1", "factures", 5)[0]
    first.text = "mutated"
    first.categories.append("zzz")
    first.embedding.append(9.9)
    again = index.search("C1", "factures", 5)[0]
    assert again.text != "mutated"
    assert "zzz" not in again.categories
    assert again.embedding == [0.1, 0.2]
    assert again.keyword_score is not None


def test_input_chunk_not_mutated():
    idx = InMemoryFullTextIndex(Settings())
    chunk = _chunk("a", "factures payables")
    idx.upsert([chunk])
    idx.search("C1", "factures", 5)
    assert chunk.keyword_score is None
    chunk.text = "changed afterwards"
    assert [c.chunk_id for c in idx.search("C1", "factures", 5)] == ["a"]


def test_off_topic_query_returns_empty(index):
    assert index.search("C1", "zeppelin quantum", 5) == []
    assert index.search("C1", "", 5) == []
    assert index.search("UNKNOWN", "factures", 5) == []



LONG_TEXT = (
    "Les factures émises par le fournisseur sont payables à quarante-cinq (45) jours "
    "à compter de la date de facture, sous réserve de la réception conforme des marchandises "
    "et de la validation du bon de livraison par l'acheteur."
)


@pytest.mark.parametrize("heading", [True, False])
@pytest.mark.parametrize("ref", ["Voir 5.1.", "article 5.1"])
def test_clause_first_despite_cross_reference(heading, ref):
    idx = InMemoryFullTextIndex(Settings())
    text = ("5.1 Conditions de paiement\n" if heading else "") + LONG_TEXT
    idx.upsert(
        [
            _chunk("a", text, "5.1", idx=0),
            _chunk("b", ("6.2 Retard\n" if heading else "") + ref, "6.2", idx=1),
        ]
    )
    res = idx.search("C1", "5.1", 5)
    assert res[0].clause_number == "5.1"
    if len(res) > 1:
        assert res[1].keyword_score < res[0].keyword_score


def test_cross_reference_gets_no_clause_boost():
    idx = InMemoryFullTextIndex(Settings())
    idx.upsert(
        [
            _chunk("a", "5.1 Paiement\n" + LONG_TEXT, "5.1", idx=0),
            _chunk("b", "6.2 Retard\nVoir 5.1.", "6.2", idx=1),
        ]
    )
    scores = {c.chunk_id: c.keyword_score for c in idx.search("C1", "5.1", 5)}
    assert scores["b"] < scores["a"]


def test_integer_amount_literal_still_boosted():
    idx = InMemoryFullTextIndex(Settings())
    idx.upsert(
        [
            _chunk("a", "Paiement à 45 jours fin de mois.", "5.1", idx=0),
            _chunk("b", "Paiement sous réserve de validation, jours ouvrés.", "5.2", idx=1),
        ]
    )
    assert idx.search("C1", "45", 3)[0].chunk_id == "a"


def test_rejects_non_positive_saturation():
    s = dataclasses.replace(Settings(), KEYWORD_SCORE_SATURATION_BM25=0)
    with pytest.raises(ValueError):
        InMemoryFullTextIndex(s)
