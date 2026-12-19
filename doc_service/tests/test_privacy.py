"""Masking of personal data (specification §6.2): rules, placeholders, separate vault, API."""

import json
import logging
import socket

import pytest
from fastapi.testclient import TestClient

from doc_service.app.config import Settings
from doc_service.app.extraction.document import read_document
from doc_service.app.main import create_app
from doc_service.app.privacy import rules
from doc_service.app.privacy.detector import (
    PiiDetectionError,
    PiiDetector,
    PiiSpan,
    _without_overlaps,
    default_detector,
    guess_language,
)
from doc_service.app.privacy.masking import PiiMapping, PiiVault, mask_texts
from doc_service.app.privacy.recognizers import (
    CheckedPhoneRecognizer,
    ContextNameRecognizer,
    plausible_model_name,
)
from doc_service.tools.make_pii_eval import (
    DEV_DECOYS,
    DEV_POOLS,
    SETS,
    TEST2_DECOYS,
    TEST2_POOLS,
    TEST_DECOYS,
    TEST_POOLS,
    build,
)

# ------------------------------------------------------------------ rules


def test_fold_keeps_offsets():
    text = "Réceptionné par : Mme Leïla Çelik"
    assert rules.fold(text) == "Receptionne par : Mme Leila Celik"
    assert len(rules.fold(text)) == len(text)


@pytest.mark.parametrize(
    ("span", "min_words", "expected"),
    [
        ("Karim Alaoui", 2, True),
        ("ALAOUI Karim", 2, True),
        ("Nadia El Idrissi", 2, True),
        ("Hamid el Fassi", 2, True),
        ("Alaoui", 2, False),
        ("Alaoui", 1, True),
        ("ALAOUI", 1, True),
        ("Montant HT", 2, False),
        ("Service Comptabilité", 2, False),
        ("Magasin Central", 2, False),
        ("Groupe Horizon", 2, False),
        ("Main Warehouse", 2, False),
        ("Avenue Hassan", 2, False),
        ("TVA HT", 2, False),
        ("ATLAS NOVA", 2, False),
        ("karim alaoui", 2, False),
        ("Karim 2026", 2, False),
    ],
)
def test_plausible_name(span, min_words, expected):
    assert rules.plausible_name(span, min_words=min_words) is expected


@pytest.mark.parametrize(
    ("candidate", "line", "expected"),
    [
        ("+212 5 39 34 12 78", "Tél : ", True),
        ("06 61 23 45 67", "", True),
        ("0661234567", "", True),
        ("(0)5 37 12 34 56", "", True),
        ("5 37 12 34 56", "Tel. ", True),
        ("5 37 12 34 56", "Montant ", False),
        ("2026-000123", "N° ", False),
        ("05-01-2027", "Due Date: ", False),
        ("08.11.2026", "Date commande : ", False),
        ("004954159444272", "VAT No.: ", False),
        ("004954159444272", "Tél : ", False),
    ],
)
def test_phone_shape(candidate, line, expected):
    assert rules.phone_shaped(candidate, "Previous line 06\n" + line) is expected


def test_iban_check_digits():
    assert rules.iban_valid("FR76 3000 6000 0112 3456 7890 189")
    assert not rules.iban_valid("FR76 3000 6000 0112 3456 7890 188")
    assert not rules.iban_valid("FR76 3000")


def test_iban_followed_by_a_word_keeps_the_valid_part():
    candidate = rules.IBAN_CANDIDATE.search("IBAN : FR76 3000 6000 0112 3456 7890 189 BANK").group()
    assert rules.longest_valid_iban(candidate) == "FR76 3000 6000 0112 3456 7890 189"


def test_french_rib_key():
    assert rules.french_rib_valid("30006 00001 12345678901 89")
    assert not rules.french_rib_valid("30006 00001 12345678901 88")


@pytest.mark.parametrize(
    "rib",
    ["011 640 0001234567890123 45", "011640000123456789012345", "011 640 0001 2345 6789 0123 45"],
)
def test_moroccan_rib_formats(rib):
    assert rules.MOROCCAN_RIB.search(f"RIB : {rib} - Banque").group() == rib


def test_ice_and_document_numbers_are_not_bank_accounts():
    for text in ("ICE : 001234567000089", "N° 2026-000123", "RC 123456 IF 12345678"):
        assert rules.MOROCCAN_RIB.search(text) is None
        assert rules.IBAN_CANDIDATE.search(text) is None


# ------------------------------------------------------------------ name contexts (no model)


def _names(text: str) -> list[str]:
    found = ContextNameRecognizer("fr").analyze(text, ["PERSON"])
    return sorted({text[r.start : r.end] for r in found})


