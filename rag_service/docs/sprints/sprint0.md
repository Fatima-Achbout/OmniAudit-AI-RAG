# Sprint 0 note

Scope: research, scope and shared contracts (B8 Sprint 0). All data is synthetic and anonymized.

## Delivered

- Four synthetic contracts in `rag_service/data/samples/`: `contract_fr_001.txt` (French, 4 pages, long delivery article of more than 450 tokens spanning a page break), `contract_en_001.txt` (English, 4 pages), `contract_injection_001.txt` (one clause carries an injected instruction, used as an untrusted-data test), `contract_noanswer_001.txt` (no late-delivery penalty clause, used for `evidence_found: false`).
- `manifest.json` listing contract id, file, supplier id and language of every sample.
- Mock JSON interfaces: `contract_evidence_example.json` (`/ask` response shape), `mock_discrepancies.json` (input from Engineer 3) and `mock_analysis_response.json` (`/analyze` response marked `"mock": true`, for Engineer 3).
- Decision note: `rag_service/docs/decisions/technical_decision_note.md` (categories, embedding candidates, vector-store comparison, chunking, hybrid retrieval, text-search configuration, citation metadata, error convention).
- Tests: `rag_service/tests/test_samples.py` checks page markers, structure, clause lengths, the injection and no-answer constraints, the payment clause, the manifest and the fixtures.

## Demo

Offline, from the repository root:

```
python -m pytest rag_service/tests/test_samples.py -q
```

Expected output shape: a line of dots followed by `N passed in X.XXs`, with no failure.

How to read the fixtures:

- `manifest.json`: `{"contracts": [{"contract_id", "file", "supplier_id", "language"}]}`. Later tasks append entries.
- `contract_evidence_example.json`: one `/ask` answer for the question about the payment deadline; the quote is the exact text of clause 5.1 on page 2 of `contract_fr_001.txt`.
- `mock_discrepancies.json`: list of discrepancies (`price_variance`, `late_delivery`, `quantity_over_po`), all for the supplier of `CTR-FR-001`.
- `mock_analysis_response.json`: matching `/analyze` response with one item per discrepancy, status, extracted parameters (rates and caps only, no computed amounts) and citations.

## Limitations

- Embedding model, vector store index, chunk size, fusion weights and thresholds are decisions on paper only. All are to be measured; nothing was benchmarked.
- No preprocessing, chunking, retrieval or answer generation exists yet; the fixtures are hand-written mocks, not service output.
- The schemas are proposals pending the joint schema meeting with Engineers 1 and 3.
- Samples are short synthetic text files. No real PDF, scanned document or Arabic contract is covered.
- The gold question set is not built yet.
