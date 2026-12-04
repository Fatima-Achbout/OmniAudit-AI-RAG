"""FATURA: an external check of doc_service on invoices it was not developed on.

FATURA (Limam, Dhiaf, Kessentini, 2023; https://zenodo.org/records/10371464, CC BY 4.0) holds
10,000 synthetic English invoice images drawn from 50 templates, with box and text annotations
of 24 classes. None of its layouts was drawn by this project. See ``docs/fatura.md`` for the
protocol; this module holds the parts fixed before the single run:

- ``download``: fetch the archive from Zenodo, check its MD5, extract it **outside the
  repository** (images are never committed);
- the sample: ``PER_TEMPLATE`` instances per template, drawn with ``SEED``;
- the truth: values read from FATURA's own annotation texts by fixed rules
  (``truth_from_annotation``), with the reason when an annotated field is not scored;
- ``prepare``: write ``data/fatura/manifest.json`` (sample, SHA-256 of every image and
  annotation, truth), which is committed **before** the run and checked by the evaluation.

Usage, from the repository root::

    python -m doc_service.tools.fatura download --root <folder outside the repository>
    python -m doc_service.tools.fatura prepare --root <folder>/invoices_dataset_final
"""

import argparse
import hashlib
import json
import random
import re
import urllib.request
import zipfile
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from pathlib import Path

import pymupdf

ARCHIVE_URL = "https://zenodo.org/api/records/10371464/files/FATURA2.zip/content"
ARCHIVE_NAME = "FATURA2.zip"
ARCHIVE_MD5 = "4c9404462f22c5241eb1a290a02eb2a2"
DATASET_DIR = "invoices_dataset_final"
IMAGES = "images"
ANNOTATIONS = "Annotations/Original_Format"
SOURCE = {
    "name": "FATURA",
    "authors": "Mahmoud Limam, Marwa Dhiaf, Yousri Kessentini",
    "record": "https://zenodo.org/records/10371464",
    "doi": "10.5281/zenodo.10371464",
    "licence": "CC BY 4.0",
    "archive": ARCHIVE_NAME,
    "archive_md5": ARCHIVE_MD5,
}

TEMPLATES = range(1, 51)
INSTANCES = 200
PER_TEMPLATE = 2
SEED = 20261204
MANIFEST = Path(__file__).resolve().parents[1] / "data" / "fatura" / "manifest.json"

_MONTHS = {
    name: number
    for number, name in enumerate(
        ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"),
        start=1,
    )
}
_AMOUNT = r"(\d+(?:\.\d+)?)"
_CURRENCY = r"(?:\s*(\S+))?"
_DATE = r"(\d{2})-([A-Z][a-z]{2})-(\d{4})"
_RULES = {
    "NUMBER": re.compile(r"^(?:INVOICE\s*#|INVOICE\s+ID|Invoice\s+number)\s*(\S+)$"),
    "DATE": re.compile(rf"^(?:Invoice\s+)?Date\s*:\s*{_DATE}$"),
    "DUE_DATE": re.compile(rf"^Due\s+Date\s*:\s*{_DATE}$"),
    "PO_NUMBER": re.compile(r"^PO\s+Number\s*:\s*(\S+)$"),
    "SELLER_NAME": re.compile(r"^([^\n:]+)$"),
    "BUYER": re.compile(r"^(?:Bill\s+to|Buyer)\s*:\s*([^\n]+)"),
    "BILL_TO": re.compile(r"^BILL_TO:\s*\n([^\n]+)"),
    "TOTAL": re.compile(rf"^(TOTAL|BALANCE DUE)\s*:\s*{_AMOUNT}{_CURRENCY}$"),
    "SUB_TOTAL": re.compile(rf"^SUB_TOTAL\s*:\s*{_AMOUNT}{_CURRENCY}$"),
    "TAX": re.compile(rf"^TAX\s*:\s*VAT\s*\(\d+(?:\.\d+)?%\)\s*:\s*{_AMOUNT}{_CURRENCY}$"),
}
"""How each annotation text is read. A text that does not match is not scored (reason kept)."""
_CURRENCY_MARK = re.compile(r"\b(?:EUR|USD|GBP|INR|CAD|AUD|CHF|JPY|MAD)\b|[$€£₹¥]")
"""Currency codes and signs looked for in the page text (``OTHER``) around the totals' code."""


@dataclass(frozen=True)
class Truth:
    expected: dict[str, str]
    """Field path -> value in the contract's JSON form (ISO dates, decimal strings)."""
    excluded: dict[str, str]
    """Field path -> why an annotated field is not scored."""


