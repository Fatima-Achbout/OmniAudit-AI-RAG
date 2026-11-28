"""Robustness of the pipeline on OCR-like noisy text (B5.7 'scanned/poor-quality text').

The sample ``contract_ocr_noisy_001.txt`` imitates the OCR output of a scanned
French contract: words split across lines with hyphens, tabs and irregular
spacing, non-breaking spaces, 'ﬁ'/'ﬂ' ligatures, a repeated header, a
'Page n / N' footer, stray artifact lines and '•' bullets.

Handled by normalization (checked below):
- words broken by a line-end hyphen are rejoined ('paie-\\nment' -> 'paiement');
- ligatures are expanded (NFKC) and non-breaking spaces become plain spaces;
- tabs and runs of spaces are collapsed;
- the repeated header and the 'Page n / N' footer are removed;
- '•' bullets are rewritten to '- '.

NOT handled (known limitations, not asserted as fixed):
- character substitutions such as 'l' for '1' ('l5 jours' for '15 jours' stays
  as is, so a numeric parameter in that text is not recognised);
- stray artifact lines such as '|||' or '~': normalization keeps them as body
  text of the surrounding clause, so they remain in chunks;
- other substitutions ('O' for '0', 'rn' for 'm'), words broken without a
  hyphen, and legitimate compound words that happen to break at a hyphen
  ('quarante-\\ncinq' would become 'quarantecinq').
"""

import re

import pytest

from rag_service.app.embeddings.fake import FakeEmbedder
from rag_service.app.indexing import run_ingestion
from rag_service.app.ingestion.clauses import parse_clauses
from rag_service.app.ingestion.loader import (
    Page,
    SampleSource,
    TextFileSource,
    load_manifest,
)
from rag_service.app.ingestion.normalize import normalize_pages
from rag_service.app.retrieval.fulltext import InMemoryFullTextIndex
from rag_service.app.retrieval.hybrid import HybridRetriever
from rag_service.app.retrieval.vector_store import InMemoryVectorStore

FILE_NAME = "contract_ocr_noisy_001.txt"
CONTRACT_ID = "CTR-OCR-001"
HEADER = "Contrat de fourniture CTR-OCR-001"
QUESTION = "Quel est le délai de paiement des factures ?"

EXPECTED_CLAUSES = {
    "1": 1,
    "2": 1,
    "2.1": 1,
    "2.2": 1,
    "3": 1,
    "3.1": 1,
    "4": 2,
    "4.1": 2,
    "4.2": 2,
    "5": 2,
    "5.1": 2,
    "5.2": 2,
    "6": 3,
    "6.1": 3,
    "6.2": 3,
    "7": 3,
    "7.1": 3,
    "7.2": 3,
}


@pytest.fixture
def raw_text(samples_dir):
    return (samples_dir / FILE_NAME).read_text(encoding="utf-8")


@pytest.fixture
def raw_pages(samples_dir):
    return TextFileSource(samples_dir / FILE_NAME).load(CONTRACT_ID)


@pytest.fixture
def pages(raw_pages):
    return normalize_pages(raw_pages)


@pytest.fixture
def parsed(pages):
    return parse_clauses(pages)


def _by_number(parsed):
    return {c.clause_number: c for c in parsed.clauses}


def test_sample_really_contains_the_noise(raw_text, raw_pages):
    assert len(raw_pages) == 3
    assert "paie-\nment" in raw_text
    assert "ﬁ" in raw_text and "ﬂ" in raw_text
    assert "\u00a0" in raw_text
    assert "\t" in raw_text
    assert "•" in raw_text
    assert "\n|||\n" in raw_text
    assert "\n~\n" in raw_text
    assert len(re.findall(r"Contrat de fourniture\s+CTR-OCR-001", raw_text)) == 3
    for n in (1, 2, 3):
        assert f"Page {n}" in raw_text


def test_manifest_entry(samples_dir):
    entries = [e for e in load_manifest(samples_dir) if e["contract_id"] == CONTRACT_ID]
    assert len(entries) == 1
    assert entries[0]["file"] == FILE_NAME
    assert entries[0]["language"] == "fr"


def test_broken_words_are_rejoined(raw_pages, pages):
    raw = "\n".join(p.text for p in raw_pages)
    text = "\n".join(p.text for p in pages)
    for fragment, word in (
        ("paie-\nment", "paiement"),
        ("Fournis-\nseur", "Fournisseur"),
        ("Ache-\nteur", "Acheteur"),
        ("plafon-\nnée", "plafonnée"),
        ("accep-\nté", "accepté"),
    ):
        assert fragment in raw
        assert fragment not in text
        assert word in text
    assert "-\n" not in text


