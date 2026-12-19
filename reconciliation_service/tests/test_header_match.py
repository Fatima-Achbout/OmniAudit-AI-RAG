"""Unit tests for E3-S2-01 supplier & document reference header matching."""

from __future__ import annotations

import json
from pathlib import Path

from reconciliation_service.app.clients.supplier_map import normalize_supplier_name
from reconciliation_service.app.reconciliation.header_match import match_headers
from reconciliation_service.app.schemas.inputs import ExtractionResult

FIXTURES_DIR = Path(__file__).resolve().parents[1] / "data" / "fixtures"


def _load_compliant() -> tuple[ExtractionResult, list[ExtractionResult], ExtractionResult]:
    payload = json.loads((FIXTURES_DIR / "case_01_compliant.json").read_text(encoding="utf-8"))
    po = ExtractionResult.model_validate(payload["purchase_order"])
    grns = [ExtractionResult.model_validate(g) for g in payload["goods_received_notes"]]
    inv = ExtractionResult.model_validate(payload["invoices"][0])
    return po, grns, inv


def test_exact_header_match_and_supplier_resolution() -> None:
    po, grns, inv = _load_compliant()
    res = match_headers(inv, po, grns)
    assert res.needs_verification is False
    assert res.findings == []
    assert res.supplier_id == "SUP-001"
    assert res.contract_id == "CTR-FR-001"


def test_supplier_name_normalization_allows_case_and_spacing_diff() -> None:
    po, grns, inv = _load_compliant()
    inv.document.supplier.name.value = "  atlas   composants  SA "
    res = match_headers(inv, po, grns)
    assert res.needs_verification is False
    assert res.findings == []
    assert normalize_supplier_name("  Atlas  Composants, S.A.! ") == "atlas composants s a"


def test_missing_po_or_grn_flags_verification() -> None:
    po, grns, inv = _load_compliant()
    res_no_po = match_headers(inv, None, grns)
    assert res_no_po.needs_verification is True
    assert res_no_po.findings[0].type == "missing_document"

    res_no_grn = match_headers(inv, po, [])
    assert res_no_grn.needs_verification is True
    assert res_no_grn.findings[0].type == "missing_document"


def test_po_reference_mismatch_flags_verification() -> None:
    po, grns, inv = _load_compliant()
    inv.document.po_reference.value = "PO-WRONG-999"
    grns[0].document.po_reference.value = "PO-WRONG-888"
    res = match_headers(inv, po, grns)
    assert res.needs_verification is True
    assert [f.type for f in res.findings] == ["po_reference_mismatch", "po_reference_mismatch"]


def test_supplier_mismatch_flags_verification() -> None:
    po, grns, inv = _load_compliant()
    inv.document.supplier.tax_id.value = "999999999000001"
    inv.document.supplier.name.value = "Autre Fournisseur SARL"
    res = match_headers(inv, po, grns)
    assert res.needs_verification is True
    assert [f.type for f in res.findings] == ["supplier_mismatch", "supplier_mismatch"]


def test_currency_mismatch_and_unknown_currency_flag_verification() -> None:
    po, grns, inv = _load_compliant()
    inv.document.currency.value = "MAD"
    res_mismatch = match_headers(inv, po, grns)
    assert res_mismatch.needs_verification is True
    assert [f.type for f in res_mismatch.findings] == ["currency_mismatch"]

    inv.document.currency.value = "XXX"
    res_unknown = match_headers(inv, po, grns)
    assert res_unknown.needs_verification is True
    assert [f.type for f in res_unknown.findings] == ["unknown_currency"]
