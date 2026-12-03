"""Field extraction: samples (development set) and built edge cases."""

import pytest

from doc_service.app.classification.classifier import Classification, classify
from doc_service.app.evaluation.field_accuracy import field_accuracy
from doc_service.app.evaluation.ground_truth import GroundTruth, TruthValue
from doc_service.app.extraction.document import read_document
from doc_service.app.extraction.models import DocumentContent, PageContent, TextLine, Word
from doc_service.app.fields.extract import extract_fields
from doc_service.app.fields.layout import Segment, match_label
from doc_service.app.fields.models import FieldCandidate, FieldExtraction, field_paths
from doc_service.tools.make_samples import SAMPLES_DIR

CHAR = 6.0


def cell(text, x, top, height=12.0, confidence=1.0) -> TextLine:
    """One text line starting at x; words 6 pt per character, 3 pt apart."""
    words, cursor = [], x
    for token in text.split():
        right = cursor + CHAR * len(token)
        words.append(
            Word(text=token, bbox=(cursor, top, right, top + height), confidence=confidence)
        )
        cursor = right + 3
    return TextLine(words=words, bbox=(x, top, cursor - 3, top + height))


def content(*pages) -> DocumentContent:
    built = []
    for number, cells in enumerate(pages, start=1):
        lines = [cell(*c) for c in cells]
        built.append(
            PageContent(
                number=number,
                width=595,
                height=842,
                kind="native" if lines else "blank",
                text_source="native_text",
                lines=lines,
                image_coverage=0,
            )
        )
    return DocumentContent(pages=built)


def typed(kind: str) -> Classification:
    return Classification(document_type=kind, confidence=0.95, reason="test", title=None, labels=[])


def run(kind, *pages):
    result = extract_fields(content(*pages), typed(kind))
    return {path: found.raw_text for path, found in result.fields.items()}, result


def segment(text) -> Segment:
    return Segment(1, tuple(cell(text, 40, 100).words), "native_text")


HEADER = [
    ("Réf.", 40, 300),
    ("Désignation", 110, 300),
    ("Qté", 315, 300),
    ("Unité", 340, 300),
    ("P.U. HT", 410, 300),
    ("TVA", 470, 300),
    ("Total HT", 510, 300),
]


def item(
    top,
    ref="A-1",
    desc="Stylo bleu",
    qty="10",
    unit="unité",
    price="2,50",
    rate="20 %",
    total="25,00",
):
    return [
        (ref, 40, top),
        (desc, 110, top),
        (qty, 330 - CHAR * len(qty), top),
        (unit, 340, top),
        (price, 458 - CHAR * len(price) - 3, top),
        (rate, 470, top),
        (total, 560 - CHAR * len(total) - 3, top),
    ]


# --------------------------------------------------------------------------- samples


SAMPLE_NAMES = sorted(p.name.removesuffix(".truth.json") for p in SAMPLES_DIR.glob("*.truth.json"))
# Recorded when the rules were written (docs/fields.md). The samples are a development set: this
# guards against regressions, it does not measure accuracy on unseen documents.
EXPECTED_ERRORS = {
    "invoice_001_scan": [
        ("document.lines[0].tax_rate_percent", "wrong_box"),
        ("document.lines[2].tax_rate_percent", "wrong_box"),
    ],
}


@pytest.mark.parametrize(
    "name",
    [
        pytest.param(n, marks=pytest.mark.integration) if n.endswith("_scan") else n
        for n in SAMPLE_NAMES
    ],
)
def test_samples(name):
    truth = GroundTruth.model_validate_json(
        (SAMPLES_DIR / f"{name}.truth.json").read_text(encoding="utf-8")
    )
    document = read_document((SAMPLES_DIR / truth.file).read_bytes())
    result = field_accuracy(extract_fields(document, classify(document)), truth)

    assert [(e.path, e.outcome) for e in result.errors()] == EXPECTED_ERRORS.get(name, [])


