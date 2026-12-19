"""Field being built: typed value, status and evidence, before it becomes an ``ExtractedField``.

Mutable on purpose: the consistency checks run after every field is typed and may lower an
``ok`` field to ``uncertain``. They never change a value.
"""

from dataclasses import dataclass
from typing import Any

from doc_service.app.schemas.evidence import Evidence
from doc_service.app.schemas.field import ExtractedField, FieldStatus


@dataclass
class Draft:
    kind: type[ExtractedField]
    value: Any
    raw_text: str | None
    confidence: float
    status: FieldStatus
    evidence: Evidence | None

    @property
    def readable(self) -> bool:
        """A value is available (``ok`` or ``uncertain``) and may enter a check."""
        return self.status in ("ok", "uncertain")

    def doubt(self) -> None:
        """An ``ok`` field involved in a failed check becomes ``uncertain``."""
        if self.status == "ok":
            self.status = "uncertain"

    def build(self) -> ExtractedField:
        return self.kind(
            value=self.value,
            raw_text=self.raw_text,
            confidence=self.confidence,
            status=self.status,
            evidence=self.evidence,
        )

    @classmethod
    def missing(cls, kind: type[ExtractedField]) -> "Draft":
        return cls(kind, None, None, 0.0, "missing", None)
