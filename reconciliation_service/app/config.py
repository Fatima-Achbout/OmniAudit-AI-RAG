"""Configuration settings for reconciliation_service."""

from __future__ import annotations

import os
from decimal import Decimal

from pydantic import BaseModel, Field

from reconciliation_service.app.reconciliation.tolerances import ToleranceConfig


# REVISE: Add PostgreSQL DB URL and Celery/Redis settings in Sprint 5.
class Settings(BaseModel):
    """Service and deterministic rule settings (env-overridable)."""

    rules_version: str = "0.2.0"
    doc_service_url: str = Field(default_factory=lambda: os.getenv("DOC_SERVICE_URL", "http://127.0.0.1:8001"))
    rag_service_url: str = Field(default_factory=lambda: os.getenv("RAG_SERVICE_URL", "http://127.0.0.1:8000"))
    ollama_url: str = Field(default_factory=lambda: os.getenv("OLLAMA_URL", "http://127.0.0.1:11434"))
    ollama_model: str = Field(default_factory=lambda: os.getenv("OLLAMA_MODEL", "phi3.5:3.8b"))
    tolerances: ToleranceConfig = Field(
        default_factory=lambda: ToleranceConfig(
            rounding_epsilon=Decimal(os.getenv("TOLERANCE_ROUNDING_EPSILON", "0.02")),
            price_tolerance_percent=Decimal(os.getenv("TOLERANCE_PRICE_PERCENT", "0.00")),
            price_tolerance_abs=Decimal(os.getenv("TOLERANCE_PRICE_ABS", "0.00")),
            qty_tolerance_percent=Decimal(os.getenv("TOLERANCE_QTY_PERCENT", "0.00")),
            delivery_grace_days=int(os.getenv("TOLERANCE_DELIVERY_GRACE_DAYS", "0")),
        )
    )