# --------------------------------------------------------------------------- labels


@pytest.mark.parametrize(
    ("text", "phrase", "rest"),
    [
        ("Facture N°", "facture n", None),
        ("Facture n° : FAC/2026/001", "facture n", "FAC/2026/001"),
        ("Invoice No. 4711", "invoice no", "4711"),
        ("ICE:001234567000089", "ice", "001234567000089"),
        ("BonN° BR-12", "bon n", "BR-12"),
        ("Date d'échéance : 19 janvier 2027", "date d echeance", "19 janvier 2027"),
    ],
)
def test_match_label(text, phrase, rest):
    phrases = ("facture n", "invoice no", "ice", "bon n", "date", "date d echeance", "bonne")
    found, value = match_label(segment(text), phrases)

    assert found == phrase
    assert (value.text if value else None) == rest


def test_label_must_end_on_a_word_boundary():
    assert match_label(segment("Bonne réception"), ("bon n",)) is None
    assert match_label(segment("Datei 12"), ("date",)) is None


def test_glued_value_gets_a_box_cut_by_characters():
    _, value = match_label(segment("ICE:0012"), ("ice",))

    # "ICE:0012" is 8 characters over 48 pt; the value starts at character 4.
    assert value.bbox[0] == pytest.approx(40 + 4 * CHAR)


def test_value_on_the_right_below_and_inline():
    fields, _ = run(
        "invoice",
        [
            ("Facture N°", 330, 80),
            ("F-1", 440, 80),
            ("Date d'émission : 05/12/2026", 40, 120),
            ("Échéance", 330, 150),
            ("19/01/2027", 330, 164),
        ],
    )

    assert fields["document.invoice_number"] == "F-1"
    assert fields["document.invoice_date"] == "05/12/2026"
    assert fields["document.due_date"] == "19/01/2027"


def test_a_longer_label_is_not_read_as_a_value():
    fields, _ = run(
        "invoice",
        [
            ("Date de livraison 12/11/2026", 40, 80),
            ("Date de livraison", 40, 100),
            ("12/11", 200, 100),
        ],
    )

    assert "document.invoice_date" not in fields


def test_value_of_the_wrong_kind_is_refused():
    fields, _ = run("invoice", [("Facture N°", 330, 80), ("voir annexe", 440, 80)])

    assert "document.invoice_number" not in fields


def test_labels_depend_on_the_document_type():
    page = [("Commande N°", 330, 80), ("PO-7", 440, 80)]

    assert run("purchase_order", page)[0]["document.po_number"] == "PO-7"
    assert run("invoice", page)[0]["document.po_reference"] == "PO-7"


# --------------------------------------------------------------------------- parties


def test_parties_from_headings_and_letterhead():
    fields, _ = run(
        "invoice",
        [
            ("Atlas SARL", 40, 50),
            ("FACTURE", 450, 50, 24),
            ("12 rue des Orangers", 40, 64),
            ("ICE :", 40, 78),
            ("001234567000089", 80, 78),
            ("Client : Nordia SA", 40, 160),
            ("45 avenue Hassan II", 40, 174),
            ("Tél : 05 39 00 00 00", 40, 188),
        ],
    )

    assert fields["document.supplier.name"] == "Atlas SARL"
    assert fields["document.supplier.address"] == "12 rue des Orangers"
    assert fields["document.supplier.tax_id"] == "001234567000089"
    assert fields["document.buyer.name"] == "Nordia SA"
    assert fields["document.buyer.address"] == "45 avenue Hassan II"
    assert "document.buyer.tax_id" not in fields  # the phone line is not a tax id


def test_supplier_heading_wins_over_the_letterhead():
    fields, result = run(
        "invoice",
        [
            ("Nordia SA", 40, 50),
            ("Fournisseur :", 300, 150),
            ("Atlas SARL", 300, 164),
        ],
    )

    assert fields["document.supplier.name"] == "Atlas SARL"
    assert result.fields["document.supplier.name"].method == "party_block"


