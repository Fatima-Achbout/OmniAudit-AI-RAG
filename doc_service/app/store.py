"""Results of processed documents: the storage interface and its in-memory implementation.

``MemoryStore`` (default) keeps results as long as the process, the oldest dropped beyond
``Settings.store_size``: a local demo needs no server. ``MinioStore``
(``doc_service.app.minio_store``) keeps them in MinIO, with the original PDF; see
docs/storage.md.
"""

import threading
from collections import OrderedDict
from dataclasses import dataclass
from typing import Protocol

from doc_service.app.schemas.pages import DocumentPages
from doc_service.app.schemas.result import ExtractionResult


@dataclass(frozen=True)
class StoredDocument:
    sha256: str
    """Hash of the PDF bytes: the same id may only be reused for the same file."""
    result: ExtractionResult
    pages: DocumentPages | None
    """Page text, masked unless masking is off; ``None`` when masking failed (text withheld)."""


class StorageError(Exception):
    """The storage could not be read or written. The message names the document and the
    operation, never stored content."""

    def __init__(self, document_id: str, message: str):
        super().__init__(message)
        self.document_id = document_id


class DocumentStore(Protocol):
    def get(self, document_id: str) -> StoredDocument | None:
        """The stored document, or ``None`` if there is none. Raises ``StorageError``."""
        ...

    def put(self, document_id: str, stored: StoredDocument, pdf: bytes) -> StoredDocument:
        """Store ``stored`` (and the original ``pdf`` where the store keeps it), unless the id
        is already taken: then return what is stored, the caller decides. Raises
        ``StorageError``."""
        ...

    def delete(self, document_id: str) -> bool:
        """Remove the document; ``False`` if there was none. Raises ``StorageError``."""
        ...


class MemoryStore:
    """Thread-safe and bounded: beyond the capacity, the oldest result is dropped. The original
    PDF is not kept."""

    def __init__(self, capacity: int) -> None:
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self._capacity = capacity
        self._items: OrderedDict[str, StoredDocument] = OrderedDict()
        self._lock = threading.Lock()

    def get(self, document_id: str) -> StoredDocument | None:
        with self._lock:
            return self._items.get(document_id)

    def put(self, document_id: str, stored: StoredDocument, pdf: bytes) -> StoredDocument:
        with self._lock:
            existing = self._items.get(document_id)
            if existing is not None:
                return existing
            self._items[document_id] = stored
            while len(self._items) > self._capacity:
                self._items.popitem(last=False)
            return stored

    def delete(self, document_id: str) -> bool:
        with self._lock:
            return self._items.pop(document_id, None) is not None

    def __len__(self) -> int:
        with self._lock:
            return len(self._items)
