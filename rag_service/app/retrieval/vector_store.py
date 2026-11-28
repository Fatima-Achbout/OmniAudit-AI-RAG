"""Vector store interface and a pure-python in-memory implementation."""

import dataclasses
import math
from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Sequence

from rag_service.app.retrieval.models import StoredChunk


class VectorStore(ABC):
    @abstractmethod
    def upsert(self, chunks: Sequence[StoredChunk]) -> int:
        """Insert or replace chunks by chunk_id; return the number written."""

    @abstractmethod
    def search(
        self,
        contract_id: str,
        query_embedding: Sequence[float],
        top_k: int,
        categories: Optional[Sequence[str]] = None,
        supplier_id: Optional[str] = None,
    ) -> List[StoredChunk]:
        """Top-k chunks of a contract by cosine similarity, best first."""

    @abstractmethod
    def delete_contract(self, contract_id: str) -> int:
        """Remove every chunk of a contract; return the removed count."""

    @abstractmethod
    def get_clauses(self, contract_id: str) -> List[StoredChunk]:
        """All chunks of a contract ordered by chunk_index."""

    @abstractmethod
    def has_contract(self, contract_id: str) -> bool:
        """True when at least one chunk of the contract is stored."""


def cosine_similarity(a: Sequence[float], b: Sequence[float]) -> float:
    if len(a) != len(b):
        raise ValueError(f"embedding dimension mismatch: {len(a)} != {len(b)}")
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    return dot / (norm_a * norm_b)


def _copy_chunk(chunk: StoredChunk, **changes) -> StoredChunk:
    return dataclasses.replace(
        chunk,
        embedding=list(chunk.embedding),
        categories=list(chunk.categories),
        **changes,
    )


class InMemoryVectorStore(VectorStore):
    def __init__(self) -> None:
        self._chunks: Dict[str, StoredChunk] = {}

    def upsert(self, chunks: Sequence[StoredChunk]) -> int:
        count = 0
        for chunk in chunks:
            self._chunks[chunk.chunk_id] = _copy_chunk(chunk)
            count += 1
        return count

    def search(
        self,
        contract_id: str,
        query_embedding: Sequence[float],
        top_k: int,
        categories: Optional[Sequence[str]] = None,
        supplier_id: Optional[str] = None,
    ) -> List[StoredChunk]:
        if top_k < 0:
            raise ValueError("top_k must be >= 0")
        wanted = set(categories) if categories else None
        scored = []
        for chunk in self._chunks.values():
            if chunk.contract_id != contract_id:
                continue
            if supplier_id is not None and chunk.supplier_id != supplier_id:
                continue
            if wanted is not None and wanted.isdisjoint(chunk.categories):
                continue
            score = min(1.0, max(0.0, cosine_similarity(chunk.embedding, query_embedding)))
            scored.append((score, chunk))
        scored.sort(key=lambda item: (-item[0], item[1].chunk_index, item[1].chunk_id))
        return [_copy_chunk(c, vector_score=s) for s, c in scored[:top_k]]

    def delete_contract(self, contract_id: str) -> int:
        doomed = [k for k, c in self._chunks.items() if c.contract_id == contract_id]
        for key in doomed:
            del self._chunks[key]
        return len(doomed)

    def get_clauses(self, contract_id: str) -> List[StoredChunk]:
        rows = [c for c in self._chunks.values() if c.contract_id == contract_id]
        rows.sort(key=lambda c: (c.chunk_index, c.chunk_id))
        return [_copy_chunk(c) for c in rows]

    def has_contract(self, contract_id: str) -> bool:
        return any(c.contract_id == contract_id for c in self._chunks.values())
