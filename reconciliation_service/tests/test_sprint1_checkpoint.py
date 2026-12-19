"""E3-S1-03 — Sprint 1 Integration Checkpoint against Engineer 1 demo outputs & Engineer 2 mocks."""

from __future__ import annotations

import json
from pathlib import Path

from reconciliation_service.app.reconciliation.prototype import reconcile_case
from reconciliation_service.app.schemas.inputs import ExtractionResult

REPO_ROOT = Path(__file__).resolve().parents[2]
DOC_DEMO_DIR = REPO_ROOT / "doc_service" / "data" / "demo"
RAG_SAMPLES_DIR = REPO_ROOT / "rag_service" / "data" / "samples"


def test_sprint1_checkpoint_doc_service_demo_and_rag_alignment() -> None:
    po = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_purchase_order.result.json").read_text(encoding="utf-8")
    )
    grn = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_goods_received_note.result.json").read_text(encoding="utf-8")
    )
    inv = ExtractionResult.model_validate_json(
        (DOC_DEMO_DIR / "demo_invoice.result.json").read_text(encoding="utf-8")
    )

    result = reconcile_case(
        dossier_id="DEMO-CHECKPOINT-S1",
        purchase_order=po,
        goods_received_notes=[grn],
        invoices=[inv],
    )

    assert result.human_validation_required is True
    assert result.functional_status == "Écart non justifié détecté"
    found_types = {f.type for f in result.findings}
    assert {"price_variance", "quantity_over_po"}.issubset(found_types)

    # Confirm discrepancy types align with Engineer 2's mock_discrepancies.json
    rag_mock = json.loads((RAG_SAMPLES_DIR / "mock_discrepancies.json").read_text(encoding="utf-8"))
    rag_types = {item["type"] for item in rag_mock}
    assert found_types.issubset(rag_types)
