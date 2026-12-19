# 01 — Architecture & Architecture Decision Records (ADRs)

## 1. Non-Negotiable Invariants
- **AI explains & extracts parameters as strings; zero financial math in the LLM.** All `Decimal` calculations and tolerance decisions live in `reconciliation_service`.
- **`human_validation_required` is always `true`.**
- **100% offline runtime:** `OLLAMA_BASE_URL` rejects non-local hosts; `FastEmbed` runs locally on CPU.
- **Single shared Ollama model tag (`phi3.5:3.8b`)** across `rag_service` and `reconciliation_service` to stay within **4 GB VRAM / 16 GB RAM**.

---

## 2. Offline Ingestion Pipeline

```mermaid
flowchart LR
    A[Contract PDF / TXT] --> B[PyMuPDF / Text Loader]
    B --> C[OCR Noise & Accent Normalization]
    C --> D[Clause-Aware Chunker + Page Tracking]
    D --> E[FastEmbed CPU 384-dim]
    D --> F[Postgres tsvector]
    E --> G[(PostgreSQL + pgvector)]
    F --> G
```

## 3. Online Analysis Pipeline (`/analyze`)

```mermaid
flowchart LR
    Q[Discrepancy Payload] --> QE[Bilingual Query Expansion FR+EN]
    QE --> V[pgvector Cosine Search]
    QE --> K[Postgres ts_rank_cd]
    V --> RRF[Reciprocal Rank Fusion k=60]
    K --> RRF
    RRF --> GATE{relevance_score >= 0.15?}
    GATE -- No --> ABS[Abstain: no_relevant_clause]
    GATE -- Yes --> INJ[XML Delimiters + Injection Guard]
    INJ --> LLM[Ollama phi3.5:3.8b Sequential]
    LLM --> VER[Deterministic Quote & Page Verifier]
    VER --> OUT[Grounded ContractAnalysisItem]
```

---

## 4. Architecture Decision Records (ADRs)

| ID | Decision | Context | Rejected Alternatives | Trade-offs |
| :--- | :--- | :--- | :--- | :--- |
| **ADR-01** | **Hybrid RAG (`pgvector` + `tsvector` + RRF)** | Contracts mix semantic phrasing (*"plafond de révision"*) with exact codes (`DIS-SSD-1T`, `TVA 20%`, `DAP`). | Vector-only (misses exact SKUs/numbers); GraphRAG (excessive VRAM/latency for 4 GB GPU, per *Cahier des charges* p. 5). | Requires maintaining two indexes per chunk inside PostgreSQL. |
| **ADR-02** | **CPU `FastEmbed` (`paraphrase-multilingual-MiniLM-L12-v2`)** | Must support French + English contracts without competing with Ollama for 4 GB VRAM. | GPU-hosted embeddings; cloud embedding APIs. | Slightly slower batch ingestion on CPU, but 0 GB VRAM overhead. |
| **ADR-03** | **No Fine-Tuning** | Supplier contracts and annexes change dynamically; fine-tuning risks hallucination and exceeds 4 GB VRAM. | LoRA / QLoRA fine-tuning of 3B–7B models. | Relies on prompt engineering + Pydantic + deterministic quote verification. |
| **ADR-04** | **PostgreSQL + `pgvector`** | 16 GB RAM budget requires minimal container footprint and ACID joins with contract metadata. | Separate Qdrant / Milvus / Weaviate cluster. | Fewer moving parts; single backup/restore target. |
