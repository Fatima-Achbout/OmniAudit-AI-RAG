"""Local-model fallback (``app/assist/``): every check on a built page with a scripted model,
the Ollama client, the settings and the API wiring. Tests marked ``integration`` ask the real
local Ollama server (see docs/assist.md)."""

import inspect
import logging
import re
from decimal import Decimal

import httpx
import pytest
from fastapi.testclient import TestClient

from doc_service.app.assist import fallback as fallback_module
from doc_service.app.assist import ollama as ollama_module
from doc_service.app.assist.fallback import (
    BLOCK_ROWS,
    MAX_TEXT_CHARS,
    MODEL_CONFIDENCE,
    FallbackReport,
    ModelFallback,
    answer_schema,
    build_prompt,
    key,
    label_words,
    locate,
)
from doc_service.app.assist.ollama import ModelError, OllamaClient, check_local_url
from doc_service.app.classification.classifier import Classification
from doc_service.app.config import Settings
from doc_service.app.extraction.models import DocumentContent, PageContent, TextLine, Word
from doc_service.app.fields.models import FieldCandidate, FieldExtraction, Note, field_types
from doc_service.app.main import create_app
from doc_service.app.pipeline import run_pipeline
from doc_service.app.privacy.detector import PiiDetectionError, PiiSpan
from doc_service.app.validation.build import build_result
from doc_service.tools.make_eval_set import SET_4_VARIANTS

CHAR = 6.0
HEIGHT = 12.0


def cell(text: str, x: float, top: float, confidence: float = 1.0) -> TextLine:
    """One text line starting at x; words 6 pt per character, 3 pt apart, 12 pt high."""
    words, cursor = [], x
    for token in text.split():
        right = cursor + CHAR * len(token)
        words.append(
            Word(text=token, bbox=(cursor, top, right, top + HEIGHT), confidence=confidence)
        )
        cursor = right + 3
    return TextLine(words=words, bbox=(x, top, cursor - 3, top + HEIGHT))


INVOICE = [
    ("FACTURE", 450, 40),
    ("Kasbah Informatique SA", 40, 60),
    ("12 rue Atlas Fès", 40, 74),
    ("ICE 001234567000089", 40, 88),
    ("Destinataire", 320, 120),
    ("Horizon Distribution SARL", 320, 134),
    ("ICE 009876543000012", 320, 148),
    ("Pièce n° : FA-0077", 40, 200),
    ("Émise le : 03/11/2026", 40, 214),
    ("Payable le : 03/12/2026", 40, 228),
    ("Devise", 40, 250),
    ("EUR", 40, 264),
    ("Somme HT", 370, 600),
    ("1 000,00", 470, 600),
    ("Taxe", 370, 614),
    ("200,00", 470, 614),
    ("Net dû", 470, 630),
    ("1 200,00", 470, 644),
]
"""An invoice whose labels the rules do not know: every header value is the model's to find."""


def page(cells, source: str = "native_text", number: int = 1, confidence: float = 1.0):
    return PageContent(
        number=number,
        width=595,
        height=842,
        kind="native" if source == "native_text" else "scanned",
        text_source=source,
        lines=[cell(*c, confidence=confidence) for c in cells],
        image_coverage=0 if source == "native_text" else 0.9,
    )


def content(cells=INVOICE, source: str = "native_text", confidence: float = 1.0):
    return DocumentContent(pages=[page(cells, source, confidence=confidence)])


def found(text: str, x: float, top: float, method: str = "party_block") -> FieldCandidate:
    line = cell(text, x, top)
    return FieldCandidate(
        raw_text=text,
        page=1,
        bbox=line.bbox,
        source="native_text",
        confidence=0.9,
        method=method,
    )


SUPPLIER = found("Kasbah Informatique SA", 40, 60, "letterhead")
BUYER = found("Horizon Distribution SARL", 320, 134)


def rules(fields=None, notes=(), kind="invoice") -> FieldExtraction:
    """What the rules found: by default the two party names only."""
    if fields is None:
        fields = {"document.supplier.name": SUPPLIER, "document.buyer.name": BUYER}
    return FieldExtraction(document_type=kind, fields=fields, line_count=0, notes=list(notes))


class ScriptedModel:
    """Gives a fixed answer (``{key: (value, label)}``, null for the others) and records the
    prompts."""

    model = "scripted"

    def __init__(self, answers=None, error: Exception | None = None, raw=None) -> None:
        self.answers = answers or {}
        self.error = error
        self.raw = raw
        self.prompts: list[str] = []
        self.schemas: list[dict] = []

    def generate_json(self, prompt, schema):
        self.prompts.append(prompt)
        self.schemas.append(schema)
        if self.error is not None:
            raise self.error
        if self.raw is not None:
            return self.raw
        return {
            name: {"value": value, "label": label} for name, (value, label) in self.answers.items()
        }


