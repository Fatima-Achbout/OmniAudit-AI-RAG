# Document JSON contract — version 0.1 (proposal)

What `doc_service` returns for each PDF. Engineer 3 consumes it for reconciliation; it is a
**proposal to confirm in the joint schema meeting**. Until the extraction is implemented, code
against the examples below: they are exactly what the service will send.

| File | Content |
|---|---|
| [`examples/invoice.json`](examples/invoice.json) | Expected output for `data/samples/invoice_001.pdf`, every field read cleanly |
| [`examples/purchase_order.json`](examples/purchase_order.json) | Expected output for `purchase_order_001.pdf` |
| [`examples/goods_received_note.json`](examples/goods_received_note.json) | Expected output for `goods_received_note_001.pdf` |
| [`examples/invoice_scanned_with_issues.json`](examples/invoice_scanned_with_issues.json) | Illustrative OCR output for `invoice_001_scan.pdf` with typical failures: `uncertain`, `missing` and `invalid` fields and their issues |
| [`document_schema.json`](document_schema.json) | Generated JSON Schema (source of truth: `app/schemas/`) |

The three clean documents form one **nominal matching case** (same order `PO-2026-0042`,
same supplier, lines, prices and quantities; totals are arithmetically exact). Seeded
mismatches belong to the audit test cases. The values, printed texts, pages and boxes of the
examples match the sample PDFs exactly (checked by the tests; see [samples.md](samples.md)).

## Top level: `ExtractionResult`

| Key | Type | Meaning |
|---|---|---|
| `schema_version` | `"0.1"` | Contract version; any breaking change bumps it |
| `document_id` | string `^[A-Za-z0-9_-]{1,64}$` | Same format as `contract_id` in `rag_service` |
| `document_type` | `invoice` \| `purchase_order` \| `goods_received_note` \| `contract` \| `unknown` | Detected type |
| `type_confidence` | number 0–1 | Confidence of the detected type |
| `pages` | list of `{number, width, height, text_source}` | Pages 1..n, size in PDF points, `native_text` or `ocr` |
| `document` | object or `null` | Extracted fields; `null` for `contract` and `unknown` |
| `issues` | list of `{code, severity, message, field_path}` | Problems kept visible for the reviewer |

`document.document_type` always equals `document_type` (it selects the model:
`Invoice`, `PurchaseOrder` or `GoodsReceivedNote`).

## Every extracted value: `ExtractedField`

```json
{
  "value": "6190.00",
  "raw_text": "6 190,00",
  "confidence": 0.98,
  "status": "ok",
  "evidence": {"document_id": "DOC-INV-0001", "page": 1, "bbox": [519.97, 352.32, 555.0, 364.69], "source": "native_text"}
}
```

`raw_text` is the value exactly as printed, **without its label** (`6 190,00`, not `Total HT 6 190,00`).

| `status` | `value` | `raw_text` | `evidence` | `confidence` | What to do |
|---|---|---|---|---|---|
| `ok` | present | text read | **required** | ≥ 0.80 | Use it |
| `uncertain` | present | text read, or null if inferred | optional | any | Use with care; flag for human review |
| `missing` | `null` | `null` | `null` | 0 | Not found; **never treat as zero** |
| `invalid` | `null` | text that failed | required | any | Found but unreadable; needs review |

These rules are enforced by the models: a payload that breaks them is rejected.

## Conventions

| Topic | Rule |
|---|---|
| Amounts, quantities, rates | Exact decimals sent as **strings** (`"1440.00"`); read them with `Decimal`, never `float` |
| Tax rate | Percent: `"20.00"` means 20 % |
| Dates | ISO 8601 (`"2026-11-20"`); `raw_text` keeps the printed form (`20/11/2026`) |
| Currency | ISO 4217 (`"MAD"`, `"EUR"`) |
| Pages | 1-based, same as PDF.js and `rag_service` |
| `bbox` | `[x0, y0, x1, y1]` in PDF points (1/72 inch), origin at the **top-left** of the page; `null` when unknown |
| `field_path` | Dotted path from the top level; list indexes are 0-based: `document.lines[1].quantity` is the line with `line_number` 2 |
| Totals | As printed on the document; `doc_service` never recomputes them into the values (checks are reported as issues) |
| Unknown keys | Rejected at every level |
| Errors | Same body as `rag_service`: `{"error_code", "message", "detail"}` |

## Open points for the schema meeting

1. Fields Engineer 3 needs that are not here yet (discounts, shipping costs, payment terms, delivery address).
2. Who creates `document_id`, and how a document is linked to its case (dossier).
3. Whether purchase orders and goods received notes also arrive as CSV/JSON imports (cahier §2.4); if so, add an
   evidence source `structured_import`.
4. Whether `bbox` should also be given in PDF.js coordinates (origin bottom-left) for the review screen.
