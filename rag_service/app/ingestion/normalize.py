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


def _mask(line: str) -> str:
    return _DIGITS_RE.sub("0", line.strip())


def _strip_pass(pages: List[Page]) -> List[Page]:
    copies = [Page(number=p.number, text=p.text) for p in pages]
    if len(copies) < 2:
        return copies

    split = [p.text.split("\n") for p in copies]

    def window(lines: List[str]) -> List[int]:
        idx = [i for i, ln in enumerate(lines) if ln.strip()]
        picked = idx[:HEADER_FOOTER_WINDOW] + idx[-HEADER_FOOTER_WINDOW:]
        return sorted(set(picked))

    counts: Dict[str, int] = {}
    windows = [window(lines) for lines in split]
    for lines, win in zip(split, windows):
        for key in {_mask(lines[i]) for i in win}:
            counts[key] = counts.get(key, 0) + 1

    repeated = {k for k, c in counts.items() if c * 2 > len(copies)}
    if not repeated:
        return copies

    result: List[Page] = []
    for page, lines, win in zip(copies, split, windows):
        drop = {
            i
            for i in win
            if _mask(lines[i]) in repeated and not _HEADING_RE.match(lines[i].strip())
        }
        kept = [ln for i, ln in enumerate(lines) if i not in drop]
        result.append(
            Page(number=page.number, text=normalize_whitespace("\n".join(kept)))
        )
    return result


def strip_repeated_headers_footers(pages: List[Page]) -> List[Page]:
    """Remove lines repeated in the first/last 3 lines of more than half the pages.

    The pass is repeated until nothing changes so that headers or footers longer
    than the window are removed completely (idempotent result).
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