def text_of(annotation: dict, key: str) -> str | None:
    """Annotated text of one class, or ``None`` when the class is empty or has no text."""
    item = annotation.get(key)
    if isinstance(item, dict) and isinstance(item.get("text"), str) and item["text"].strip():
        return item["text"].strip()
    return None


def iso_date(day: str, month: str, year: str) -> str | None:
    if month not in _MONTHS:
        return None
    return f"{year}-{_MONTHS[month]:02d}-{day}"


def truth_from_annotation(annotation: dict) -> Truth:
    """Expected values of the invoice fields FATURA annotates, read by the fixed rules."""
    expected: dict[str, str] = {}
    excluded: dict[str, str] = {}
    found: dict[str, re.Match[str]] = {}
    for key, rule in _RULES.items():
        text = text_of(annotation, key)
        if text is None:
            continue
        match = rule.match(text)
        if match is None:
            excluded[_PATHS[key]] = f"annotation not read: {text!r}"
        else:
            found[key] = match

    if "NUMBER" in found:
        expected["document.invoice_number"] = found["NUMBER"].group(1)
    for key, path in (("DATE", "document.invoice_date"), ("DUE_DATE", "document.due_date")):
        if key in found:
            value = iso_date(*found[key].groups())
            if value is None:
                excluded[path] = f"unknown month in {found[key].group(0)!r}"
            else:
                expected[path] = value
    if "PO_NUMBER" in found:
        expected["document.po_reference"] = found["PO_NUMBER"].group(1)
    if "SELLER_NAME" in found:
        expected["document.supplier.name"] = _collapse(found["SELLER_NAME"].group(1))

    buyers = [found[key].group(1) for key in ("BUYER", "BILL_TO") if key in found]
    if len(buyers) == 1:
        expected["document.buyer.name"] = _collapse(buyers[0])
    elif len(buyers) > 1:
        excluded["document.buyer.name"] = "two buyer blocks (Bill to and BILL_TO)"

    currencies: set[str] = set()
    if "TOTAL" in found:
        label, amount, currency = found["TOTAL"].groups()
        currencies.add(currency or "")
        if label == "TOTAL":
            expected["document.totals.total_incl_tax"] = amount
        else:
            excluded["document.totals.total_incl_tax"] = "labelled BALANCE DUE, not a total"
    if "SUB_TOTAL" in found:
        amount, currency = found["SUB_TOTAL"].groups()
        currencies.add(currency or "")
        if text_of(annotation, "DISCOUNT") is None:
            expected["document.totals.total_excl_tax"] = amount
        else:
            excluded["document.totals.total_excl_tax"] = "discount after the subtotal"
    if "TAX" in found:
        amount, currency = found["TAX"].groups()
        currencies.add(currency or "")
        if any(key.startswith("GST") and text_of(annotation, key) for key in annotation):
            excluded["document.totals.total_tax"] = "GST lines next to the VAT line"
        else:
            expected["document.totals.total_tax"] = amount

    codes = {c for c in currencies if re.fullmatch(r"[A-Z]{3}", c)}
    if len(codes) == 1 and codes == currencies:
        code = codes.pop()
        others = set(_CURRENCY_MARK.findall(text_of(annotation, "OTHER") or "")) - {code}
        if others:
            shown = ", ".join(sorted(others))
            excluded["document.currency"] = f"another currency printed elsewhere ({shown})"
        else:
            expected["document.currency"] = code
    elif currencies:
        shown = ", ".join(sorted(c or "none" for c in currencies))
        excluded["document.currency"] = f"no single ISO code printed ({shown})"
    for path in excluded:
        expected.pop(path, None)
    return Truth(expected, excluded)


_PATHS = {
    "NUMBER": "document.invoice_number",
    "DATE": "document.invoice_date",
    "DUE_DATE": "document.due_date",
    "PO_NUMBER": "document.po_reference",
    "SELLER_NAME": "document.supplier.name",
    "BUYER": "document.buyer.name",
    "BILL_TO": "document.buyer.name",
    "TOTAL": "document.totals.total_incl_tax",
    "SUB_TOTAL": "document.totals.total_excl_tax",
    "TAX": "document.totals.total_tax",
}


def same_value(path: str, expected: str, found: str | None) -> bool:
    """Amounts compare as numbers (``14.8`` = ``14.80``); other values as printed, spaces
    collapsed."""
    if found is None:
        return False
    if path.startswith("document.totals."):
        try:
            return Decimal(expected) == Decimal(found)
        except InvalidOperation:
            return False
    return _collapse(expected) == _collapse(found)