def test_ligatures_are_expanded(pages):
    text = "\n".join(p.text for p in pages)
    assert "ﬁ" not in text and "ﬂ" not in text
    for word in ("définit", "figurent", "notifié", "Confidentialité", "finales", "conflit"):
        assert word in text


def test_spacing_is_normalized(pages):
    text = "\n".join(p.text for p in pages)
    assert "\t" not in text
    assert "\u00a0" not in text
    assert "  " not in text
    assert "CONTRAT DE FOURNITURE" in text
    assert "Document synthétique, simulant" in text


def test_bullets_are_rewritten(pages):
    text = "\n".join(p.text for p in pages)
    assert "•" not in text
    assert "- commandes ponctuelles hors catalogue ;" in text
    assert "- commandes financées par lettre de crédit." in text


def test_header_and_footer_removed(pages):
    assert [p.number for p in pages] == [1, 2, 3]
    for page in pages:
        assert HEADER not in page.text
        assert "Page " not in page.text
        assert "(scan)" not in page.text
        assert "/ 3" not in page.text


def test_normalization_does_not_mutate_input(raw_pages):
    snapshot = [Page(number=p.number, text=p.text) for p in raw_pages]
    normalize_pages(raw_pages)
    assert [(p.number, p.text) for p in raw_pages] == [(p.number, p.text) for p in snapshot]


def test_clause_numbers_and_pages(parsed):
    assert parsed.structure_detected is True
    clauses = _by_number(parsed)
    assert set(clauses) == set(EXPECTED_CLAUSES) | {"preamble"}
    for number, page in EXPECTED_CLAUSES.items():
        assert clauses[number].page_start == page, number
    assert clauses["5.2"].page_end == 3
    assert clauses["5.1"].page_end == 2
    assert clauses["5.1"].parent_clause == "5"
    assert clauses["6.1"].parent_clause == "6"
    assert clauses["5"].parent_clause is None


def test_clause_titles_survive_noise(parsed):
    clauses = _by_number(parsed)
    assert clauses["5"].title == "Conditions de paiement"
    assert clauses["5.1"].title == "Délai de paiement"
    assert clauses["6.1"].title == "Pénalités de retard"
    assert clauses["3.1"].title == "Remise de volume"
    assert clauses["4.2"].title == "Plafond de révision"


def test_payment_and_penalty_text(parsed):
    clauses = _by_number(parsed)
    assert (
        "Les factures sont payables à quarante-cinq (45) jours à compter de la date de facture."
        in clauses["5.1"].text
    )
    assert "paiement s'effectue" in clauses["5.1"].text
    assert "0,5 % par jour de retard" in clauses["6.1"].text
    assert "plafonnée à 10 %" in clauses["6.1"].text


def test_documented_limitations_remain_in_body_text(parsed):
    clauses = _by_number(parsed)
    assert "|||" in clauses["2.1"].text.split("\n")
    assert "~" in clauses["6.1"].text.split("\n")
    assert "l5 jours" in clauses["7.2"].text
    assert "15 jours" not in clauses["7.2"].text


@pytest.fixture
def retriever_env(settings_factory, samples_dir):
    settings = settings_factory()
    embedder = FakeEmbedder()
    vector_store = InMemoryVectorStore()
    fulltext = InMemoryFullTextIndex(settings)
    summary = run_ingestion(
        CONTRACT_ID,
        "SUP-005",
        SampleSource(samples_dir, FILE_NAME),
        embedder,
        vector_store,
        fulltext,
        settings,
        language="fr",
    )
    return summary, vector_store, HybridRetriever(embedder, vector_store, fulltext, settings)


def test_ingestion_summary(retriever_env):
    summary, vector_store, _ = retriever_env
    assert summary["structure_detected"] is True
    assert summary["strategy_used"] == "clause"
    assert summary["language"] == "fr"
    assert summary["chunks_indexed"] >= len(EXPECTED_CLAUSES)
    stored_text = " ".join(c.text for c in vector_store.get_clauses(CONTRACT_ID))
    assert "ﬁ" not in stored_text
    assert "paiement s'effectue" in stored_text


def test_payment_question_retrieves_payment_clause(retriever_env):
    _, _, retriever = retriever_env
    hits, found = retriever.search(CONTRACT_ID, QUESTION)
    assert found is True
    assert hits
    assert hits[0].clause_number == "5.1"
    assert hits[0].page == 2
    assert "quarante-cinq (45) jours" in hits[0].text
    assert "paiement" in hits[0].text


@pytest.mark.parametrize("mode", ["hybrid", "keyword"])
def test_payment_clause_found_per_mode(retriever_env, mode):
    _, _, retriever = retriever_env
    hits, found = retriever.search(CONTRACT_ID, QUESTION, mode=mode)
    assert found is True
    assert "5.1" in [h.clause_number for h in hits]
