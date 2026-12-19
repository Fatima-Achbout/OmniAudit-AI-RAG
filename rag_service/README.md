# `rag_service` — Local Contract RAG & Evidence Retrieval

`rag_service` indexes supplier contracts (French, English, and Moroccan MAD/EUR) locally and retrieves exact contractual clauses with page citations and prompt-injection guardrails.

## Architecture & Retrieval Flow

```mermaid
flowchart LR
    A["Supplier Contract PDFs"] --> B["Chunking & Clause Parser"]
    B --> C["Local Embeddings"]
    C --> D["Local Vector Store"]
    Q["Audit Query / Discrepancy"] --> E["Security & Injection Guardrails"]
    E --> D
    D --> F["Top-K Reranked Clauses + Page Citations"]
```

## Key Modules & Data

- `data/samples/morocco/` — Moroccan supplier contract fixtures (`contract_ma_001.txt`–`005.txt`)
- `data/samples/pdf/` — PDF contract samples (`contract_fr_001.pdf`, `contract_en_001.pdf`, `contract_injection_001.pdf`)
- `docs/` — ADRs (`01_architecture_adr.md`–`06_evaluation_benchmarks.md`), `rag_tests_latest.md`

## Running Tests

```powershell
.\rag_service\scripts\run-rag-tests.ps1
```
