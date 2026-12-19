"""CLI entrypoint to run the Sprint 1 matching prototype on a fixture JSON file."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from reconciliation_service.app.reconciliation.prototype import reconcile_case
from reconciliation_service.app.schemas.inputs import ExtractionResult


def run_fixture_file(path: Path) -> str:
    payload = json.loads(path.read_text(encoding="utf-8"))
    po = ExtractionResult.model_validate(payload["purchase_order"]) if payload.get("purchase_order") else None
    grns = [ExtractionResult.model_validate(g) for g in payload.get("goods_received_notes", [])]
    invoices = [ExtractionResult.model_validate(i) for i in payload.get("invoices", [])]
    result = reconcile_case(
        dossier_id=payload.get("case_id", path.stem),
        purchase_order=po,
        goods_received_notes=grns,
        invoices=invoices,
    )
    return result.model_dump_json(indent=2)


def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python -m reconciliation_service.app.cli <fixture.json>")
    print(run_fixture_file(Path(sys.argv[1])))


if __name__ == "__main__":
    main()
