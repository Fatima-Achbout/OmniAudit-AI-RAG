"""Page layout for field extraction: segments, visual rows and label matching.

A segment is one text line of the reading layer (a run of words: a cell, a label, a value).
Rows are rebuilt from geometry, because OCR returns lines out of left-to-right order and a
slightly skewed scan moves a value a few points above or below its label.
"""

import re
import statistics
from dataclasses import dataclass

from doc_service.app.classification.rules import normalise
from doc_service.app.extraction.models import DocumentContent, Word
from doc_service.app.schemas.evidence import BBox, TextSource

ROW_TOLERANCE = 0.5
"""Two segments share a row if their vertical centres differ by less than this many line
heights (a 0.6° skew moves the right end of a row about 5 pt; rows are 14 pt or more apart)."""

_TOKEN = re.compile(r"[^\W_]+|#")
"""Label tokens; ``#`` stands for "number" like ``N°`` (``PO #`` is ``po n``)."""
_LABEL_PUNCTUATION = " :°º#."
"""Characters that end a label (``N°``, ``No.``, ``#``, ``:``) and never start its value."""


@dataclass(frozen=True)
class Segment:
    page: int
    words: tuple[Word, ...]
    source: TextSource

    @property
    def text(self) -> str:
        return " ".join(word.text for word in self.words)

    @property
    def bbox(self) -> BBox:
        """Box used for layout (rows, columns, alignment): on the straightened page for the OCR
        of a skewed scan, see ``Word.layout_bbox``."""
        return union(word.layout_box for word in self.words)

    @property
    def page_bbox(self) -> BBox:
        """Box on the page as displayed: the one reported as evidence."""
        return union(word.bbox for word in self.words)

    @property
    def norm(self) -> str:
        return normalise(self.text)

    @property
    def height(self) -> float:
        return self.bbox[3] - self.bbox[1]

    @property
    def centre_y(self) -> float:
        return (self.bbox[1] + self.bbox[3]) / 2

    @property
    def confidence(self) -> float:
        return min(word.confidence for word in self.words)


@dataclass(frozen=True)
class Row:
    page: int
    segments: tuple[Segment, ...]
    """Left to right."""

    @property
    def top(self) -> float:
        return min(segment.bbox[1] for segment in self.segments)

    @property
    def bottom(self) -> float:
        return max(segment.bbox[3] for segment in self.segments)


@dataclass(frozen=True)
class Value:
    """Printed value found for a field: its text, words' box, page and reading confidence."""

    text: str
    bbox: BBox
    page: int
    source: TextSource
    confidence: float


def union(boxes) -> BBox:
    boxes = list(boxes)
    return (
        min(b[0] for b in boxes),
        min(b[1] for b in boxes),
        max(b[2] for b in boxes),
        max(b[3] for b in boxes),
    )


def page_rows(content: DocumentContent) -> list[list[Row]]:
    """Visual rows of every page, top to bottom; segments in a row left to right."""
    result = []
    for page in content.pages:
        segments = [
            Segment(page.number, tuple(line.words), page.text_source) for line in page.lines
        ]
        result.append(_rows(segments))
    return result


def _rows(segments: list[Segment]) -> list[Row]:
    if not segments:
        return []
    height = statistics.median(segment.height for segment in segments)
    groups: list[list[Segment]] = []
    for segment in sorted(segments, key=lambda s: s.centre_y):
        if groups:
            centre = statistics.median(s.centre_y for s in groups[-1])
            if abs(segment.centre_y - centre) < ROW_TOLERANCE * height:
                groups[-1].append(segment)
                continue
        groups.append([segment])
    return [Row(group[0].page, tuple(sorted(group, key=lambda s: s.bbox[0]))) for group in groups]


