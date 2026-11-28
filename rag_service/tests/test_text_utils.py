from rag_service.app.text_utils import (
    STOPWORDS,
    casefold_fold,
    fold_diacritics,
    guess_language,
    tokenize,
)

REQUIRED_STOPWORDS = (
    "le la les de des du et a au aux un une pour sur en dans par quel quelle est "
    "the of and an is what to for in on"
).split()


def test_fold_diacritics():
    assert fold_diacritics("Pénalités") == "Penalites"
    assert fold_diacritics("pénalité") == "penalite"


def test_casefold_fold():
    assert casefold_fold("PÉNALITÉ à") == "penalite a"


def test_required_stopwords_present():
    for w in REQUIRED_STOPWORDS:
        assert w in STOPWORDS, w
    assert all(w == casefold_fold(w) for w in STOPWORDS)


def test_tokenize_off_topic():
    assert tokenize("recette de la tarte aux pommes") == ["recette", "tarte", "pommes"]


def test_tokenize_keeps_numbers_clauses_percent():
    toks = tokenize("Selon la clause 5.1, paiement à 45 jours, pénalité de 3%.")
    assert "5.1" in toks
    assert "45" in toks
    assert "3%" in toks
    assert "penalite" in toks
    assert "la" not in toks and "de" not in toks


def test_tokenize_keep_stopwords():
    assert tokenize("the price of", drop_stopwords=False) == ["the", "price", "of"]


def test_guess_language():
    assert guess_language("Les factures sont payables dans un délai de 45 jours pour le client") == "fr"
    assert guess_language("What is the payment deadline for the invoices in this contract?") == "en"
    assert guess_language("") is None
    assert guess_language("12345") is None
