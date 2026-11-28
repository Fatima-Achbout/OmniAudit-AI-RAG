"""Keyword channel: full-text index interface and a pure-python BM25 index (B5.4)."""

import dataclasses
import math
import re
from abc import ABC, abstractmethod
from collections import Counter
from typing import Dict, List, Optional, Sequence, Set

from rag_service.app.config import Settings
from rag_service.app.retrieval.models import StoredChunk
from rag_service.app.text_utils import tokenize

BM25_K1 = 1.2
BM25_B = 0.75
EXACT_TERM_BOOST = 2.0

_CLAUSE_NUMBER_RE = re.compile(r"\d+(\.\d+)+")
_NUMERIC_TOKEN_RE = re.compile(r"\d+(?:[.,]\d+)*%?")


class FullTextIndex(ABC):
    @abstractmethod
    def upsert(self, chunks: Sequence[StoredChunk]) -> int:
        """Insert or replace chunks by chunk_id; return the number written."""

    @abstractmethod
    def delete_contract(self, contract_id: str) -> int:
        """Remove every chunk of a contract; return the removed count."""

    @abstractmethod
    def search(
        self,
        contract_id: str,
        query: str,
        top_k: int,
        categories: Optional[Sequence[str]] = None,
        supplier_id: Optional[str] = None,
    ) -> List[StoredChunk]:
        """Top-k chunks of a contract by keyword score, best first."""


def _copy_chunk(chunk: StoredChunk, **changes) -> StoredChunk:
    return dataclasses.replace(
        chunk,
        embedding=list(chunk.embedding),
        categories=list(chunk.categories),
        **changes,
    )


class InMemoryFullTextIndex(FullTextIndex):
    def __init__(self, settings: Settings) -> None:
        if settings.KEYWORD_SCORE_SATURATION_BM25 <= 0:
            raise ValueError("KEYWORD_SCORE_SATURATION_BM25 must be > 0")
        self._settings = settings
        self._chunks: Dict[str, StoredChunk] = {}
        self._terms: Dict[str, Counter] = {}
        self._lengths: Dict[str, int] = {}

    def upsert(self, chunks: Sequence[StoredChunk]) -> int:
        count = 0
        for chunk in chunks:
            tokens = tokenize(chunk.text)
            self._chunks[chunk.chunk_id] = _copy_chunk(chunk)
            self._terms[chunk.chunk_id] = Counter(tokens)
            self._lengths[chunk.chunk_id] = len(tokens)
            count += 1
        return count

    def delete_contract(self, contract_id: str) -> int:
        doomed = [k for k, c in self._chunks.items() if c.contract_id == contract_id]
        for key in doomed:
            del self._chunks[key]
            del self._terms[key]
            del self._lengths[key]
        return len(doomed)

    def search(
        self,
        contract_id: str,
        query: str,
        top_k: int,
        categories: Optional[Sequence[str]] = None,
        supplier_id: Optional[str] = None,
    ) -> List[StoredChunk]:
        if top_k < 0:
            raise ValueError("top_k must be >= 0")
        query_tokens = list(dict.fromkeys(tokenize(query)))
        if not query_tokens or top_k == 0:
            return []
        corpus = [c for c in self._chunks.values() if c.contract_id == contract_id]
        if not corpus:
            return []
        n_docs = len(corpus)
        avg_len = sum(self._lengths[c.chunk_id] for c in corpus) / n_docs
        doc_freq = {
            t: sum(1 for c in corpus if t in self._terms[c.chunk_id]) for t in query_tokens
        }
        wanted: Optional[Set[str]] = set(categories) if categories else None
        saturation = self._settings.KEYWORD_SCORE_SATURATION_BM25

        scored = []
        for chunk in corpus:
            if supplier_id is not None and chunk.supplier_id != supplier_id:
                continue
            if wanted is not None and wanted.isdisjoint(chunk.categories):
                continue
            terms = self._terms[chunk.chunk_id]
            length = self._lengths[chunk.chunk_id]
            raw = 0.0
            for token in query_tokens:
                tf = terms.get(token, 0)
                if tf == 0:
                    continue
                n = doc_freq[token]
                idf = math.log(1.0 + (n_docs - n + 0.5) / (n + 0.5))
                norm = 1.0 - BM25_B + BM25_B * (length / avg_len if avg_len else 0.0)
                raw += idf * tf * (BM25_K1 + 1.0) / (tf + BM25_K1 * norm)
            if self._has_exact_match(query_tokens, chunk, terms):
                raw += EXACT_TERM_BOOST
            if raw <= 0.0:
                continue
            scored.append((raw / (raw + saturation), chunk))
        scored.sort(key=lambda item: (-item[0], item[1].chunk_index, item[1].chunk_id))
        return [_copy_chunk(c, keyword_score=s) for s, c in scored[:top_k]]

    @staticmethod
    def _has_exact_match(query_tokens: Sequence[str], chunk: StoredChunk, terms: Counter) -> bool:
        number = (chunk.clause_number or "").strip()
        for token in query_tokens:
            if _CLAUSE_NUMBER_RE.fullmatch(token):
                if token == number:
                    return True
                continue
            if _NUMERIC_TOKEN_RE.fullmatch(token) and token in terms:
                return True
        return False
