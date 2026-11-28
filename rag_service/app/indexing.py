"""Single ingestion pipeline: pages -> clauses -> chunks -> embeddings -> both indexes (B5.1-B5.3).

Every caller (Celery task, API, evaluation, tests) must reuse ``run_ingestion``.
"""

import argparse
import json
import logging
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

from rag_service.app.config import Settings, get_settings
from rag_service.app.embeddings.base import Embedder
from rag_service.app.ingestion.chunking import chunk_document
from rag_service.app.ingestion.clauses import parse_clauses
from rag_service.app.ingestion.loader import (
    DocumentSource,
    SampleSource,
    load_manifest,
    load_pages,
    resolve_sample_path,
)
from rag_service.app.ingestion.normalize import normalize_pages
from rag_service.app.retrieval.fulltext import FullTextIndex, InMemoryFullTextIndex
from rag_service.app.retrieval.models import StoredChunk
from rag_service.app.retrieval.vector_store import InMemoryVectorStore, VectorStore
from rag_service.app.text_utils import guess_language

logger = logging.getLogger(__name__)


def run_ingestion(
    contract_id: str,
    supplier_id: Optional[str],
    source: DocumentSource,
    embedder: Embedder,
    vector_store: VectorStore,
    fulltext_index: FullTextIndex,
    settings: Settings,
    language: Optional[str] = None,
    strategy: str = "auto",
    prepend_title: Optional[bool] = None,
) -> Dict[str, Any]:
    """Ingest one contract; re-running replaces the previous index content."""
    pages = normalize_pages(load_pages(source, contract_id))
    parsed = parse_clauses(pages)
    if language is None:
        language = guess_language("\n".join(p.text for p in pages))
    chunks = chunk_document(
        contract_id,
        supplier_id,
        pages,
        parsed,
        settings,
        language=language,
        strategy=strategy,
        prepend_title=prepend_title,
    )
    use_clauses = strategy == "clause" or (strategy == "auto" and parsed.structure_detected)
    strategy_used = "clause" if use_clauses else "sliding_window"

    embeddings = embedder.embed_documents([c.text for c in chunks]) if chunks else []
    if len(embeddings) != len(chunks):
        raise ValueError(
            f"embedder returned {len(embeddings)} vectors for {len(chunks)} chunks"
        )
    model_version = f"{embedder.model_name}|{settings.RETRIEVAL_CONFIG_VERSION}"
    stored: List[StoredChunk] = [
        StoredChunk.from_chunk(chunk, vector, model_version)
        for chunk, vector in zip(chunks, embeddings)
    ]

    vector_store.delete_contract(contract_id)
    fulltext_index.delete_contract(contract_id)
    vector_store.upsert(stored)
    fulltext_index.upsert(stored)

    summary = {
        "contract_id": contract_id,
        "chunks_indexed": len(stored),
        "structure_detected": parsed.structure_detected,
        "strategy_used": strategy_used,
        "language": language,
        "model_version": model_version,
    }
    logger.info(
        "ingestion done model_fingerprint=%s summary=%s",
        model_version,
        json.dumps(summary, ensure_ascii=False, sort_keys=True),
    )
    return summary


def index_samples(
    samples_dir: Any,
    embedder: Embedder,
    vector_store: VectorStore,
    fulltext_index: FullTextIndex,
    settings: Settings,
    contract_ids: Optional[Sequence[str]] = None,
) -> List[Dict[str, Any]]:
    """Index manifest contracts (all, or only ``contract_ids``) and return their summaries."""
    entries = load_manifest(samples_dir)
    if contract_ids is not None:
        wanted = set(contract_ids)
        unknown = wanted - {e["contract_id"] for e in entries}
        if unknown:
            raise ValueError(f"unknown contract ids: {sorted(unknown)}")
        entries = [e for e in entries if e["contract_id"] in wanted]
    return [
        run_ingestion(
            entry["contract_id"],
            entry.get("supplier_id"),
            SampleSource(samples_dir, entry["file"]),
            embedder,
            vector_store,
            fulltext_index,
            settings,
            language=entry.get("language"),
        )
        for entry in entries
    ]


def _build_embedder(name: str, settings: Settings) -> Embedder:
    if name == "fake":
        from rag_service.app.embeddings.fake import FakeEmbedder

        return FakeEmbedder()
    from rag_service.app.embeddings.fastembed_adapter import FastEmbedEmbedder

    return FastEmbedEmbedder(
        settings.EMBEDDING_MODEL,
        settings.EMBEDDING_DIM,
        cache_dir=settings.EMBEDDING_CACHE_DIR or None,
        local_files_only=settings.EMBEDDING_LOCAL_FILES_ONLY,
    )


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m rag_service.app.indexing",
        description="Index a sample contract and run a vector query against it.",
    )
    parser.add_argument("sample_file_name")
    parser.add_argument("--query", required=True)
    parser.add_argument("--top-k", type=int, default=None)
    parser.add_argument("--embedder", choices=("fake", "fastembed"), default="fake")
    parser.add_argument("--output", default=None)
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code) if isinstance(exc.code, int) else 2

    settings = get_settings()
    top_k = args.top_k if args.top_k is not None else settings.TOP_K
    if top_k < 1:
        print("error: --top-k must be >= 1", file=sys.stderr)
        return 2

    try:
        path = resolve_sample_path(settings.SAMPLES_DIR, args.sample_file_name)
        entries = [e for e in load_manifest(settings.SAMPLES_DIR) if e["file"] == path.name]
        entry = entries[0] if entries else {}
        contract_id = entry.get("contract_id") or path.stem.upper().replace("_", "-")
        embedder = _build_embedder(args.embedder, settings)
        vector_store = InMemoryVectorStore()
        fulltext_index = InMemoryFullTextIndex(settings)
        summary = run_ingestion(
            contract_id,
            entry.get("supplier_id"),
            SampleSource(settings.SAMPLES_DIR, path.name),
            embedder,
            vector_store,
            fulltext_index,
            settings,
            language=entry.get("language"),
        )
        hits = vector_store.search(contract_id, embedder.embed_query(args.query), top_k)
    except (ValueError, OSError, ImportError, RuntimeError) as exc:
        # RuntimeError covers ModelNotAvailableError (model not cached, no downloads).
        print(f"error: {exc}", file=sys.stderr)
        return 2

    payload = json.dumps(
        {
            "summary": summary,
            "hits": [
                {
                    "chunk_id": h.chunk_id,
                    "clause_number": h.clause_number,
                    "page": h.page_start,
                    "vector_score": h.vector_score,
                }
                for h in hits
            ],
        },
        ensure_ascii=False,
        indent=2,
    )
    if args.output:
        out = Path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(payload + "\n", encoding="utf-8")
    else:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")
        print(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
