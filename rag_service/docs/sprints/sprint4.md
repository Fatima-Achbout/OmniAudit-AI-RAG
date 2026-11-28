# Sprint 4 note

Scope: contract analysis agent interface, as agent tools and a Semantic Kernel plugin (B8 Sprint 4, B11.2). All data is synthetic and anonymized.

## Delivered

- `ContractTools(retriever, analyzer)` in `app/agent/tools.py`, with JSON-friendly functions for an agent:
  - `search_clauses(contract_id, query, top_k=5, mode='hybrid', categories=None)` returns a `SearchResponse`-shaped dict.
  - `get_clause(contract_id, clause_number)` returns a `ClauseOut`-shaped dict, or `None` when the clause does not exist.
  - `extract_clause_parameters(text, dtype)` returns `{"dtype", "parameters"}` with parsed literals (days, rates, caps, tolerances). No amount is computed.
  - `analyze_discrepancies(contract_id, discrepancies)` returns an `AnalyzeResponse`-shaped dict, built by the deterministic `ContractAnalyzer` and validated with the T-002 schemas. `human_validation_required` is passed through and is always true.
- `TOOL_SPECS`: a list of `{name, description, parameters}` descriptors (JSON-schema parameters) whose names match the `ContractTools` methods.
- `build_sk_plugin(tools)` in `app/agent/sk_plugin.py` returns a `ContractAuditPlugin` whose methods are decorated with `semantic_kernel.functions.kernel_function`. They take and return JSON strings and delegate to `ContractTools`. Invalid input returns `{"error": "..."}` as JSON. `register_plugin(kernel, tools, name='contract_audit')` adds it to a kernel.
- `semantic_kernel` is imported inside `build_sk_plugin` only. The module imports without it, and `build_sk_plugin` raises `ImportError` with the hint `python -m pip install semantic-kernel`.
- Demo command `python -m rag_service.app.agent.tools` (FakeEmbedder, in-memory stores).
- Tests: `test_agent_tools.py` (schema-valid output of each tool, `get_clause('5.1')`, invalid input, `TOOL_SPECS` against methods, `ImportError` with `sys.modules['semantic_kernel'] = None`, plugin delegation through a stand-in decorator, `register_plugin`, a real Semantic Kernel test skipped when the package is missing, the demo command).

## Demo

Offline, from the repository root:

```
python -m rag_service.app.agent.tools contract_fr_001.txt --output demo_analysis.json
python -m rag_service.app.agent.tools contract_fr_001.txt --discrepancies rag_service/data/samples/mock_discrepancies.json
python -m pytest rag_service/tests/test_agent_tools.py -q -p no:cacheprovider -m "not integration"
```

Expected output shape:

- First command: writes `demo_analysis.json` (UTF-8), an `AnalyzeResponse` with `contract_id` `CTR-FR-001` and one item per discrepancy of `mock_discrepancies.json` (D-001, D-002, D-003). Each item has `status`, `extracted_parameters`, `citations` (`clause_number`, `page`, `quote`, `chunk_id`, `final_score`), `reasoning_summary`, `missing_evidence` and `human_validation_required` true.
- Second command: the same JSON printed to stdout.
- Third command: a line of dots (one `s` when Semantic Kernel is not installed) followed by `N passed, 1 skipped in X.XXs`.

Exit code is 2 with a message on stderr for an unknown sample, a missing discrepancies file or invalid discrepancies.

## Limitations

- The I/O contract with Engineer 3 is still the proposed mock (`Discrepancy`, `AnalysisItem`, `AnalyzeResponse`). It has not been agreed in a joint schema meeting.
- Statuses are rule-based (retrieved categories, extracted parameters, exclusion patterns). They are not an interpretation of the clause and have not been validated on a gold set.
- The Semantic Kernel plugin was exercised in the default tests only through a stand-in decorator. It was not run against a real kernel or an LLM planner here, and `semantic-kernel` is not in `requirements.txt`.
- The demo uses the fake embedder and in-memory stores, so retrieval relevance is not representative and nothing is persisted.
- `get_clause` returns the first chunk of a clause, so a long clause split into several chunks is not returned whole.
- The tools are not exposed as REST endpoints yet. Latency, RAM and VRAM of the agent path are not measured, and retrieval metrics (Recall@K, MRR, citation accuracy) are not computed.
