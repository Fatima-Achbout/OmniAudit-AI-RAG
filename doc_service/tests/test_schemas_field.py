import json
from datetime import date
from decimal import Decimal

import pytest
from pydantic import ValidationError

from doc_service.app.schemas import CONFIDENCE_OK_THRESHOLD, Evidence
from doc_service.app.schemas.field import AmountField, CurrencyField, DateField, TextField

EVIDENCE = Evidence(document_id="DOC-1", page=1, bbox=(10, 10, 50, 20), source="native_text")


def field(cls=TextField, **overrides):
    data = {"value": "X", "raw_text": "X", "confidence": 0.95, "status": "ok", "evidence": EVIDENCE}
    data.update(overrides)
    return cls(**data)


def test_ok_field():
    assert field().status == "ok"


def test_ok_needs_evidence_and_enough_confidence():
    with pytest.raises(ValidationError):
        field(evidence=None)
    with pytest.raises(ValidationError):
        field(confidence=CONFIDENCE_OK_THRESHOLD - 0.01)
    assert field(confidence=CONFIDENCE_OK_THRESHOLD).status == "ok"


def test_uncertain_needs_a_value_but_may_be_inferred():
    assert field(status="uncertain", confidence=0.4, evidence=None).value == "X"
    with pytest.raises(ValidationError):
        field(status="uncertain", value=None)


def test_missing_field_is_empty_and_never_zero():
    missing = AmountField.missing()

    assert (missing.value, missing.raw_text, missing.confidence, missing.evidence) == (
        None,
        None,
        0.0,
        None,
    )
    with pytest.raises(ValidationError):
        field(
            AmountField, status="missing", value="0", raw_text=None, confidence=0.0, evidence=None
        )
    with pytest.raises(ValidationError):
        field(status="missing", value=None, raw_text=None, confidence=0.2, evidence=None)
    with pytest.raises(ValidationError):
        field(status="missing", value=None, raw_text=None, confidence=0.0)


def test_invalid_keeps_what_failed_but_no_value():
    invalid = field(AmountField, status="invalid", value=None, raw_text="7 42B,00", confidence=0.3)

    assert invalid.value is None
    with pytest.raises(ValidationError):
        field(AmountField, status="invalid", value="12.00")
    with pytest.raises(ValidationError):
        field(AmountField, status="invalid", value=None, raw_text=None)
    with pytest.raises(ValidationError):
        field(AmountField, status="invalid", value=None, evidence=None)


@pytest.mark.parametrize("confidence", [-0.1, 1.01, float("nan")])
def test_confidence_bounds(confidence):
    with pytest.raises(ValidationError):
        field(confidence=confidence)


def test_amounts_are_exact_decimals_serialized_as_strings():
    amount = field(AmountField, value="1440.10", raw_text="1 440,10")

    assert amount.value == Decimal("1440.10")
    assert json.loads(amount.model_dump_json())["value"] == "1440.10"
    with pytest.raises(ValidationError):
        field(AmountField, value="Infinity")
    with pytest.raises(ValidationError):
        field(AmountField, value="abc")


def test_dates_are_iso():
    parsed = field(DateField, value="2026-11-20", raw_text="20/11/2026")

    assert parsed.value == date(2026, 11, 20)
    assert json.loads(parsed.model_dump_json())["value"] == "2026-11-20"
    with pytest.raises(ValidationError):
        field(DateField, value="2026-02-30")


@pytest.mark.parametrize("code", ["mad", "MA", "EURO", "€"])
def test_currency_is_iso_4217(code):
    with pytest.raises(ValidationError):
        field(CurrencyField, value=code)


def test_fields_are_immutable():
    with pytest.raises(ValidationError):
        field().confidence = 0.1
