"""Shared building blocks of the document JSON: base model, identifiers, value types."""

from decimal import Decimal
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, StringConstraints

SCHEMA_VERSION = "0.1"
"""Version of the document JSON contract. Bump it on any breaking change."""


class SchemaModel(BaseModel):
    """Base of every contract model: unknown keys are rejected, instances are immutable.

    In the published (serialization) schema, keys that have a default are still listed as
    required, because the service always sends them.
    """

    model_config = ConfigDict(
        extra="forbid",
        frozen=True,
        json_schema_serialization_defaults_required=True,
    )


DocumentId = Annotated[str, StringConstraints(pattern=r"^[A-Za-z0-9_-]{1,64}$")]
"""Identifier of a processed document. Same format as ``contract_id`` in ``rag_service``."""

CurrencyCode = Annotated[str, StringConstraints(pattern=r"^[A-Z]{3}$")]
"""ISO 4217 currency code, e.g. ``MAD`` or ``EUR``."""

Confidence = Annotated[float, Field(ge=0.0, le=1.0, allow_inf_nan=False)]
"""Confidence between 0 and 1 (same representation as ``rag_service``)."""

Amount = Annotated[Decimal, Field(allow_inf_nan=False)]
"""Exact decimal value. Serialized as a JSON string (``"1440.00"``) so no precision is lost."""
