"""Clause-based chunking with overlap and a page-aware sliding-window fallback (stdlib only).

Tokens are whitespace-separated words. ``max_tokens`` bounds the clause/page
body of a chunk; a prepended heading ('clause_number title') comes on top.
"""

import math
from dataclasses import dataclass, field
from typing import List, Optional, Sequence, Tuple

from rag_service.app.config import Settings
from rag_service.app.ingestion.categorize import categorize_clauses, categorize_text
from rag_service.app.ingestion.clauses import Clause, ParsedDocument
from rag_service.app.ingestion.loader import Page

STRATEGIES = ("auto", "clause", "sliding_window")


@dataclass
class Chunk:
    chunk_id: str
    contract_id: str
    supplier_id: Optional[str]
    clause_number: str
    title: Optional[str]
    text: str
    page_start: int
    page_end: int
    categories: List[str] = field(default_factory=list)
    parent_clause: Optional[str] = None
    chunk_index: int = 0
    language: Optional[str] = None


def count_tokens(text: str) -> int:
    return len(text.split())


def _overlap_for(max_tokens: int, overlap_ratio: float) -> int:
    if max_tokens < 1:
        raise ValueError("max_tokens must be >= 1")
    if overlap_ratio < 0:
        raise ValueError("overlap_ratio must be >= 0")
    overlap = math.floor(max_tokens * overlap_ratio)
    assert overlap < max_tokens, "overlap must be smaller than max_tokens"
    return overlap


def _windows(tokens: List[str], max_tokens: int, overlap: int) -> List[List[str]]:
    """Windows of max_tokens; consecutive windows share exactly ``overlap`` tokens."""
    if len(tokens) <= max_tokens:
        return [tokens]
    step = max_tokens - overlap
    windows: List[List[str]] = []
    start = 0
    while True:
        end = start + max_tokens
        windows.append(tokens[start:end])
        if end >= len(tokens):
            return windows
        start += step


def _heading(clause_number: str, title: Optional[str]) -> str:
    return f"{clause_number} {title}" if title else clause_number


def _make_chunk(
    contract_id: str,
    supplier_id: Optional[str],
    language: Optional[str],
    clause_number: str,
    title: Optional[str],
    text: str,
    page_start: int,
    page_end: int,
    categories: Sequence[str],
    parent_clause: Optional[str],
) -> Chunk:
    # chunk_id / chunk_index are assigned by the caller (contiguous per contract).
    return Chunk(
        chunk_id="",
        contract_id=contract_id,
        supplier_id=supplier_id,
        clause_number=clause_number,
        title=title,
        text=text,
        page_start=page_start,
        page_end=page_end,
        categories=list(categories),
        parent_clause=parent_clause,
        chunk_index=0,
        language=language,
    )


def _assign_ids(contract_id: str, chunks: List[Chunk]) -> List[Chunk]:
    for index, chunk in enumerate(chunks):
        chunk.chunk_index = index
        chunk.chunk_id = f"{contract_id}-c{index:04d}"
    return chunks


def chunk_clauses(
    contract_id: str,
    supplier_id: Optional[str],
    clauses_with_categories: Sequence[Tuple[Clause, Sequence[str]]],
    max_tokens: int,
    overlap_ratio: float,
    prepend_title: bool,
    language: Optional[str] = None,
) -> List[Chunk]:
    """One chunk per clause; clauses longer than max_tokens become overlapping windows."""
    overlap = _overlap_for(max_tokens, overlap_ratio)
    chunks: List[Chunk] = []
    for clause, categories in clauses_with_categories:
        tokens = clause.text.split()
        heading = _heading(clause.clause_number, clause.title)
        if not tokens and not prepend_title:
            continue
        for window in _windows(tokens, max_tokens, overlap):
            body = " ".join(window)
            if prepend_title:
                body = f"{heading}\n{body}" if body else heading
            chunks.append(
                _make_chunk(
                    contract_id, supplier_id, language, clause.clause_number, clause.title,
                    body, clause.page_start, clause.page_end, categories, clause.parent_clause,
                )
            )
    return _assign_ids(contract_id, chunks)


def sliding_window_chunks(
    contract_id: str,
    supplier_id: Optional[str],
    pages: Sequence[Page],
    max_tokens: int,
    overlap_ratio: float,
    language: Optional[str] = None,
) -> List[Chunk]:
    """Page-aware windows that never cross a page boundary."""
    overlap = _overlap_for(max_tokens, overlap_ratio)
    chunks: List[Chunk] = []
    for page in pages:
        tokens = page.text.split()
        if not tokens:
            continue
        for window in _windows(tokens, max_tokens, overlap):
            text = " ".join(window)
            chunks.append(
                _make_chunk(
                    contract_id, supplier_id, language, f"page-{page.number}", None,
                    text, page.number, page.number, categorize_text(text), None,
                )
            )
    return _assign_ids(contract_id, chunks)


def chunk_document(
    contract_id: str,
    supplier_id: Optional[str],
    pages: Sequence[Page],
    parsed: ParsedDocument,
    settings: Settings,
    language: Optional[str] = None,
    strategy: str = "auto",
    prepend_title: Optional[bool] = None,
) -> List[Chunk]:
    """Single entry point used by ingestion."""
    if strategy not in STRATEGIES:
        raise ValueError(f"strategy must be one of {STRATEGIES}, got {strategy!r}")
    if strategy == "clause" and not parsed.structure_detected:
        raise ValueError("clause strategy requires a detected structure")
    use_clauses = strategy == "clause" or (strategy == "auto" and parsed.structure_detected)
    if use_clauses:
        return chunk_clauses(
            contract_id,
            supplier_id,
            categorize_clauses(parsed.clauses),
            settings.CHUNK_MAX_TOKENS,
            settings.CHUNK_OVERLAP_RATIO,
            settings.CHUNK_PREPEND_TITLE if prepend_title is None else prepend_title,
            language,
        )
    return sliding_window_chunks(
        contract_id,
        supplier_id,
        pages,
        settings.CHUNK_MAX_TOKENS,
        settings.CHUNK_OVERLAP_RATIO,
        language,
    )
