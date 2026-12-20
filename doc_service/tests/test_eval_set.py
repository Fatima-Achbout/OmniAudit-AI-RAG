"""The evaluation sets must be exact and reproducible: they measure the pipeline (see
docs/evaluation.md). These tests check the sets themselves; they never run the extraction on
them."""

import re
from decimal import Decimal

import pymupdf
import pytest

from doc_service.app.classification import rules as classification_rules
from doc_service.app.classification.rules import normalise
from doc_service.app.evaluation.ground_truth import GroundTruth
from doc_service.app.fields import labels as field_labels
from doc_service.app.fields.models import field_paths
from doc_service.tools.make_eval_set import (
    _BASE_BY_LANG,
    _BASE_POOLS,
    BUYER_HEADINGS,
    BUYERS,
    CATALOGUE,
    COLUMN_HEADERS,
    HEADER_LABELS,
    PO_BUYER_HEADINGS,
    SET_1,
    SET_2,
    SET_3,
    SET_4,
    SET_5,
    SET_6,
    SETS,
    SUPPLIER_HEADINGS,
    SUPPLIERS,
    TAX_LABELS,
    TITLES,
    TOTAL_LABELS,
    EvalSpec,
    build_docs,
    build_eval_set,
)
from doc_service.tools.make_samples import PAGE_H, PAGE_W, truth_json

CENT = Decimal("0.01")
_VAT_RATE_ROW = re.compile(r"(TVA|VAT) \d+ % ")
"""A VAT row of one rate in the totals: "TVA 20 % 1 234,00"."""


def _names(spec: EvalSpec) -> list[str]:
    return sorted(p.name.removesuffix(".truth.json") for p in spec.directory.glob("*.truth.json"))


ALL = [(spec.name, name) for spec in SETS.values() for name in _names(spec)]
NATIVE = [item for item in ALL if not item[1].endswith("_scan")]
SCANS = [item for item in ALL if item[1].endswith("_scan")]
PRICED = [item for item in ALL if "goods_received_note" not in item[1]]


@pytest.fixture(scope="module")
def built():
    return {spec.name: {item.name: item for item in build_eval_set(spec)} for spec in SETS.values()}


def truth(set_name: str, name: str) -> GroundTruth:
    path = SETS[set_name].directory / f"{name}.truth.json"
    return GroundTruth.model_validate_json(path.read_text(encoding="utf-8"))


def pdf(set_name: str, name: str) -> pymupdf.Document:
    return pymupdf.open(SETS[set_name].directory / f"{name}.pdf")


@pytest.mark.parametrize("spec", SETS.values(), ids=SETS)
def test_folder_holds_exactly_the_generated_documents(spec, built):
    files = {path.name for path in spec.directory.iterdir()}
    names = built[spec.name]
    assert files == {f"{n}.pdf" for n in names} | {f"{n}.truth.json" for n in names}
    native = [n for n in names if not n.endswith("_scan")]
    assert (len(native), len(names) - len(native)) == (30, 8)


@pytest.mark.parametrize(("set_name", "name"), ALL)
def test_committed_truth_is_what_the_generator_produces(set_name, name, built):
    committed = (SETS[set_name].directory / f"{name}.truth.json").read_text(encoding="utf-8")
    assert committed == truth_json(built[set_name][name].truth), (
        "Run: python -m doc_service.tools.make_eval_set"
    )


@pytest.mark.parametrize(("set_name", "name"), NATIVE)
def test_committed_native_pdf_text_is_what_the_generator_produces(set_name, name, built):
    fresh = pymupdf.open(stream=built[set_name][name].pdf, filetype="pdf")
    assert [p.get_text() for p in pdf(set_name, name)] == [p.get_text() for p in fresh]


@pytest.mark.parametrize(("set_name", "name"), ALL)
def test_truth_lists_every_field_once(set_name, name):
    expected = truth(set_name, name)
    lines = {i.path.split("]")[0] for i in expected.values if i.path.startswith("document.lines[")}
    paths = field_paths(expected.document_type, len(lines))
    assert [item.path for item in expected.values] == paths
    with pdf(set_name, name) as document:
        assert document.page_count == expected.page_count


@pytest.mark.parametrize(("set_name", "name"), NATIVE)
def test_native_values_are_printed_exactly_inside_their_box(set_name, name):
    expected = truth(set_name, name)
    document = pdf(set_name, name)
    for item in expected.values:
        if item.value is None:
            continue
        words = document[item.page - 1].get_text("words")
        inside = sorted(
            (w for w in words if _centre_inside(w[:4], item.bbox)), key=lambda w: w[5:8]
        )
        assert " ".join(w[4] for w in inside) == item.raw_text, item.path


