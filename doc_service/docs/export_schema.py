"""Write the JSON Schema of the extraction result to docs/document_schema.json.

Run from the repository root:
    doc_service\\.venv\\Scripts\\python.exe -m doc_service.docs.export_schema
"""

import json
from pathlib import Path

from doc_service.app.schemas import ExtractionResult

SCHEMA_PATH = Path(__file__).resolve().parent / "document_schema.json"


def build_schema() -> str:
    """JSON Schema of what the service sends (serialization mode: amounts are strings)."""
    schema = ExtractionResult.model_json_schema(mode="serialization")
    return json.dumps(schema, indent=2, ensure_ascii=False) + "\n"


def main() -> None:
    SCHEMA_PATH.write_text(build_schema(), encoding="utf-8", newline="\n")
    print(f"wrote {SCHEMA_PATH}")


if __name__ == "__main__":
    main()
