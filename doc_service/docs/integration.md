# Integration with the other services

How `rag_service` (Engineer 2) and the audit service (Engineer 3) use `doc_service`, the demo
set for the plan's minimum end-to-end demo, and the points to settle together.

## Run it next to the other services

The team runs its services on the host, with the infrastructure from `docker-compose.yml`
(PostgreSQL, Redis, MinIO, Ollama). `doc_service` follows the same rule: no Docker image of its
own.

| Service | Port | Start |
|---|---|---|
| `rag_service` | 8000 | `scripts\run-production.ps1` |
| `doc_service` | 8001 | `doc_service\scripts\run-doc-service.ps1` |

```powershell
powershell -ExecutionPolicy Bypass -File doc_service\scripts\run-doc-service.ps1
```

Options:

- `-Storage minio`: keep the PDFs and results in the compose's MinIO. Set
  `DOC_SERVICE_MINIO_ACCESS_KEY` and `DOC_SERVICE_MINIO_SECRET_KEY` first; the script refuses to
  start without them and never holds credentials.
- `-Model`: turn on the local-model fallback ([assist.md](assist.md)).
- `-Port`: change the port.

Settings already in the environment win ([api.md](api.md)). Then, in another terminal:

```powershell
powershell -ExecutionPolicy Bypass -File doc_service\scripts\smoke-doc-service.ps1
```

The smoke test sends the three demo documents, reads them back, reads their page text, sends
one again (`200`, stored result) and sends another file under its id (`409`). It ends with
`OK`, or exits with code 1.

