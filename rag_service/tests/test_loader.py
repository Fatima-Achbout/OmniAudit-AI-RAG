import re
import sys

import pytest

from rag_service.app.ingestion.loader import (
    Page,
    PyMuPDFSource,
    SampleSource,
    TextFileSource,
    load_manifest,
    load_pages,
    parse_marked_text,
    resolve_sample_path,
)

MARKER = re.compile(r"<<<PAGE \d+>>>")


def test_real_samples_ordered_one_based_and_match_marker_count(samples_dir):
    manifest = load_manifest(samples_dir)
    assert manifest
    for entry in manifest:
        pages = load_pages(SampleSource(samples_dir, entry["file"]), entry["contract_id"])
        raw = (samples_dir / entry["file"]).read_text(encoding="utf-8")
        assert len(pages) == len(MARKER.findall(raw)) >= 1
        assert [p.number for p in pages] == list(range(1, len(pages) + 1))
        assert all(isinstance(p, Page) and p.text.strip() for p in pages)


def test_tmp_file_three_pages(tmp_path):
    f = tmp_path / "c.txt"
    f.write_text(
        "<<<PAGE 1>>>\nAlpha\n<<<PAGE 2>>>\nBeta\n<<<PAGE 3>>>\nGamma\n", encoding="utf-8"
    )
    pages = TextFileSource(f).load("X")
    assert [p.number for p in pages] == [1, 2, 3]
    assert [p.text for p in pages] == ["Alpha", "Beta", "Gamma"]


def test_preamble_kept_on_first_page():
    pages = parse_marked_text("Title\n<<<PAGE 1>>>\nBody")
    assert pages[0].text == "Title\nBody"


def test_no_markers_raises(tmp_path):
    f = tmp_path / "plain.txt"
    f.write_text("no markers here", encoding="utf-8")
    with pytest.raises(ValueError):
        TextFileSource(f).load("X")
    with pytest.raises(ValueError):
        parse_marked_text("")


@pytest.mark.parametrize("bad", ["../x.txt", "sub/x.txt", "missing_file.txt", "x.pdf"])
def test_resolve_rejects(samples_dir, bad):
    with pytest.raises(ValueError):
        resolve_sample_path(samples_dir, bad)


def test_resolve_rejects_absolute(samples_dir):
    with pytest.raises(ValueError):
        resolve_sample_path(samples_dir, str((samples_dir / "contract_fr_001.txt").resolve()))


def test_resolve_accepts_known(samples_dir):
    p = resolve_sample_path(samples_dir, "contract_fr_001.txt")
    assert p.name == "contract_fr_001.txt" and p.is_file()


def test_pymupdf_absent_is_clear_error(monkeypatch):
    monkeypatch.setitem(sys.modules, "fitz", None)
    src = PyMuPDFSource(pdf_bytes=b"%PDF-1.4")
    with pytest.raises((ImportError, RuntimeError)):
        src.load("X")


def test_pymupdf_requires_input():
    with pytest.raises(ValueError):
        PyMuPDFSource()


def test_pymupdf_roundtrip_bytes_and_path(tmp_path):
    fitz = pytest.importorskip("fitz")
    doc = fitz.open()
    for label in ("first page", "second page"):
        doc.new_page().insert_text((72, 72), label)
    data = doc.tobytes()
    doc.close()
    for src in (PyMuPDFSource(pdf_bytes=data), PyMuPDFSource(pdf_path=_write(tmp_path, data))):
        pages = src.load("X")
        assert [p.number for p in pages] == [1, 2]
        assert "first page" in pages[0].text and "second page" in pages[1].text


def _write(tmp_path, data):
    p = tmp_path / "t.pdf"
    p.write_bytes(data)
    return p
