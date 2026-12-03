"""Rule-based field extraction: labels, party blocks, line-item table and totals.

Works on the rows rebuilt by ``layout.py`` from native text or OCR, and on the document type
from step 5. Every value keeps its printed text, page and box. Nothing is computed or guessed:
a field without a printed value is left out (``missing`` at step 7). See docs/fields.md.
"""

import re
import statistics
from dataclasses import dataclass

from doc_service.app.classification.classifier import Classification
from doc_service.app.extraction.models import DocumentContent
from doc_service.app.fields import labels as L
from doc_service.app.fields.layout import (
    Row,
    Segment,
    Value,
    has_digit,
    match_label,
    page_rows,
    union,
    whole,
)
from doc_service.app.fields.models import FieldCandidate, FieldExtraction, Method, Note

FACTORS: dict[Method, float] = {
    "label_inline": 1.0,
    "label_right": 1.0,
    "table": 1.0,
    "totals": 1.0,
    "party_block": 0.95,
    "label_below": 0.9,
    "letterhead": 0.85,
}
"""Confidence of the method itself, multiplied by the reading confidence (provisional)."""
SPLIT_WORD_FACTOR = 0.9
"""Value glued to its label in one OCR word: the box is cut by characters, so approximate."""

MAX_RIGHT_GAP = 300.0
"""Maximum horizontal gap between a label and its value on the same row, in points."""
BLOCK_GAP = 1.6
"""Maximum vertical gap between two lines of a block, in line heights."""
ALIGN = 6.0
"""Tolerance for left or right alignment, in points."""
LETTERHEAD_ZONE = 0.30
"""The supplier letterhead is looked for in the top 30 % of page 1."""
MAX_ADDRESS_LINES = 3
TABLE_GAP = 3.0
"""A vertical gap of more than this many line heights ends the line table."""
_PAGE_NUMBER = re.compile(r"page \d+( (sur|of) \d+| \d+)?")

_CURRENCY = re.compile(r"[A-Za-z]{2,4}|[€$£]")
_EXPLICIT_TAX_TOTAL = ("total tva", "montant tva", "montant de la tva", "total vat", "total tax")


@dataclass(frozen=True)
class Column:
    name: str
    x0: float
    x1: float


