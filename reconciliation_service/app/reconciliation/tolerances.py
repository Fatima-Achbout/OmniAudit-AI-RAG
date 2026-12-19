"""Configurable tolerance thresholds for deterministic reconciliation."""

from __future__ import annotations

from decimal import Decimal

from pydantic import BaseModel


class ToleranceConfig(BaseModel):
    """Configurable business tolerances (all monetary/percentage values are Decimal)."""

    rounding_epsilon: Decimal = Decimal("0.02")
    price_tolerance_percent: Decimal = Decimal("0.00")
    price_tolerance_abs: Decimal = Decimal("0.00")
    qty_tolerance_percent: Decimal = Decimal("0.00")
    delivery_grace_days: int = 0
