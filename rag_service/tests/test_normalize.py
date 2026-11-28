import re
from pathlib import Path

import pytest

from rag_service.app.ingestion.loader import Page, TextFileSource
from rag_service.app.ingestion.normalize import (
    fix_hyphenation,
    normalize_bullets,
    normalize_page,
    normalize_pages,
    normalize_whitespace,
    strip_repeated_headers_footers,
    unicode_cleanup,
)

SAMPLES = Path(__file__).resolve().parents[1] / "data" / "samples"


@pytest.fixture
def fr_pages():
    return TextFileSource(SAMPLES / "contract_fr_001.txt").load("CTR-FR-001")


def test_hyphenation_joined():
    assert fix_hyphenation("le paie-\nment est dû") == "le paiement est dû"


def test_real_hyphenated_word_preserved():
    text = "quarante-cinq jours\nnet"
    assert fix_hyphenation(text) == text


def test_hyphenation_requires_letters_on_both_sides():
    assert fix_hyphenation("code 12-\n34") == "code 12-\n34"
    assert fix_hyphenation("a\n- b") == "a\n- b"


def test_whitespace_collapse_keeps_newlines():
    out = normalize_whitespace("a  \t b  \nc\t\n\n\n\n\nd \n")
    assert out == "a b\nc\n\nd"


def test_ligature_and_nbsp_cleanup():
    out = unicode_cleanup("ﬁn\u00a0du\u202fmois so\u00adft")
    assert out == "fin du mois soft"


@pytest.mark.parametrize("ch", ["•", "◦", "▪", "‣", "●", "–", "—", "*", "-"])
def test_bullets_converted(ch):
    assert normalize_bullets(f"{ch} Livraison sous 21 jours") == "- Livraison sous 21 jours"


def test_bullet_without_space_symbol_and_non_bullet_dash():
    assert normalize_bullets("•texte") == "- texte"
    assert normalize_bullets("-5 % de remise") == "-5 % de remise"


def test_headers_footers_removed_body_kept():
    bodies = [
        ["alpha livraison", "bravo paiement", "charlie remise"],
        ["delta transport", "echo taxes", "foxtrot quantité"],
        ["golf pénalités", "hotel résiliation", "india responsabilité"],
    ]
    pages = [
        Page(n, "\n".join(["ACME Contract", *body, f"Page {n} / 3"]))
        for n, body in zip((1, 2, 3), bodies)
    ]
    out = strip_repeated_headers_footers(pages)
    for page, body in zip(out, bodies):
        assert "ACME Contract" not in page.text
        assert "Page" not in page.text
        for line in body:
            assert line in page.text


def test_headings_never_stripped():
    pages = [Page(n, f"Article 1 - Objet\nunique {n}\nx{n}\ny{n}\nz{n}") for n in (1, 2, 3)]
    out = strip_repeated_headers_footers(pages)
    assert all("Article 1 - Objet" in p.text for p in out)


def test_single_page_untouched():
    out = strip_repeated_headers_footers([Page(1, "Header\nbody\nPage 1")])
    assert out[0].text == "Header\nbody\nPage 1"


def test_inputs_not_mutated():
    pages = [Page(1, "ﬁn  du\u00a0mois\n• item\nPage 1"), Page(2, "paie-\nment\nPage 2")]
    snapshot = [(p.number, p.text) for p in pages]
    out = normalize_pages(pages)
    assert [(p.number, p.text) for p in pages] == snapshot
    assert all(o is not p for o, p in zip(out, pages))


def test_idempotent_on_real_contract(fr_pages):
    once = normalize_pages(fr_pages)
    twice = normalize_pages(once)
    assert [(p.number, p.text) for p in once] == [(p.number, p.text) for p in twice]
    assert [normalize_page(p).text for p in once] == [p.text for p in once]


def test_real_contract_header_footer_removed(fr_pages):
    out = normalize_pages(fr_pages)
    joined = "\n".join(p.text for p in out)
    assert "Contrat-cadre d'approvisionnement CTR-FR-001" not in joined
    assert not re.search(r"^Page \d+ sur 4$", joined, re.MULTILINE)
    assert [p.number for p in out] == [1, 2, 3, 4]