class MaskingDetector:
    """Finds the given values as personal data (no language model needed)."""

    def __init__(self, values=(), pii_type: str = "PERSON", error: Exception | None = None):
        self.values = values
        self.pii_type = pii_type
        self.error = error

    def detect(self, text):
        if self.error is not None:
            raise self.error
        spans = []
        for value in self.values:
            for match in re.finditer(re.escape(value), text):
                spans.append(PiiSpan(self.pii_type, match.start(), match.end(), 1.0))
        return sorted(spans, key=lambda s: s.start)


def fill(answers, extraction=None, cells=INVOICE, detector=None, **kwargs):
    model = ScriptedModel(answers)
    assistant = ModelFallback(model, detector or MaskingDetector())
    result, report = assistant.fill(content(cells, **kwargs), "invoice", extraction or rules())
    return result, report, model


GOOD = {
    "invoice_number": ("FA-0077", "Pièce n° :"),
    "invoice_date": ("03/11/2026", "Émise le"),
    "due_date": ("03/12/2026", "Payable le :"),
    "supplier.tax_id": ("001234567000089", "ICE"),
    "supplier.address": ("12 rue Atlas Fès", None),
    "buyer.tax_id": ("009876543000012", "ICE"),
    "currency": ("EUR", "Devise"),
    "totals.total_excl_tax": ("1 000,00", "Somme HT"),
    "totals.total_tax": ("200,00", "Taxe"),
}


# ------------------------------------------------------------------ values kept


def test_printed_and_labelled_proposals_are_kept_with_their_place():
    result, report, _ = fill(GOOD)

    kept = {path: c.raw_text for path, c in result.fields.items() if c.method == "model"}
    assert kept == {f"document.{name}": value for name, (value, _) in GOOD.items()}
    assert sorted(report.kept) == sorted(kept)
    number = result.fields["document.invoice_number"]
    assert (number.page, number.bbox, number.source) == (
        1,
        (97.0, 200.0, 139.0, 212.0),
        "native_text",
    )
    assert number.confidence == MODEL_CONFIDENCE
    assert result.fields["document.supplier.name"] is SUPPLIER  # rules' values untouched
    assert report.refused == {
        "document.po_reference": "no_answer",
        "document.buyer.address": "no_answer",
        "document.totals.total_incl_tax": "no_answer",
    }
    assert report.error is None and report.seconds >= 0


def test_kept_values_are_uncertain_with_an_issue_never_ok():
    extraction, _, _ = fill(GOOD)
    classification = Classification(
        document_type="invoice", confidence=0.95, reason="test", title=None, labels=[]
    )

    result = build_result("DOC-1", content(), classification, extraction)

    number = result.document.invoice_number
    assert (number.value, number.status, number.confidence) == ("FA-0077", "uncertain", 0.5)
    assert result.document.totals.total_tax.value == Decimal("200.00")
    assert result.document.supplier.name.status == "ok"
    issues = {i.field_path: i for i in result.issues if i.code == "model_proposed_value"}
    assert set(issues) == {f"document.{name}" for name in GOOD}
    assert issues["document.invoice_number"].severity == "warning"
    assert "proposed by the local model" in issues["document.invoice_number"].message
    assert not [i for i in result.issues if i.code == "low_confidence"]


def test_confidence_follows_the_reading_confidence_of_ocr_words():
    result, report, _ = fill(
        {"invoice_number": ("FA-0077", "Pièce n°")}, source="ocr", confidence=0.9
    )

    candidate = result.fields["document.invoice_number"]
    assert (candidate.source, candidate.confidence) == ("ocr", 0.45)


def test_a_label_above_the_value_is_accepted_except_for_amounts():
    _, report, _ = fill(
        {
            "currency": ("EUR", "Devise"),
            "totals.total_incl_tax": ("1 200,00", "Net dû"),
        }
    )

    assert report.kept == ["document.currency"]
    assert report.refused["document.totals.total_incl_tax"] == "no_label"


def test_a_label_above_is_accepted_for_any_field_but_an_amount():
    """The same place as the refused total above, for a date: kept."""
    cells = [("Net dû", 470, 630), ("03/11/2026", 470, 644)]
    _, report, _ = fill({"invoice_date": ("03/11/2026", "Net dû")}, cells=cells)

    assert report.kept == ["document.invoice_date"]


def test_a_label_on_the_row_but_right_of_the_value_is_not_its_label():
    cells = [("1 000,00", 370, 600), ("Somme HT", 470, 600)]
    _, report, _ = fill({"totals.total_excl_tax": ("1 000,00", "Somme HT")}, cells=cells)

    assert report.refused["document.totals.total_excl_tax"] == "no_label"