@pytest.mark.parametrize(
    ("text", "names"),
    [
        ("Réceptionné par : M. Karim Alaoui", ["M. Karim Alaoui"]),
        ("Received by: Karim Alaoui", ["Karim Alaoui"]),
        ("Visa : Mme BENNANI", ["BENNANI"]),
        ("Contact : Salma Bennani - Tél : 06 61 23 45 67", ["Salma Bennani"]),
        ("Livré par : Youssef El Idrissi (chauffeur)", ["Youssef El Idrissi"]),
        ("Youssef El Idrissi", ["Youssef El Idrissi"]),
        ("Contact : Service comptabilité", []),
        ("Réceptionné par : Magasin central - contrôle quantitatif", []),
        ("Livré par : Transports Atlas SARL", []),
        ("Contact Karim", []),
        ("Contact Salma Bennani", []),
        ("Groupe Horizon Distribution SA", []),
        ("Prepared by K. Benjelloun, Accounts Payable", ["K. Benjelloun"]),
        ("Signé par Mme J.-P. Martin", ["J.-P. Martin"]),
        ("EL IDRISSI Mehdi", ["EL IDRISSI Mehdi"]),
        ("Pour toute question, contactez SMITH Meryem au 06 61 23 45 67.", ["SMITH Meryem"]),
        ("Hicham Martin — h.martin@exemple.ma", ["Hicham Martin"]),
        (
            "Livreur : Ilyas Naciri    Réceptionnaire : Houda Tahiri",
            ["Houda Tahiri", "Ilyas Naciri"],
        ),
        ("Zone industrielle Sidi Ghanem, lot 77", []),
        ("Coordonnées bancaires : Bank of Africa Agadir — compte n° 1", []),
        ("Écran 24 pouces Full HD", []),
        ("Signé par : Le Directeur Général", []),
        ("situé au boulevard Mohammed Zerktouni", []),
        ("Karim Alaoui, chauffeur", ["Karim Alaoui"]),
        ("Ilyas Naciri      Houda Tahiri", ["Houda Tahiri", "Ilyas Naciri"]),
        ("Écran TV Samsung Galaxy", []),
    ],
)
def test_names_from_their_context(text, names):
    assert _names(text) == names


def test_a_title_applies_to_its_own_name_only():
    """After ``M. Alaoui``, a later label still needs two words. ``M.`` is masked with the name
    (it may be an initial); other titles are not."""
    assert _names("M. Alaoui\nContact : Bennani") == ["M. Alaoui"]
    assert _names("Visa : Mme Bennani") == ["Bennani"]


@pytest.mark.parametrize(
    ("line", "name", "kept"),
    [
        ("Signé : Karim Alaoui", "Karim Alaoui", True),
        ("Médina Papeterie SARL", "Médina Papeterie", False),
        ("Ets Karim Alaoui SARL", "Karim Alaoui", False),
        ("12 boulevard Mohammed Zerktouni", "Mohammed Zerktouni", False),
        ("Parc industriel Hassan Lyoussi, lot 18, 80150 Agadir", "Hassan Lyoussi", False),
        ("CBL-01 Cable Karim Alaoui 12 45,00", "Karim Alaoui", False),
        ("Hassan Lyoussi 80150 Agadir", "Hassan Lyoussi", False),
        ("Karim\nAlaoui", "Karim\nAlaoui", False),
    ],
)
def test_names_proposed_by_the_model_are_checked(line, name, kept):
    start = line.index(name)
    assert plausible_model_name(line, start, start + len(name)) is kept


def test_numbers_that_are_not_phones_are_dropped():
    text = "N° 2026-000123 du 05-01-2027 - CHA-ERG-02-16 - 2,067.00 - Tél : 06 61 23 45 67"
    found = CheckedPhoneRecognizer("fr").analyze(text, ["PHONE_NUMBER"])
    assert [text[r.start : r.end] for r in found] == ["06 61 23 45 67"]


def test_a_phone_in_an_unallocated_range_is_still_masked():
    """``+212 6 86 ...`` is not a valid Moroccan number for ``phonenumbers`` today, but it is
    written as a phone."""
    text = "Tél. direct +212686069178"
    found = CheckedPhoneRecognizer("fr").analyze(text, ["PHONE_NUMBER"])
    assert [text[r.start : r.end] for r in found] == ["+212686069178"]


def test_overlapping_spans_keep_the_longest():
    spans = [
        PiiSpan("PERSON", 10, 22, 0.85),
        PiiSpan("PERSON", 10, 15, 0.9),
        PiiSpan("EMAIL", 0, 30, 0.9),
        PiiSpan("PHONE", 40, 50, 0.4),
    ]
    assert _without_overlaps(spans) == [spans[2], spans[3]]


# ------------------------------------------------------------------ placeholders and vault


