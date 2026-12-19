# Reading layer: native PDF text and OCR (steps 3 and 4)

`read_document` (`app/extraction/document.py`) reads a PDF given as bytes and returns a
`DocumentContent` (`app/extraction/models.py`): for every page, its size, its kind, where its
text comes from, and its text lines with the words, boxes and confidence. This is internal to
`doc_service`; the other services receive the document JSON of
[document_contract.md](document_contract.md), built from it at later steps.

```python
from doc_service.app.extraction.document import read_document

content = read_document(pdf_bytes)
page = content.pages[0]
page.kind  # "native" | "scanned" | "blank"
page.text_source  # "native_text" | "ocr"
page.text  # plain text, one line per text line
page.words[0]  # Word(text="Facture", bbox=(x0, y0, x1, y1), confidence=1.0)
```

1. `read_pdf` (`native.py`) reads the text layer of every page with PyMuPDF and sets the
   page kind.
2. If a page is `scanned`, `apply_ocr` (`ocr.py`) renders it at 200 dpi and gives the image to
   the OCR engine (`engines.py`, RapidOCR with PaddleOCR's PP-OCRv6 models, see
   [decisions/ocr_engine.md](decisions/ocr_engine.md)). Native and blank pages are not
   rendered, and a native PDF never loads the engine.
3. Before OCR, a scanned page is **straightened** (`deskew.py`): its skew is estimated from the
   image (projection profile: the angle at which the rows of ink are sharpest, searched within
   ±5° by 0.25° then 0.02° steps) and the image is rotated back if the skew is 0.1° or more.
   On a test page the estimate is within 0.1° of the true angle; it takes about 45 ms per
   page. A 2.5° skew moves the right end of a 500 pt wide table by about 22 pt, more than the
   distance between two rows, so without this step table rows can no longer be rebuilt.

## Coordinates

Same as the contract: PDF points, origin at the top-left of the page **as displayed**
(page rotation applied), boxes clipped to the page and rounded to 0.01 pt, pages numbered
from 1. For a page rotated by 90°, `width` and `height` are those of the displayed page. OCR
boxes are converted from image pixels to points, so native and OCR words share one system.

On a straightened scan every OCR word has two boxes: `bbox`, mapped back onto the page **as
scanned** (the one that goes into the contract as evidence, so it frames the word where a
reviewer sees it), and `layout_bbox`, on the straightened page (used only to rebuild rows and
columns at step 6). On a native page or a straight scan `layout_bbox` is `None`. On a skewed
page, `bbox` is the axis-aligned envelope of the rotated word, so it is slightly taller than
the word.

## Text cleanup

Every word, native or OCR, is normalised to Unicode NFC. Non-breaking spaces (U+00A0,
U+2007, U+202F, common in French amounts such as `6 190,00`) become ordinary spaces. Soft
hyphens, zero-width characters, the BOM and control characters are removed. Typographic
ligatures (`ﬁ`, `ﬂ`) are expanded to their letters.

## Page kind

| Kind | Rule | Text source |
|---|---|---|
| `native` | at least 20 characters of text, or some text and no large image | `native_text` |
| `scanned` | fewer than 20 characters and images cover at least 30 % of the page | `ocr` once read |
| `blank` | no text and no large image | `native_text` (empty) |

A short footer such as `Page 2/2` on a page without images stays `native`. Image coverage
is the summed area of the images shown on the page (overlaps are not deduplicated, capped
at 1). A scanned page where OCR finds nothing keeps `text_source == "ocr"` and no lines, so
"read and empty" is distinguishable from "not read".

## Confidence

`Word.confidence` is 1.0 for a native text layer and the engine score (0 to 1) for OCR.
It becomes the field confidence (step 6); below 0.80 the field is `uncertain` (step 7). On the
invoice scan, the lowest scores were on amounts (0.53 to 0.70), which are exactly the words to
check.

## Refused files

`read_document` raises `ExtractionError` with a stable `code`, to be returned by the API at
step 8 with the team error convention:

| Code | When |
|---|---|
| `invalid_pdf` | empty bytes, not a PDF (no `%PDF-` header in the first 1 KB), damaged file or page |
| `encrypted_pdf` | the PDF needs a password to open |
| `empty_pdf` | the PDF has no pages |
| `too_many_pages` | more than 100 pages (`MAX_PAGES`) |
| `ocr_failed` | the OCR engine raised an error on a page (never reported as an empty page) |

A truncated PDF is either repaired by MuPDF (the readable pages are returned) or refused
with `invalid_pdf`; it never raises another exception.

## Measured result

`app/evaluation/text_recall.py` checks every value present in a sample's ground truth:

1. the words whose centre lies inside the expected box (plus 0.5 pt) are taken in order;
2. joined by spaces they must read exactly as the printed `raw_text` (else: text differs);
3. the box around them must match the expected box within the sample's `bbox_tolerance`
   (0 for native samples, 3 pt for scans, fixed at step 2) plus 0.5 pt on every side
   (else: box outside tolerance).

```powershell
doc_service\.venv\Scripts\python.exe -m doc_service.tools.evaluate_text
```

| Sample | Pages | Exact text | Exact text, box within tolerance | Time |
|---|---|---|---|---|
| `DOC-INV-0001` | native | 35 / 35 | 35 / 35 | < 0.1 s |
| `DOC-INV-0002` | native, native | 195 / 195 | 195 / 195 | < 0.1 s |
| `DOC-PO-0001` | native | 34 / 34 | 34 / 34 | < 0.1 s |
| `DOC-GRN-0001` | native | 18 / 18 | 18 / 18 | < 0.1 s |
| `DOC-INV-0001-SCAN` | scanned (OCR) | 33 / 35 | 33 / 35 | 2 to 4 s |
| `DOC-GRN-0001-SCAN` | scanned (OCR) | 17 / 18 | 17 / 18 | 2 to 4 s |
| **Native** | | **282 / 282** | **282 / 282** | |
| **OCR** | | **50 / 53** | **50 / 53** | |

OCR misses: the tax identifiers `ICE : 001234567000089` are read as one word
`ICE:001234567000089` (3 values; field extraction recovers them, step 6). The `20 %` boxes
ended about 3.5 pt early before scans were straightened (48 / 53 with a box within
tolerance); reading the straightened page and mapping the boxes back fixes them (50 / 53,
measured with and without the straightening on the same samples).
Times are CPU only, on the development laptop; the first OCR call also loads the engine.

These are synthetic samples generated by the project itself; results on real supplier PDFs
and real scans remain to be measured.

## Limits

- Reading order: on every sample page, lines come sorted by their bottom edge, then left
  edge (MuPDF for native pages, the same order is applied to OCR lines). Columns side by side
  may interleave; field extraction (step 6) relies on boxes, not on line order.
- Text drawn as vector paths (outlined fonts) is not text for the PDF: such pages are seen as
  `blank` or `native` with little text, and are not sent to OCR.
- A page with a real text layer and a scanned image (for example a digital stamp on a scan)
  is `native` if the text has 20 characters or more; the image part is then not read.
- Fonts without a Unicode mapping can produce unreadable characters; these are kept
  as read: an amount or a date containing them is `invalid` at step 7, a text field keeps them
  (not detected).
- OCR: scans rotated by 90° inside the image (not by the page rotation), or skewed by more
  than 5°, are not straightened; only upside-down lines are corrected by the engine. The skew
  estimate assumes horizontal lines of text; a page that is mostly a photo or a drawing may
  get a wrong small angle. Handwriting, photos and
  faxes were not evaluated.
