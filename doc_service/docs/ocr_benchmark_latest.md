# CPU OCR Model Comparison Leaderboard

- **Updated:** `2026-12-18 05:04:14 UTC` *(overwritten automatically on every run)*
- **Dataset:** `FATURA (dev)` (`20` scanned invoices)
- **Hardware Mode:** 100% CPU (0 GB VRAM reserved for Ollama)

## Leaderboard (Ranked by Accuracy -> Lowest Silent Errors -> Fastest)

| Rank | Model ID | Family | Field Acc | Type Acc | Silent Err | Flagged Err | Invalid | Missed | Median s/doc | Load s |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | `rapidocr_v6_small_ch` | RapidOCR (ONNX CPU) | **90.9%** (120/132) | 100.0% | 0 | 1 | 0 | 11 | 1.29s | 0.62s |
| 2 | `rapidocr_v6_medium_ch` | RapidOCR (ONNX CPU) | **90.9%** (120/132) | 100.0% | 0 | 1 | 0 | 11 | 4.75s | 0.02s |
| 3 | `rapidocr_v6_tiny_ch` | RapidOCR (ONNX CPU) | **89.4%** (118/132) | 100.0% | 0 | 2 | 1 | 11 | 0.70s | 0.02s |
| 4 | `rapidocr_v5_mobile_ch` | RapidOCR (ONNX CPU) | **71.2%** (94/132) | 90.0% | 5 | 3 | 0 | 30 | 1.66s | 0.03s |
| 5 | `rapidocr_v4_mobile_en` | RapidOCR (ONNX CPU) | **59.8%** (79/132) | 95.0% | 8 | 2 | 1 | 42 | 2.20s | 0.02s |
| 6 | `rapidocr_v5_server_ch` | RapidOCR (ONNX CPU) | **55.3%** (73/132) | 70.0% | 6 | 3 | 1 | 49 | 6.08s | 0.02s |
| 7 | `rapidocr_v4_mobile_latin` | RapidOCR (ONNX CPU) | **47.0%** (62/132) | 85.0% | 8 | 2 | 5 | 55 | 1.60s | 0.02s |

## Skipped Optional Models (Not Installed / Unavailable)

| Model ID | Family | Reason | How to Enable |
| :--- | :--- | :--- | :--- |
| `tesseract_eng_fra` | Tesseract 5.5 (CPU) | `ModuleNotFoundError: No module named 'pytesseract'` | `pip install pytesseract (+ Tesseract binary in PATH)` |
| `onnxtr_cpu` | OnnxTR / DocTR (ONNX CPU) | `ModuleNotFoundError: No module named 'onnxtr'` | `pip install onnxtr[cpu]` |
| `easyocr_cpu` | EasyOCR (PyTorch CPU) | `ModuleNotFoundError: No module named 'easyocr'` | `pip install easyocr` |
