"""OCR of scanned pages, independent of the OCR engine.

Each scanned page is rendered as displayed (rotation applied) and given to an ``OcrEngine``.
Boxes come back in image pixels and are converted to PDF points, so that OCR words follow the
same contract as native words. Native and blank pages are left unchanged.
"""

from dataclasses import dataclass
from typing import Protocol

import numpy as np
import pymupdf

from doc_service.app.extraction.deskew import straighten
from doc_service.app.extraction.errors import ExtractionError
from doc_service.app.extraction.models import DocumentContent, PageContent, TextLine, Word
from doc_service.app.extraction.native import clean_word

OCR_DPI = 200
"""Rendering resolution. Office scans are usually 150 to 300 dpi."""

PIXEL_BOX = tuple[float, float, float, float]


@dataclass(frozen=True)
class OcrWord:
    """A word found by an engine: text, axis-aligned box in image pixels, score from 0 to 1."""

    text: str
    box: PIXEL_BOX
    confidence: float


class OcrEngine(Protocol):
    """What ``doc_service`` needs from an OCR engine."""

    name: str

    def recognize(self, image: np.ndarray) -> list[list[OcrWord]]:
        """Text lines (each a list of words in reading order) of an RGB image (H x W x 3)."""
        ...


def apply_ocr(
    data: bytes, content: DocumentContent, engine: OcrEngine, *, dpi: int = OCR_DPI
) -> DocumentContent:
    """Read the scanned pages of ``content`` (built by ``read_pdf`` from the same ``data``)."""
    if not content.needs_ocr:
        return content
    pages = list(content.pages)
    with pymupdf.open(stream=data, filetype="pdf") as document:
        if document.page_count != content.page_count:
            raise ValueError("content was not read from this PDF")
        for index, page in enumerate(pages):
            if page.kind == "scanned" and page.text_source != "ocr":  # same test as needs_ocr
                pages[index] = ocr_page(document[index], page, engine, dpi=dpi)
    return DocumentContent(pages=pages)


def ocr_page(
    pdf_page: pymupdf.Page, page: PageContent, engine: OcrEngine, *, dpi: int = OCR_DPI
) -> PageContent:
    """Replace the (empty or nearly empty) text of a scanned page by the OCR result.

    A skewed page is straightened first (``deskew.py``): each word keeps its box on the page
    as scanned (``bbox``) and its box on the straightened page (``layout_bbox``).
    """
    pixmap = pdf_page.get_pixmap(dpi=dpi, colorspace=pymupdf.csRGB, alpha=False)
    image = np.frombuffer(pixmap.samples, dtype=np.uint8).reshape(pixmap.height, pixmap.width, 3)
    straight = straighten(image)
    try:
        found = engine.recognize(straight.image)
    except Exception as exc:  # an engine failure must not look like an empty page
        raise ExtractionError(
            "ocr_failed", f"OCR failed on page {page.number} ({engine.name})."
        ) from exc

    # Rendering keeps the page proportions: one scale per axis is exact even after rounding.
    scale_x, scale_y = page.width / pixmap.width, page.height / pixmap.height

    def points(box: PIXEL_BOX) -> PIXEL_BOX:
        return _to_points(box, scale_x, scale_y, page.width, page.height)

    lines = []
    for ocr_line in found:
        words = []
        for word in ocr_line:
            text = clean_word(word.text)
            if not text:
                continue
            confidence = round(min(max(float(word.confidence), 0.0), 1.0), 4)
            words.append(
                Word(
                    text=text,
                    bbox=points(straight.to_original(word.box)),
                    confidence=confidence,
                    layout_bbox=points(word.box) if straight.skew else None,
                )
            )
        if words:
            lines.append(TextLine(words=words, bbox=_union([w.bbox for w in words])))

    # Same order as native pages: by bottom edge, then left edge (on the straightened page).
    def order(line: TextLine) -> tuple[float, float]:
        box = _union([word.layout_box for word in line.words])
        return round(box[3], 1), box[0]

    lines.sort(key=order)
    # Built anew (not model_copy) so that the page rules are validated.
    return PageContent(**{**dict(page), "lines": lines, "text_source": "ocr"})


def _to_points(box: PIXEL_BOX, sx: float, sy: float, width: float, height: float) -> PIXEL_BOX:
    x0, y0, x1, y1 = box
    x0, x1 = sorted((x0 * sx, x1 * sx))
    y0, y1 = sorted((y0 * sy, y1 * sy))
    x0, x1 = min(max(x0, 0.0), width), min(max(x1, 0.0), width)
    y0, y1 = min(max(y0, 0.0), height), min(max(y1, 0.0), height)
    return (round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2))


def _union(boxes: list[PIXEL_BOX]) -> PIXEL_BOX:
    return (
        min(b[0] for b in boxes),
        min(b[1] for b in boxes),
        max(b[2] for b in boxes),
        max(b[3] for b in boxes),
    )