def _collapse(text: str) -> str:
    return " ".join(text.split())


def sample() -> list[tuple[int, int]]:
    """(template, instance) pairs of the sample, fixed by ``SEED``."""
    rng = random.Random(SEED)
    return [
        (template, instance)
        for template in TEMPLATES
        for instance in sorted(rng.sample(range(INSTANCES), PER_TEMPLATE))
    ]


def document_id(template: int, instance: int) -> str:
    return f"FATURA-T{template:02d}-I{instance:03d}"


def file_stem(template: int, instance: int) -> str:
    return f"Template{template}_Instance{instance}"


def image_to_pdf(image: bytes) -> bytes:
    """One image-only PDF page, one point per image pixel (FATURA images are 595 x 841)."""
    pixels = pymupdf.Pixmap(image)
    rect = pymupdf.Rect(0, 0, pixels.width, pixels.height)
    with pymupdf.open() as pdf:
        page = pdf.new_page(width=rect.width, height=rect.height)
        page.insert_image(rect, stream=image)
        return pdf.tobytes()


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_manifest(root: Path) -> dict:
    documents = []
    for template, instance in sample():
        stem = file_stem(template, instance)
        image = root / IMAGES / f"{stem}.jpg"
        annotation_path = root / ANNOTATIONS / f"{stem}.json"
        annotation = json.loads(annotation_path.read_text(encoding="utf-8"))
        truth = truth_from_annotation(annotation)
        documents.append(
            {
                "document_id": document_id(template, instance),
                "template": template,
                "instance": instance,
                "image": f"{IMAGES}/{stem}.jpg",
                "image_sha256": sha256(image),
                "annotation": f"{ANNOTATIONS}/{stem}.json",
                "annotation_sha256": sha256(annotation_path),
                "expected": dict(sorted(truth.expected.items())),
                "excluded": dict(sorted(truth.excluded.items())),
            }
        )
    return {
        "source": SOURCE,
        "sample": {"templates": len(TEMPLATES), "per_template": PER_TEMPLATE, "seed": SEED},
        "documents": documents,
    }


def load_manifest(path: Path = MANIFEST) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def check_files(manifest: dict, root: Path) -> list[str]:
    """Documents whose image or annotation differs from the frozen manifest."""
    changed = []
    for doc in manifest["documents"]:
        for key in ("image", "annotation"):
            path = root / doc[key]
            if not path.is_file() or sha256(path) != doc[f"{key}_sha256"]:
                changed.append(f"{doc['document_id']}: {doc[key]}")
    return changed


def download(target: Path) -> Path:
    """Fetch and check the archive, then extract it into ``target``; returns the data root."""
    target.mkdir(parents=True, exist_ok=True)
    archive = target / ARCHIVE_NAME
    if not archive.is_file():
        print(f"downloading {ARCHIVE_URL} (690.7 MB) ...")
        urllib.request.urlretrieve(ARCHIVE_URL, archive)
    md5 = hashlib.md5(usedforsecurity=False)
    with archive.open("rb") as stream:
        while chunk := stream.read(1 << 20):
            md5.update(chunk)
    digest = md5.hexdigest()
    if digest != ARCHIVE_MD5:
        raise SystemExit(f"{archive}: MD5 {digest}, expected {ARCHIVE_MD5}")
    with zipfile.ZipFile(archive) as content:
        for name in content.namelist():
            if name.startswith(("/", "\\")) or ".." in Path(name).parts:
                raise SystemExit(f"unsafe path in the archive: {name}")
        content.extractall(target)
    return target / DATASET_DIR


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    get = sub.add_parser("download", help="fetch, check and extract the archive")
    get.add_argument("--root", type=Path, required=True, help="folder outside the repository")
    prep = sub.add_parser("prepare", help="write data/fatura/manifest.json")
    prep.add_argument("--root", type=Path, required=True, help=f"the {DATASET_DIR} folder")
    args = parser.parse_args()
    if args.command == "download":
        print(f"data root: {download(args.root)}")
        return
    manifest = build_manifest(args.root)
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(manifest, ensure_ascii=False, indent=1) + "\n"
    MANIFEST.write_text(text, encoding="utf-8", newline="\n")
    scored = sum(len(doc["expected"]) for doc in manifest["documents"])
    print(f"{MANIFEST}: {len(manifest['documents'])} documents, {scored} values to score")


if __name__ == "__main__":
    main()
