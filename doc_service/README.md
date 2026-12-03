# doc_service — Document Intelligence (Engineer 1)

Turns supplier PDFs (invoice, purchase order, goods received note; native or scanned) into
structured JSON: document type, validated fields, confidence and page-level evidence.

| Consumer | Receives |
|---|---|
| Engineer 3 (audit) | Invoice / PO / GRN JSON with normalised values, confidence and evidence |
| Engineer 2 (`rag_service`) | Optional: text per page (1-based) for scanned contracts |

## Status

| Step | Content | State |
|---|---|---|
| 0 | Project skeleton, `/health`, team error convention, tests | done |
| 1 | Shared document JSON (Pydantic schemas + examples), see [docs/document_contract.md](docs/document_contract.md) | done (v0.1 proposal) |
| 2 | Sample PDFs with their ground truth, see [docs/samples.md](docs/samples.md) | done |
| 3 | Native PDF extraction (PyMuPDF: pages, words, boxes, page kind), see [docs/extraction.md](docs/extraction.md) | done |
| 4 | OCR of scanned pages (RapidOCR, PaddleOCR PP-OCRv6 models), see [docs/decisions/ocr_engine.md](docs/decisions/ocr_engine.md) | done |
| 5 | Document classification (title, then typical labels), see [docs/classification.md](docs/classification.md) | done |
| 6 | Field extraction with rules (printed text, page, box per field), see [docs/fields.md](docs/fields.md); local LLM for missed fields not done | done (rules) |
| 7 | Typed values, statuses, consistency checks and issues; full pipeline `process_pdf`, see [docs/validation.md](docs/validation.md) | done |
| 8 | Extraction API: `POST /documents/extract`, `GET /documents/{id}`, `GET /documents/{id}/pages`, see [docs/api.md](docs/api.md) | done (results in memory) |
| 9a | Evaluation on frozen, separate test sets of 38 documents, see [docs/evaluation.md](docs/evaluation.md) | set 1: 72.2 % of mandatory fields at its frozen run; rules then improved on it (now development data, 99.9 %); set 2, frozen before, run once: **66.8 %, 20 silent errors, 12 invented: target of 95 % not met**, causes listed; rules then improved on set 2 (now development data, 100 %); set 3, frozen before, run once: **46.2 %, 21 silent errors, 9 invented: target not met**, causes listed |
| 9b, 9c | MinIO storage, PII masking | to do |

## Layout

```
doc_service/
  app/
    api/             # FastAPI routes, error convention
    schemas/         # Pydantic models of the shared document JSON
    extraction/      # PDF reading: native text (PyMuPDF), straightening and OCR of scanned pages
    classification/  # document type: keyword rules and classifier
    fields/          # field extraction: layout rows, label dictionaries, rules
    validation/      # value parsing, statuses, consistency checks, issues
    evaluation/      # ground truth, text recall, field and value accuracy, text loader
    pipeline.py      # process_pdf: read, classify, extract, validate
    config.py        # settings from environment variables
    store.py         # results kept in memory (MinIO at step 9b)
    main.py          # FastAPI app factory
  tools/
    make_samples.py  # generates data/samples/ (deterministic)
    evaluate_text.py # text recall of the reading layer, per sample
    evaluate_classification.py # detected type of every sample
    evaluate_fields.py # field extraction against the ground truth
    evaluate_values.py # final values and statuses against the ground truth
    make_examples.py # writes the clean contract examples from the pipeline
    make_eval_set.py # generates data/eval/, eval2/ and eval3/ (separate generator, fixed seeds)
    evaluate_eval_set.py # mandatory-field accuracy on one set (run once each, see docs/evaluation.md)
  tests/
  data/samples/      # sample PDFs + ground truth (synthetic only)
  data/eval/         # test set 1: 38 PDFs + ground truth (synthetic only)
  data/eval2/        # test set 2: new variants, frozen before the rules were improved
  data/eval3/        # test set 3: its own new variants, frozen before the rules were improved on set 2
  docs/
    api.md                 # endpoints, errors, settings, measured times
    document_contract.md   # the document JSON, explained
    document_schema.json   # generated JSON Schema
    examples/              # example payloads for the other services
    extraction.md          # PDF reading, straightening and OCR: coordinates, page kind, results
    decisions/ocr_engine.md  # why RapidOCR with the PaddleOCR models
    classification.md      # type rules, confidence, results, limits
    fields.md              # field extraction rules, measure, results, limits
    validation.md          # value parsing, statuses, checks, issues, results, limits
    samples.md             # the sample documents, explained
    evaluation.md          # test sets, protocol, results, causes
    evaluation_run1.txt    # raw output of the run on set 1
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
few minutes: PyMuPDF and RapidOCR bring numpy, OpenCV and ONNX Runtime.

```powershell
cd doc_service
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
```

## Run the tests and the checks

```powershell
python -m pytest
python -m pytest -m integration   # real OCR engine on the scanned samples
python -m ruff check app tests docs tools
python -m ruff format --check app tests docs tools
```

## Run the service

From the repository root (port 8001, `rag_service` uses 8000):

```powershell
doc_service\.venv\Scripts\python.exe -m uvicorn doc_service.app.main:app --port 8001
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
