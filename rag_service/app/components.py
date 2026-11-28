"""Component wiring: build the embedder, stores, retriever, LLM, pipeline and analyzer once.

Heavy dependencies (fastembed, psycopg, httpx, minio) stay inside the adapters and
are only imported when an adapter is actually used.
"""

import threading
from dataclasses import dataclass
from typing import Any, Optional

from rag_service.app.agent.analysis import ContractAnalyzer
from rag_service.app.config import Settings, get_settings
from rag_service.app.embeddings.base import Embedder
from rag_service.app.embeddings.fake import FakeEmbedder
from rag_service.app.ingestion.loader import (
    DocumentSource,
    SampleSource,
    resolve_sample_path,
)
from rag_service.app.rag.llm import FakeLLMClient, LLMClient
from rag_service.app.rag.pipeline import RagPipeline
from rag_service.app.retrieval.fulltext import FullTextIndex, InMemoryFullTextIndex
from rag_service.app.retrieval.hybrid import HybridRetriever
from rag_service.app.retrieval.vector_store import InMemoryVectorStore, VectorStore


@dataclass
class Components:
    settings: Settings
    embedder: Embedder
    vector_store: VectorStore
    fulltext_index: FullTextIndex
    retriever: HybridRetriever
    llm: LLMClient
    pipeline: RagPipeline
    analyzer: ContractAnalyzer


def _assemble(
    settings: Settings,
    embedder: Embedder,
    vector_store: VectorStore,
    fulltext_index: FullTextIndex,
    llm: LLMClient,
) -> Components:
    retriever = HybridRetriever(embedder, vector_store, fulltext_index, settings)
    return Components(
        settings=settings,
        embedder=embedder,
        vector_store=vector_store,
        fulltext_index=fulltext_index,
        retriever=retriever,
        llm=llm,
        pipeline=RagPipeline(retriever, llm, settings),
        analyzer=ContractAnalyzer(retriever, llm, settings),
    )


def build_local_components(settings: Settings) -> Components:
    """In-memory, offline components (tests, demos, local profile)."""
    return _assemble(
        settings,
        FakeEmbedder(dim=settings.EMBEDDING_DIM),
        InMemoryVectorStore(),
        InMemoryFullTextIndex(settings),
        FakeLLMClient(),
    )


def build_production_components(settings: Settings) -> Components:
    """FastEmbed (offline), PostgreSQL/pgvector, PostgreSQL FTS and Ollama."""
    from rag_service.app.embeddings.fastembed_adapter import FastEmbedEmbedder
    from rag_service.app.rag.ollama_client import OllamaClient
    from rag_service.app.retrieval.pg_fulltext import PgFullTextIndex
    from rag_service.app.retrieval.pgvector_store import PgVectorStore

    embedder = FastEmbedEmbedder(
        settings.EMBEDDING_MODEL,
        settings.EMBEDDING_DIM,
        cache_dir=settings.EMBEDDING_CACHE_DIR or None,
        local_files_only=settings.EMBEDDING_LOCAL_FILES_ONLY,
    )
    return _assemble(
        settings,
        embedder,
        PgVectorStore(settings.PG_DSN, settings),
        PgFullTextIndex(settings.PG_DSN, settings),
        OllamaClient(settings.OLLAMA_BASE_URL, settings=settings),
    )


_lock = threading.Lock()
_components: Optional[Components] = None


def get_components(settings: Optional[Settings] = None) -> Components:
    """Process-wide instance, built on first use from ``settings.RAG_PROFILE``."""
    global _components
    with _lock:
        if _components is None:
            settings = settings if settings is not None else get_settings()
            if settings.RAG_PROFILE == "production":
                _components = build_production_components(settings)
            else:
                _components = build_local_components(settings)
        return _components


def set_components(components: Components) -> None:
    global _components
    with _lock:
        _components = components


def reset_components() -> None:
    global _components
    with _lock:
        _components = None


def make_source(source_type: str, source_ref: str, settings: Settings) -> DocumentSource:
    if source_type == "sample":
        # Validates the bare file name and the samples directory before any read.
        resolve_sample_path(settings.SAMPLES_DIR, source_ref)
        return SampleSource(settings.SAMPLES_DIR, source_ref)
    if source_type == "minio":
        from rag_service.app.ingestion.minio_source import MinioSource

        return MinioSource(source_ref, settings)
    raise ValueError(f"unknown source_type: {source_type!r}")
