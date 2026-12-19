"""Native PDF reading with PyMuPDF: words, lines and boxes of every page, plus page kind.

Pages without a usable text layer are marked ``scanned`` (then read by ``ocr.py``) or
``blank``.
"""

import unicodedata
from collections.abc import Iterable

import pymupdf

from doc_service.app.extraction.errors import ExtractionError
from doc_service.app.extraction.models import DocumentContent, PageContent, PageKind, TextLine, Word

MAX_PAGES = 100
"""Larger files are refused: supplier documents are a few pages long."""

MIN_NATIVE_CHARS = 20
"""Below this many characters, a page with a large image is treated as scanned."""

MIN_SCAN_IMAGE_COVERAGE = 0.30
"""Share of the page an image must cover for a page without text to count as scanned."""

PDF_HEADER = b"%PDF-"
HEADER_SEARCH_BYTES = 1024
"""The PDF specification lets readers tolerate bytes before the header."""

TEXT_FLAGS = pymupdf.TEXTFLAGS_WORDS & ~pymupdf.TEXT_PRESERVE_LIGATURES
"""Default word flags, but ligatures are expanded (``ﬁ`` becomes ``fi``)."""

_SPACES = {" ": " ", " ": " ", " ": " "}
_INVISIBLE = {"­", "​", "‌", "‍", "⁠", "﻿"}


def read_pdf(data: bytes, *, max_pages: int = MAX_PAGES) -> DocumentContent:
    """Read every page of a PDF given as bytes.

    Raises ``ExtractionError`` for files that are not readable PDFs.
    """
    if HEADER_SEARCH_BYTES and PDF_HEADER not in data[:HEADER_SEARCH_BYTES]:
        raise ExtractionError("invalid_pdf", "The file is not a PDF document.")
    try:
        document = pymupdf.open(stream=data, filetype="pdf")
    except (pymupdf.FileDataError, pymupdf.EmptyFileError, RuntimeError, ValueError) as exc:
        raise ExtractionError("invalid_pdf", "The PDF file is damaged and cannot be read.") from exc

    with document:
        if document.needs_pass:
            raise ExtractionError("encrypted_pdf", "The PDF is password protected.")
        if document.page_count == 0:
            raise ExtractionError("empty_pdf", "The PDF has no pages.")
        if document.page_count > max_pages:
            raise ExtractionError(
                "too_many_pages",
                f"The PDF has {document.page_count} pages; the limit is {max_pages}.",
            )
        pages = []
        for page in document:
            try:
                pages.append(_read_page(page))
            except RuntimeError as exc:
                raise ExtractionError(
                    "invalid_pdf", f"Page {page.number + 1} is damaged and cannot be read."
                ) from exc
    return DocumentContent(pages=pages)


def clean_word(text: str) -> str:
    """Unicode NFC, non-breaking spaces as spaces, invisible and control characters removed."""
    text = unicodedata.normalize("NFC", text)
    kept = []
    for char in text:
        if char in _INVISIBLE or unicodedata.category(char) == "Cc":
            continue
        kept.append(_SPACES.get(char, char))
    return "".join(kept).strip()


def _read_page(page: pymupdf.Page) -> PageContent:
    width, height = page.rect.width, page.rect.height
    groups: dict[tuple[int, int], list[Word]] = {}
    for x0, y0, x1, y1, raw, block, line, _ in page.get_text("words", flags=TEXT_FLAGS, sort=True):
        text = clean_word(raw)
        if not text:
            continue
        bbox = _displayed_box(page, (x0, y0, x1, y1))
        groups.setdefault((block, line), []).append(Word(text=text, bbox=bbox))

    lines = [TextLine(words=words, bbox=_union(w.bbox for w in words)) for words in groups.values()]
    coverage = _image_coverage(page)
    return PageContent(
        number=page.number + 1,
        width=round(width, 2),
        height=round(height, 2),
        kind=_page_kind(lines, coverage),
        text_source="native_text",
        lines=lines,
        image_coverage=coverage,
    )


def _page_kind(lines: list[TextLine], image_coverage: float) -> PageKind:
    characters = sum(len(word.text) for line in lines for word in line.words)
    if characters >= MIN_NATIVE_CHARS:
        return "native"
    if image_coverage >= MIN_SCAN_IMAGE_COVERAGE:
        return "scanned"
    return "native" if lines else "blank"


def _displayed_box(page: pymupdf.Page, box) -> tuple[float, float, float, float]:
    """Box in displayed-page coordinates (rotation applied), clipped to the page, rounded."""
    rect = pymupdf.Rect(box)
    if page.rotation:
        rect = (rect * page.rotation_matrix).normalize()
    rect = rect & page.rect
    return (round(rect.x0, 2), round(rect.y0, 2), round(rect.x1, 2), round(rect.y1, 2))


def _union(boxes: Iterable[tuple[float, float, float, float]]) -> tuple[float, ...]:
    x0s, y0s, x1s, y1s = zip(*boxes, strict=True)
    return (min(x0s), min(y0s), max(x1s), max(y1s))


def _image_coverage(page: pymupdf.Page) -> float:
    """Approximate share of the page covered by images (overlaps are not deduplicated)."""
    page_area = page.rect.width * page.rect.height
    covered = 0.0
    for info in page.get_image_info():
        rect = pymupdf.Rect(info["bbox"])
        if page.rotation:
            rect = (rect * page.rotation_matrix).normalize()
        rect = rect & page.rect
        if not rect.is_empty:
            covered += rect.width * rect.height
    return round(min(covered / page_area, 1.0), 4)