class _Builder:
    def __init__(self, content: DocumentContent, classification: Classification):
        self.kind = classification.document_type
        self.title = classification.title
        self.rows = page_rows(content)
        self.page_height = {page.number: page.height for page in content.pages}
        self.fields: dict[str, FieldCandidate] = {}
        self.notes: list[Note] = []
        self.used: set[int] = set()  # id() of segments already used as labels or values
        self.line_count = 0
        header_phrases: dict[str, tuple[str, L.ValueKind]] = {}
        for path, kind, phrases in L.HEADER_FIELDS[self.kind]:
            for phrase in phrases:
                header_phrases[phrase] = (path, kind)
        self.header_phrases = header_phrases
        self.all_labels = (
            tuple(header_phrases)
            + L.SUPPLIER_HEADINGS
            + L.BUYER_HEADINGS
            + L.TAX_ID_LABELS
            + tuple(p for _, phrases in L.TOTALS for p in phrases)
        )

    # ------------------------------------------------------------------ output

    def put(self, path: str, value: Value, method: Method, split: bool = False) -> None:
        """Record a field found under ``document.<path>``; the first value found is kept."""
        if self.has(path) or not value.text:
            return
        confidence = value.confidence * FACTORS[method] * (SPLIT_WORD_FACTOR if split else 1.0)
        self.fields[f"document.{path}"] = FieldCandidate(
            raw_text=value.text,
            page=value.page,
            bbox=value.bbox,
            source=value.source,
            confidence=round(confidence, 4),
            method=method,
        )

    def note(self, path: str, message: str) -> None:
        self.notes.append(Note(field_path=f"document.{path}", message=message))

    def has(self, path: str) -> bool:
        return f"document.{path}" in self.fields

    # ------------------------------------------------------------------ helpers

    def is_label(self, segment: Segment) -> bool:
        found = match_label(segment, self.all_labels)
        if found is None:
            return False
        _, rest = found
        return rest is None or not has_digit(rest.text) or ":" in segment.text

    def segments(self):
        for rows in self.rows:
            for row in rows:
                for segment in row.segments:
                    yield row, segment

    def right_of(self, row: Row, segment: Segment) -> Segment | None:
        after = [s for s in row.segments if s.bbox[0] >= segment.bbox[2] - 1]
        if not after:
            return None
        nearest = min(after, key=lambda s: s.bbox[0])
        if nearest.bbox[0] - segment.bbox[2] > MAX_RIGHT_GAP or self.is_label(nearest):
            return None
        return nearest

    def below(self, segment: Segment, span: tuple[float, float] | None = None) -> list[Segment]:
        """Segments of the next row on the same page, aligned with ``span`` (left or right)."""
        x0, x1 = span or (segment.bbox[0], segment.bbox[2])
        rows = self.rows[segment.page - 1]
        for row in rows:
            gap = row.top - segment.bbox[3]
            if row.top <= segment.bbox[1] + 1 or gap < -segment.height / 2:
                continue
            if gap > BLOCK_GAP * segment.height:
                return []
            aligned = [
                s
                for s in row.segments
                if abs(s.bbox[0] - x0) <= ALIGN
                or abs(s.bbox[2] - x1) <= ALIGN
                or (s.bbox[0] >= x0 - ALIGN and s.bbox[2] <= x1 + ALIGN)
            ]
            if aligned:
                return aligned
        return []

    # ------------------------------------------------------------------ header

    def header_fields(self) -> None:
        for row, segment in self.segments():
            if id(segment) in self.used:
                continue
            found = match_label(segment, tuple(self.header_phrases))
            if found is None:
                continue
            phrase, rest = found
            path, kind = self.header_phrases[phrase]
            if self.has(path):
                continue
            split = rest is not None and _starts_inside_word(segment, rest)
            if rest is not None:
                if not _valid_inline(kind, segment, rest):
                    continue  # another label sharing the start ("Date de livraison")
                self.used.add(id(segment))
                self.put(path, rest, "label_inline", split)
                continue
            value = self.right_of(row, segment)
            method: Method = "label_right"
            if value is None or not _valid(kind, value.text):
                below = [s for s in self.below(segment) if not self.is_label(s)]
                value = below[0] if below else None
                method = "label_below"
            if value is not None and _valid(kind, value.text):
                self.used.update((id(segment), id(value)))
                self.put(path, whole(value), method)

    # ------------------------------------------------------------------ parties

    def parties(self) -> None:
        wanted = L.PARTIES[self.kind]
        if "buyer" in wanted:
            heading = self._heading(L.BUYER_HEADINGS)
            if heading is not None:
                self._block("buyer", *heading)
        heading = self._heading(L.SUPPLIER_HEADINGS)
        if heading is not None:
            self._block("supplier", *heading)
        else:
            self._letterhead()

    def _heading(self, phrases) -> tuple[Segment, Value | None] | None:
        for _, segment in self.segments():
            if id(segment) in self.used or segment.page != 1:
                continue
            found = match_label(segment, phrases)
            if found is None:
                continue
            _, rest = found
            # "Client : X" or a bare heading "Client"; "Client fidèle depuis 2010" is not one.
            if rest is None or ":" in segment.text:
                return segment, rest
        return None

    def _block(self, party: str, heading: Segment, inline: Value | None) -> None:
        self.used.add(id(heading))
        if inline is not None:
            name, span, last = inline, (heading.bbox[0], heading.bbox[2]), heading
        else:
            below = [s for s in self.below(heading) if not self.is_label(s)]
            if not below:
                self.note(party, f"Heading '{heading.text}' without a name below it.")
                return
            first = below[0]
            self.used.add(id(first))
            name, span, last = whole(first), (first.bbox[0], first.bbox[2]), first
        self.put(f"{party}.name", name, "party_block")
        self._block_lines(party, last, span, "party_block")

    def _letterhead(self) -> None:
        if not self.rows or not self.rows[0]:
            return
        limit = LETTERHEAD_ZONE * self.page_height[1]
        title = self.title.bbox if self.title is not None and self.title.page == 1 else None
        for row in self.rows[0]:
            if row.top > limit:
                break
            for segment in row.segments:
                if id(segment) in self.used or segment.bbox == title or self.is_label(segment):
                    continue
                self.used.add(id(segment))
                self.put("supplier.name", whole(segment), "letterhead")
                self._block_lines(
                    "supplier", segment, (segment.bbox[0], segment.bbox[2]), "letterhead"
                )
                return
        self.note("supplier", "No heading and no letterhead found at the top of page 1.")

    def _block_lines(self, party: str, last: Segment, span, method: Method) -> None:
        """Address lines and tax id under a party name, while the block stays aligned."""
        address: list[Segment] = []
        for _ in range(MAX_ADDRESS_LINES + 3):
            below = [s for s in self.below(last, span) if id(s) not in self.used]
            if not below:
                break
            first = below[0]
            tax = match_label(first, L.TAX_ID_LABELS)
            if tax is not None:
                _, rest = tax
                row = self._row_of(first)
                value, split = rest, rest is not None and _starts_inside_word(first, rest)
                if value is None:
                    neighbour = self.right_of(row, first)
                    value = whole(neighbour) if neighbour is not None else None
                    if neighbour is not None:
                        self.used.add(id(neighbour))
                if value is not None and has_digit(value.text):
                    self.used.add(id(first))
                    self.put(f"{party}.tax_id", value, method, split)
                break
            if self.is_label(first) or ":" in first.text or len(address) == MAX_ADDRESS_LINES:
                break
            self.used.add(id(first))
            address.append(first)
            last = first
            span = (min(span[0], first.bbox[0]), max(span[1], first.bbox[2]))
        if address:
            text = " ".join(segment.text for segment in address)
            value = Value(
                text,
                union(s.bbox for s in address),
                address[0].page,
                address[0].source,
                min(s.confidence for s in address),
            )
            self.put(f"{party}.address", value, method)

    def _row_of(self, segment: Segment) -> Row:
        return next(r for r in self.rows[segment.page - 1] if segment in r.segments)

    # ------------------------------------------------------------------ line items

    def table(self) -> tuple[int, float] | None:
        """Fill the line items; return where the table ends (page, bottom) or None."""
        columns_by_name = L.COLUMNS[self.kind]
        key_columns = {"quantity", "quantity_received", "line_total_excl_tax"}
        index, end = 0, None
        for rows in self.rows:
            header_at = None
            for position, row in enumerate(rows):
                columns = _header_columns(row, columns_by_name)
                if len(columns) >= L.MIN_HEADER_COLUMNS:
                    header_at, header = position, columns
                    break
            if header_at is None:
                continue
            for segment in rows[header_at].segments:
                self.used.add(id(segment))
            pitch = statistics.median(s.height for s in rows[header_at].segments)
            previous_bottom = rows[header_at].bottom
            last_item: dict[str, list[Segment]] | None = None
            end = (rows[header_at].page, rows[header_at].bottom)
            for row in rows[header_at + 1 :]:
                if _ends_table(row) or row.top - previous_bottom > TABLE_GAP * pitch:
                    end = (row.page, row.top)
                    break
                cells = _cells(row, header)
                if key_columns & cells.keys():
                    last_item = cells
                    self._put_item(index, cells)
                    index += 1
                elif (
                    last_item is not None
                    and set(cells) == {"description"}
                    and row.top - previous_bottom <= pitch
                ):
                    last_item["description"].extend(cells["description"])
                    self._put_item(index - 1, last_item, replace=("description",))
                else:
                    end = (row.page, row.top)
                    break
                for segment in row.segments:
                    self.used.add(id(segment))
                previous_bottom = row.bottom
                end = (row.page, row.bottom)
        self.line_count = index
        if end is None:
            self.note("lines", "No table header row found.")
        return end

    def _put_item(self, index: int, cells: dict[str, list[Segment]], replace=()) -> None:
        for name, segments in cells.items():
            path = f"lines[{index}].{name}"
            if name in replace:
                self.fields.pop(f"document.{path}", None)
            value = Value(
                " ".join(s.text for s in segments),
                union(s.bbox for s in segments),
                segments[0].page,
                segments[0].source,
                min(s.confidence for s in segments),
            )
            self.put(path, value, "table")

    # ------------------------------------------------------------------ totals

    def totals(self, table_end: tuple[int, float] | None) -> None:
        if self.kind not in L.TOTALS_TYPES:
            return
        phrases = {p: name for name, group in L.TOTALS for p in group}
        found: dict[str, list[tuple[str, Value]]] = {}
        for rows in self.rows:
            for row in rows:
                if table_end is not None and (row.page, row.top + 1) < table_end:
                    continue
                for segment in row.segments:
                    if id(segment) in self.used:
                        continue
                    match = match_label(segment, tuple(phrases))
                    if match is None:
                        continue
                    phrase, rest = match
                    amounts = [
                        s
                        for s in row.segments
                        if s.bbox[0] >= segment.bbox[2] - 1 and has_digit(s.text)
                    ]
                    if amounts:
                        value = whole(max(amounts, key=lambda s: s.bbox[2]))
                    elif rest is not None and has_digit(rest.text) and ":" in segment.text:
                        value = rest
                    else:
                        continue
                    found.setdefault(phrases[phrase], []).append((phrase, value))
        for name, hits in found.items():
            if len(hits) == 1:
                self.put(f"totals.{name}", hits[0][1], "totals")
            elif name == "total_tax":
                explicit = [h for h in hits if h[0] in _EXPLICIT_TAX_TOTAL]
                if len(explicit) == 1:
                    self.put(f"totals.{name}", explicit[0][1], "totals")
                else:
                    self.note(
                        "totals.total_tax",
                        f"{len(hits)} VAT amounts and no single VAT total; they are not added up.",
                    )
            else:
                self.put(f"totals.{name}", hits[-1][1], "totals")
                self.note(f"totals.{name}", f"{len(hits)} occurrences; the last one is kept.")