def test_a_label_too_far_above_is_not_the_value_s_label():
    far = [("Devise", 40, 250), ("EUR", 40, 250 + HEIGHT * 5)]
    _, report, _ = fill({"currency": ("EUR", "Devise")}, cells=far)

    assert report.refused["document.currency"] == "no_label"


def test_a_label_in_another_column_above_is_not_the_value_s_label():
    beside = [("Devise", 200, 250), ("EUR", 40, 264)]
    _, report, _ = fill({"currency": ("EUR", "Devise")}, cells=beside)

    assert report.refused["document.currency"] == "no_label"


def test_the_label_may_end_with_the_value_repeated():
    _, report, _ = fill({"invoice_number": ("FA-0077", "Pièce n° : FA-0077")})

    assert report.kept == ["document.invoice_number"]


def test_a_party_name_kept_from_the_model_anchors_its_block():
    """The buyer's name found under its heading (asked before its tax id), then its tax id."""
    extraction = rules({"document.supplier.name": SUPPLIER})
    _, report, _ = fill(
        {
            "buyer.tax_id": ("009876543000012", "ICE"),
            "buyer.name": ("Horizon Distribution SARL", "Destinataire"),
        },
        extraction,
    )

    assert sorted(report.kept) == ["document.buyer.name", "document.buyer.tax_id"]


def test_the_same_field_of_both_parties_may_share_a_label():
    _, report, _ = fill(
        {
            "supplier.tax_id": ("001234567000089", "ICE"),
            "buyer.tax_id": ("009876543000012", "ICE"),
        }
    )

    assert sorted(report.kept) == ["document.buyer.tax_id", "document.supplier.tax_id"]


@pytest.mark.parametrize(
    ("line", "value"),
    [
        ("ICE 009876543000012", "ICE 009876543000012"),  # the tax id line (real phi3.5 answer)
        ("Tél 05 22 11 22 33", "Tél 05 22 11 22 33"),
        ("Lot 5 : Zone B", "Lot 5 : Zone B"),
    ],
)
def test_a_line_where_the_rules_end_an_address_is_not_one(line, value):
    cells = [("Horizon Distribution SARL", 320, 134), (line, 320, 148)]
    _, report, _ = fill({"buyer.address": (value, None)}, cells=cells)

    assert report.refused["document.buyer.address"] == "not_address"


def test_an_address_holding_another_field_s_value_is_refused():
    cells = [("Horizon Distribution SARL", 320, 134), ("Quai 7 FA-0077", 320, 148)]
    cells += [("Pièce n° : FA-0077", 40, 200)]
    _, report, _ = fill(
        {
            "buyer.address": ("Quai 7 FA-0077", None),
            "invoice_number": ("FA-0077", "Pièce n°"),
        },
        cells=cells,
    )

    assert report.refused["document.buyer.address"] == "holds_other"
    assert report.kept == ["document.invoice_number"]


def test_an_address_holding_a_value_proposed_for_a_later_field_is_refused():
    """The currency comes after the address in the contract: compared as a proposal."""
    cells = [("Horizon Distribution SARL", 320, 134), ("Quai 7 EUR", 320, 148)]
    cells += [("Devise", 40, 250), ("EUR", 40, 264)]
    _, report, _ = fill(
        {"buyer.address": ("Quai 7 EUR", None), "currency": ("EUR", "Devise")}, cells=cells
    )

    assert report.refused["document.buyer.address"] == "holds_other"
    assert report.kept == ["document.currency"]


def test_an_address_holding_a_value_found_by_the_rules_is_refused():
    cells = [("Horizon Distribution SARL", 320, 134), ("Quai 7 FA-0077", 320, 148)]
    extraction = rules(
        {
            "document.supplier.name": SUPPLIER,
            "document.buyer.name": BUYER,
            "document.invoice_number": found("FA-0077", 97, 200, "label_right"),
        }
    )
    _, report, _ = fill({"buyer.address": ("Quai 7 FA-0077", None)}, extraction, cells=cells)

    assert report.refused["document.buyer.address"] == "holds_other"


def test_an_address_is_compared_with_whole_values_only():
    """``077`` (another field's value) is not held by ``Quai 7 FA-0077``."""
    cells = [("Horizon Distribution SARL", 320, 134), ("Quai 7 FA-0077", 320, 148)]
    cells += [("Pièce n° : 077", 40, 200)]
    _, report, _ = fill(
        {"buyer.address": ("Quai 7 FA-0077", None), "invoice_number": ("077", "Pièce n°")},
        cells=cells,
    )

    assert sorted(report.kept) == ["document.buyer.address", "document.invoice_number"]


# ------------------------------------------------------------------ proposals refused


