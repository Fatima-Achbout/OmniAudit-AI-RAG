"""Export the OpenAPI document of the contract RAG service (B9).

Usage, from the repository root:

    python rag_service/docs/export_openapi.py

By default the document is written to ``openapi.json`` next to this file, whatever
the current working directory is. ``export(path)`` writes to another location and
always returns the OpenAPI dictionary. Nothing is sent over the network: the schema
is built in-process from the FastAPI application.
"""

import json
import sys
from pathlib import Path
from typing import Optional, Union

_REPO_ROOT = Path(__file__).resolve().parents[2]


def export(path: Optional[Union[str, Path]] = None) -> dict:
    """Write ``create_app().openapi()`` as UTF-8 JSON to ``path`` and return it.

    ``path`` defaults to ``openapi.json`` next to this script (never CWD-relative).
    """
    if str(_REPO_ROOT) not in sys.path:
        sys.path.insert(0, str(_REPO_ROOT))
    from rag_service.app.main import create_app  # lazy: builds the app only on demand

    target = Path(path) if path is not None else Path(__file__).with_name("openapi.json")
    schema = create_app().openapi()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        json.dumps(schema, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return schema


if __name__ == "__main__":
    document = export()
    print(f"wrote {len(document.get('paths', {}))} paths to {Path(__file__).with_name('openapi.json')}")