@pytest.mark.parametrize(("set_name", "name"), NATIVE)
def test_all_text_is_inside_the_page(set_name, name):
    for page in pdf(set_name, name):
        for x0, y0, x1, y1, *_ in page.get_text("words"):
            assert 0 <= x0 and x1 <= PAGE_W and 0 <= y0 and y1 <= PAGE_H


@pytest.mark.parametrize(("set_name", "name"), SCANS)
def test_scans_have_no_text_layer(set_name, name):
    for page in pdf(set_name, name):
        assert page.get_text().strip() == ""
        assert len(page.get_images()) == 1


@pytest.mark.parametrize(("set_name", "name"), PRICED)
def test_priced_documents_are_arithmetically_exact(set_name, name):
    values = truth(set_name, name).value_map()

    def amount(path):
        value = values[f"document.{path}"].value
        return None if value is None else Decimal(value)

    index, subtotal = 0, Decimal(0)
    while f"document.lines[{index}].line_total_excl_tax" in values:
        quantity, price, total = (
            amount(f"lines[{index}].{key}")
            for key in ("quantity", "unit_price", "line_total_excl_tax")
        )
        assert (quantity * price).quantize(CENT) == total
        subtotal += total
        index += 1
    assert amount("totals.total_excl_tax") == subtotal
    tax = amount("totals.total_tax")
    if tax is not None:
        assert subtotal + tax == amount("totals.total_incl_tax")


@pytest.mark.parametrize(("set_name", "name"), [i for i in PRICED if not i[1].endswith("_scan")])
def test_vat_total_is_absent_only_when_no_single_vat_amount_is_printed(set_name, name):
    """A single "TVA 20 %" row is the VAT total; only several rate rows without a total row
    leave it absent (set 1 had two truth files wrong on this; see docs/evaluation.md)."""
    if truth(set_name, name).value_map()["document.totals.total_tax"].value is not None:
        return
    rows = {
        " ".join(w[4] for w in words)
        for page in pdf(set_name, name)
        for words in _rows(page.get_text("words"))
    }
    assert sum(bool(_VAT_RATE_ROW.match(row)) for row in rows) >= 2


@pytest.mark.parametrize("spec", SETS.values(), ids=SETS)
def test_the_set_covers_the_announced_variations(spec):
    truths = [truth(spec.name, name) for name in _names(spec)]
    assert {t.document_type for t in truths} == {
        "invoice",
        "purchase_order",
        "goods_received_note",
    }
    assert max(t.page_count for t in truths) >= 3  # table over pages, blank last page
    absent = {i.path for t in truths for i in t.values if i.value is None}
    assert {"document.due_date", "document.buyer.tax_id", "document.totals.total_tax"} <= absent
    printed = [i.raw_text for t in truths for i in t.values if i.raw_text]
    assert any("décembre" in text or "octobre" in text or "novembre" in text for text in printed)
    assert any("," in text and "." in text for text in printed)  # 1.890,00 or 6,190.00


def test_set_1_never_draws_the_new_variants():
    docs = build_docs(SET_1)
    styles = [doc.style for doc in docs]
    assert not any(s.line_numbers or s.currency_after_totals for s in styles)
    assert not any(s.registry_after_tax_id or s.dates == "short_month" for s in styles)
    assert [label for doc in docs for label in _new_labels(doc)] == []
    assert {doc.supplier[0] for doc in docs} <= {name for name, _ in SUPPLIERS}
    assert {doc.buyer[0] for doc in docs} <= {name for name, _ in BUYERS}


@pytest.mark.parametrize(
    "spec", [SET_2, SET_3, SET_4, SET_5, SET_6], ids=["eval2", "eval3", "eval4", "eval5", "eval6"]
)
def test_later_sets_draw_each_kind_of_new_variant(spec):
    docs = build_docs(spec)
    styles = [doc.style for doc in docs]
    assert any(s.line_numbers for s in styles)
    assert any(s.currency_after_totals and s.currency_print for s in styles)
    assert any(s.registry_after_tax_id for s in styles)
    assert any(s.dates == "short_month" for s in styles)
    assert any(doc.supplier not in SUPPLIERS or doc.buyer not in BUYERS for doc in docs)
    new = [label for doc in docs for label in _new_labels(doc)]
    assert len(new) >= 40, len(new)
    assert sum(bool(_new_labels(doc)) for doc in docs) >= 20


