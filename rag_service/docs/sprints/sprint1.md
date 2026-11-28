# Sprint 1 note

Scope: preprocessing prototype (B8 Sprint 1). All data is synthetic and anonymized.

## Delivered

- Text loading from the sample files with page markers (`loader.py`) and normalization of whitespace, hyphenation and repeated headers/footers (`normalize.py`).
- Rule-based clause parsing (`clauses.py`): articles, sections and numbered sub-clauses, titles, `parent_clause` hierarchy, `page_start`/`page_end`, and a `structure_detected` flag.
- Clause JSON output through a command line tool.
- Rule-based bilingual (French/English) multi-label categorisation (`categorize.py`) into the 11 config categories plus `other`. Matching ignores case and accents and uses whole words or phrases.
- Tests: `test_loader.py`, `test_normalize.py`, `test_clauses.py`, `test_categorize.py`, plus the Sprint 0 fixture tests.

## Demo

Offline, from the repository root:

```
python -m rag_service.app.ingestion.clauses contract_fr_001.txt
python -m pytest rag_service/tests/test_clauses.py rag_service/tests/test_categorize.py -q -p no:cacheprovider
python -m pytest rag_service/tests -q -p no:cacheprovider -m "not integration"
```

Expected output shape:

- First command: a JSON list printed to stdout. Each item has `clause_number`, `title`, `text`, `page_start`, `page_end`, `parent_clause`. The first item is `"preamble"`, then `"1"`, `"2"`, `"2.1"`, and so on up to `"11"`.
- Test commands: a line of dots followed by `N passed in X.XXs`, with no failure.

Categorisation from Python:

```
python -c "from rag_service.app.ingestion.categorize import categorize_text; print(categorize_text('Pénalités de retard de livraison'))"
```

Expected: `['penalties', 'delivery']`.

## Limitations

- Headings are detected by rules only (`Article N`, `Clause N`, `Section N`, numbered lines with an uppercase title). Other layouts, such as lettered or roman numbering, are not recognised.
- Categories come from keyword lists, with no context. A clause that only mentions a topic in passing gets that label, and paraphrases without a listed keyword fall into `other`. Arabic keywords are not covered.
- Whole-word matching means inflected forms not in the lists (for example 'indexé') are missed.
- Categorisation accuracy has not been measured; there is no gold set yet.
- Input is limited to the synthetic text files. Real PDF, scanned documents and bounding boxes are not handled.
- No chunking, embeddings, retrieval or answer generation exists yet.
