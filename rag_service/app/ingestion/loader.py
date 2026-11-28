"""Contract input layer: page-aware document sources (text files, PDFs, samples)."""

import json
import re
from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

PAGE_MARKER_RE = re.compile(r"<<<PAGE\s+(\d+)>>>")
_SAMPLE_NAME_RE = re.compile(r"^[A-Za-z0-9_-]+\.txt$")


@dataclass
class Page:
    number: int
    text: str


class DocumentSource(ABC):
    """Anything that can yield the ordered pages of a contract."""

    @abstractmethod
    def load(self, contract_id: str) -> List[Page]:
        raise NotImplementedError


def parse_marked_text(text: str) -> List[Page]:
    """Split text on '<<<PAGE {n}>>>' markers into pages.

    Text found before the first marker is kept by prepending it to the first page.
    Raises ValueError when no marker is present.
    """
    matches = list(PAGE_MARKER_RE.finditer(text))
    if not matches:
        raise ValueError("no '<<<PAGE n>>>' markers found in text")
    pages: List[Page] = []
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        pages.append(Page(number=int(m.group(1)), text=text[m.end():end].strip()))
    preamble = text[: matches[0].start()].strip()
    if preamble:
        first = pages[0]
        first.text = (preamble + "\n" + first.text).strip()
    return pages


class TextFileSource(DocumentSource):
    def __init__(self, path: Union[str, Path]):
        self.path = Path(path)

    def load(self, contract_id: str) -> List[Page]:
        return parse_marked_text(self.path.read_text(encoding="utf-8"))


class PyMuPDFSource(DocumentSource):
    """PDF source; PyMuPDF (fitz) is imported only when load() runs."""

    def __init__(
        self,
        pdf_path: Optional[Union[str, Path]] = None,
        pdf_bytes: Optional[bytes] = None,
    ):
        if pdf_path is None and pdf_bytes is None:
            raise ValueError("either pdf_path or pdf_bytes is required")
        self.pdf_path = Path(pdf_path) if pdf_path is not None else None
        self.pdf_bytes = pdf_bytes

    def load(self, contract_id: str) -> List[Page]:
        try:
            import fitz  # type: ignore
        except ImportError as exc:
            raise ImportError(
                "PyMuPDF is required to read PDF contracts (pip install pymupdf)"
            ) from exc
        if fitz is None:  # defensive: module masked as unavailable
            raise ImportError("PyMuPDF is required to read PDF contracts")
        if self.pdf_bytes is not None:
            doc = fitz.open(stream=self.pdf_bytes, filetype="pdf")
        else:
            doc = fitz.open(str(self.pdf_path))
        try:
            return [
                Page(number=index, text=page.get_text("text"))
                for index, page in enumerate(doc, start=1)
            ]
        finally:
            doc.close()


def resolve_sample_path(samples_dir: Union[str, Path], file_name: str) -> Path:
    """Resolve a bare sample file name inside samples_dir, rejecting anything else."""
    if not isinstance(file_name, str) or not _SAMPLE_NAME_RE.match(file_name):
        raise ValueError(f"invalid sample file name: {file_name!r}")
    base = Path(samples_dir).resolve()
    candidate = (base / file_name).resolve()
    try:
        candidate.relative_to(base)
    except ValueError:
        raise ValueError(f"sample path escapes samples directory: {file_name!r}")
    if not candidate.is_file():
        raise ValueError(f"sample file not found: {file_name!r}")
    return candidate


class SampleSource(DocumentSource):
    def __init__(self, samples_dir: Union[str, Path], file_name: str):
        self.samples_dir = Path(samples_dir)
        self.file_name = file_name

    def load(self, contract_id: str) -> List[Page]:
        path = resolve_sample_path(self.samples_dir, self.file_name)
        return TextFileSource(path).load(contract_id)


def load_manifest(samples_dir: Union[str, Path]) -> List[Dict[str, Any]]:
    path = Path(samples_dir) / "manifest.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    return list(data["contracts"])


def load_pages(source: DocumentSource, contract_id: str) -> List[Page]:
    return source.load(contract_id)
