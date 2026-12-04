"""Results of processed documents, kept in memory.

A local demo needs no database: results live as long as the process, and the oldest are
dropped beyond ``Settings.store_size``. Persistent storage (MinIO) is step 9.
"""

import threading
from collections import OrderedDict
from dataclasses import dataclass

from doc_service.app.schemas.pages import DocumentPages
from doc_service.app.schemas.result import ExtractionResult


@dataclass(frozen=True)
class StoredDocument:
    sha256: str
    """Hash of the PDF bytes: the same id may only be reused for the same file."""
    result: ExtractionResult
    pages: DocumentPages | None
    """Page text, masked unless masking is off; ``None`` when masking failed (text withheld)."""


class DocumentStore:
    """Thread-safe and bounded: beyond the capacity, the oldest result is dropped."""

    def __init__(self, capacity: int) -> None:
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self._capacity = capacity
        self._items: OrderedDict[str, StoredDocument] = OrderedDict()
        self._lock = threading.Lock()

    def get(self, document_id: str) -> StoredDocument | None:
        with self._lock:
            return self._items.get(document_id)

    def put(self, document_id: str, stored: StoredDocument) -> StoredDocument:
        """Store, unless the id is already taken: then return what is stored (caller decides)."""
        with self._lock:
            existing = self._items.get(document_id)
            if existing is not None:
                return existing
            self._items[document_id] = stored
            while len(self._items) > self._capacity:
                self._items.popitem(last=False)
            return stored

    def __len__(self) -> int:
        with self._lock:
            return len(self._items)
