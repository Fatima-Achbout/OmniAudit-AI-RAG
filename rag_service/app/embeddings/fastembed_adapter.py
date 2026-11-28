"""Offline-only, lazily loaded FastEmbed adapter.

The constructor never imports fastembed. The first embed call checks the local
cache, sets HF_HUB_OFFLINE=1, imports fastembed and loads the model with
``local_files_only=True``. Nothing is ever downloaded at runtime (B4).
"""

import os
from pathlib import Path
from typing import Any, List, Optional

from rag_service.app.embeddings.base import Embedder


class ModelNotAvailableError(RuntimeError):
    """The embedding model files are not in the local cache."""


def _cache_root(cache_dir: Optional[str]) -> Path:
    if cache_dir:
        return Path(cache_dir)
    hub = os.environ.get("HF_HUB_CACHE")
    if hub:
        return Path(hub)
    home = os.environ.get("HF_HOME")
    if home:
        return Path(home) / "hub"
    return Path.home() / ".cache" / "huggingface" / "hub"


def is_model_cached(model_name: str, cache_dir: Optional[str] = None) -> bool:
    """True when a HF-style cache entry for the model holds an ONNX file.

    Only inspects the local filesystem; never imports fastembed or touches the network.
    """
    root = _cache_root(cache_dir)
    short = model_name.rsplit("/", 1)[-1].lower()
    try:
        if not root.is_dir():
            return False
        for entry in root.iterdir():
            if not entry.name.startswith("models--") or short not in entry.name.lower():
                continue
            snapshots = entry / "snapshots"
            if snapshots.is_dir() and any(snapshots.glob("**/*.onnx")):
                return True
    except OSError:
        return False
    return False


class FastEmbedEmbedder(Embedder):
    def __init__(
        self,
        model_name: str,
        dim: int,
        cache_dir: Optional[str] = None,
        local_files_only: bool = True,
    ):
        self._model_name = model_name
        self._dim = dim
        self._cache_dir = cache_dir or None
        self._local_files_only = local_files_only
        self._model: Any = None

    @property
    def model_name(self) -> str:
        return self._model_name

    @property
    def dim(self) -> int:
        return self._dim

    def _load(self) -> Any:
        if self._model is not None:
            return self._model
        if not is_model_cached(self._model_name, self._cache_dir):
            raise ModelNotAvailableError(
                f"model {self._model_name!r} is not in the local cache "
                f"({_cache_root(self._cache_dir)}); runtime downloads are disabled"
            )
        os.environ["HF_HUB_OFFLINE"] = "1"
        from fastembed import TextEmbedding  # lazy: heavy optional dependency

        try:
            self._model = TextEmbedding(
                model_name=self._model_name,
                cache_dir=self._cache_dir,
                local_files_only=True,
            )
        except Exception as exc:
            raise ModelNotAvailableError(
                f"cannot load model {self._model_name!r} offline: {exc}"
            ) from exc
        return self._model

    def _needs_manual_prefix(self) -> bool:
        return "e5" in self._model_name.lower()

    def _to_lists(self, vectors: Any) -> List[List[float]]:
        out = [[float(x) for x in v] for v in vectors]
        for v in out:
            if len(v) != self._dim:
                raise ValueError(
                    f"embedding dimension mismatch: expected {self._dim}, got {len(v)}"
                )
        return out

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        texts = list(texts)
        model = self._load()
        if not texts:
            return []
        if hasattr(model, "passage_embed"):
            vectors = model.passage_embed(texts)
        else:
            if self._needs_manual_prefix():
                texts = ["passage: " + t for t in texts]
            vectors = model.embed(texts)
        return self._to_lists(vectors)

    def embed_query(self, text: str) -> List[float]:
        model = self._load()
        if hasattr(model, "query_embed"):
            vectors = model.query_embed(text)
        else:
            if self._needs_manual_prefix():
                text = "query: " + text
            vectors = model.embed([text])
        return self._to_lists(vectors)[0]