class FakeDetector:
    """Spans given per text, to test masking without the models."""

    def __init__(self, spans: dict[str, list[PiiSpan]]) -> None:
        self.spans = spans

    def detect(self, text: str) -> list[PiiSpan]:
        return self.spans.get(text, [])


def _span(text: str, value: str, pii_type: str) -> PiiSpan:
    start = text.index(value)
    return PiiSpan(pii_type, start, start + len(value), 1.0)


def test_placeholders_are_numbered_per_type_and_shared_across_pages():
    page1 = "Contact : Salma Bennani - Tél : 06 61 23 45 67\nReçu par Karim Alaoui"
    page2 = "Rappel : SALMA BENNANI, GSM +212 6 61 23 45 67"
    detector = FakeDetector(
        {
            page1: [
                _span(page1, "Salma Bennani", "PERSON"),
                _span(page1, "06 61 23 45 67", "PHONE"),
                _span(page1, "Karim Alaoui", "PERSON"),
            ],
            page2: [
                _span(page2, "SALMA BENNANI", "PERSON"),
                _span(page2, "+212 6 61 23 45 67", "PHONE"),
            ],
        }
    )

    masked = mask_texts([page1, page2], detector)

    assert masked.texts == (
        "Contact : <PERSON_1> - Tél : <PHONE_1>\nReçu par <PERSON_2>",
        "Rappel : <PERSON_1>, GSM <PHONE_1>",
    )
    assert masked.mapping.counts() == {"PERSON": 2, "PHONE": 1}
    assert masked.mapping.reidentify(masked.texts[0]) == page1


def test_mapping_and_vault_never_show_values():
    mapping = PiiMapping()
    mapping.placeholder("PERSON", "Karim Alaoui")
    vault = PiiVault(2)
    vault.put("DOC-1", mapping)

    assert "Karim" not in repr(mapping)
    assert "Karim" not in repr(vault)
    assert vault.reidentify("DOC-1", "Reçu par <PERSON_1>") == "Reçu par Karim Alaoui"
    assert vault.reidentify("DOC-1", "<PERSON_9>") == "<PERSON_9>"
    assert vault.reidentify("DOC-404", "x") is None


def test_vault_drops_the_oldest_beyond_its_size():
    vault = PiiVault(1)
    vault.put("DOC-1", PiiMapping())
    vault.put("DOC-2", PiiMapping())
    assert vault.reidentify("DOC-1", "x") is None
    assert vault.reidentify("DOC-2", "x") == "x"
    with pytest.raises(ValueError):
        PiiVault(0)


# ------------------------------------------------------------------ detector (spaCy models)

PAGE = """BON DE RÉCEPTION
Médina Papeterie SARL
12 boulevard Mohammed VI, 90000 Tanger
Tél : +212 5 39 34 12 78
ICE : 001234567000089
N° BR-2026-0412 du 05/11/2026
CBL-01 Câble Réseau Cat6 12 45,00 540,00
Réceptionné par : M. Karim Alaoui
Contact : salma.bennani@medina.ma
RIB : 011 640 0001234567890123 45 - Banque Populaire Tanger"""


def test_detector_masks_personal_data_and_keeps_business_data():
    masked = mask_texts([PAGE], default_detector()).texts[0]

    for value in ("Karim Alaoui", "+212 5 39 34 12 78", "salma.bennani", "0001234567890123"):
        assert value not in masked
    for value in (
        "Médina Papeterie SARL",
        "boulevard Mohammed VI",
        "001234567000089",
        "BR-2026-0412",
        "05/11/2026",
        "Câble Réseau Cat6 12 45,00 540,00",
        "Banque Populaire Tanger",
    ):
        assert value in masked
    assert "Réceptionné par : <PERSON_1>" in masked


def test_detector_runs_without_network(monkeypatch):
    """Loading the models and detecting open no connection (Presidio's e-mail and URL
    recognisers, which may download a list, are not used)."""

    def refuse(*args, **kwargs):
        raise AssertionError("network access attempted")

    monkeypatch.setattr(socket.socket, "connect", refuse)
    monkeypatch.setattr(socket, "create_connection", refuse)
    spans = PiiDetector().detect("Contact : k.alaoui@exemple.ma - www.exemple.ma")

    assert [s.type for s in spans] == ["EMAIL"]


def test_missing_model_is_refused_not_downloaded(monkeypatch):
    """Presidio would download a missing spaCy model: the detector refuses instead."""
    from doc_service.app.privacy import detector as detector_module

    def refuse(*args, **kwargs):
        raise AssertionError("network access attempted")

    monkeypatch.setattr(socket.socket, "connect", refuse)
    monkeypatch.setitem(detector_module.SPACY_MODELS, "fr", "fr_model_that_is_not_installed")
    with pytest.raises(PiiDetectionError, match="fr_model_that_is_not_installed"):
        PiiDetector().detect("Karim Alaoui")