def test_clause_numbers_and_articles_survive(fr_pages):
    original = "\n".join(p.text for p in fr_pages)
    normalized = "\n".join(p.text for p in normalize_pages(fr_pages))
    sub = set(re.findall(r"\d+\.\d+", original))
    arts = set(re.findall(r"Article \d+", original))
    assert sub and arts
    assert sub <= set(re.findall(r"\d+\.\d+", normalized))
    assert arts <= set(re.findall(r"Article \d+", normalized))



def test_idempotent_with_deep_header_and_footer():
    header = ["H1 société", "H2 contrat", "H3 version", "H4 confidentiel"]
    words = ["alpha", "bravo", "charlie", "delta", "echo"]
    pages = [
        Page(
            n,
            "\n".join(
                [*header, *[f"corps {w}{n * 'x'} unique" for w in words], f"Page {n} / 3"]
            ),
        )
        for n in (1, 2, 3)
    ]
    once = normalize_pages(pages)
    twice = normalize_pages(once)
    assert [(p.number, p.text) for p in once] == [(p.number, p.text) for p in twice]
    for n, page in zip((1, 2, 3), once):
        for line in header:
            assert line not in page.text
        assert "Page" not in page.text
        for w in words:
            assert f"corps {w}{n * 'x'} unique" in page.text


def test_soft_hyphen_line_break_joins_word():
    assert normalize_page(Page(1, "paie\u00ad\nment")).text == "paiement"


def _snap(pages):
    return [(p.number, p.text) for p in pages]


def test_deep_header_idempotent_all_removed():
    header = [f"En-tête ligne {k}" for k in range(1, 5)]
    pages = [
        Page(n, "\n".join([*header, f"corps A{n}", f"corps B{n}", f"corps C{n}", f"Page {n} / 3"]))
        for n in (1, 2, 3)
    ]
    once = normalize_pages(pages)
    for n, page in zip((1, 2, 3), once):
        assert page.text == f"corps A{n}\ncorps B{n}\ncorps C{n}"
    assert _snap(normalize_pages(once)) == _snap(once)


@pytest.mark.parametrize("identical", [False, True])
def test_price_grid_rows_survive(identical):
    pages = []
    for n, art in zip((1, 2, 3), (4, 5, 6)):
        rows = [
            f"Ref {100 + r} : {'10' if identical else n * 10 + r},50 EUR HT"
            for r in range(1, 9)
        ]
        pages.append(Page(n, "\n".join([f"Article {art} - Prix", *rows, f"Fin du lot {n}"])))
    out = normalize_pages(pages)
    for src, dst in zip(pages, out):
        assert dst.text == src.text


def test_short_pages_keep_payment_line():
    pages = [
        Page(n, f"Le paiement est dû sous {d} jours.\nPage {n} / 3")
        for n, d in zip((1, 2, 3), (30, 45, 60))
    ]
    out = normalize_pages(pages)
    assert [p.text for p in out] == [
        f"Le paiement est dû sous {d} jours." for d in (30, 45, 60)
    ]


def test_running_header_with_digits_removed():
    pages = [Page(n, f"Réf CTR-FR-001\ncorps unique {n}\nautre {n}") for n in (1, 2, 3)]
    out = normalize_pages(pages)
    assert [p.text for p in out] == [f"corps unique {n}\nautre {n}" for n in (1, 2, 3)]


def test_soft_hyphen_in_normalize_pages():
    assert normalize_page(Page(1, "paie\u00ad\nment")).text == "paiement"


@pytest.mark.parametrize(
    "name,footer",
    [("contract_fr_001.txt", r"^Page \d+ sur 4$"), ("contract_en_001.txt", r"^Page \d+ of 4$")],
)
def test_real_contracts_lose_only_header_and_footer(samples_dir, name, footer):
    pages = TextFileSource(samples_dir / name).load("x")
    out = normalize_pages(pages)
    for src, dst in zip(pages, out):
        src_lines = [l.strip() for l in src.text.split("\n") if l.strip()]
        dst_lines = [l.strip() for l in dst.text.split("\n") if l.strip()]
        removed = [l for l in src_lines if l not in dst_lines]
        assert len(removed) == 2
        assert re.match(footer, removed[1])
        assert "CTR-" in removed[0]
        assert len(dst_lines) == len(src_lines) - 2
