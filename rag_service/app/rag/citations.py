"""Citation verification (B4, B5.5, B9; stdlib only).

A citation is trusted only when its quote is found, after normalization, as a
contiguous substring of the ORIGINAL chunk text. The LLM sees escaped text, so
quotes are unescaped first (see ``prompt.unescape_delimiters``).
"""

import re
import unicodedata
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from rag_service.app.rag.prompt import unescape_delimiters
from rag_service.app.text_utils import fold_diacritics

MIN_QUOTE_TOKENS = 3

_QUOTE_CHARS = "«»\"'\u201c\u201d\u2018\u2019\u201e"
_WS_RE = re.compile(r"\s+")


def normalize_for_match(s: str) -> str:
    """Normalize text for quote matching.

    Unescape delimiters, NFKC, fold diacritics, lowercase, collapse whitespace,
    strip surrounding quotes.
    """
    text = unescape_delimiters(s or "")
    text = unicodedata.normalize("NFKC", text)
    text = fold_diacritics(text).casefold()
    text = _WS_RE.sub(" ", text).strip()
    # Strip surrounding quotes (and spaces left next to them), repeatedly.
    while text and (text[0] in _QUOTE_CHARS or text[-1] in _QUOTE_CHARS):
        if text[0] in _QUOTE_CHARS:
            text = text[1:].strip()
        if text and text[-1] in _QUOTE_CHARS:
            text = text[:-1].strip()
    return text


def quote_in_chunk(quote: str, chunk_text: str) -> bool:
    """True only if the normalized quote (>= 3 tokens) is a contiguous substring
    of the normalized original chunk text."""
    nq = normalize_for_match(quote)
    if len(nq.split()) < MIN_QUOTE_TOKENS:
        return False
    return nq in normalize_for_match(chunk_text)


def _get(citation: Any, name: str) -> Any:
    if isinstance(citation, Mapping):
        return citation.get(name)
    return getattr(citation, name, None)


def _with_chunk_id(citation: Any, chunk_id: str) -> Any:
    """Return a copy of the citation with chunk_id set (input is not mutated)."""
    if isinstance(citation, Mapping):
        copy = dict(citation)
        copy["chunk_id"] = chunk_id
        return copy
    if hasattr(citation, "model_copy"):
        return citation.model_copy(update={"chunk_id": chunk_id})
    import copy as _copy

    clone = _copy.copy(citation)
    setattr(clone, "chunk_id", chunk_id)
    return clone


def _page_ok(page: Any, bounds: Optional[Tuple[int, int]]) -> bool:
    if bounds is None:
        return True
    if isinstance(page, bool) or not isinstance(page, int):
        return False
    return bounds[0] <= page <= bounds[1]


def verify_citations(
    citations: Sequence[Any],
    chunks_by_id: Dict[str, str],
    pages_by_id: Optional[Dict[str, Tuple[int, int]]] = None,
    clause_numbers_by_id: Optional[Dict[str, str]] = None,
) -> Tuple[List[Any], List[Any]]:
    """Partition citations into (verified, rejected).

    A citation is verified only if its chunk_id is known, its quote is found in
    that chunk, and, when ``pages_by_id`` is given, its page lies in the chunk's
    [page_start, page_end]. A citation without chunk_id is matched against all
    chunks with the same clause_number and the matching chunk_id is filled in on
    the returned copy. Callers must pass ``clause_numbers_by_id`` (chunk_id to
    clause number) for this: without it, or when the citation has no
    clause_number, a citation without chunk_id is rejected (fail closed). When
    ``clause_numbers_by_id`` is given, a citation with a chunk_id is also
    rejected if its clause_number differs from the chunk's clause number.
    """
    verified: List[Any] = []
    rejected: List[Any] = []
    for citation in citations:
        quote = _get(citation, "quote")
        page = _get(citation, "page")
        if not isinstance(quote, str):
            rejected.append(citation)
            continue
        chunk_id = _get(citation, "chunk_id")

        def passes(cid: str) -> bool:
            text = chunks_by_id.get(cid)
            if text is None or not quote_in_chunk(quote, text):
                return False
            bounds = pages_by_id.get(cid) if pages_by_id is not None else None
            if pages_by_id is not None and bounds is None:
                return False
            return _page_ok(page, bounds)

        clause_number = _get(citation, "clause_number")

        if chunk_id:
            clause_ok = True
            if clause_numbers_by_id is not None:
                expected = clause_numbers_by_id.get(chunk_id)
                clause_ok = (
                    expected is not None
                    and clause_number is not None
                    and str(clause_number) == str(expected)
                )
            if clause_ok and chunk_id in chunks_by_id and passes(chunk_id):
                verified.append(citation)
            else:
                rejected.append(citation)
            continue

        if clause_numbers_by_id is None or clause_number is None:
            rejected.append(citation)
            continue
        found = None
        for cid in chunks_by_id:
            if clause_numbers_by_id.get(cid) != str(clause_number):
                continue
            if passes(cid):
                found = cid
                break
        if found is None:
            rejected.append(citation)
        else:
            verified.append(_with_chunk_id(citation, found))
    return verified, rejected


def enforce_grounding(
    citations: Sequence[Any],
    chunks_by_id: Dict[str, str],
    pages_by_id: Optional[Dict[str, Tuple[int, int]]] = None,
    clause_numbers_by_id: Optional[Dict[str, str]] = None,
) -> Tuple[List[Any], bool]:
    """Return (verified citations, evidence_found). evidence_found is False when
    no citation verifies. Callers must pass ``clause_numbers_by_id`` for
    citations without chunk_id to be matched; otherwise they are rejected."""
    verified, _ = verify_citations(
        citations, chunks_by_id, pages_by_id, clause_numbers_by_id
    )
    return verified, bool(verified)
