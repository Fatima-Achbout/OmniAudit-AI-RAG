"""Unit tests for E3-S3-03 exact and near-duplicate invoice detection."""

from __future__ import annotations

import json
from pathlib import Path

from reconciliation_service.app.reconciliation.duplicates import detect_duplicate_invoices
from reconciliation_service.app.schemas.inputs import ExtractionResult

FIXTURES_DIR = Path(__file__).resolve().parents[1] / "data" / "fixtures"


def test_exact_duplicate_fixture_flagged_critical() -> None:
    payload = json.loads((FIXTURES_DIR / "case_05_duplicate_invoice.json").read_text(encoding="utf-8"))
    invoices = [ExtractionResult.model_validate(i) for i in payload["invoices"]]

    findings = detect_duplicate_invoices(invoices)
    assert len(findings) == 1
    assert findings[0].type == "duplicate_invoice"
    assert findings[0].severity == "critical"
    assert findings[0].deltas["colliding_document_id"] == "SYN-INV-05A"


def test_near_duplicate_altered_invoice_number_flagged_high() -> None:
    payload = json.loads((FIXTURES_DIR / "case_05_duplicate_invoice.json").read_text(encoding="utf-8"))
    inv_a = ExtractionResult.model_validate(payload["invoices"][0])
    inv_b = ExtractionResult.model_validate(payload["invoices"][1])
    inv_b.document.invoice_number.value = "FA-2026-1005-BIS"

    findings = detect_duplicate_invoices([inv_a, inv_b])
    assert len(findings) == 1
    assert findings[0].type == "duplicate_invoice"
    assert findings[0].severity == "high"
    assert findings[0].rule_applied == "duplicates.near_duplicate_signature"
    assert findings[0].deltas["colliding_document_id"] == "SYN-INV-05A"


def test_historical_duplicate_and_distinct_supplier_not_flagged() -> None:
    payload = json.loads((FIXTURES_DIR / "case_05_duplicate_invoice.json").read_text(encoding="utf-8"))
    inv_a = ExtractionResult.model_validate(payload["invoices"][0])
    inv_b = ExtractionResult.model_validate(payload["invoices"][1])

    # Historical collision
    findings_hist = detect_duplicate_invoices([inv_b], historical_invoices=[inv_a])
    assert len(findings_hist) == 1
    assert findings_hist[0].deltas["colliding_document_id"] == "SYN-INV-05A"

    # Different supplier with same invoice number -> not a duplicate
    inv_b.document.supplier.tax_id.value = "999999999000001"
    inv_b.document.supplier.name.value = "Autre Fournisseur SA"
    assert detect_duplicate_invoices([inv_a, inv_b]) == []
