"""Deterministic extraction of contractual parameters from clause text (B5.6, B4).

Only literal values are returned, exactly as written in the text (strings). A
French decimal comma is converted to a point ('0,5 %' -> '0.5') and the raw
text is kept under '<key>_raw'. Nothing is ever computed: amounts are left to
the audit engine (B4, no arithmetic outside deterministic business code).
"""

import re
from typing import Callable, Dict, List, Optional

_NUM = r"\d+(?:[.,]\d+)?"
_PCT = rf"({_NUM}\s*%)"
_FLAGS = re.IGNORECASE

_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?;:])\s+|\n+")
_NUM_RE = re.compile(_NUM)

_PAYMENT_RE = re.compile(
    r"(?:pay\w*|paiement|r[èe]glement)\b[^.]{0,120}?\(?(\d+)\)?\s*(?:jours?|days?)\b",
    _FLAGS,
)
_NET_DAYS_RE = re.compile(r"\bnet\s+(\d+)\b", _FLAGS)

_RATE_RE = re.compile(
    rf"{_PCT}\s*(?:par|per|/|chaque|every|each)\s*"
    r"(jours?|days?|semaines?|weeks?|mois|months?|heures?|hours?)\b",
    _FLAGS,
)
_RATE_CONTEXT_RE = re.compile(r"p[ée]nalit|penalt|retard|late|delay", _FLAGS)

_CAP_MARKER = (
    r"(?:plafonn\w*|plafond|capped?|maximum|maximal\w*|not\s+exceed\w*|"
    r"ne\s+(?:peut|peuvent)\s+(?:pas\s+)?exc[ée]der|exc[èe]de\w*)"
)
_CAP_RE = re.compile(rf"{_CAP_MARKER}[^.%]{{0,80}}?{_PCT}", _FLAGS)
_PENALTY_CONTEXT_RE = re.compile(r"p[ée]nalit|penalt|retard|late|delay", _FLAGS)
_REVISION_CONTEXT_RE = re.compile(
    r"r[ée]vis|indexation|hausse|augmentation|increase|escalation", _FLAGS
)

_TOLERANCE_RE = re.compile(rf"tol[ée]rance[^.%]{{0,60}}?{_PCT}", _FLAGS)
_TOLERANCE_REV_RE = re.compile(rf"{_PCT}[^.]{{0,30}}tol[ée]rance", _FLAGS)

_DISCOUNT_RE = re.compile(
    rf"(?:remise|rabais|ristourne|discount)\w*[^.%]{{0,60}}?{_PCT}", _FLAGS
)
_DISCOUNT_REV_RE = re.compile(
    rf"{_PCT}\s*(?:de\s+)?(?:remise|rabais|ristourne|discount)", _FLAGS
)

_INDEX_NAME = r"([A-Z][A-Z0-9]+(?:[-_][A-Z0-9]+)+)"
_INDEX_AFTER_RE = re.compile(rf"(?i:indice|index)\s+(?:\w+\s+)?{_INDEX_NAME}")
_INDEX_BEFORE_RE = re.compile(rf"{_INDEX_NAME}\s+(?:\w+\s+)?(?i:index|indice)\b")

_MONTHS_FR = (
    "janvier|f[ée]vrier|mars|avril|mai|juin|juillet|ao[uû]t|"
    "septembre|octobre|novembre|d[ée]cembre"
)
_MONTHS_EN = (
    "January|February|March|April|May|June|July|August|"
    "September|October|November|December"
)
_DATE_RES = [
    re.compile(r"\b\d{4}-\d{2}-\d{2}\b"),
    re.compile(rf"\b\d{{1,2}}(?:er)?\s+(?:{_MONTHS_FR})(?:\s+\d{{4}})?\b", _FLAGS),
    re.compile(
        rf"\b(?:{_MONTHS_EN})\s+\d{{1,2}}(?:st|nd|rd|th)?(?:,\s*\d{{4}})?\b", _FLAGS
    ),
    re.compile(r"\bdate\s+anniversaire\b", _FLAGS),
    re.compile(r"\banniversary\s+date\b", _FLAGS),
]


