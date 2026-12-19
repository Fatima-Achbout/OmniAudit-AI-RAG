# `doc_service` — Offline OCR & Document Extraction

`doc_service` handles 100% local document ingestion, OCR extraction, layout/column parsing, PII privacy detection, and schema validation for **Invoices**, **Purchase Orders (PO)**, and **Goods Received Notes (GRN)**.

## Architecture & Pipeline

```mermaid
flowchart LR
    A["PDF / Image Input"] --> B["OCR Engine (CPU)"]
    B --> C["Layout & Column Parser"]
    C --> D["Field & Label Extractor"]
    D --> E["Privacy / PII Detector"]
    E --> F["Schema Validator"]
    F --> G["Structured JSON Output"]
```

## Key Modules

- `app/fields/` — `layout.py`, `columns.py`, `labels.py`, `extract.py`
- `app/privacy/` — `detector.py`, `rules.py`
- `app/validation/` — `parse.py`
- `tools/` — `benchmark_ocr.py`, `fatura_dev.py`
- `docs/` — `document_schema.json`, `dataset_strategy.md`, `ocr_benchmark_latest.md`

## Running Tests & Benchmarks

```powershell
.\doc_service\scripts\run-doc-tests.ps1
.\doc_service\scripts\run-ocr-benchmark.ps1
```
