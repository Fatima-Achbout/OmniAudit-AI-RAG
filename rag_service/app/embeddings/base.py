"""Embedder interface: every embedding backend implements this ABC."""

from abc import ABC, abstractmethod
from typing import List


class Embedder(ABC):
    @property
    @abstractmethod
    def model_name(self) -> str:
        """Identifier logged with every result (B4)."""

    @property
    @abstractmethod
    def dim(self) -> int:
        """Length of every returned vector."""

    @abstractmethod
    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """Embed passages to be indexed."""

    @abstractmethod
    def embed_query(self, text: str) -> List[float]:
        """Embed a search query."""
