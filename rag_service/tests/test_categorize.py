import pytest

from rag_service.app.config import CATEGORIES
from rag_service.app.ingestion import loader
from rag_service.app.ingestion.categorize import (
    KEYWORDS,
    categorize_clause,
    categorize_clauses,
    categorize_text,
)
from rag_service.app.ingestion.clauses import Clause, parse_clauses
from rag_service.app.ingestion.normalize import normalize_pages


def _load(samples_dir, name):
    pages = normalize_pages(loader.TextFileSource(samples_dir / name).load(name))
    return pages, parse_clauses(pages)


def test_keywords_cover_all_categories_but_other():
    assert set(KEYWORDS) == set(CATEGORIES) - {"other"}
    assert KEYWORDS["penalties"] == [
        "pénalité", "pénalités", "pénalités de retard", "indemnité de retard",
        "penalty", "penalties", "liquidated damages",
    ]


def test_payment_clause_only_payment_terms():
    clause = Clause(
        "5.1",
        "Délai de paiement",
        "Les factures sont payables à quarante-cinq (45) jours à compter de la date de facture.",
        2,
        2,
        "5",
    )
    assert categorize_clause(clause) == ["payment_terms"]
    assert categorize_text("Invoices are payable within net 30 days.") == ["payment_terms"]


def test_penalties_and_delivery():
    # Results follow CATEGORIES order, where penalties precedes delivery.
    assert categorize_text("Pénalités de retard de livraison") == ["penalties", "delivery"]


def test_accent_insensitive_and_case():
    a = categorize_text("Pénalités de retard")
    assert a == categorize_text("Penalites de retard") == categorize_text("PÉNALITÉS DE RETARD")
    assert a == ["penalties"]


def test_english_keywords():
    assert categorize_text("Liquidated damages apply.") == ["penalties"]
    assert categorize_text("Payment is due within net 30.") == ["payment_terms"]


def test_whole_word_matching():
    assert categorize_text("Le taxonomiste indexe les prixfaux.") == ["other"]
    assert categorize_text("jours  fin\nde mois") == ["payment_terms"]


def test_unrelated_is_other():
    assert categorize_text("Le chat dort sur le canapé.") == ["other"]
    assert categorize_text("") == ["other"]


def test_order_and_subset():
    text = "Responsabilité, résiliation, TVA, remise, prix, quantité, livraison, pénalité, paiement"
    result = categorize_text(text)
    assert set(result) <= set(CATEGORIES)
    assert result == [c for c in CATEGORIES if c in result]
    assert "other" not in result
    assert len(result) == 9


@pytest.mark.parametrize(
    "text,expected",
    [
        ("Remise de volume", "discount"),
        ("frais de port", "transport"),
        ("Incoterm DAP", "transport"),
        ("lead time", "delivery"),
        ("tolerance", "quantity"),
        ("termination", "termination"),
        ("indemnify", "liability"),
        ("VAT", "tax"),
        ("unit price", "pricing"),
        ("price revision", "price_revision"),
    ],
)
def test_each_category_matches(text, expected):
    assert expected in categorize_text(text)


def test_categorize_clause_uses_title_and_text():
    assert categorize_clause(Clause("8", "Pénalités", "Texte neutre.", 1, 1, None)) == ["penalties"]
    assert categorize_clause(Clause("9", None, "Texte neutre.", 1, 1, None)) == ["other"]


def test_categorize_clauses_pairs():
    clauses = [Clause("1", "Remise", "x", 1, 1, None), Clause("2", None, "y", 1, 1, None)]
    result = categorize_clauses(clauses)
    assert [c for c, _ in result] == clauses
    assert [cats for _, cats in result] == [["discount"], ["other"]]


def test_contract_fr_sample(samples_dir):
    _, parsed = _load(samples_dir, "contract_fr_001.txt")
    by = {c.clause_number: cats for c, cats in categorize_clauses(parsed.clauses)}
    assert "penalties" in by["8.1"] and "penalties" in by["8.2"]
    assert "price_revision" in by["4.1"] and "price_revision" in by["4.2"]
    assert by["5.1"] == ["payment_terms"]
    assert "discount" in by["3.1"]
    assert "termination" in by["10"]
    assert "liability" in by["11"]


def test_noanswer_sample_has_no_penalties(samples_dir):
    pages, parsed = _load(samples_dir, "contract_noanswer_001.txt")
    for clause, cats in categorize_clauses(parsed.clauses):
        assert "penalties" not in cats, clause.clause_number
    assert "penalties" not in categorize_text("\n".join(p.text for p in pages))
