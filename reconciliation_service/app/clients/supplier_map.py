"""Deterministic supplier name normalization and ICE/name -> supplier_id/contract_id mapping."""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass


def normalize_supplier_name(name: str) -> str:
    """Normalize a supplier name for deterministic comparison (lowercase, ASCII, collapsed spaces)."""
    decomposed = unicodedata.normalize("NFKD", name)
    ascii_only = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    cleaned = re.sub(r"[^a-zA-Z0-9\s]", " ", ascii_only)
    return re.sub(r"\s+", " ", cleaned).strip().lower()


@dataclass(frozen=True)
class SupplierRecord:
    """Resolved supplier metadata."""

    supplier_id: str
    contract_id: str | None = None


class SupplierRegistry:
    """Maps supplier ICE (tax_id) or normalized name to (supplier_id, contract_id)."""

    def __init__(
        self,
        by_ice: dict[str, SupplierRecord] | None = None,
        by_name: dict[str, SupplierRecord] | None = None,
    ) -> None:
        self._by_ice = dict(by_ice or {})
        self._by_name = {normalize_supplier_name(k): v for k, v in (by_name or {}).items()}

    def resolve(self, name: str | None, ice: str | None = None) -> SupplierRecord | None:
        """Look up supplier by ICE first, then by normalized name."""
        if ice:
            rec = self._by_ice.get(ice.strip())
            if rec is not None:
                return rec
        if name:
            return self._by_name.get(normalize_supplier_name(name))
        return None


# REVISE: Replace hardcoded demo mapping with PostgreSQL/config lookup when wiring the full persistence layer.
DEFAULT_SUPPLIER_REGISTRY = SupplierRegistry(
    by_ice={
        "001234567000089": SupplierRecord(supplier_id="SUP-001", contract_id="CTR-FR-001"),
        "001122334000056": SupplierRecord(supplier_id="SUP-001", contract_id="CTR-FR-001"),
        "000252406843088": SupplierRecord(supplier_id="SUP-MA-001", contract_id="CTR-MA-001"),
        "000899260526324": SupplierRecord(supplier_id="SUP-MA-002", contract_id="CTR-MA-002"),
        "000540804513433": SupplierRecord(supplier_id="SUP-MA-003", contract_id="CTR-MA-003"),
        "000187419360019": SupplierRecord(supplier_id="SUP-MA-004", contract_id="CTR-MA-004"),
        "000113343459516": SupplierRecord(supplier_id="SUP-MA-005", contract_id="CTR-MA-005"),
    },
    by_name={
        "Atlas Composants SA": SupplierRecord(supplier_id="SUP-001", contract_id="CTR-FR-001"),
        "Argan Services SARL": SupplierRecord(supplier_id="SUP-MA-001", contract_id="CTR-MA-001"),
        "Nord Équipement SA": SupplierRecord(supplier_id="SUP-MA-002", contract_id="CTR-MA-002"),
        "Médina Papeterie SARL": SupplierRecord(supplier_id="SUP-MA-003", contract_id="CTR-MA-003"),
        "Kasbah Informatique SA": SupplierRecord(supplier_id="SUP-MA-004", contract_id="CTR-MA-004"),
        "Cèdre Logistique SARL": SupplierRecord(supplier_id="SUP-MA-005", contract_id="CTR-MA-005"),
    },
)
