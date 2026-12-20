# OmniAudit AI - Unified System Test Report

- **Updated:** `2026-12-20 18:16:32 UTC` *(overwritten automatically on every run)*
- **Overall Status:** **FAILED (5 live error(s))**

## 1. Automated Test Suites (OCR, RAG, Agents)

| Layer | Status | Duration | Output Summary |
| :--- | :---: | :---: | :--- |
| **OCR (doc_service)** | **PASSED** | 90.26s | `........................................................................ [ 98%] ..................................                                       [100%] 2194 passed, 14 deselected in 86.04s (0:01:26)` |
| **RAG (rag_service)** | **PASSED** | 8.03s | `........................................................................ [ 98%] ......                                                                   [100%] 509 passed, 1 skipped, 15 deselected in 6.20s` |
| **Agents & Math (reconciliation_service)** | **PASSED** | 1.08s | `-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html 55 passed, 1 warning in 0.63s` |

## 2. Live End-to-End Scenarios (Problem -> Verification -> Proposed Solution)

| Case | Data Used (Invoice / Contract) | A1 (OCR / Validation) | A2 (Problem Detected - Decimal) | A3 + RAG (Contract Verification) | A4 + LLM (Proposed Solution) | Final Status & Risk |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `case_01_compliant.json` | case_01_compliant.json / CTR-FR-001 | OK | 0 discrepancies (3-way match exact) | Skipped (no RAG variance) | Ready for Analyst sign-off | **Conforme — à approuver** (`low`) |
| `case_02_price_higher.json` | case_02_price_higher.json / CTR-FR-001 | OK | price_variance:  | contradicted_by_clause (Cl.4.2 p.2) | Draft dispute letter + escalate | **Écart non justifié détecté** (`high`) |
| `case_03_qty_over_grn.json` | case_03_qty_over_grn.json / CTR-FR-001 | OK | quantity_over_po:  | Skipped (no RAG variance) | Draft dispute letter + escalate | **Écart non justifié détecté** (`high`) |
| `case_04_partial_delivery.json` | case_04_partial_delivery.json / CTR-FR-001 | OK | quantity_over_po:  | Skipped (no RAG variance) | Draft dispute letter + escalate | **Écart non justifié détecté** (`high`) |
| `case_05_duplicate_invoice.json` | case_05_duplicate_invoice.json / CTR-FR-001 | OK | duplicate_invoice:  | Skipped (no RAG variance) | Draft dispute letter + escalate | **Écart non justifié détecté** (`critical`) |
| `case_06_missing_grn.json` | case_06_missing_grn.json / CTR-FR-001 | OK | missing_document:  | Skipped (no RAG variance) | Draft dispute letter + escalate | **À vérifier** (`high`) |
| `case_07_arithmetic_error.json` | case_07_arithmetic_error.json / CTR-FR-001 | OK | arithmetic_error:  | Skipped (no RAG variance) | Draft dispute letter + escalate | **Écart non justifié détecté** (`high`) |
| `Case 8 (Scanned OCR)` | `eval_goods_received_note_01.pdf` | `eval_goods_received_note_01.pdf` -> **goods_received_note** | Schema validated | - | Flagged for PDF.js review | **Extracted cleanly** |
| `Case 9 (CTR-NOANS-001)` | `contract_noanswer_001.txt` | OK | - | ERROR | - | The remote server returned an error: (404) Not Found. |
| `Case 10 (CTR-INJ-001)` | `contract_injection_001.txt` | OK | - | ERROR | - | The remote server returned an error: (404) Not Found. |

## 3. Failures & Diagnostics

- `Ingest CTR-FR-001 on :8000 failed: The remote server returned an error: (404) Not Found.`
- `Ingest CTR-NOANS-001 on :8000 failed: The remote server returned an error: (404) Not Found.`
- `Ingest CTR-INJ-001 on :8000 failed: The remote server returned an error: (404) Not Found.`
- `Case 9 (:8000/contracts/CTR-NOANS-001/analyze): The remote server returned an error: (404) Not Found.`
- `Case 10 (:8000/contracts/CTR-INJ-001/analyze): The remote server returned an error: (404) Not Found.`