def _sentences(text: str) -> List[str]:
    return [s.strip() for s in _SENTENCE_SPLIT_RE.split(text or "") if s.strip()]


def _number_of(raw_pct: str) -> str:
    """'0,5 %' -> '0.5' (the number as written, comma converted to a point)."""
    match = _NUM_RE.match(raw_pct.strip())
    return match.group(0).replace(",", ".") if match else ""


def _put_percent(out: Dict[str, str], key: str, raw_pct: str) -> None:
    raw = re.sub(r"\s+", " ", raw_pct.strip())
    out[key] = _number_of(raw)
    if "," in raw:
        out[f"{key}_raw"] = raw


def _payment(text: str, out: Dict[str, str]) -> None:
    match = _PAYMENT_RE.search(text) or _NET_DAYS_RE.search(text)
    if match:
        out["payment_term_days"] = match.group(1)


def _penalty_rate(text: str, out: Dict[str, str]) -> None:
    for sentence in _sentences(text):
        match = _RATE_RE.search(sentence)
        if match and _RATE_CONTEXT_RE.search(sentence):
            _put_percent(out, "penalty_rate_percent", match.group(1))
            out["penalty_rate_period"] = match.group(2)
            return


def _first_cap(text: str, context: "re.Pattern[str]") -> Optional[str]:
    for sentence in _sentences(text):
        match = _CAP_RE.search(sentence)
        if match and context.search(sentence):
            return match.group(1)
    return None


def _penalty_cap(text: str, out: Dict[str, str]) -> None:
    raw = _first_cap(text, _PENALTY_CONTEXT_RE)
    if raw is not None:
        _put_percent(out, "penalty_cap_percent", raw)


def _tolerance(text: str, out: Dict[str, str]) -> None:
    for sentence in _sentences(text):
        match = _TOLERANCE_RE.search(sentence) or _TOLERANCE_REV_RE.search(sentence)
        if match:
            _put_percent(out, "tolerance_percent", match.group(1))
            return


def _discount(text: str, out: Dict[str, str]) -> None:
    for sentence in _sentences(text):
        match = _DISCOUNT_RE.search(sentence) or _DISCOUNT_REV_RE.search(sentence)
        if match:
            _put_percent(out, "discount_percent", match.group(1))
            return


def _revision(text: str, out: Dict[str, str]) -> None:
    for sentence in _sentences(text):
        if not _REVISION_CONTEXT_RE.search(sentence):
            continue
        if "price_revision_index" not in out:
            match = _INDEX_AFTER_RE.search(sentence) or _INDEX_BEFORE_RE.search(sentence)
            if match:
                out["price_revision_index"] = match.group(1)
        if "price_revision_date" not in out:
            for date_re in _DATE_RES:
                match = date_re.search(sentence)
                if match:
                    out["price_revision_date"] = match.group(0)
                    break
    raw = _first_cap(text, _REVISION_CONTEXT_RE)
    if raw is not None:
        _put_percent(out, "price_revision_cap_percent", raw)


_Extractor = Callable[[str, Dict[str, str]], None]

_ALL_EXTRACTORS: List[_Extractor] = [
    _payment,
    _penalty_rate,
    _penalty_cap,
    _tolerance,
    _discount,
    _revision,
]

_EXTRACTORS_BY_TYPE: Dict[str, List[_Extractor]] = {
    "payment_terms": [_payment],
    "late_delivery": [_penalty_rate, _penalty_cap],
    "quantity_over_po": [_tolerance],
    "discount": [_discount],
    "price_variance": [_revision, _discount],
    "transport": [],
    "tax": [],
}


def extract_parameters(text: str, dtype: Optional[str] = None) -> Dict[str, str]:
    """Extract literal contractual parameters from ``text`` for a discrepancy type.

    Values are strings written as in the text (decimal commas converted to
    points, raw text under '<key>_raw'). Unknown or missing ``dtype`` tries every
    extractor. Never computes any amount.
    """
    extractors = _EXTRACTORS_BY_TYPE.get(dtype or "", _ALL_EXTRACTORS)
    out: Dict[str, str] = {}
    for extractor in extractors:
        extractor(text or "", out)
    return out
