# doc_service — Document Intelligence (Engineer 1)

Turns supplier PDFs (invoice, purchase order, goods received note; native or scanned) into
structured JSON: document type, validated fields, confidence and page-level evidence.

| Consumer | Receives |
|---|---|
| Engineer 3 (audit) | Invoice / PO / GRN JSON with normalised values, confidence and evidence |
| Engineer 2 (`rag_service`) | Optional: text per page (1-based) for scanned contracts, personal data masked |

## Status

| Step | Content | State |
|---|---|---|
| 0 | Project skeleton, `/health`, team error convention, tests | done |
| 1 | Shared document JSON (Pydantic schemas + examples), see [docs/document_contract.md](docs/document_contract.md) | done (v0.1 proposal) |
| 2 | Sample PDFs with their ground truth, see [docs/samples.md](docs/samples.md); public datasets reviewed (DocILE, FATURA, CORD, SROIE, FUNSD, XFUND, RVL-CDIP ...) and the choice of synthetic data explained, see [docs/decisions/datasets.md](docs/decisions/datasets.md) | done; no public dataset covers the three document types in French |
| 3 | Native PDF extraction (PyMuPDF: pages, words, boxes, page kind), see [docs/extraction.md](docs/extraction.md) | done |
| 4 | OCR of scanned pages (RapidOCR, PaddleOCR PP-OCRv6 models), see [docs/decisions/ocr_engine.md](docs/decisions/ocr_engine.md) | done |
| 5 | Document classification (title, then typical labels), see [docs/classification.md](docs/classification.md) | done |
| 6 | Field extraction with rules (printed text, page, box per field), see [docs/fields.md](docs/fields.md); table columns whose title is unknown named by their content (quantity × unit price = line total, `%`, longest text ...), a column named by an assumed position always `uncertain`; optional local-model fallback (Ollama, `phi3.5:3.8b`) for the header fields the rules miss, values kept only if printed and labelled, always `uncertain`, see [docs/assist.md](docs/assist.md) | done; fallback off by default; frozen set 4 run once per configuration: rules only **35.0 %**, rules + model **37.4 %** (+36 mandatory fields; model values 40 correct, 1 wrong, 2 invented, all flagged `uncertain`; silent errors 9 in both): target not met, causes listed |
| 7 | Typed values, statuses, consistency checks and issues; full pipeline `process_pdf`, see [docs/validation.md](docs/validation.md) | done |
| 8 | Extraction API: `POST /documents/extract`, `GET /documents/{id}`, `GET /documents/{id}/pages`, see [docs/api.md](docs/api.md); optional service key (`X-API-Key`); optional queued extraction with Celery + Redis (`POST /documents/extract/async`, `GET /documents/{id}/status`), see [docs/queue.md](docs/queue.md) | done; key and queue off by default; queue checked with separate API and worker processes, Redis and MinIO: results identical to the synchronous endpoint |
| 9a | Evaluation on frozen, separate test sets of 38 documents, see [docs/evaluation.md](docs/evaluation.md) | set 1: 72.2 % of mandatory fields at its frozen run; rules then improved on it (now development data, 99.9 %); set 2, frozen before, run once: **66.8 %, 20 silent errors, 12 invented: target of 95 % not met**, causes listed; rules then improved on set 2 (now development data, 100 %); set 3, frozen before, run once: **46.2 %, 21 silent errors, 9 invented: target not met**, causes listed; set 4, frozen before the local-model fallback, run once per configuration: **35.0 % rules only, 37.4 % with the model, 9 silent errors: target not met**, causes listed (line items 26.1 %, header fields and totals 65.6 %); set 5 (1,118 of its 1,444 mandatory fields are line items), frozen before the table reading by column geometry, run once per configuration: **58.4 % with the rules of the freeze, 84.5 % with the table reading** (line items 54.8 % → 88.6 %, no silent error in the lines; 126 of the 128 missed line items on 3 documents of the wrong type; header fields 70.6 % in both; 17 silent errors, all in header fields): target not met, causes listed; set 6 (two new titles per type and language, 141 new labels), frozen without a commit (SHA-256 record) before the classification and header-label changes, run once per configuration: **70.9 % with the rules of the freeze, 84.2 % with the changed rules** (document types 26 → 33 of 38, header fields 55.5 % → 73.2 %, line items 75.5 % → 87.5 %, silent errors 7 → 6, invented 3 → 0; 4 invoices that the freeze rules typed through a label line are `unknown` with the changed rules): target not met, causes listed |
| 9a (external) | External check on 100 public FATURA invoices (CC BY 4.0, 50 templates not drawn by this project, images only, data kept outside the repository), see [docs/fatura.md](docs/fatura.md) | protocol, sample and truth (583 header and total values) frozen before the run; first run stopped on a crash of the table reading (defect fixed, deviation documented, first 20 invoices identical in both runs); complete run: **77.0 %, 14 silent errors (all on the supplier's name)**, 100 % read as invoices; dates, buyer, subtotal 100 %; causes listed (letterhead taken as supplier, label `INVOICE ID`, VAT line with its rate, currency after the amounts); header fields only, not comparable with sets 3 and 4 |
| 9b | MinIO storage of the original PDF, the result and the masked page text (optional, memory by default), deletion command, see [docs/storage.md](docs/storage.md) | done; integration tests pass against the repository's MinIO; about 10 ms added per extraction |
| 9c | Personal data masking of the page text (Presidio + spaCy + dedicated rules, placeholders, separate correspondence table), see [docs/privacy.md](docs/privacy.md) | done; first frozen test set run once: 85.8 % of personal values masked; rules corrected, then a second test set frozen before the corrections and run once: **92.2 % masked, person names 88.1 %, bank accounts 88.9 %**, precision 92.8 %, causes listed |
| 10 | Integration: run and smoke scripts next to `rag_service` (port 8001), end-to-end demo set aligned with `rag_service`'s contract `CTR-FR-001` and its mock discrepancies, guide for Engineers 2 and 3, see [docs/integration.md](docs/integration.md); integration decisions (ids, supplier, queue, authentication, citations, GPU) with their reasons, see [docs/decisions/integration_points.md](docs/decisions/integration_points.md) | demo set extracted without error; smoke test passes with memory and MinIO storage; Engineer 2's sample contract read as 4 numbered pages; audit service not in the repository yet |

## Layout

```
doc_service/
  app/
    api/             # FastAPI routes, error convention, service key
    schemas/         # Pydantic models of the shared document JSON
    extraction/      # PDF reading: native text (PyMuPDF), straightening and OCR of scanned pages
    classification/  # document type: keyword rules and classifier
    fields/          # field extraction: layout rows, label dictionaries, rules
    validation/      # value parsing, statuses, consistency checks, issues
    evaluation/      # ground truth, text recall, field and value accuracy, text loader
    privacy/         # personal data masking: detector (Presidio, spaCy, rules), placeholders, vault
    assist/          # local-model fallback: Ollama client, proposals checked against the page
    pipeline.py      # process_pdf: read, classify, extract, validate
    service.py       # extraction of one PDF, stored: shared by the endpoint and the worker
    components.py    # parts built once per process (store, OCR, masking, model), API and worker
    jobs.py          # queued extraction: Celery app, task, submission, status
    worker.py        # Celery worker entry point (DOC_SERVICE_QUEUE=celery)
    config.py        # settings from environment variables
    store.py         # storage interface; results kept in memory (default)
    minio_store.py   # results kept in MinIO: original PDF, result, masked page text
    main.py          # FastAPI app factory
  tools/
    make_samples.py  # generates data/samples/ (deterministic)
    evaluate_text.py # text recall of the reading layer, per sample
    evaluate_classification.py # detected type of every sample
    evaluate_fields.py # field extraction against the ground truth
    evaluate_values.py # final values and statuses against the ground truth
    make_examples.py # writes the clean contract examples from the pipeline
    make_demo.py     # generates data/demo/: order, receipt and invoice with seeded discrepancies
    make_eval_set.py # generates data/eval/ to eval5/ (separate generator, fixed seeds)
    evaluate_eval_set.py # mandatory-field accuracy on one set (run once each, see docs/evaluation.md)
    make_pii_eval.py # generates data/pii_dev/, pii_test/ and pii_test2/ (annotated page text)
    evaluate_pii.py  # masking recall and precision on one annotated set
    fatura.py        # FATURA: download (outside the repository), sample, truth, data/fatura/manifest.json
    evaluate_fatura.py # single run on the frozen FATURA sample (see docs/fatura.md)
    delete_document.py # deletion procedure of documents stored in MinIO
  scripts/
    run-doc-service.ps1   # starts the service on the host (port 8001), memory or MinIO, model on/off
    run-doc-worker.ps1    # starts the Celery worker of the queued extraction
    smoke-doc-service.ps1 # smoke test of a running service on the demo set (direct or -Async)
  tests/
  data/samples/      # sample PDFs + ground truth (synthetic only)
  data/eval/         # test set 1: 38 PDFs + ground truth (synthetic only)
  data/eval2/        # test set 2: new variants, frozen before the rules were improved
  data/eval3/        # test set 3: its own new variants, frozen before the rules were improved on set 2
  data/demo/         # end-to-end demo: 3 PDFs, ground truth, extraction results, seeded discrepancies
  data/eval4/        # test set 4: its own new variants, frozen before the local-model fallback was written
  data/eval5/        # test set 5: its own new variants, frozen before the table reading by column geometry
  data/eval6/        # test set 6: its own new variants (two new titles per type), frozen before the title and header-label changes
  data/pii_dev/      # annotated page text for the masking rules (development)
  data/pii_test/     # annotated page text, frozen before its single run (development since)
  data/pii_test2/    # annotated page text, frozen before its single run
  data/fatura/       # manifest of the FATURA sample: files, SHA-256, expected values (no image)
  docs/
    api.md                 # endpoints, service key, errors, settings, measured times
    queue.md               # queued extraction: states, settings, worker, reliability, privacy
    document_contract.md   # the document JSON, explained
    document_schema.json   # generated JSON Schema
    examples/              # example payloads for the other services
    extraction.md          # PDF reading, straightening and OCR: coordinates, page kind, results
    decisions/ocr_engine.md  # why RapidOCR with the PaddleOCR models
    decisions/pii_masking.md # why Presidio with small spaCy models and dedicated rules
    decisions/datasets.md  # public datasets reviewed, why synthetic data, what was built
    decisions/integration_points.md # ids, supplier, queue, authentication, citations, GPU
    privacy.md             # personal data masking: scope, API, evaluation, results, limits
    storage.md             # result storage: memory or MinIO, layout, retention, deletion
    assist.md              # local-model fallback: checks, privacy, settings, results, limits
    integration.md         # running next to the other services, demo set, interfaces, decisions
    privacy_run_test.txt   # raw output of the run on the first PII test set
    privacy_run_test2.txt  # raw output of the run on the second PII test set
    classification.md      # type rules, confidence, results, limits
    fields.md              # field extraction rules, measure, results, limits
    validation.md          # value parsing, statuses, checks, issues, results, limits
    samples.md             # the sample documents, explained
    evaluation.md          # test sets, protocol, results, causes
    evaluation_run1.txt    # raw output of the run on set 1 (also _set2, _set3)
    evaluation_run_set4_rules.txt # raw output of set 4, rules only
    evaluation_run_set4_model.txt # raw output of set 4, rules + local model
    evaluation_run_set5_freeze.txt  # raw output of set 5, rules of the freeze commit
    evaluation_run_set5_columns.txt # raw output of set 5, rules with the table reading
    evaluation_set6_freeze.sha256   # SHA-256 record of set 6 and of the rules at its freeze
    evaluation_run_set6_freeze.txt  # raw output of set 6, rules of the freeze
    evaluation_run_set6_changed.txt # raw output of set 6, changed rules
    fatura.md              # external check on public FATURA invoices: data, sample, truth, protocol
    fatura_run_aborted.txt # raw output of the first FATURA run, stopped by a crash
    fatura_run.txt         # raw output of the complete FATURA run
```

After changing a model in `app/schemas/`, regenerate the published schema (a test fails otherwise):

```powershell
doc_service\.venv\Scripts\python.exe -m doc_service.docs.export_schema
```

After changing `tools/make_samples.py`, regenerate the samples (a test fails otherwise):

```powershell
doc_service\.venv\Scripts\python.exe -m doc_service.tools.make_samples
```

After a deliberate change of the extraction output, regenerate the clean examples (a test fails
otherwise) and review their diff:

```powershell
doc_service\.venv\Scripts\python.exe -m doc_service.tools.make_examples
```

## Setup (Windows, PowerShell)

Python 3.11 is used (the OCR stack was tested on it). Installing the requirements takes a
few minutes: PyMuPDF and RapidOCR bring numpy, OpenCV and ONNX Runtime; Presidio brings spaCy,
and its two small models are downloaded from the spaCy releases on GitHub at install time
(pinned wheels, checked by SHA-256). The service itself never downloads anything at run time.

```powershell
cd doc_service
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
```

## Run the tests and the checks

```powershell
python -m pytest
python -m pytest -m integration   # real OCR engine; MinIO and Redis tests skip without a server
python -m ruff check app tests docs tools
python -m ruff format --check app tests docs tools
```

## Run the service

From the repository root (port 8001, `rag_service` uses 8000):

```powershell
doc_service\.venv\Scripts\python.exe -m uvicorn doc_service.app.main:app --port 8001
```

Or with the script, which also sets MinIO storage (`-Storage minio`) and the local model
(`-Model`), and its smoke test ([docs/integration.md](docs/integration.md)):

```powershell
powershell -ExecutionPolicy Bypass -File doc_service\scripts\run-doc-service.ps1
```

```powershell
powershell -ExecutionPolicy Bypass -File doc_service\scripts\smoke-doc-service.ps1
```

Then open http://127.0.0.1:8001/health or http://127.0.0.1:8001/docs. Extract a PDF:

```powershell
curl.exe -F "file=@doc_service\data\samples\invoice_001.pdf" http://127.0.0.1:8001/documents/extract
```

Endpoints, errors and settings: [docs/api.md](docs/api.md).

## Conventions

- Errors: `{"error_code", "message", "detail"}`, same as `rag_service`.
- Pages are 1-based (same as PDF.js and `rag_service`).
- Synthetic, anonymised documents only; no real personal data in the repository.