def test_language_guess():
    assert guess_language("Received by the warehouse on the date of the order") == "en"
    assert guess_language("Reçu par le magasin à la date de la commande") == "fr"
    assert guess_language("") == "fr"


# ------------------------------------------------------------------ API


@pytest.fixture
def grn(samples_dir):
    return (samples_dir.parent / "eval" / "eval_goods_received_note_01.pdf").read_bytes()


def _extract(client: TestClient, data: bytes, document_id: str):
    return client.post(
        "/documents/extract",
        files={"file": ("grn.pdf", data, "application/pdf")},
        data={"document_id": document_id},
    )


def test_pages_are_masked_and_the_correspondence_kept_apart(client, grn):
    assert _extract(client, grn, "DOC-GRN").status_code == 200

    body = client.get("/documents/DOC-GRN/pages").json()

    text = body["pages"][0]["text"]
    assert body["masked"] is True
    assert body["masked_values"] == {"PERSON": 1}
    assert "Karim Alaoui" not in json.dumps(body, ensure_ascii=False)
    assert "Réceptionné par : <PERSON_1>" in text
    vault = client.app.state.pii_vault
    assert vault.reidentify("DOC-GRN", text) == read_document(grn).pages[0].text


def test_masking_can_be_turned_off(grn):
    client = TestClient(create_app(Settings(pii_masking=False)))
    _extract(client, grn, "DOC-GRN")

    body = client.get("/documents/DOC-GRN/pages").json()

    assert (body["masked"], body["masked_values"]) == (False, {})
    assert "M. Karim Alaoui" in body["pages"][0]["text"]
    assert client.app.state.pii_detector is None


class BrokenDetector:
    def detect(self, text):
        raise PiiDetectionError("PII detector unavailable: OSError")


def test_text_is_withheld_when_masking_cannot_run(grn):
    client = TestClient(create_app(Settings(), pii_detector=BrokenDetector()))

    extracted = _extract(client, grn, "DOC-GRN")

    assert extracted.status_code == 200
    assert extracted.json()["document_type"] == "goods_received_note"
    response = client.get("/documents/DOC-GRN/pages")
    assert response.status_code == 503
    assert response.json()["error_code"] == "pii_masking_unavailable"
    assert client.app.state.pii_vault.reidentify("DOC-GRN", "x") is None


def test_log_holds_counts_not_values(client, grn):
    records: list[logging.LogRecord] = []
    handler = logging.Handler()
    handler.emit = records.append
    logger = logging.getLogger("doc_service")
    logger.addHandler(handler)
    try:
        _extract(client, grn, "DOC-GRN")
    finally:
        logger.removeHandler(handler)

    messages = [record.getMessage() for record in records]
    assert any("1 personal value(s) masked" in message for message in messages)
    assert not any("Alaoui" in message for message in messages)


@pytest.mark.parametrize(
    ("raw", "expected"), [("false", False), ("OFF", False), ("0", False), ("true", True)]
)
def test_masking_setting_from_environment(monkeypatch, raw, expected):
    monkeypatch.setenv("DOC_SERVICE_PII_MASKING", raw)
    assert Settings.from_env().pii_masking is expected


def test_invalid_masking_setting_is_refused(monkeypatch):
    monkeypatch.setenv("DOC_SERVICE_PII_MASKING", "maybe")
    with pytest.raises(ValueError, match="DOC_SERVICE_PII_MASKING"):
        Settings.from_env()


# ------------------------------------------------------------------ annotated sets


@pytest.mark.parametrize(
    ("one", "other"),
    [(DEV_POOLS, TEST_POOLS), (DEV_POOLS, TEST2_POOLS), (TEST_POOLS, TEST2_POOLS)],
)
def test_sets_share_no_value_pool(one, other):
    for pool in ("first_names", "last_names", "email_domains", "bank_names"):
        assert not set(getattr(one, pool)) & set(getattr(other, pool)), pool


def test_test_set_2_sentences_are_new():
    """No inserted sentence or decoy of pii_test2 is one of the earlier sets."""
    earlier = set(DEV_DECOYS) | set(TEST_DECOYS)
    assert not set(TEST2_DECOYS) & earlier


@pytest.mark.parametrize("name", sorted(SETS))
def test_committed_set_is_what_the_generator_produces(name):
    committed = json.loads(SETS[name].path.read_text(encoding="utf-8"))
    assert committed == build(SETS[name])


@pytest.mark.parametrize("name", sorted(SETS))
def test_annotated_spans_hold_personal_values(name):
    for page in json.loads(SETS[name].path.read_text(encoding="utf-8")):
        for span in page["spans"]:
            value = page["text"][span["start"] : span["end"]]
            assert value == value.strip() and "\n" not in value, value
