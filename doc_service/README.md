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
| 4 | OCR of scanned pages (detection done at step 3) | to do |
| 5 | Document classification | to do |
| 6 | Field extraction (rules, then local LLM) | to do |
| 7 | Normalisation, validation, confidence | to do |
| 8 | Extraction API | to do |
| 9 | Evaluation, PII masking, MinIO integration | to do |

## Layout

```
doc_service/
  app/
    api/             # FastAPI routes, error convention
    schemas/         # Pydantic models of the shared document JSON
    extraction/      # PDF reading (PyMuPDF), OCR at step 4
    classification/  # document type detection
    fields/          # field extraction and normalisation
    validation/      # consistency checks, confidence
    evaluation/      # ground truth of the samples, text recall metric
    main.py          # FastAPI app factory
  tools/
    make_samples.py  # generates data/samples/ (deterministic)
    evaluate_text.py # text recall of the reading layer, per sample
  tests/
  data/samples/      # sample PDFs + ground truth (synthetic only)
  docs/
    document_contract.md   # the document JSON, explained
    document_schema.json   # generated JSON Schema
    examples/              # example payloads for the other services
    extraction.md          # PDF reading: coordinates, page kind, errors, results
    samples.md             # the sample documents, explained
```

After changing a model in `app/schemas/`, regenerate the published schema (a test fails otherwise):

```powershell
doc_service\.venv\Scripts\python.exe -m doc_service.docs.export_schema
```

After changing `tools/make_samples.py`, regenerate the samples (a test fails otherwise):

```powershell
doc_service\.venv\Scripts\python.exe -m doc_service.tools.make_samples
```

## Setup (Windows, PowerShell)

Python 3.11 is used for compatibility with the OCR stack added at step 4.

```powershell
cd doc_service
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
```

## Run the tests and the checks

```powershell
python -m pytest
python -m ruff check app tests docs tools
python -m ruff format --check app tests docs tools
```

## Run the service

From the repository root (port 8001, `rag_service` uses 8000):

```powershell
doc_service\.venv\Scripts\python.exe -m uvicorn doc_service.app.main:app --port 8001
```

Then open http://127.0.0.1:8001/health or http://127.0.0.1:8001/docs.

## Conventions

- Errors: `{"error_code", "message", "detail"}`, same as `rag_service`.
- Pages are 1-based (same as PDF.js and `rag_service`).
- Synthetic, anonymised documents only; no real personal data in the repository.
