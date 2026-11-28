import json
from collections import Counter

import pytest

from rag_service.app import text_utils
from rag_service.app.ingestion import loader
from rag_service.app.ingestion.clauses import (
    Clause,
    ParsedDocument,
    clauses_to_dicts,
    main,
    parse_clauses,
)
from rag_service.app.ingestion.loader import Page
from rag_service.app.ingestion.normalize import normalize_pages

KEYWORDS = {"article", "clause", "section"}


def _load(samples_dir, name):
    pages = loader.TextFileSource(samples_dir / name).load(name)
    return normalize_pages(pages)


def _by_number(parsed):
    return {c.clause_number: c for c in parsed.clauses}


@pytest.fixture
def fr(samples_dir):
    pages = _load(samples_dir, "contract_fr_001.txt")
    return pages, parse_clauses(pages)


@pytest.fixture
def en(samples_dir):
    pages = _load(samples_dir, "contract_en_001.txt")
    return pages, parse_clauses(pages)


EXPECTED = [str(i) for i in range(1, 12)] + [
    "2.1", "2.2", "3.1", "3.2", "4.1", "4.2", "5.1", "5.2", "6.1", "6.2", "8.1", "8.2",
]


@pytest.mark.parametrize("fixture_name", ["fr", "en"])
def test_expected_clause_numbers(request, fixture_name):
    _, parsed = request.getfixturevalue(fixture_name)
    assert parsed.structure_detected is True
    numbers = [c.clause_number for c in parsed.clauses]
    assert numbers[0] == "preamble"
    assert sorted(numbers[1:]) == sorted(EXPECTED)
    assert len(numbers) == len(set(numbers))


def test_preamble(fr):
    _, parsed = fr
    pre = parsed.clauses[0]
    assert (pre.clause_number, pre.title, pre.parent_clause) == ("preamble", None, None)
    assert "Atlas Composants" in pre.text
    assert pre.page_start == 1


def test_hierarchy_and_titles(fr, en):
    for _, parsed in (fr, en):
        by = _by_number(parsed)
        assert by["5.1"].parent_clause == "5"
        assert by["5"].parent_clause is None
        assert by["8.2"].parent_clause == "8"
    assert _by_number(fr[1])["5.1"].title == "Délai de paiement"
    assert _by_number(fr[1])["1"].title == "Objet du contrat"
    assert _by_number(en[1])["9"].title == "Quantity Tolerance"


def test_pages(fr, en):
    by = _by_number(fr[1])
    assert by["4.2"].page_start == 2 and by["4.2"].page_end == 2
    assert by["5.1"].page_start == 2
    assert by["7"].page_start == 3
    assert by["7"].page_end > by["7"].page_start
    assert by["8.1"].page_start == 4
    assert _by_number(en[1])["8.1"].page_start == 4


def test_unit_lines_are_not_headings(fr):
    _, parsed = fr
    by = _by_number(parsed)
    assert "45 jours fin de mois" in by["5.2"].text
    assert not any("jours fin de mois" in (c.title or "") for c in parsed.clauses)

    pages = [Page(1, "Article 1 - Prix\n5.1 Prix\n10 % du montant\n10 Jours restants\nTexte")]
    parsed = parse_clauses(pages)
    assert [c.clause_number for c in parsed.clauses] == ["1"]
    assert "10 % du montant" in parsed.clauses[0].text
    assert "5.1 Prix" in parsed.clauses[0].text


def test_percent_line_is_body_text():
    pages = [Page(1, "Article 5 - Remise\n10 % du montant total.\nFin")]
    parsed = parse_clauses(pages)
    assert [c.clause_number for c in parsed.clauses] == ["5"]
    assert "10 % du montant total." in parsed.clauses[0].text