Checked on 4 December 2026 with both stores (memory, and the repository's MinIO), local model
on and off:

- the first extraction takes about 5 s (the personal-data detector loads), the next ones
  0.1 s;
- the API returns exactly the `*.result.json` files of the demo set.

## For the audit service (Engineer 3)

`POST /documents/extract` (multipart: `file`, optional `document_id`) returns the shared
document JSON ([document_contract.md](document_contract.md), JSON Schema
[document_schema.json](document_schema.json)). `GET /documents/{id}` returns it again.

How to read it:

- `document_type`: `invoice`, `purchase_order`, `goods_received_note`, `contract` or `unknown`.
  Only the first three have a `document`.
- Each field has `value`, `raw_text`, `confidence`, `status` and `evidence` (document id, page
  from 1, box in PDF points, `native_text` or `ocr`).
- `status`:
  - `ok`: the value can be used;
  - `uncertain`: use with a review flag (its `issues` say why: OCR correction, ambiguous
    value, low confidence, failed total, value proposed by the local model);
  - `missing`: `value` is `null`, **never zero**;
  - `invalid`: printed but unreadable as its type.
- Amounts and quantities are decimal strings (`"7428.00"`, `"34.5"`). Dates are ISO
  (`"2026-11-30"`). Currencies are ISO 4217 codes.
- Links between documents: `invoice.po_reference` and `goods_received_note.po_reference` hold
  the order's `po_number` as printed. Lines are matched by `reference`.
- Errors follow the team convention (`error_code`, `message`, `detail`):
  - `404` unknown id;
  - `409` another file under the same id;
  - `413` file too large;
  - `422` not a readable PDF (damaged, encrypted, empty, over 100 pages) or bad request;
  - `500` OCR failure;
  - `503` storage unavailable.

  The full list is in [api.md](api.md).

### Demo set (`data/demo/`)

`python -m doc_service.tools.make_demo` writes it. A test checks that the committed files are
up to date.

| File | Content |
|---|---|
| `demo_purchase_order.pdf` | `PO-2026-0081`, 2 November 2026, delivery expected on 23 November, 3 lines |
| `demo_goods_received_note.pdf` | `BR-2026-0215`, received on 28 November 2026, same quantities as ordered |
| `demo_invoice.pdf` | `FA-2026-0342`, 30 November 2026, due 45 days later |
| `*.truth.json` | the expected values |
| `*.result.json` | what `doc_service` returns for each PDF: code against these before calling the service |
| `scenario.json` | the seeded discrepancies, with the fields that prove them |

The documents come from **Atlas Composants SA**, the supplier of `rag_service`'s sample
contract `CTR-FR-001` (`SUP-001`). The seeded discrepancies are those of
`rag_service/data/samples/mock_discrepancies.json`:

| `type` | In the documents | Contract `CTR-FR-001` |
|---|---|---|
| `price_variance` | ROUL-6204 invoiced 12.50 EUR, ordered at 11.90 EUR (+5.0 %) | yearly revision capped at 3 % (art. 4.2) |
| `late_delivery` | received on 28 Nov., expected on 23 Nov. (5 days late) | delivery within 21 days of the order (art. 7) |
| `quantity_over_po` | JOINT-T40 invoiced 110, ordered and received 100 (+10 %) | - |

Nothing else differs: VIS-M8-30 is identical on the three documents, and the due date
respects the 45 days of article 5.1. The three PDFs are extracted without error and without
issue (every value `ok`). They use the layout of the development samples: this demonstrates
the chain, not the extraction of unseen layouts ([evaluation.md](evaluation.md)).

### End-to-end demo (plan, section 5)

1. `rag_service`: ingest `CTR-FR-001` (`scripts\smoke-api.ps1` does it).
2. `doc_service`: extract the three demo PDFs (`smoke-doc-service.ps1` does it).
3. Audit service: reconcile the three JSON results and find the three discrepancies of
   `scenario.json`.
4. Audit service: call `POST /contracts/CTR-FR-001/analyze` with them. The price variance
   should meet article 4.2.
5. Audit service: report with findings, risk level, evidence (document id, page, box) and
   review status.

Steps 1 and 2 are checked. Steps 3 to 5 wait for the audit service, which is not in the
repository yet.

## For the contract service (Engineer 2)

`rag_service` reads contract PDFs itself (option A of its guide). For a **scanned** contract it
does no OCR, so it can take `doc_service`'s text (option B). Upload the PDF with
`POST /documents/extract`, `document_id` = the contract id, then read
`GET /documents/{id}/pages`:

```json
{"document_id": "CTR-FR-001", "masked": true, "masked_values": {"PERSON": 1},
 "pages": [{"number": 1, "width": 595.0, "height": 842.0, "kind": "native",
            "text_source": "native_text", "text": "Contrat-cadre ..."}]}
```

The page number is in **`number`** (from 1, as in `rag_service`'s citations), not `page` as in
the guide's sketch:

```python
class DocServiceSource(DocumentSource):
    def load(self, contract_id):
        data = httpx.get(f"{DOC_SERVICE}/documents/{contract_id}/pages", timeout=30).json()
        return [Page(number=p["number"], text=p["text"]) for p in data["pages"]]
```

The sample contract `CTR-FR-001`, put into a PDF and sent through the API, comes back as type
`contract` with its 4 pages numbered 1 to 4 and its clauses intact.

**The text is masked**: names of people, phone numbers, e-mails and bank details become
`<PERSON_1>`, `<PHONE_1>` … ([privacy.md](privacy.md)). One name was masked in `CTR-FR-001`.
A citation quoting such a passage shows the placeholder.

## Points to settle together

1. **Ids**: `document_id` is chosen by the caller (`^[A-Za-z0-9_-]{1,64}$`), or derived from
   the file's hash. Who creates the ids of invoices, orders and receipts?
2. **Supplier id**: the extraction gives the supplier's printed name and tax id (ICE), not
   `SUP-001`. The audit service maps one to the other.
3. **Calls are synchronous**: about 0.1 s for a native page and 2 to 3 s for a scanned one,
   plus 4 to 8 s when the local model is asked. Decide whether a Celery queue is needed in
   front.
4. **Authentication between services**: none, as in `rag_service`. A trusted local network
   is assumed.
5. **Masked contract text**: is it acceptable in citations (privacy) or not?
6. **Shared GPU**: `doc_service`'s fallback and `rag_service`'s answers use the same Ollama.
   One generation at a time, so calls queue.
