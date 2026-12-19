"""Entry point of the reading layer: native text where it exists, OCR for scanned pages."""

from doc_service.app.extraction.models import DocumentContent
from doc_service.app.extraction.native import read_pdf
from doc_service.app.extraction.ocr import OcrEngine, apply_ocr


def read_document(data: bytes, *, engine: OcrEngine | None = None) -> DocumentContent:
    """Read every page of a PDF; scanned pages go through OCR.

    ``engine`` defaults to the shared RapidOCR engine, loaded only if a page needs OCR.
    Raises ``ExtractionError`` for unreadable files or an OCR failure.
    """
    content = read_pdf(data)
    if not content.needs_ocr:
        return content
    if engine is None:
        from doc_service.app.extraction.engines import default_engine

        engine = default_engine()
    return apply_ocr(data, content, engine)