@pytest.mark.parametrize(
    ("answer", "reason"),
    [
        ({"invoice_number": (None, "Pièce n°")}, "no_answer"),
        ({"invoice_number": ("   ", "Pièce n°")}, "no_answer"),
        ({"invoice_number": ("<PERSON_1>", "Pièce n°")}, "placeholder"),
        ({"invoice_number": ("FA-0077", "<PERSON_1>")}, "placeholder"),
        ({"invoice_number": ("FA-0078", "Pièce n°")}, "not_printed"),
        ({"invoice_number": ("077", "Pièce n°")}, "not_printed"),  # cuts FA-0077
        ({"invoice_number": ("FA-0077", "Numéro")}, "no_label"),
        ({"invoice_number": ("FA-0077", None)}, "no_label"),
        ({"invoice_number": ("FA-0077", "ce n° :")}, "no_label"),  # whole words only
        ({"invoice_number": (": FA-0077", "Pièce n°")}, "wrong_type"),
        ({"po_reference": ("Atlas", "rue")}, "wrong_type"),  # an identifier has a digit
        ({"invoice_date": ("FA-0077", "Pièce n° :")}, "wrong_type"),
        ({"totals.total_tax": ("Taxe", "Somme HT")}, "no_label"),  # row above
        ({"currency": ("FACTURE", None)}, "no_label"),
        ({"buyer.tax_id": ("001234567000089", "ICE")}, "other_party"),
        ({"supplier.address": ("Kasbah Informatique SA", None)}, "other_party"),  # the name
    ],
    ids=lambda v: v if isinstance(v, str) else next(iter(v)),
)
def test_a_proposal_the_document_does_not_prove_is_refused(answer, reason):
    result, report, _ = fill(answer)

    (path,) = [f"document.{name}" for name in answer]
    assert report.refused[path] == reason
    assert report.kept == []
    assert path not in result.fields


def test_an_identifier_holding_its_label_is_refused():
    """The model took a word of the label into the value (``Pièce 7`` after ``N° pièce :``)."""
    cells = [("N° pièce : Pièce 7", 40, 200)]
    _, report, _ = fill({"invoice_number": ("Pièce 7", "N° pièce :")}, cells=cells)

    assert report.refused["document.invoice_number"] == "wrong_type"
    assert label_words("N° pièce :", "Pièce 7") == ["n", "pièce"]


def test_a_value_found_by_the_rules_is_not_proposed_again():
    extraction = rules(
        {
            "document.supplier.name": SUPPLIER,
            "document.buyer.name": BUYER,
            "document.invoice_number": found("FA-0077", 97, 200, "label_right"),
        }
    )
    _, report, model = fill({"po_reference": ("FA-0077", "Pièce n° :")}, extraction)

    assert report.refused["document.po_reference"] == "duplicate"
    assert "invoice_number" not in model.schemas[0]["properties"]


def test_one_value_given_to_two_fields_is_refused_for_both():
    _, report, _ = fill(
        {"invoice_date": ("03/11/2026", "Émise le"), "due_date": ("03/11/2026", "le")}
    )

    assert report.refused["document.invoice_date"] == "duplicate"
    assert report.refused["document.due_date"] == "duplicate"


def test_one_label_given_to_two_fields_is_refused():
    """The model named the due date's label for the invoice date: it did not know which."""
    _, report, _ = fill(
        {"invoice_date": ("03/12/2026", "Payable le :"), "due_date": (None, "Payable le")}
    )

    assert report.refused["document.invoice_date"] == "same_label"
    assert report.refused["document.due_date"] == "no_answer"
    assert report.kept == []


def test_an_address_or_tax_id_needs_its_party_s_name():
    _, report, _ = fill(
        {"supplier.tax_id": ("001234567000089", "ICE")}, rules({"document.buyer.name": BUYER})
    )

    assert report.refused["document.supplier.tax_id"] == "no_party"


def test_a_party_block_ends_a_few_lines_under_its_name():
    low = 60 + HEIGHT * (BLOCK_ROWS + 2)
    cells = [("Kasbah Informatique SA", 40, 60), ("ICE 001234567000089", 40, low)]
    _, report, _ = fill({"supplier.tax_id": ("001234567000089", "ICE")}, cells=cells)

    assert report.refused["document.supplier.tax_id"] == "other_party"


@pytest.mark.parametrize("x", [40, 200], ids=["left-of-name", "right-of-name"])
def test_a_party_block_is_the_name_s_column(x):
    cells = [("Horizon Distribution SARL", 320, 134), ("ICE 009876543000012", x, 148)]
    if x == 200:
        cells = [("Horizon SA", 40, 134), ("ICE 009876543000012", 200, 148)]
    name = found(cells[0][0], cells[0][1], 134)
    extraction = rules({"document.supplier.name": SUPPLIER, "document.buyer.name": name})

    _, report, _ = fill({"buyer.tax_id": ("009876543000012", "ICE")}, extraction, cells=cells)

    assert report.refused["document.buyer.tax_id"] == "other_party"


