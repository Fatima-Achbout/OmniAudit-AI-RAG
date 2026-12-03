"""Build a ``DocumentContent`` from plain text, to evaluate stages that follow the reading layer.

Used for rag_service's synthetic contracts (``<<<PAGE n>>>`` separators) and for tests. Boxes
are synthetic: every line is 12 pt high, 14 pt apart, words 6 pt per character. There is no
font size information, so a title is not taller than the other lines.
"""

import re

from doc_service.app.extraction.models import DocumentContent, PageContent, TextLine, Word

PAGE_WIDTH = 595.0
MIN_PAGE_HEIGHT = 842.0
LEFT, TOP, LINE_HEIGHT, LINE_STEP, CHAR_WIDTH, SPACE = 40.0, 40.0, 12.0, 14.0, 6.0, 3.0

_PAGE_SEPARATOR = re.compile(r"<<<PAGE \d+>>>\n?")


def make_page(
    lines: list[tuple[str, float, float]], *, number: int = 1, height: float = MIN_PAGE_HEIGHT
) -> PageContent:
    """A native page from lines given as (text, top, line height)."""
    built = []
    for text, top, size in lines:
        words, x = [], LEFT
        for token in text.split():
            words.append(Word(text=token, bbox=(x, top, x + CHAR_WIDTH * len(token), top + size)))
            x += CHAR_WIDTH * len(token) + SPACE
        if words:
            built.append(TextLine(words=words, bbox=(LEFT, top, x - SPACE, top + size)))
    return PageContent(
        number=number,
        width=PAGE_WIDTH,
        height=height,
        kind="native" if built else "blank",
        text_source="native_text",
        lines=built,
        image_coverage=0.0,
    )


def content_from_tagged_text(text: str) -> DocumentContent:
    """Pages separated by ``<<<PAGE n>>>`` lines (rag_service sample format)."""
    bodies = _PAGE_SEPARATOR.split(text)[1:]
    if not bodies:
        raise ValueError("no '<<<PAGE n>>>' separator found")
    pages = []
    for number, body in enumerate(bodies, start=1):
        rows = [line for line in body.splitlines() if line.split()]
        lines = [(line, TOP + LINE_STEP * i, LINE_HEIGHT) for i, line in enumerate(rows)]
        height = max(MIN_PAGE_HEIGHT, 2 * TOP + LINE_STEP * len(rows))
        pages.append(make_page(lines, number=number, height=height))
    return DocumentContent(pages=pages)
