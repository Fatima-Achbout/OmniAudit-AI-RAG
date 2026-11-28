"""Rule-based clause/section parsing with hierarchy and page tracking (stdlib only).

``parse_clauses`` is the single place that decides whether a contract has a
structure: ``structure_detected`` is True iff at least one heading was accepted.
When it is False, ``clauses`` is empty and the chunker applies its page-aware
sliding window instead.

Run as ``python -m rag_service.app.ingestion.clauses <sample_file_name> [--output PATH]``.
"""

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from rag_service.app.config import get_settings
from rag_service.app.ingestion import loader
from rag_service.app.ingestion.loader import Page
from rag_service.app.ingestion.normalize import normalize_pages

PREAMBLE = "preamble"
MAX_DEPTH = 4
MAX_COMPONENT = 99

# 'Article 5', 'ARTICLE 5 - Title', 'Clause 7.1', 'Section 3 : Title' (fr/en).
_KEYWORD_HEADING_RE = re.compile(
    r"^(?:article|clause|section)\s+(\d+(?:\.\d+)*)(?=$|[\s\-\u2013\u2014:.)])(.*)$",
    re.IGNORECASE,
)
# '5 Title', '5.1 Title', '5.2.3) Title' (candidate only; context rules apply).
_BARE_HEADING_RE = re.compile(r"^(\d+(?:\.\d+)*)[.)]?\s+(\S.*)$")
_SEPARATOR_CHARS = " \t-\u2013\u2014:.)"
_UNIT_WORDS = frozenset(
    {"jours", "jour", "days", "day", "%", "\u20ac", "eur", "mad", "mois", "months", "month"}
)


@dataclass
class Clause:
    clause_number: str
    title: Optional[str]
    text: str
    page_start: int
    page_end: int
    parent_clause: Optional[str]


@dataclass
class ParsedDocument:
    clauses: List[Clause]
    structure_detected: bool


def _parts(number: str) -> List[int]:
    return [int(p) for p in number.split(".")]


def _parent_of(number: str) -> Optional[str]:
    return number.rsplit(".", 1)[0] if "." in number else None


def _is_consistent(candidate: List[int], current: Optional[List[int]]) -> bool:
    """Child of current, next sibling, or next number at an ancestor level."""
    if current is None:
        return candidate == [1]
    if candidate == current + [1]:
        return True
    for level in range(1, len(current) + 1):
        if candidate == current[: level - 1] + [current[level - 1] + 1]:
            return True
    return False


def _keyword_heading(line: str) -> Optional[Tuple[str, Optional[str]]]:
    match = _KEYWORD_HEADING_RE.match(line)
    if not match:
        return None
    title = match.group(2).strip(_SEPARATOR_CHARS)
    return match.group(1), (title or None)


def _bare_heading(line: str, current: Optional[List[int]]) -> Optional[Tuple[str, str]]:
    match = _BARE_HEADING_RE.match(line)
    if not match:
        return None
    number, rest = match.group(1), match.group(2).strip()
    first = rest[0]
    if not (first.isalpha() and first.isupper()):
        return None
    first_token = rest.split()[0].strip(".,;:()").casefold()
    if first_token in _UNIT_WORDS:
        return None
    parts = _parts(number)
    if len(parts) > MAX_DEPTH or any(p > MAX_COMPONENT for p in parts):
        return None
    if not _is_consistent(parts, current):
        return None
    return number, rest


def parse_clauses(pages: Sequence[Page]) -> ParsedDocument:
    """Split pages into clauses; hierarchy comes from the numbering."""
    clauses: List[Clause] = []
    current_parts: Optional[List[int]] = None
    accepted = False

    number = PREAMBLE
    title: Optional[str] = None
    page_start = pages[0].number if pages else 0
    body: List[str] = []
    body_last_page: Optional[int] = None

    def flush() -> None:
        text = "\n".join(body).strip()
        if number == PREAMBLE and not text:
            return
        clauses.append(
            Clause(
                clause_number=number,
                title=title,
                text=text,
                page_start=page_start,
                page_end=body_last_page if body_last_page is not None else page_start,
                parent_clause=None if number == PREAMBLE else _parent_of(number),
            )
        )

    for page in pages:
        for line in page.text.split("\n"):
            stripped = line.strip()
            heading: Optional[Tuple[str, Optional[str]]] = None
            if stripped:
                heading = _keyword_heading(stripped) or _bare_heading(stripped, current_parts)
            if heading is not None:
                flush()
                accepted = True
                number, title = heading
                current_parts = _parts(number)
                page_start = page.number
                body = []
                body_last_page = None
                continue
            body.append(stripped)
            if stripped:
                body_last_page = page.number

    if not accepted:
        return ParsedDocument(clauses=[], structure_detected=False)
    flush()
    return ParsedDocument(clauses=clauses, structure_detected=True)


def clauses_to_dicts(parsed: ParsedDocument) -> List[Dict[str, Any]]:
    """Clause JSON (B8 Sprint 1): one dict per clause."""
    return [asdict(c) for c in parsed.clauses]


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m rag_service.app.ingestion.clauses",
        description="Parse a sample contract into clause JSON.",
    )
    parser.add_argument("sample_file_name")
    parser.add_argument("--output", default=None)
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code) if isinstance(exc.code, int) else 2

    try:
        path = loader.resolve_sample_path(get_settings().SAMPLES_DIR, args.sample_file_name)
        pages = normalize_pages(loader.TextFileSource(path).load(args.sample_file_name))
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    payload = json.dumps(clauses_to_dicts(parse_clauses(pages)), ensure_ascii=False, indent=2)
    if args.output:
        out = Path(args.output)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(payload + "\n", encoding="utf-8")
    else:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")
        print(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