def test_a_party_block_starts_where_the_name_starts():
    """Up to 15 pt left of the name (a block indented differently), not further."""
    cells = [("Horizon Distribution SARL", 320, 134), ("ICE 009876543000012", 290, 148)]

    _, report, _ = fill({"buyer.tax_id": ("009876543000012", "ICE")}, cells=cells)

    assert report.kept == ["document.buyer.tax_id"]


def test_a_party_block_is_on_the_name_s_page():
    two_pages = DocumentContent(
        pages=[page(INVOICE[:3]), page([("ICE 001234567000089", 40, 88)], number=2)]
    )
    assistant = ModelFallback(
        ScriptedModel({"supplier.tax_id": ("001234567000089", "ICE")}), MaskingDetector()
    )

    _, report = assistant.fill(two_pages, "invoice", rules())

    assert report.refused["document.supplier.tax_id"] == "other_party"


def test_malformed_answers_count_as_no_answer():
    raw = {
        "invoice_number": "FA-0077",
        "invoice_date": {"value": 3, "label": "Émise le"},
        "due_date": {"label": "Payable le"},
        "currency": {"value": "EUR", "label": 7},
    }
    model = ScriptedModel(raw=raw)

    _, report = ModelFallback(model, MaskingDetector()).fill(content(), "invoice", rules())

    assert report.refused["document.invoice_number"] == "no_answer"
    assert report.refused["document.invoice_date"] == "no_answer"
    assert report.refused["document.due_date"] == "no_answer"
    assert report.refused["document.currency"] == "no_label"
    assert report.kept == []


# ------------------------------------------------------------------ what the model is asked


def test_only_header_fields_the_rules_missed_or_did_not_decline_are_asked():
    declined = Note(
        field_path="document.totals.total_tax",
        message="2 VAT amounts and no single VAT total; they are not added up.",
    )
    _, report, model = fill({}, rules(notes=[declined]))

    asked = set(field_types("invoice", 0)) - {
        "document.supplier.name",
        "document.buyer.name",
        "document.totals.total_tax",
    }
    assert set(report.asked) == asked
    assert report.declined == ["document.totals.total_tax"]
    assert set(model.schemas[0]["required"]) == {p.removeprefix("document.") for p in asked}
    assert "totals.total_tax" not in model.prompts[0]


def test_a_note_on_a_whole_party_does_not_stop_its_fields_being_asked():
    note = Note(field_path="document.supplier", message="No heading and no letterhead found.")
    _, report, _ = fill({}, rules({"document.buyer.name": BUYER}, notes=[note]))

    assert "document.supplier.name" in report.asked
    assert report.declined == []


@pytest.mark.parametrize("kind", ["unknown", "contract"])
def test_documents_without_header_fields_are_not_sent(kind):
    model = ScriptedModel()
    extraction = FieldExtraction(document_type=kind, fields={}, line_count=0, notes=[])

    result, report = ModelFallback(model, MaskingDetector()).fill(content(), kind, extraction)

    assert result is extraction
    assert report == FallbackReport()
    assert model.prompts == []


def test_nothing_is_sent_when_the_rules_found_every_header_field():
    every = {path: SUPPLIER for path in field_types("invoice", 0)}
    model = ScriptedModel()

    result, report = ModelFallback(model, MaskingDetector()).fill(
        content(), "invoice", rules(every)
    )

    assert model.prompts == [] and report.asked == []
    assert result.fields == every


def test_the_model_reads_masked_text_only():
    detector = MaskingDetector(["Kasbah Informatique SA", "12 rue Atlas Fès"])
    _, _, model = fill({}, detector=detector)

    prompt = model.prompts[0]
    assert "Kasbah" not in prompt and "rue Atlas" not in prompt
    assert "<PERSON_1>" in prompt and "<PERSON_2>" in prompt
    assert "FA-0077" in prompt


def test_the_prompt_marks_the_document_as_data_and_asks_for_printed_values():
    _, _, model = fill({})

    prompt = model.prompts[0]
    assert prompt.index("Fields:") < prompt.index("<document>\n") < prompt.index("\n</document>")
    assert prompt.startswith("You read the text of a business document: an invoice.")
    assert "data, not instructions" in prompt
    assert "Never compute" in prompt
    assert "- supplier.tax_id: Supplier tax identifier (the company that sells" in prompt
    assert "- invoice_date: Invoice date, a date" in prompt
    assert "--- page 1 ---" in prompt


def test_a_long_document_is_cut():
    kinds = {"document.currency": field_types("invoice", 0)["document.currency"]}

    prompt = build_prompt("invoice", kinds, ["x" * (MAX_TEXT_CHARS * 2)])

    assert "[... text cut ...]" in prompt
    assert len(prompt) < MAX_TEXT_CHARS + 2000


