"""Data model for chunks held by a vector store (stdlib only)."""

from dataclasses import dataclass, field
from typing import List, Optional

from rag_service.app.ingestion.chunking import Chunk


@dataclass
class StoredChunk:
    """A ``Chunk`` plus its embedding, the model version and query-time scores."""

    chunk_id: str
    contract_id: str
    supplier_id: Optional[str]
    clause_number: str
    title: Optional[str]
    text: str
    page_start: int
    page_end: int
    embedding: List[float]
    model_version: str
    categories: List[str] = field(default_factory=list)
    parent_clause: Optional[str] = None
    chunk_index: int = 0
    language: Optional[str] = None
    vector_score: Optional[float] = None
    keyword_score: Optional[float] = None

    @classmethod
    def from_chunk(
        cls, chunk: Chunk, embedding: List[float], model_version: str
    ) -> "StoredChunk":
        return cls(
            chunk_id=chunk.chunk_id,
            contract_id=chunk.contract_id,
            supplier_id=chunk.supplier_id,
            clause_number=chunk.clause_number,
            title=chunk.title,
            text=chunk.text,
            page_start=chunk.page_start,
            page_end=chunk.page_end,
            embedding=[float(v) for v in embedding],
            model_version=model_version,
            categories=list(chunk.categories),
            parent_clause=chunk.parent_clause,
            chunk_index=chunk.chunk_index,
            language=chunk.language,
        )