def test_address_lines_are_joined_and_stop_at_a_label():
    fields, _ = run(
        "purchase_order",
        [
            ("Acheteur", 40, 160),
            ("Nordia SA", 40, 174),
            ("Zone industrielle, lot 12", 40, 188),
            ("90000 Tanger", 40, 202),
            ("Email : achats@example.test", 40, 216),
        ],
    )

    assert fields["document.buyer.address"] == "Zone industrielle, lot 12 90000 Tanger"


# --------------------------------------------------------------------------- table


def test_table_rows_until_totals_and_page_number():
    fields, result = run(
        "invoice",
        [
            *HEADER,
            *item(320, ref="A-1"),
            *item(338, ref="A-2", desc="Gomme", qty="3", total="7,50"),
            ("Total HT", 380, 370),
            ("32,50", 525, 370),
            ("Page 1/1", 520, 800),
        ],
    )

    assert result.line_count == 2
    assert fields["document.lines[1].reference"] == "A-2"
    assert fields["document.lines[1].description"] == "Gomme"
    assert fields["document.lines[1].quantity"] == "3"
    assert fields["document.totals.total_excl_tax"] == "32,50"


def test_text_after_a_gap_is_not_a_line():
    # A footer number in the amount column, far below the table: only the gap ends the table.
    _, result = run(
        "invoice", [*HEADER, *item(320), ("Réf. dossier", 380, 790), ("4711", 530, 790)]
    )

    assert result.line_count == 1


def test_page_number_right_after_the_last_line_is_not_a_line():
    _, result = run("invoice", [*HEADER, *item(320), ("Page 1/2", 512, 336)])

    assert result.line_count == 1


def test_tax_id_without_digits_is_not_taken():
    fields, _ = run("invoice", [("Atlas SARL", 40, 50), ("ICE : en cours", 40, 64)])

    assert fields["document.supplier.name"] == "Atlas SARL"
    assert "document.supplier.tax_id" not in fields


def test_wrapped_description_is_joined():
    fields, result = run(
        "invoice", [*HEADER, *item(320, desc="Classeur à levier"), ("75 mm dos large", 110, 333)]
    )

    assert result.line_count == 1
    assert fields["document.lines[0].description"] == "Classeur à levier 75 mm dos large"


def test_table_continues_on_the_next_page_after_a_repeated_header():
    _, result = run("invoice", [*HEADER, *item(320, ref="A-1")], [*HEADER, *item(320, ref="A-2")])

    assert result.line_count == 2
    assert result.fields["document.lines[1].reference"].page == 2


def test_grn_columns():
    fields, result = run(
        "goods_received_note",
        [
            ("Réf.", 40, 300),
            ("Désignation", 110, 300),
            ("Qté reçue", 378, 300),
            ("Unité", 435, 300),
            ("A-1", 40, 320),
            ("Stylo", 110, 320),
            ("50", 408, 320),
            ("boîte", 435, 320),
        ],
    )

    assert result.line_count == 1
    assert fields["document.lines[0].quantity_received"] == "50"
    assert fields["document.lines[0].unit"] == "boîte"


def test_no_table_header_gives_no_lines_and_a_note():
    _, result = run("invoice", [("Stylo bleu 10 2,50", 40, 300)])

    assert result.line_count == 0
    assert ("document.lines", "No table header row found.") in [
        (n.field_path, n.message) for n in result.notes
    ]


# --------------------------------------------------------------------------- totals


def test_several_vat_amounts_are_never_added_up():
    fields, result = run(
        "invoice",
        [("TVA 10 %", 380, 400), ("10,00", 525, 400), ("TVA 20 %", 380, 415), ("40,00", 525, 415)],
    )

    assert "document.totals.total_tax" not in fields
    assert any(
        n.field_path == "document.totals.total_tax" and "not added up" in n.message
        for n in result.notes
    )


