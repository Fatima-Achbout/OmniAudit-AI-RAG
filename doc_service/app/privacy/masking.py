"""Pseudonymisation of a document's page text, and the separate store of the correspondence.

Each personal value is replaced by a placeholder numbered per document and per type, in order
of appearance (``<PERSON_1>``, ``<PHONE_2>``); the same value gets the same placeholder on every
page, so that a model reading the masked text can still tell two people apart. The table from
placeholder to original value is kept apart from the masked text, in ``PiiVault``, and is never
logged or returned by the API (specification §6.2).
"""

import re
import threading
from collections import OrderedDict
from collections.abc import Sequence
from dataclasses import dataclass, field

from doc_service.app.privacy.detector import PII_TYPES, PiiDetector, PiiSpan
from doc_service.app.schemas.pages import PiiType

PLACEHOLDER = re.compile(r"<(PERSON|PHONE|EMAIL|BANK_ACCOUNT)_(\d+)>")


@dataclass
class PiiMapping:
    """Placeholder to the original value, for one document. Its ``repr`` shows no value."""

    values: dict[str, str] = field(default_factory=dict)
    _keys: dict[tuple[PiiType, str], str] = field(default_factory=dict)

    def placeholder(self, pii_type: PiiType, value: str) -> str:
        key = (pii_type, _comparable(pii_type, value))
        existing = self._keys.get(key)
        if existing is not None:
            return existing
        number = sum(1 for k in self._keys if k[0] == pii_type) + 1
        placeholder = f"<{pii_type}_{number}>"
        self._keys[key] = placeholder
        self.values[placeholder] = value
        return placeholder

    def counts(self) -> dict[PiiType, int]:
        """Distinct values masked, per type (types with none left out)."""
        counts: dict[PiiType, int] = {}
        for pii_type, _ in self._keys:
            counts[pii_type] = counts.get(pii_type, 0) + 1
        return {t: counts[t] for t in PII_TYPES if t in counts}

    def reidentify(self, text: str) -> str:
        """Placeholders of this document put back to their original value."""
        return PLACEHOLDER.sub(lambda m: self.values.get(m.group(), m.group()), text)

    def __repr__(self) -> str:
        return f"PiiMapping({len(self.values)} value(s))"


@dataclass(frozen=True)
class MaskedText:
    texts: tuple[str, ...]
    mapping: PiiMapping


def mask_texts(texts: Sequence[str], detector: PiiDetector) -> MaskedText:
    """Mask the pages of one document (one placeholder table for all of them)."""
    mapping = PiiMapping()
    masked = tuple(_mask(text, detector.detect(text), mapping) for text in texts)
    return MaskedText(masked, mapping)


def _mask(text: str, spans: list[PiiSpan], mapping: PiiMapping) -> str:
    parts: list[str] = []
    position = 0
    for span in spans:
        parts.append(text[position : span.start])
        parts.append(mapping.placeholder(span.type, text[span.start : span.end]))
        position = span.end
    parts.append(text[position:])
    return "".join(parts)


def _comparable(pii_type: PiiType, value: str) -> str:
    """Two spellings of the same value share a placeholder: digits only for a phone, letters
    and digits for an account, case and spacing ignored for a name or an address."""
    if pii_type == "PHONE":
        digits = re.sub(r"\D", "", value)
        return digits[-9:] if len(digits) >= 9 else digits
    if pii_type == "BANK_ACCOUNT":
        return re.sub(r"[^0-9A-Za-z]", "", value).upper()
    return " ".join(value.casefold().split())


class PiiVault:
    """Correspondence tables of the stored documents, in memory, apart from the results.

    Bounded like ``DocumentStore`` (oldest dropped first) and thread-safe. Nothing in it is
    logged; its ``repr`` shows counts only. No endpoint reads it yet: re-identification over
    HTTP needs authentication first (see docs/privacy.md).
    """

    def __init__(self, capacity: int) -> None:
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self._capacity = capacity
        self._items: OrderedDict[str, PiiMapping] = OrderedDict()
        self._lock = threading.Lock()

    def put(self, document_id: str, mapping: PiiMapping) -> None:
        with self._lock:
            self._items[document_id] = mapping
            self._items.move_to_end(document_id)
            while len(self._items) > self._capacity:
                self._items.popitem(last=False)

    def reidentify(self, document_id: str, text: str) -> str | None:
        """``text`` with the document's placeholders replaced; ``None`` if the document has no
        table (unknown, dropped, or masking off)."""
        with self._lock:
            mapping = self._items.get(document_id)
        return None if mapping is None else mapping.reidentify(text)

    def __len__(self) -> int:
        with self._lock:
            return len(self._items)

    def __repr__(self) -> str:
        return f"PiiVault({len(self)} document(s))"