def test_keyword_variants():
    text = "\n".join(
        [
            "ARTICLE 1",
            "a",
            "Article 2 : Livraison",
            "b",
            "Clause 2.1",
            "c",
            "Section 3 – Divers",
            "d",
        ]
    )
    parsed = parse_clauses([Page(1, text)])
    by = _by_number(parsed)
    assert list(by) == ["1", "2", "2.1", "3"]
    assert by["1"].title is None
    assert by["2"].title == "Livraison"
    assert by["3"].title == "Divers"
    assert by["2.1"].parent_clause == "2"


def test_bare_heading_consistency_and_accents():
    text = "1 Objet\nx\n1.1 Détail\ny\n2) Éléments\nz\n7 Faux départ\nw\n2.1 Suite\nv"
    parsed = parse_clauses([Page(1, text)])
    numbers = [c.clause_number for c in parsed.clauses]
    assert numbers == ["1", "1.1", "2", "2.1"]
    assert "7 Faux départ" in _by_number(parsed)["2"].text


def test_bare_heading_limits():
    deep = "1 A\n1.1 B\n1.1.1 C\n1.1.1.1 D\n1.1.1.1.1 E"
    numbers = [c.clause_number for c in parse_clauses([Page(1, deep)]).clauses]
    assert numbers == ["1", "1.1", "1.1.1", "1.1.1.1"]
    big = parse_clauses([Page(1, "99 Total\n100 Autre")])
    assert [c.clause_number for c in big.clauses] == []  # 99 is not consistent with start
    unit = parse_clauses([Page(1, "Article 1\n2 EUR par unité\n2 Jours")])
    assert [c.clause_number for c in unit.clauses] == ["1"]


def test_headingless_pages():
    parsed = parse_clauses([Page(1, "Du texte libre.\nEncore du texte."), Page(2, "Suite.")])
    assert parsed == ParsedDocument(clauses=[], structure_detected=False)
    assert parse_clauses([]).structure_detected is False


@pytest.mark.parametrize("name", ["contract_fr_001.txt", "contract_en_001.txt"])
def test_no_lost_text(samples_dir, name):
    pages = _load(samples_dir, name)
    parsed = parse_clauses(pages)

    source = Counter()
    for p in pages:
        source.update(text_utils.tokenize(p.text))

    rebuilt = Counter()
    for c in parsed.clauses:
        if c.clause_number != "preamble":
            rebuilt.update(text_utils.tokenize(c.clause_number))
        if c.title:
            rebuilt.update(text_utils.tokenize(c.title))
        rebuilt.update(text_utils.tokenize(c.text))

    for kw in KEYWORDS:
        source.pop(kw, None)
        rebuilt.pop(kw, None)
    missing = {t: n - rebuilt[t] for t, n in source.items() if rebuilt[t] < n}
    assert missing == {}


def test_other_samples_parse(samples_dir):
    for name in ("contract_injection_001.txt", "contract_noanswer_001.txt"):
        parsed = parse_clauses(_load(samples_dir, name))
        assert parsed.structure_detected is True


def test_clauses_to_dicts(fr):
    _, parsed = fr
    dicts = clauses_to_dicts(parsed)
    assert len(dicts) == len(parsed.clauses)
    assert set(dicts[0]) == {
        "clause_number", "title", "text", "page_start", "page_end", "parent_clause",
    }
    assert isinstance(parsed.clauses[0], Clause)


def test_main_writes_json(tmp_path):
    out = tmp_path / "c.json"
    assert main(["contract_fr_001.txt", "--output", str(out)]) == 0
    data = json.loads(out.read_text(encoding="utf-8"))
    assert isinstance(data, list) and data
    assert all({"clause_number", "page_start", "page_end"} <= set(i) for i in data)


def test_main_stdout(capsys):
    assert main(["contract_en_001.txt"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data[0]["clause_number"] == "preamble"


def test_main_invalid_name(capsys):
    assert main(["../x.txt"]) == 2
    assert "error" in capsys.readouterr().err
    assert main(["missing_file.txt"]) == 2
    assert main([]) == 2
