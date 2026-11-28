"""Hybrid retriever orchestration: vector + keyword channels, fusion, threshold (B5.4, B9)."""

from dataclasses import dataclass, field
from typing import List, Optional, Sequence, Tuple

from rag_service.app.config import Settings, threshold_for_mode
from rag_service.app.embeddings.base import Embedder
from rag_service.app.retrieval import fusion
from rag_service.app.retrieval.fulltext import FullTextIndex
from rag_service.app.retrieval.vector_store import VectorStore

MODES = ("hybrid", "vector", "keyword")
MIN_POOL = 20
POOL_FACTOR = 4


@dataclass
class RetrievedChunk:
    chunk_id: str
    clause_number: str
    page: int
    page_end: int
    text: str
    title: Optional[str]
    vector_score: float
    keyword_score: float
    final_score: float
    relevance_score: float
    categories: List[str] = field(default_factory=list)
    parent_clause: Optional[str] = None


class HybridRetriever:
    def __init__(
        self,
        embedder: Embedder,
        vector_store: VectorStore,
        fulltext_index: FullTextIndex,
        settings: Settings,
    ) -> None:
        self.embedder = embedder
        self.vector_store = vector_store
        self.fulltext_index = fulltext_index
        self.settings = settings

    def search(
        self,
        contract_id: str,
        query: str,
        top_k: Optional[int] = None,
        mode: str = "hybrid",
        categories: Optional[Sequence[str]] = None,
        supplier_id: Optional[str] = None,
    ) -> Tuple[List[RetrievedChunk], bool]:
        """Return up to ``top_k`` chunks and the evidence_found flag."""
        if mode not in MODES:
            raise ValueError(f"mode must be one of {MODES}, got {mode!r}")
        if top_k is None:
            top_k = self.settings.TOP_K
        if top_k < 1:
            raise ValueError("top_k must be >= 1")
        pool = max(top_k * POOL_FACTOR, MIN_POOL)

        vector_hits = []
        keyword_hits = []
        if mode in ("hybrid", "vector"):
            vector_hits = self.vector_store.search(
                contract_id,
                self.embedder.embed_query(query),
                pool,
                categories=categories,
                supplier_id=supplier_id,
            )
        if mode in ("hybrid", "keyword"):
            keyword_hits = self.fulltext_index.search(
                contract_id,
                query,
                pool,
                categories=categories,
                supplier_id=supplier_id,
            )

        if mode == "vector":
            fused = fusion.single_channel(vector_hits, "vector")
        elif mode == "keyword":
            fused = fusion.single_channel(keyword_hits, "keyword")
        else:
            s = self.settings
            fused = fusion.fuse(
                vector_hits,
                keyword_hits,
                s.FUSION_METHOD,
                s.VECTOR_WEIGHT,
                s.KEYWORD_WEIGHT,
                s.RRF_K,
            )

        kept, evidence_found = fusion.apply_threshold(
            fused, threshold_for_mode(self.settings, mode)
        )
        results = [
            RetrievedChunk(
                chunk_id=h.chunk.chunk_id,
                clause_number=h.chunk.clause_number,
                page=h.chunk.page_start,
                page_end=h.chunk.page_end,
                text=h.chunk.text,
                title=h.chunk.title,
                vector_score=h.vector_score,
                keyword_score=h.keyword_score,
                final_score=h.final_score,
                relevance_score=h.relevance_score,
                categories=list(h.chunk.categories),
                parent_clause=h.chunk.parent_clause,
            )
            for h in kept[:top_k]
        ]
        return results, evidence_found