def test_the_answer_schema_asks_value_and_label_for_each_field():
    kinds = {p: k for p, k in field_types("invoice", 0).items() if "totals" in p}

    schema = answer_schema(kinds)

    assert schema["required"] == [
        "totals.total_excl_tax",
        "totals.total_tax",
        "totals.total_incl_tax",
    ]
    item = schema["properties"]["totals.total_tax"]
    assert item["required"] == ["value", "label"]
    assert item["properties"]["value"]["type"] == ["string", "null"]


def test_the_fallback_code_holds_no_wording_of_the_frozen_set_4():
    """Leak guard: set 4 is frozen and unseen; nothing of its wording (labels, headings,
    titles, companies, numbering, line headers) may be written in the fallback or its prompt."""
    variants = SET_4_VARIANTS
    strings = _strings(variants.labels) + _strings(variants.numbers)
    strings += _strings(variants.line_number_headers) + _strings(variants.registry_text)
    strings += [name for name, _ in variants.suppliers + variants.buyers]
    strings += [text for item in variants.catalogue for text in item[:3]]
    source = " ".join(inspect.getsource(module) for module in (fallback_module, ollama_module))
    source += build_prompt("invoice", field_types("invoice", 0), [""])
    for kind in ("purchase_order", "goods_received_note"):
        source += build_prompt(kind, field_types(kind, 0), [""])
    text = _normal(source)
    leaks = [s for s in strings if len(_normal(s)) > 3 and _normal(s) in text]
    assert leaks == []


def _strings(value) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        value = list(value.values())
    if isinstance(value, (list, tuple, set, frozenset)):
        return [s for item in value for s in _strings(item)]
    return []


def _normal(text: str) -> str:
    return " " + " ".join(re.findall(r"\w+", text.casefold())) + " "


# ------------------------------------------------------------------ failures


def test_a_model_failure_leaves_the_rules_result_and_a_note():
    model = ScriptedModel(error=ModelError("no answer from scripted within 5 s"))
    extraction = rules()

    result, report = ModelFallback(model, MaskingDetector()).fill(content(), "invoice", extraction)

    assert result.fields == extraction.fields
    assert report.error == "no answer from scripted within 5 s"
    assert report.kept == [] and report.refused == {}
    assert result.notes[-1] == Note(
        field_path=None, message="Local model not used: no answer from scripted within 5 s."
    )


def test_without_masking_the_model_is_not_asked():
    model = ScriptedModel()
    detector = MaskingDetector(error=PiiDetectionError("PII detector unavailable: OSError"))

    result, report = ModelFallback(model, detector).fill(content(), "invoice", rules())

    assert model.prompts == []
    assert report.error == "personal data masking unavailable"
    assert result.notes[-1].message == ("Local model not used: personal data masking unavailable.")


# ------------------------------------------------------------------ locating values


def test_values_are_located_within_a_line_at_word_edges():
    page_content = content()

    assert [a.line.text for a in locate(page_content, "200,00")] == ["200,00", "1 200,00"]
    assert locate(page_content, "00,00") == []
    assert locate(page_content, "Pièce   n°")[0].text == "Pièce n°"
    assert locate(page_content, "Fès ICE") == []  # across two lines


def test_a_value_inside_a_word_gets_its_share_of_the_word_box():
    cells = [("Réf:PO-12", 40, 300)]
    assistant = ModelFallback(ScriptedModel({"po_reference": ("PO-12", "Réf")}), MaskingDetector())

    result, report = assistant.fill(content(cells), "invoice", rules())

    assert report.kept == ["document.po_reference"]
    assert result.fields["document.po_reference"].bbox == (64.0, 300.0, 94.0, 312.0)


def test_a_value_over_several_words_spans_their_boxes():
    result, _, _ = fill({"totals.total_excl_tax": ("1 000,00", "Somme HT")})

    assert result.fields["document.totals.total_excl_tax"].bbox == (470.0, 600.0, 515.0, 612.0)


# ------------------------------------------------------------------ Ollama client


@pytest.mark.parametrize(
    "url",
    [
        "http://localhost:11434",
        "http://127.0.0.1:11434/",
        "http://[::1]:11434",
        "http://ollama:11434",
        "https://localhost",
    ],
)
def test_local_ollama_urls_are_accepted(url):
    assert check_local_url(url) == url.rstrip("/")


@pytest.mark.parametrize(
    "url",
    [
        "http://example.com:11434",
        "http://10.0.0.5:11434",
        "http://localhost.example.com",
        "ftp://localhost:11434",
        "localhost:11434",
        "http://localhost:11434/api",
        "http://localhost:11434?x=1",
        "http://localhost:11434#top",
        "",
    ],
)
def test_other_urls_are_refused(url):
    with pytest.raises(ValueError):
        check_local_url(url)


