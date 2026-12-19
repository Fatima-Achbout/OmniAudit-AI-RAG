"""OCR engine used by doc_service: RapidOCR running PaddleOCR's PP-OCRv6 models on ONNX Runtime.

See docs/decisions/ocr_engine.md for the comparison with PaddleOCR. The engine is loaded on
first use (a few seconds) and then reused; the models ship inside the ``rapidocr`` package, so
nothing is downloaded at runtime.
"""

import threading
from collections.abc import Sequence
from functools import lru_cache

import numpy as np

from doc_service.app.extraction.ocr import OcrWord

PIXEL_BOX = tuple[float, float, float, float]

MODEL = {"ocr_version": "PP-OCRv6", "model_type": "small", "lang_type": "ch"}
"""Pinned so that a library upgrade cannot silently change the models.

``ch`` is PaddleOCR's default multilingual model (Chinese, English and Latin letters with
accents); it read French accents correctly on every sample.
"""


class RapidOcrEngine:
    name = "rapidocr"

    def __init__(self) -> None:
        from rapidocr import ModelType, OCRVersion, RapidOCR  # heavy import, done once

        version = OCRVersion(MODEL["ocr_version"])
        model_type = ModelType(MODEL["model_type"])
        self._ocr = RapidOCR(
            params={
                "Global.log_level": "error",
                "Det.ocr_version": version,
                "Det.model_type": model_type,
                "Rec.ocr_version": version,
                "Rec.model_type": model_type,
            }
        )
        self._lock = threading.Lock()

    def recognize(self, image: np.ndarray) -> list[list[OcrWord]]:
        # One engine is shared by the API's worker threads; RapidOCR does not document its
        # pipeline as thread-safe, so pages are recognised one at a time.
        with self._lock:
            result = self._ocr(image, return_word_box=True)
        if not result.txts:
            return []
        lines = []
        for text, line_quad, score, words in zip(
            result.txts, result.boxes, result.scores, result.word_results, strict=True
        ):
            lines.append(_line_words(text, _bounds(line_quad), float(score), words))
        return lines


def _line_words(text: str, line_box: PIXEL_BOX, score: float, words) -> list[OcrWord]:
    """Words of a line with their own boxes, or an even split of the line box if missing."""
    if words and all(box is not None for _, _, box in words):
        return [OcrWord(word, _bounds(box), float(s)) for word, s, box in words]
    return split_line(text, line_box, score)


def split_line(text: str, box: PIXEL_BOX, score: float) -> list[OcrWord]:
    """Approximate word boxes: the line box divided in proportion to the characters."""
    x0, y0, x1, y1 = box
    tokens = text.split()
    if not tokens:
        return []
    per_char = (x1 - x0) / len(text.strip())
    words, position = [], text.strip()
    offset = 0
    for token in tokens:
        start = position.index(token, offset)
        offset = start + len(token)
        words.append(OcrWord(token, (x0 + start * per_char, y0, x0 + offset * per_char, y1), score))
    return words


def _bounds(points: Sequence[Sequence[float]]) -> PIXEL_BOX:
    xs = [float(p[0]) for p in points]
    ys = [float(p[1]) for p in points]
    return (min(xs), min(ys), max(xs), max(ys))


@lru_cache(maxsize=1)
def default_engine() -> RapidOcrEngine:
    """The shared engine, created on first use."""
    return RapidOcrEngine()