def extract_fields(content: DocumentContent, classification: Classification) -> FieldExtraction:
    """Printed values of every field the rules can find, for a classified document."""
    kind = classification.document_type
    if kind not in L.HEADER_FIELDS:
        return FieldExtraction(
            document_type=kind,
            fields={},
            line_count=0,
            notes=[
                Note(field_path=None, message=f"No fields are extracted for a {kind} document.")
            ],
        )
    builder = _Builder(content, classification)
    table_end = builder.table()
    builder.header_fields()
    builder.parties()
    builder.totals(table_end)
    return FieldExtraction(
        document_type=kind,
        fields=builder.fields,
        line_count=builder.line_count,
        notes=builder.notes,
    )


def _valid(kind: L.ValueKind, text: str) -> bool:
    if kind in ("id", "date"):
        return has_digit(text)
    if kind == "currency":
        return len(text.split()) == 1 and _CURRENCY.fullmatch(text) is not None
    return bool(text.strip())


def _valid_inline(kind: L.ValueKind, segment: Segment, rest: Value) -> bool:
    """A value printed after its label in the same segment.

    After a ``:`` the value only has to fit its kind. Without ``:``, the text must start like a
    value (a digit for ids and dates, a currency code alone); otherwise the label continues
    ("Date de livraison 12/11/2026" is not an invoice date).
    """
    label_part = segment.text[: len(segment.text) - len(rest.text)]
    if ":" in label_part:
        return _valid(kind, rest.text)
    first = rest.text.split()[0]
    if kind in ("id", "date"):
        return has_digit(first)
    if kind == "currency":
        return _valid(kind, rest.text)
    return False


