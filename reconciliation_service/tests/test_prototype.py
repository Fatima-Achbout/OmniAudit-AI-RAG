"""Unit tests for the Sprint 1 basic 3-way matching prototype."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from reconciliation_service.app.cli import run_fixture_file
from reconciliation_service.app.reconciliation.prototype import reconcile_case
from reconciliation_service.app.schemas.inputs import ExtractionResult
from reconciliation_service.app.schemas.report import AuditResult

FIXTURES_DIR = Path(__file__).resolve().parents[1] / "data" / "fixtures"
MANIFEST = json.loads((FIXTURES_DIR / "manifest.json").read_text(encoding="utf-8"))["cases"]


@pytest.mark.parametrize("entry", MANIFEST, ids=[c["case_id"] for c in MANIFEST])
def test_fixture_cases(entry: dict) -> None:
    case_path = FIXTURES_DIR / entry["file"]
    payload = json.loads(case_path.read_text(encoding="utf-8"))
    po = ExtractionResult.model_validate(payload["purchase_order"]) if payload.get("purchase_order") else None
    grns = [ExtractionResult.model_validate(g) for g in payload.get("goods_received_notes", [])]
    invoices = [ExtractionResult.model_validate(i) for i in payload.get("invoices", [])]

    result = reconcile_case(
        dossier_id=entry["case_id"],
        purchase_order=po,
        goods_received_notes=grns,
        invoices=invoices,
    )

    assert result.human_validation_required is True
    assert result.functional_status == entry["expected_status"]
    assert [f.type for f in result.findings] == entry["expected_discrepancies"]


def test_cli_outputs_valid_audit_result_json() -> None:
    raw = run_fixture_file(FIXTURES_DIR / "case_02_price_higher.json")
    parsed = AuditResult.model_validate_json(raw)
    assert parsed.dossier_id == "case_02_price_higher"
    assert parsed.findings[0].deltas["delta_unit_price"] == "0.60"