def test_explicit_vat_total_is_used_among_rate_lines():
    fields, _ = run(
        "invoice",
        [
            ("TVA 10 %", 380, 400),
            ("10,00", 525, 400),
            ("TVA 20 %", 380, 415),
            ("40,00", 525, 415),
            ("Total TVA", 380, 430),
            ("50,00", 525, 430),
        ],
    )

    assert fields["document.totals.total_tax"] == "50,00"


def test_inline_total_and_absent_totals_stay_absent():
    fields, _ = run("invoice", [("Total TTC : 1 200,00", 380, 400)])

    assert fields["document.totals.total_incl_tax"] == "1 200,00"
    assert "document.totals.total_excl_tax" not in fields
    assert "document.totals.total_tax" not in fields


def test_grn_has_no_totals_and_no_buyer():
    fields, _ = run(
        "goods_received_note", [("Client : Nordia SA", 40, 160), ("Total TTC : 9,00", 380, 400)]
    )

    assert not any(p.startswith(("document.totals", "document.buyer")) for p in fields)


# --------------------------------------------------------------------------- general


def test_contract_and_unknown_have_no_fields():
    for kind in ("contract", "unknown"):
        _, result = run(kind, [("Facture N° : F-1", 40, 80)])
        assert result.fields == {} and result.line_count == 0


def test_ocr_confidence_and_method_factor():
    page = [("Facture N°", 330, 80, 12, 0.9), ("F-1", 440, 80, 12, 0.8)]
    found = extract_fields(content(page), typed("invoice")).fields["document.invoice_number"]

    assert (found.confidence, found.method) == (0.8, "label_right")


def test_every_found_path_belongs_to_the_contract():
    document = read_document((SAMPLES_DIR / "invoice_002.pdf").read_bytes())
    result = extract_fields(document, classify(document))

    assert set(result.fields) <= set(field_paths("invoice", result.line_count))


# --------------------------------------------------------------------------- measure


def test_field_accuracy_outcomes():
    truth = GroundTruth(
        document_id="T-1",
        file="t.pdf",
        document_type="invoice",
        text_source="native_text",
        page_count=1,
        bbox_tolerance=0,
        values=[
            TruthValue(path=p, value=None, raw_text=None, page=None, bbox=None)
            for p in field_paths("invoice", 0)
            if p not in ("document.invoice_number", "document.currency", "document.due_date")
        ]
        + [
            TruthValue(
                path="document.invoice_number",
                value="F-1",
                raw_text="F-1",
                page=1,
                bbox=(10, 10, 30, 20),
            ),
            TruthValue(
                path="document.currency", value="MAD", raw_text="MAD", page=1, bbox=(10, 30, 30, 40)
            ),
            TruthValue(
                path="document.due_date",
                value="2027-01-19",
                raw_text="19/01/2027",
                page=1,
                bbox=(10, 50, 70, 60),
            ),
        ],
    )

    def found(text, box):
        return FieldCandidate(
            raw_text=text,
            page=1,
            bbox=box,
            source="native_text",
            confidence=1.0,
            method="label_right",
        )

    extraction = FieldExtraction(
        document_type="invoice",
        fields={
            "document.invoice_number": found("F-1", (10, 10, 30, 20)),
            "document.currency": found("MAD", (200, 30, 220, 40)),
            "document.buyer.tax_id": found("123", (10, 70, 30, 80)),
            "document.lines[0].reference": found("A-1", (10, 90, 30, 100)),
        },
        line_count=1,
        notes=[],
    )
    result = field_accuracy(extraction, truth)
    outcomes = {item.path: item.outcome for item in result.outcomes}

    assert outcomes["document.invoice_number"] == "correct"
    assert outcomes["document.currency"] == "wrong_box"
    assert outcomes["document.due_date"] == "missed"
    assert outcomes["document.buyer.tax_id"] == "invented"
    assert outcomes["document.lines[0].reference"] == "invented"
    assert outcomes["document.supplier.name"] == "correct"  # absent and not found
