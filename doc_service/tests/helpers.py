"""Helpers shared by the test modules."""

import json
from pathlib import Path

EXAMPLES_DIR = Path(__file__).resolve().parents[1] / "docs" / "examples"
EXAMPLE_FILES = (
    "invoice.json",
    "invoice_scanned_with_issues.json",
    "purchase_order.json",
    "goods_received_note.json",
)


def load_example(name: str) -> dict:
    """Return a fresh copy of a contract example as plain JSON data."""
    return json.loads((EXAMPLES_DIR / name).read_text(encoding="utf-8"))
