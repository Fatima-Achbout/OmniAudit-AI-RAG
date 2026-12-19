"""Extracted field: a typed value with its raw text, confidence, status and evidence."""

from datetime import date
from typing import Generic, Literal, Self, TypeVar

from pydantic import model_validator

from doc_service.app.schemas.common import Amount, Confidence, CurrencyCode, SchemaModel
from doc_service.app.schemas.evidence import Evidence

T = TypeVar("T")

FieldStatus = Literal["ok", "uncertain", "missing", "invalid"]
"""
- ``ok``: value read with confidence >= ``CONFIDENCE_OK_THRESHOLD`` and anchored to the document.
- ``uncertain``: value present but needs human review (low confidence, inferred, or inconsistent).
- ``missing``: nothing found in the document. A missing value is never replaced by zero.
- ``invalid``: text found but it cannot be parsed into the expected type.
"""

CONFIDENCE_OK_THRESHOLD = 0.80
"""Minimum confidence for a field to be reported as ``ok``."""


class ExtractedField(SchemaModel, Generic[T]):
    """A value read from a document, with provenance and a consistency contract."""

    value: T | None
    raw_text: str | None
    confidence: Confidence
    status: FieldStatus
    evidence: Evidence | None

    @model_validator(mode="after")
    def _check_consistency(self) -> Self:
        if self.status == "missing":
            if self.value is not None or self.raw_text is not None or self.evidence is not None:
                raise ValueError("a missing field has no value, raw_text or evidence")
            if self.confidence != 0.0:
                raise ValueError("a missing field has confidence 0")
        elif self.status == "invalid":
            if self.value is not None:
                raise ValueError("an invalid field has no parsed value")
            if self.raw_text is None or self.evidence is None:
                raise ValueError("an invalid field keeps the raw_text and evidence that failed")
        else:
            if self.value is None:
                raise ValueError(f"a field with status {self.status!r} needs a value")
            if self.status == "ok":
                if self.evidence is None:
                    raise ValueError("an ok field must be anchored to the document (evidence)")
                if self.confidence < CONFIDENCE_OK_THRESHOLD:
                    raise ValueError(f"an ok field needs confidence >= {CONFIDENCE_OK_THRESHOLD}")
        return self

    @classmethod
    def missing(cls) -> Self:
        """Field for a value that is absent from the document."""
        return cls(value=None, raw_text=None, confidence=0.0, status="missing", evidence=None)


class TextField(ExtractedField[str]):
    """Free text value."""


class DateField(ExtractedField[date]):
    """Calendar date, ISO 8601 in JSON (``2026-11-20``)."""


class AmountField(ExtractedField[Amount]):
    """Exact decimal (money, quantity, rate), a JSON string such as ``"1440.00"``."""


class CurrencyField(ExtractedField[CurrencyCode]):
    """ISO 4217 currency code."""
