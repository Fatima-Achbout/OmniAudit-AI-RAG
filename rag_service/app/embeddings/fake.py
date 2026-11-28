"""Deterministic hashing embedder used by tests and offline demos (stdlib only)."""

import hashlib
import math
from typing import List

from rag_service.app.embeddings.base import Embedder
from rag_service.app.text_utils import tokenize


class FakeEmbedder(Embedder):
    def __init__(self, dim: int = 384, model_name: str = "fake-embedder@v1"):
        if dim <= 0:
            raise ValueError("dim must be positive")
        self._dim = dim
        self._model_name = model_name

    @property
    def model_name(self) -> str:
        return self._model_name

    @property
    def dim(self) -> int:
        return self._dim

    def _embed(self, text: str) -> List[float]:
        vec = [0.0] * self._dim
        for token in tokenize(text):
            digest = hashlib.sha256(token.encode("utf-8")).digest()
            bucket = int.from_bytes(digest[:8], "big") % self._dim
            sign = 1.0 if digest[8] & 1 else -1.0
            vec[bucket] += sign
        norm = math.sqrt(sum(v * v for v in vec))
        if norm == 0.0:
            return vec
        return [v / norm for v in vec]

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        return [self._embed(t) for t in texts]

    def embed_query(self, text: str) -> List[float]:
        return self._embed(text)