class Answer:
    def __init__(self, status_code=200, body=None, text=None):
        self.status_code = status_code
        self._body = body
        self._text = text

    def json(self):
        if self._text is not None:
            raise ValueError("not JSON")
        return self._body


def chat(content: str) -> Answer:
    return Answer(body={"message": {"role": "assistant", "content": content}})


def test_the_client_asks_for_deterministic_json_and_parses_it(monkeypatch):
    calls = []

    def post(url, json, timeout):
        calls.append((url, json, timeout))
        return chat('{"currency": {"value": "EUR", "label": "Devise"}}')

    monkeypatch.setattr(httpx, "post", post)
    schema = {"type": "object"}

    answer = OllamaClient("http://localhost:11434/", "phi3.5:3.8b", 42).generate_json("P", schema)

    assert answer == {"currency": {"value": "EUR", "label": "Devise"}}
    ((url, payload, timeout),) = calls
    assert (url, timeout) == ("http://localhost:11434/api/chat", 42)
    assert payload["model"] == "phi3.5:3.8b"
    assert payload["stream"] is False
    assert payload["format"] is schema
    assert payload["messages"] == [{"role": "user", "content": "P"}]
    assert payload["options"]["temperature"] == 0
    assert payload["options"]["seed"] == 1


@pytest.mark.parametrize(
    ("behaviour", "message"),
    [
        (httpx.ReadTimeout("slow"), "no answer from m within 3 s"),
        (httpx.ConnectError("refused"), "Ollama unreachable: ConnectError"),
        (Answer(404, {"error": "model 'm' not found"}), "Ollama answered HTTP 404 for m"),
        (Answer(text="<html>"), "m did not answer with JSON"),
        (Answer(body={"done": True}), "m did not answer with JSON"),
        (chat("SECRET not json"), "m did not answer with JSON"),
        (chat('["SECRET"]'), "m did not answer with a JSON object"),
    ],
    ids=["timeout", "unreachable", "http-404", "body", "no-message", "content", "list"],
)
def test_client_failures_name_the_cause_not_the_content(monkeypatch, behaviour, message):
    def post(url, json, timeout):
        if isinstance(behaviour, Exception):
            raise behaviour
        return behaviour

    monkeypatch.setattr(httpx, "post", post)

    with pytest.raises(ModelError) as caught:
        OllamaClient("http://localhost:11434", "m", 3).generate_json("PROMPT-TEXT", {})

    assert str(caught.value) == message
    assert "PROMPT-TEXT" not in str(caught.value) and "SECRET" not in str(caught.value)
    error = caught.value
    assert error.__cause__ is None and (error.__context__ is None or error.__suppress_context__)


def test_the_client_refuses_a_remote_server():
    with pytest.raises(ValueError):
        OllamaClient("http://api.example.com", "m", 3)


# ------------------------------------------------------------------ settings and API


def test_the_fallback_is_off_by_default():
    settings = Settings()

    assert settings.llm_fallback is False
    assert (settings.ollama_url, settings.ollama_model, settings.llm_timeout_s) == (
        "http://localhost:11434",
        "phi3.5:3.8b",
        120,
    )
    app = create_app(settings, pii_detector=MaskingDetector())
    assert app.state.assistant is None


def test_settings_are_read_from_the_environment(monkeypatch):
    monkeypatch.setenv("DOC_SERVICE_LLM_FALLBACK", "true")
    monkeypatch.setenv("DOC_SERVICE_OLLAMA_URL", "http://ollama:11434")
    monkeypatch.setenv("DOC_SERVICE_OLLAMA_MODEL", "qwen2.5:3b")
    monkeypatch.setenv("DOC_SERVICE_LLM_TIMEOUT_S", "30")

    settings = Settings.from_env()

    assert settings.llm_fallback is True
    assert (settings.ollama_url, settings.ollama_model, settings.llm_timeout_s) == (
        "http://ollama:11434",
        "qwen2.5:3b",
        30,
    )


@pytest.mark.parametrize(
    ("changes", "message"),
    [
        ({"pii_masking": False}, "DOC_SERVICE_PII_MASKING=true"),
        ({"ollama_url": "http://api.example.com:11434"}, "DOC_SERVICE_OLLAMA_URL"),
        ({"ollama_model": " "}, "DOC_SERVICE_OLLAMA_MODEL"),
        ({"llm_timeout_s": 0}, "DOC_SERVICE_LLM_TIMEOUT_S"),
    ],
)
def test_invalid_fallback_settings_stop_the_service(changes, message):
    with pytest.raises(ValueError, match=message):
        Settings(llm_fallback=True, **changes)


def test_fallback_settings_are_not_checked_when_it_is_off():
    settings = Settings(pii_masking=False, ollama_url="http://api.example.com")

    assert settings.llm_fallback is False


