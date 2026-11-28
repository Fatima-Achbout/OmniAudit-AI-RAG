"""Embedding backends and factory."""

from rag_service.app.embeddings.base import Embedder


def get_embedder(name: str, settings) -> Embedder:
    """'fake' -> FakeEmbedder; anything else -> offline FastEmbedEmbedder."""
    if name == "fake":
        from rag_service.app.embeddings.fake import FakeEmbedder

        return FakeEmbedder(dim=settings.EMBEDDING_DIM)
    from rag_service.app.embeddings.fastembed_adapter import FastEmbedEmbedder

    return FastEmbedEmbedder(
        model_name=name or settings.EMBEDDING_MODEL,
        dim=settings.EMBEDDING_DIM,
        cache_dir=settings.EMBEDDING_CACHE_DIR or None,
        local_files_only=settings.EMBEDDING_LOCAL_FILES_ONLY,
    )
