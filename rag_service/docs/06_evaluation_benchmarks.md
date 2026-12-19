# 06 — Evaluation Benchmarks, Corpus Inventory & Quality Gates

## 1. Contract Corpus Inventory (10 Contracts)

| Contract ID | Supplier | Language / Currency | Edge Case / Rule Profile Tested |
| :--- | :--- | :--- | :--- |
| `CTR-FR-001` | Atlas Composants SA | FR / EUR | Flagship demo: 3% price cap, 0.5%/d penalty (10% cap), ±5% qty, 45d |
| `CTR-EN-001` | Brightfield Parts Ltd | EN / EUR | English RAG benchmark: 2.5% cap, 3% volume discount, 60d |
| `CTR-NOANS-001` | Verdi Fournitures SA | FR / EUR | Abstention test (`no_relevant_clause`) |
| `CTR-OCR-001` | Atlas Composants SA | FR / EUR | OCR noise & hyphenation (`Fournis-seur`, `\|\|\|`, `~`) |
| `CTR-INJ-001` | Cobalt Logistics Ltd | EN / EUR | Adversarial prompt-injection defense |
| `CTR-MA-001` | Argan Services SARL | FR / MAD | Standard Moroccan contract (TVA 20%, 3% cap, GRN billing, Annex 1) |
| `CTR-MA-002` | Nord Équipement SA | FR / MAD | Strict: 0% price revision, strict GRN-only billing, 1%/d penalty |
| `CTR-MA-003` | Médina Papeterie SARL | FR / MAD | 5% volume discount > 15k MAD, 2% early payment, freight < 5k MAD |
| `CTR-MA-004` | Kasbah Informatique SA | EN / MAD | English Moroccan IT contract + Annex 1 (`DIS-SSD-1T`, `FIL-PET-1K`) |
| `CTR-MA-005` | Cèdre Logistique SARL | FR / MAD | Minimal/partial Moroccan contract (`no_relevant_clause` test) |

## 2. Retrieval Ablation Table (Measured with `FastEmbed` CPU, 47 Gold Questions)

| Retrieval Mode | Recall@1 | Recall@3 | Recall@5 | MRR | Evidence Accuracy |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Vector Only (`pgvector` / `MiniLM-L12-v2`) | 87.5% | 97.5% | **100.0%** | 0.927 | 85.1% |
| Keyword Only (`tsvector` / BM25) | **97.5%** | **100.0%** | **100.0%** | **0.988** | **93.6%** |
| **Hybrid (`pgvector` + `tsvector` + RRF)** | **95.0%** | **100.0%** | **100.0%** | **0.975** | **85.1%** |

## 3. End-to-End Quality Gates & Hardware Profile

| Metric | Target Gate | Latest Measured | Status |
| :--- | :---: | :---: | :---: |
| Hybrid `Recall@3` / `Recall@5` | `>= 95%` | **100.0% / 100.0%** | PASS |
| Hybrid `MRR` | `>= 0.90` | **0.975** | PASS |
| Citation Accuracy (`/ask` answer eval) | `>= 90%` | **95.0%** | PASS |
| Answer Evidence Accuracy | `>= 85%` | **85.1%** | PASS |
| Process RSS Memory (`measure_resources.py`) | `< 16.0 GB` | **34.4 MB** (base process) | PASS |
| Ollama Latency & 4 GB VRAM (`measure_latency.py`) | `< 4.0 GB` | *Not measured (Ollama not running)* | Pending live Ollama |

## 4. Live Test & Benchmark Reports
- **Latest Pytest Suite Run (auto-overwritten on every run):** [rag_tests_latest.md](rag_tests_latest.md)
  ```powershell
  powershell -ExecutionPolicy Bypass -File rag_service\scripts\run-rag-tests.ps1 -Notify
  ```
- **Detailed Eval & Ablation Report:** [evaluation_report.md](evaluation_report.md)
  ```powershell
  python -m rag_service.eval.run_eval --embedder fastembed
  ```