@pytest.mark.parametrize(
    ("spec", "before"),
    [
        (SET_3, [SET_2]),
        (SET_4, [SET_2, SET_3]),
        (SET_5, [SET_2, SET_3, SET_4]),
        (SET_6, [SET_2, SET_3, SET_4, SET_5]),
    ],
    ids=["eval3", "eval4", "eval5", "eval6"],
)
def test_set_variants_are_new_to_the_earlier_sets(spec, before):
    """Sets 3 to 6 measure wording that no earlier set had: every one of their variants is
    absent from the base pools and from the variants of the sets before them."""
    earlier_variants = [b.variants for b in before]
    earlier = {
        normalise(s)
        for s in _strings([_BASE_POOLS, _BASE_BY_LANG] + [v.labels for v in earlier_variants])
    }
    new = spec.variants
    assert [s for s in _strings(new.labels) if normalise(s) in earlier] == []
    old_items = {item[0] for item in CATALOGUE + [i for v in earlier_variants for i in v.catalogue]}
    assert not {item[0] for item in new.catalogue} & old_items
    old_parties = {name for name, _ in SUPPLIERS + BUYERS}
    for v in earlier_variants:
        old_parties |= {name for name, _ in v.suppliers + v.buyers}
    assert not {name for name, _ in new.suppliers + new.buyers} & old_parties
    for v in earlier_variants:
        assert not set(new.numbers.values()) & set(v.numbers.values())
        assert not set(_strings(new.line_number_headers)) & set(_strings(v.line_number_headers))
        assert not set(new.registry_text.values()) & set(v.registry_text.values())


@pytest.mark.parametrize(
    "spec", [SET_3, SET_4, SET_5, SET_6], ids=["eval3", "eval4", "eval5", "eval6"]
)
def test_frozen_set_wording_is_unknown_to_the_rules(spec):
    """Préserver le vocabulaire inédit des jeux 3 à 6, sauf l’exception documentée."""
    known = {
        normalise(s)
        for module in (field_labels, classification_rules)
        for name in dir(module)
        if name.isupper()
        for s in _strings(getattr(module, name))
    }
    # Depuis 580aab7, seule cette étiquette du jeu 3 est admise dans les règles.
    # Toute autre intersection, y compris dans les autres jeux, doit faire échouer le test.
    if spec is SET_3:
        known.remove("invoice id")
    assert [s for s in _strings(spec.variants.labels) if normalise(s) in known] == []


SET_6_KNOWN_BEFORE = {
    "identifiant commun": "start of the tax label 'identifiant commun de l entreprise', in the "
    "dictionaries before set 6 was written; the shorter label is still not matched",
}


def test_set_6_wording_appears_nowhere_in_the_rules():
    """Leak guard on the code itself, comments and docstrings included: no label, heading or
    title of set 6 of two words or more is written anywhere under ``app/``."""
    from pathlib import Path

    app = Path(__file__).resolve().parents[1] / "app"
    code = " ".join(normalise(p.read_text(encoding="utf-8")) for p in app.rglob("*.py"))
    code = f" {' '.join(code.split())} "
    wording = {normalise(s) for s in _strings(SET_6.variants.labels)}
    found = sorted(
        w
        for w in wording
        if len(w.split()) >= 2 and f" {w} " in code and w not in SET_6_KNOWN_BEFORE
    )
    assert found == []


def _strings(value) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        value = list(value.values())
    if isinstance(value, (list, tuple, set, frozenset)):
        return [s for item in value for s in _strings(item)]
    return []


def _new_labels(doc) -> list[str]:
    """Labels of a document absent from the set-1 pool of their own key."""
    style, lang = doc.style, doc.style.lang
    drawn = [(TITLES[(doc.kind, lang)], style.title), (TAX_LABELS[lang], style.tax_label)]
    drawn += [(HEADER_LABELS[(name, lang)], label) for name, label in style.labels.items()]
    drawn += [(COLUMN_HEADERS[(key, lang)], title) for key, title in style.columns]
    drawn += [(TOTAL_LABELS[(name, lang)], label) for name, label in style.totals.items()]
    headings = BUYER_HEADINGS[lang] + PO_BUYER_HEADINGS[lang]
    if style.supplier_heading:
        drawn.append((SUPPLIER_HEADINGS[lang], style.supplier_heading))
    if style.buyer_heading:
        drawn.append((headings, style.buyer_heading))
    return [label for pool, label in drawn if label not in pool]


def _rows(words, tolerance=2.0):
    rows: list[list] = []
    for word in sorted(words, key=lambda w: (round(w[3]), w[0])):
        if rows and abs(rows[-1][0][3] - word[3]) <= tolerance:
            rows[-1].append(word)
        else:
            rows.append([word])
    return [sorted(row, key=lambda w: w[0]) for row in rows]


def _centre_inside(word, bbox, tolerance=0.5):
    cx, cy = (word[0] + word[2]) / 2, (word[1] + word[3]) / 2
    return (
        bbox[0] - tolerance <= cx <= bbox[2] + tolerance
        and bbox[1] - tolerance <= cy <= bbox[3] + tolerance
    )
