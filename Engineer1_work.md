Analyzed pipeline.py:L1-54

Here is Engineer 1's `doc_service` broken down **part by part**, in the exact order a PDF flows through [pipeline.py](file:///c:/Users/Moaad/Desktop/Projects/OmniAudit-AI-RAG/doc_service/app/pipeline.py):

---

### Part 1 — PDF Reading & OCR (`doc_service/app/extraction/`)
**Goal:** Turn raw PDF bytes into pages, words, and bounding boxes.
- **Native PDFs (`native.py`):** Uses **PyMuPDF** to read text and word coordinates directly.
- **Scanned PDFs (`deskew.py`, `ocr.py`, `engines.py`):** If a page has no native text (it's an image), it straightens tilted scans (`deskew.py`) and runs **RapidOCR** (with PaddleOCR models) to extract text + bounding boxes.
- **Output:** `DocumentContent` — 1-based pages, words, boxes, and whether each page is `native` or `scanned`.

---

### Part 2 — Document Classification (`doc_service/app/classification/`)
**Goal:** Decide what kind of document the PDF is.
- `classify()` checks document titles and typical labels (`rules.py`, `classifier.py`).
- **Output:** One of `invoice`, `purchase_order`, `goods_received_note`, `contract`, or `unknown` (with confidence).

---

### Part 3 — Field & Table Extraction (`doc_service/app/fields/`)
**Goal:** Pull out the actual financial fields and line items using deterministic rules.
- **Header fields (`labels.py`, `layout.py`):** Finds labels like supplier name, ICE, invoice/PO/GRN number, dates, currency, subtotal, tax, and total.
- **Line-item tables (`columns.py`, `extract.py`):** Reads table rows by column geometry (reference, description, quantity, unit, unit price, line total).
- **Evidence:** Every extracted value keeps its **exact printed text, page number, and bounding box**.

---

### Part 4 — Optional Local LLM Fallback (`doc_service/app/assist/`)
**Goal:** Fill header fields that the rules missed *(off by default)*.
- If enabled, `assistant.fill()` sends masked page text to local **Ollama (`phi3.5:3.8b`)** for missing header fields only.
- **Safety check:** A value from the LLM is kept **only** if it actually appears printed on the page, and it is always marked `uncertain`.

---

### Part 5 — Validation & Output Building (`doc_service/app/validation/` + `app/schemas/`)
**Goal:** Clean, type-check, and package the final JSON for Engineer 3.
- `build_result()` parses strings into normalized formats (decimal strings like `"7428.00"`, ISO dates like `"2026-11-30"`, ISO 4217 currencies like `"EUR"`).
- Checks arithmetic/consistency and assigns each field a `status`:
  - `ok` (safe to use)
  - `uncertain` (needs review — e.g. OCR fix, low confidence, failed total check, or LLM fallback)
  - `missing` (`value` is `null`, never `0`)
  - `invalid` (printed but unreadable)
- **Output:** `ExtractionResult` JSON (the exact format in `doc_service/data/demo/*.result.json`).

---

### Part 6 — Privacy / PII Masking (`doc_service/app/privacy/`)
**Goal:** Hide personal data before any LLM or external consumer sees raw text.
- Uses **Microsoft Presidio + spaCy + custom rules** (`masking.py`, `detector.py`, `recognizers.py`).
- Replaces people's names, phone numbers, emails, and bank details with placeholders like `<PERSON_1>`, `<PHONE_1>`.
- Used when serving `GET /documents/{id}/pages` (for Engineer 2) and before the optional Ollama fallback.

---

### Part 7 — API, Storage & Async Queue (`doc_service/app/api/`, `store.py`, `minio_store.py`, `worker.py`)
**Goal:** Expose `doc_service` over HTTP on port **`8001`**.
- **Sync:** `POST /documents/extract` → returns `ExtractionResult` immediately.
- **Async (optional):** `POST /documents/extract/async` → queues a **Celery + Redis** job, polled via `GET /documents/{id}/status`.
- **Read back:** `GET /documents/{id}` (full JSON for Engineer 3) and `GET /documents/{id}/pages` (masked text per page for Engineer 2).
- **Storage:** In-memory by default, or **MinIO** when configured.



## Example

Analyzed demo_invoice.result.json:L1-90

Here is a concrete example for each of the 7 parts, using the demo invoice ([demo_invoice.result.json](file:///c:/Users/Moaad/Desktop/Projects/OmniAudit-AI-RAG/doc_service/data/demo/demo_invoice.result.json)):

---

### Part 1 — PDF Reading & OCR
**Input:** `demo_invoice.pdf` (raw PDF bytes)  
**What it does:** Reads page 1 with PyMuPDF (`native_text`) and records page dimensions and word coordinates. *(If the PDF were a tilted scan, it would straighten it and run RapidOCR instead, tagging words as `ocr`.)*  
**Example output:**
```json
"pages": [
  { "number": 1, "width": 595.28, "height": 841.89, "text_source": "native_text" }
]
```

---

### Part 2 — Document Classification
**Input:** Extracted words/text from page 1  
**What it does:** Sees header/labels like `"FACTURE"` / `"Facture N°"` and classifies the document.  
**Example output:**
```json
"document_type": "invoice",
"type_confidence": 0.95
```

---

### Part 3 — Field & Table Extraction
**Input:** Page text + word bounding boxes  
**What it does:** Finds labels (`"Date"`, `"Réf. commande"`, table columns like `Référence`, `Quantité`, `PU HT`) and grabs the raw printed value + exact PDF coordinates (`bbox`).  
**Example:**
- Finds printed `"30/11/2026"` next to the invoice date label at `page: 1`, `bbox: [440.0, 94.32, 485.04, 106.69]`.
- Finds line item `"ROUL-6204"` with its quantity, unit price, and line total from the table columns.

---

### Part 4 — Optional Local LLM Fallback *(off by default)*
**Input:** Masked page text + any header field that Part 3 rules missed (for example, `po_reference` if a strange layout had no recognized label).  
**What it does:** Asks local Ollama (`phi3.5:3.8b`) for the missing field.  
**Example:** If Ollama returns `"PO-2026-0081"`, `doc_service` checks that `"PO-2026-0081"` is actually printed on the PDF; if yes, it keeps it but marks `"status": "uncertain"` so Engineer 3 / the human reviewer knows to double-check it.

---

### Part 5 — Validation & Output Building
**Input:** Raw extracted strings (`"30/11/2026"`, `"7428.00"`, etc.)  
**What it does:** Normalizes formats, checks totals/consistency, and attaches `status` + `evidence`.  
**Example output:**
```json
"invoice_date": {
  "value": "2026-11-30",
  "raw_text": "30/11/2026",
  "confidence": 1.0,
  "status": "ok",
  "evidence": {
    "document_id": "DEMO-INV-0342",
    "page": 1,
    "bbox": [440.0, 94.32, 485.04, 106.69],
    "source": "native_text"
  }
}
```
*(If a field wasn't found at all, `"value": null` and `"status": "missing"`.)*

---

### Part 6 — Privacy / PII Masking
**Input:** Raw page text from a contract or document (e.g. `CTR-FR-001`)  
**What it does:** Detects personal data (names, phone numbers, emails, IBANs) and replaces them before sending text to an LLM or `GET /documents/{id}/pages`.  
**Example:**
- Before: `"Contact: Jean Dupont, 06 12 34 56 78"`
- After: `"Contact: <PERSON_1>, <PHONE_1>"`

---

### Part 7 — API, Storage & Async Queue
**What it does:** Lets Engineer 3 or Engineer 2 call `doc_service` over HTTP on port `8001`.  
**Example:**
- Upload & extract now: `POST http://127.0.0.1:8001/documents/extract` (with `demo_invoice.pdf`) → returns the full `ExtractionResult` JSON above.
- Fetch later (Engineer 3): `GET http://127.0.0.1:8001/documents/DEMO-INV-0342` → returns the stored JSON.
- Fetch masked pages (Engineer 2): `GET http://127.0.0.1:8001/documents/CTR-FR-001/pages` → returns `{ "masked": true, "pages": [...] }`.