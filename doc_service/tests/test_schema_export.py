import json

from doc_service.docs.export_schema import SCHEMA_PATH, build_schema


def test_published_schema_is_up_to_date():
    """Fails when the models change without regenerating docs/document_schema.json."""
    assert SCHEMA_PATH.read_text(encoding="utf-8") == build_schema(), (
        "Run: python -m doc_service.docs.export_schema"
    )


def test_published_schema_sends_amounts_as_strings_and_lists_every_key():
    schema = json.loads(build_schema())

    amount_value = schema["$defs"]["AmountField"]["properties"]["value"]
    assert any(item.get("type") == "string" for item in amount_value["anyOf"])
    assert not any(item.get("type") == "number" for item in amount_value["anyOf"])
    assert set(schema["required"]) == set(schema["properties"])
    assert set(schema["$defs"]["Evidence"]["required"]) == {"document_id", "page", "bbox", "source"}