def match_label(segment: Segment, phrases: tuple[str, ...]) -> tuple[str, Value | None] | None:
    """Longest phrase found at the start of the segment, with the text that follows it.

    The value after the label may start inside a word (``ICE:001234567000089`` read as one word
    by OCR); its box is then cut in proportion to the characters. Label punctuation that
    follows the phrase (``°``, ``:``, ``#``, ``.``) is dropped.
    Returns None if no phrase matches whole tokens at the start.
    """
    tokens = []  # (token, word index, end offset of the token in the word text)
    for index, word in enumerate(segment.words):
        for match in _TOKEN.finditer(word.text):
            if match.group() == "#":
                tokens.append(("n", index, match.end()))
                continue
            for token in normalise(match.group()).split():
                tokens.append((token, index, match.end()))
    best, best_end = None, 0
    for phrase in phrases:
        end = _phrase_end([t[0] for t in tokens], phrase)
        if end and (best is None or len(phrase.replace(" ", "")) > len(best.replace(" ", ""))):
            best, best_end = phrase, end
    if best is None:
        return None
    _, word_index, offset = tokens[best_end - 1]
    return best, _remainder(segment, word_index, offset)


def _phrase_end(tokens: list[str], phrase: str) -> int:
    """Number of leading tokens spelling the phrase, or 0.

    Spaces between the words of the phrase may be missing (OCR reads ``BonN°`` for
    ``Bon N°``), but the phrase must end exactly at the end of a token: ``bon n`` matches
    ``bonn`` and not ``bonne``.
    """
    target = phrase.replace(" ", "")
    spelled = ""
    for count, token in enumerate(tokens, start=1):
        spelled += token
        if spelled == target:
            return count
        if not target.startswith(spelled):
            return 0
    return 0


def _remainder(segment: Segment, word_index: int, offset: int) -> Value | None:
    """Text after character ``offset`` of word ``word_index``, without label punctuation."""
    words: list[tuple[str, BBox, float]] = []
    first = segment.words[word_index]
    rest = first.text[offset:]
    if rest.strip(_LABEL_PUNCTUATION):
        x0, y0, x1, y1 = first.bbox
        per_char = (x1 - x0) / len(first.text)
        start = offset + len(rest) - len(rest.lstrip(_LABEL_PUNCTUATION))
        box = (round(x0 + start * per_char, 2), y0, x1, y1)
        words.append((first.text[start:], box, first.confidence))
    for word in segment.words[word_index + 1 :]:
        words.append((word.text, word.bbox, word.confidence))
    while words and not words[0][0].strip(_LABEL_PUNCTUATION):
        words.pop(0)
    if words and words[0][0][0] in _LABEL_PUNCTUATION:
        text, box, confidence = words[0]
        words[0] = (text.lstrip(_LABEL_PUNCTUATION), box, confidence)
    if not words:
        return None
    return Value(
        text=" ".join(text for text, _, _ in words),
        bbox=union(box for _, box, _ in words),
        page=segment.page,
        source=segment.source,
        confidence=min(confidence for _, _, confidence in words),
    )


def after_colon(segment: Segment) -> Value | None:
    """Text after the first ``:`` of the segment (``ICE ent. : 001…`` gives ``001…``)."""
    for index, word in enumerate(segment.words):
        offset = word.text.find(":")
        if offset >= 0:
            return _remainder(segment, index, offset + 1)
    return None


def after_last_colon(segment: Segment) -> Value | None:
    """Text after the last ``:`` of the segment (``TAX:VAT (9.74%): 27.78`` gives ``27.78``)."""
    for index in range(len(segment.words) - 1, -1, -1):
        offset = segment.words[index].text.rfind(":")
        if offset >= 0:
            return _remainder(segment, index, offset + 1)
    return None


def whole(segment: Segment) -> Value:
    """The full segment as a value (with its box on the page as displayed)."""
    return Value(segment.text, segment.page_bbox, segment.page, segment.source, segment.confidence)


def label_key(text: str) -> str:
    """Normalised text without spaces, ``#`` read as ``n``: how column labels are compared, so
    that ``U.M.`` is ``UM`` and ``#`` is ``N°`` (the same tolerance as ``match_label``)."""
    return normalise(text.replace("#", " n ")).replace(" ", "")


def has_digit(text: str) -> bool:
    return any(char.isdigit() for char in text)