def _starts_inside_word(segment: Segment, value: Value) -> bool:
    return not any(
        value.text.startswith(word.text) and value.bbox[0] == word.bbox[0] for word in segment.words
    )


def _header_columns(row: Row, columns: dict[str, tuple[str, ...]]) -> list[Column]:
    found: dict[str, Column] = {}
    for segment in row.segments:
        for name, phrases in columns.items():
            if name not in found and segment.norm in phrases:
                found[name] = Column(name, segment.bbox[0], segment.bbox[2])
                break
    return sorted(found.values(), key=lambda c: c.x0)


def _cells(row: Row, columns: list[Column]) -> dict[str, list[Segment]]:
    cells: dict[str, list[Segment]] = {}
    for segment in row.segments:
        x0, x1 = segment.bbox[0], segment.bbox[2]
        overlaps = [(min(x1, c.x1 + 2) - max(x0, c.x0 - 2), c) for c in columns]
        overlap, column = max(overlaps, key=lambda item: item[0])
        if overlap <= 0:
            centre = (x0 + x1) / 2
            distance, column = min((abs(centre - (c.x0 + c.x1) / 2), c) for c in columns)
            if distance > 30:
                continue
        cells.setdefault(column.name, []).append(segment)
    return cells


def _ends_table(row: Row) -> bool:
    """A totals label (without digits in its cell) or a page number such as ``Page 1/2``."""
    ends = L.TABLE_END_WORDS + tuple(p for _, group in L.TOTALS for p in group)
    for segment in row.segments:
        text = segment.norm
        if _PAGE_NUMBER.fullmatch(text):
            return True
        if has_digit(text):
            continue
        if any(text == phrase or text.startswith(phrase + " ") for phrase in ends):
            return True
    return False
