"""Text normalization for contract pages (stdlib only, no lost text).

Every function returns new values and never mutates its input.
"""

import re
import unicodedata
from typing import Dict, List

from rag_service.app.ingestion.loader import Page

HEADER_FOOTER_WINDOW = 3

_LETTER = r"[^\W\d_]"
_HYPHEN_BREAK_RE = re.compile(rf"(?<={_LETTER})-[ \t]*\n[ \t]*(?={_LETTER})")
_SOFT_HYPHEN_BREAK_RE = re.compile(rf"(?<={_LETTER})\u00ad[ \t]*\n[ \t]*(?={_LETTER})")
_INLINE_SPACE_RE = re.compile(r"[ \t\f\v]+")
_MANY_NEWLINES_RE = re.compile(r"\n{3,}")
_HEADING_RE = re.compile(r"^(?:(?:Article|Clause)\b|\d+(?:\.\d+)*\s)")
_DIGITS_RE = re.compile(r"\d+")
_PAGE_MARKER_MAX_LEN = 60
_PAGE_MARKER_RE = re.compile(
    r"^\W*(page|p\.)?\s*\d+(\s*(/|of|sur|de)\s*\d+)?\W*$", re.IGNORECASE
)
_SYMBOL_BULLET_RE = re.compile(r"^([ \t]*)[•◦▪‣●][ \t]*(?=\S)", re.MULTILINE)
_DASH_BULLET_RE = re.compile(r"^([ \t]*)[–—*-][ \t]+(?=\S)", re.MULTILINE)


def unicode_cleanup(text: str) -> str:
    """NFKC (ligatures -> letters), NBSP/narrow NBSP -> space, drop soft hyphens."""
    text = _SOFT_HYPHEN_BREAK_RE.sub("", text)
    text = text.replace("\u00ad", "")
    text = text.replace("\u00a0", " ").replace("\u202f", " ")
    text = unicodedata.normalize("NFKC", text)
    return text.replace("\u00ad", "")


def fix_hyphenation(text: str) -> str:
    """Join words split by a line-end hyphen when both sides are letters."""
    return _HYPHEN_BREAK_RE.sub("", text)


def normalize_whitespace(text: str) -> str:
    """Collapse spaces/tabs, trim line edges, keep at most one blank line."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = [_INLINE_SPACE_RE.sub(" ", line).strip() for line in text.split("\n")]
    joined = "\n".join(lines)
    return _MANY_NEWLINES_RE.sub("\n\n", joined).strip("\n")


def normalize_bullets(text: str) -> str:
    """Rewrite leading bullet characters to '- ' keeping the item text."""
    text = _SYMBOL_BULLET_RE.sub(r"\1- ", text)
    return _DASH_BULLET_RE.sub(r"\1- ", text)


def _key(line: str) -> str:
    """Matching key: digit-masked for page-marker-like lines, else exact text."""
    stripped = line.strip()
    if (
        len(stripped) <= _PAGE_MARKER_MAX_LEN
        and _DIGITS_RE.search(stripped)
        and _PAGE_MARKER_RE.match(stripped)
    ):
        return _DIGITS_RE.sub("0", stripped)
    return stripped


def _is_heading(line: str) -> bool:
    return bool(_HEADING_RE.match(line.strip()))


def _strip_pass(pages: List[Page]) -> List[Page]:
    """One header/footer pass; page text is rewritten only when lines are removed."""
    copies = [Page(number=p.number, text=p.text) for p in pages]
    if len(copies) < 2:
        return copies

    split = [p.text.split("\n") for p in copies]
    nonblank = [[i for i, ln in enumerate(lines) if ln.strip()] for lines in split]

    support: Dict[str, int] = {}
    disqualified = set()
    for lines, idx in zip(split, nonblank):
        edge = idx[:HEADER_FOOTER_WINDOW] + idx[-HEADER_FOOTER_WINDOW:]
        edge_keys = {_key(lines[i]) for i in edge}
        occurrences: Dict[str, int] = {}
        for i in idx:
            k = _key(lines[i])
            occurrences[k] = occurrences.get(k, 0) + 1
        for k in edge_keys:
            if occurrences[k] > 1:
                disqualified.add(k)  # once-per-page guard
            else:
                support[k] = support.get(k, 0) + 1

    candidates = {
        k for k, c in support.items() if c * 2 > len(copies) and k not in disqualified
    }
    if not candidates:
        return copies

    def removable(line: str) -> bool:
        return not _is_heading(line) and _key(line) in candidates

    for page, lines, idx in zip(copies, split, nonblank):
        drop = set()
        for i in idx:
            if not removable(lines[i]):
                break
            drop.add(i)
        for i in reversed(idx):
            if i in drop or not removable(lines[i]):
                break
            drop.add(i)
        if drop:
            kept = [ln for i, ln in enumerate(lines) if i not in drop]
            page.text = normalize_whitespace("\n".join(kept))
    return copies


def strip_repeated_headers_footers(pages: List[Page]) -> List[Page]:
    """Remove running headers/footers shared by more than half of the pages.

    Needs at least 2 pages. Page-marker-like lines ('Page 2 / 3', '- 3 -') are
    compared digit-masked, other lines by exact text. A candidate sits in the
    first/last 3 non-blank lines of more than half the pages and occurs once per
    page. Removal is contiguous from the top/bottom edge and never touches clause
    headings. Passes repeat until nothing changes, so the result is idempotent.
    """
    current = _strip_pass(pages)
    cap = max((p.text.count("\n") + 1 for p in current), default=0)
    for _ in range(cap):
        nxt = _strip_pass(current)
        if [p.text for p in nxt] == [p.text for p in current]:
            break
        current = nxt
    return current


def normalize_page(page: Page) -> Page:
    text = unicode_cleanup(page.text)
    text = normalize_whitespace(text)
    text = fix_hyphenation(text)
    text = normalize_bullets(text)
    text = normalize_whitespace(text)
    return Page(number=page.number, text=text)


def normalize_pages(pages: List[Page]) -> List[Page]:
    normalized = [normalize_page(p) for p in pages]
    return strip_repeated_headers_footers(normalized)
