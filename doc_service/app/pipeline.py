"""One PDF in, one ``ExtractionResult`` out: read, classify, find fields, type and check them."""

from dataclasses import dataclass

from doc_service.app.classification.classifier import classify
from doc_service.app.extraction.document import read_document
from doc_service.app.extraction.models import DocumentContent
from doc_service.app.extraction.ocr import OcrEngine
from doc_service.app.fields.extract import extract_fields
from doc_service.app.schemas.result import ExtractionResult
from doc_service.app.validation.build import build_result


@dataclass(frozen=True)
class Processed:
    content: DocumentContent
    """Pages as read (native text or OCR), for the page text endpoint."""
    result: ExtractionResult


def run_pipeline(data: bytes, document_id: str, *, engine: OcrEngine | None = None) -> Processed:
    """Full extraction of a PDF. Scanned pages go through OCR (``engine``, default RapidOCR).

    Raises ``ExtractionError`` (``app/extraction/errors.py``) if the PDF cannot be read.
    """
    content = read_document(data, engine=engine)
    classification = classify(content)
    extraction = extract_fields(content, classification)
    return Processed(content, build_result(document_id, content, classification, extraction))


def process_pdf(
    data: bytes, document_id: str, *, engine: OcrEngine | None = None
) -> ExtractionResult:
    """``ExtractionResult`` of a PDF (see ``run_pipeline``)."""
    return run_pipeline(data, document_id, engine=engine).result