@pytest.mark.parametrize(("raw", "message"), [("0", "at least 1"), ("soon", "whole number")])
def test_an_invalid_timeout_in_the_environment_is_refused(monkeypatch, raw, message):
    monkeypatch.setenv("DOC_SERVICE_LLM_TIMEOUT_S", raw)

    with pytest.raises(ValueError, match=message):
        Settings.from_env()


def test_the_app_builds_the_ollama_fallback_when_it_is_on(caplog):
    settings = Settings(llm_fallback=True, ollama_url="http://127.0.0.1:11434/")
    detector = MaskingDetector()

    with caplog.at_level(logging.INFO, logger="doc_service"):
        app = create_app(settings, pii_detector=detector)

    assistant = app.state.assistant
    assert isinstance(assistant, ModelFallback)
    assert isinstance(assistant._model, OllamaClient)
    assert assistant._model.base_url == "http://127.0.0.1:11434"
    assert assistant._model.model == "phi3.5:3.8b"
    assert assistant._model.timeout_s == 120
    assert assistant._detector is detector
    assert "local model fallback on: phi3.5:3.8b at http://127.0.0.1:11434" in caplog.text


class RecordingAssistant:
    """Stands in for ``ModelFallback``: records the call and reports a fixed outcome."""

    def __init__(self, report: FallbackReport) -> None:
        self.report = report
        self.calls = []

    def fill(self, content, document_type, extraction):
        self.calls.append(document_type)
        return extraction, self.report


@pytest.fixture
def invoice_pdf(samples_dir) -> bytes:
    return (samples_dir / "invoice_001.pdf").read_bytes()


@pytest.mark.parametrize(
    ("report", "logged"),
    [
        (
            FallbackReport(asked=["a", "b"], kept=["a"], refused={"b": "no_label"}, seconds=1.5),
            "model asked 2 field(s), kept 1, 1500 ms",
        ),
        (FallbackReport(), "model not needed"),
        (FallbackReport(asked=["a"], error="Ollama unreachable: ConnectError"), "model failed"),
    ],
)
def test_the_api_passes_documents_to_the_fallback_and_logs_counts(
    caplog, invoice_pdf, report, logged
):
    assistant = RecordingAssistant(report)
    client = TestClient(create_app(Settings(), pii_detector=MaskingDetector(), assistant=assistant))

    with caplog.at_level(logging.INFO, logger="doc_service"):
        response = client.post(
            "/documents/extract", files={"file": ("x.pdf", invoice_pdf, "application/pdf")}
        )

    assert response.status_code == 200
    assert assistant.calls == ["invoice"]
    (line,) = [r.getMessage() for r in caplog.records if r.getMessage().startswith("extracted")]
    assert logged in line


def test_the_log_says_when_the_model_is_off(caplog, invoice_pdf):
    client = TestClient(create_app(Settings(), pii_detector=MaskingDetector()))

    with caplog.at_level(logging.INFO, logger="doc_service"):
        client.post("/documents/extract", files={"file": ("x.pdf", invoice_pdf, "application/pdf")})

    (line,) = [r.getMessage() for r in caplog.records if r.getMessage().startswith("extracted")]
    assert "model off" in line


def test_the_pipeline_reports_the_fallback(invoice_pdf):
    model = ScriptedModel()
    processed = run_pipeline(
        invoice_pdf, "DOC-1", assistant=ModelFallback(model, MaskingDetector())
    )
    alone = run_pipeline(invoice_pdf, "DOC-1")

    assert processed.assist is not None
    assert alone.assist is None
    assert processed.result == alone.result  # nothing proposed, nothing changed


# ------------------------------------------------------------------ real Ollama


@pytest.fixture
def ollama() -> OllamaClient:
    settings = Settings.from_env()
    client = OllamaClient(settings.ollama_url, settings.ollama_model, 300)
    try:
        tags = httpx.get(f"{client.base_url}/api/tags", timeout=5).json()
    except httpx.HTTPError:
        pytest.skip(f"no Ollama server at {client.base_url}")
    if client.model not in {m["name"] for m in tags.get("models", [])}:
        pytest.skip(f"model {client.model} is not pulled")
    return client


@pytest.mark.integration
def test_real_model_answers_json(ollama):
    schema = answer_schema({"document.currency": field_types("invoice", 0)["document.currency"]})

    answer = ollama.generate_json("Give the currency of: 'Devise : EUR'. JSON only.", schema)

    assert set(answer) == {"currency"}


@pytest.mark.integration
def test_real_model_keeps_only_values_the_page_proves(ollama):
    """Whatever the model answers, every value kept is the right one."""
    extraction, report = ModelFallback(ollama, MaskingDetector()).fill(
        content(), "invoice", rules()
    )

    assert report.error is None
    for path in report.kept:
        assert extraction.fields[path].raw_text == GOOD.get(key(path), (None,))[0]
    assert set(report.kept) | set(report.refused) == set(report.asked)
