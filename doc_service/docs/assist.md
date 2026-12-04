# Local-model fallback (step 6, second stage)

The specification's second extraction stage ("extraction assistée", §5): a local model (Ollama,
`phi3.5:3.8b`) proposes the header fields the rules missed. Its risks are listed in §6.4:
answers must be validated JSON with mandatory evidence, the model must not compute, and the
document text is untrusted. The fallback is **off by default** (`DOC_SERVICE_LLM_FALLBACK`).

## What happens

1. The rules run as before ([fields.md](fields.md)).
2. The header fields of an invoice, order or receipt that the rules did not find are listed.
   Line items are never asked: they stay with the rules. A field the rules saw and declined
   on purpose, with a note on that field, is not asked either. For example, with several VAT
   amounts and no single VAT total, the rules add none of them up, and neither does the
   model. Nothing is sent when no field is missing or the type is `unknown` or `contract`.
3. The page text is **masked** (personal data replaced by `<PERSON_1>`, `<PHONE_1>` …,
   [privacy.md](privacy.md)) and sent to the local Ollama server in one request per document:
   - the instructions;
   - the fields asked;
   - the text between `<document>` and `</document>`, stated as data and not instructions.

   The answer is constrained by a JSON schema: for each field, `value` (the text exactly as
   printed) and `label` (the text printed just before or above it), or `null` for both.
4. Each proposal is checked against the page (below). Only the proposals that pass are added.
5. Types, statuses, checks and issues are computed as for the rules' values
   ([validation.md](validation.md)).

## Checks: a proposal is kept only if the document proves it

| # | Check | Reason when refused |
|---|---|---|
| 1 | A value was given | `no_answer` |
| 2 | No masked placeholder in the value or the label | `placeholder` |
| 3 | The value is printed within one line, spaces collapsed, at word edges (`077` is not printed in `FA-0077`) | `not_printed` |
| 4 | For a party's address or tax id: the party's name is known (found by the rules, or kept from the model: a name is asked before its party's other fields) | `no_party` |
| 5 | That value lies in the block under the name: same page, from 15 pt left of the name to its right end, within 8 line heights below | `other_party` |
| 6 | Except for an address, the label's words are printed right before the value. This means one of three places: on its line; on its row, to its left; or above it within 3 line heights, overlapping it. **Amounts: on the same row only** (above an amount is often another total's label). Words are compared whole, case and punctuation aside. A label that repeats the value at its end is cut. | `no_label` |
| 7 | The value reads as its type: date, amount and currency must parse. An identifier must have a digit, no `:` and no word of its own label (`N° pièce : Pièce 7`). | `wrong_type` |
| 8 | No value found by the rules, and no other proposal, is the same | `duplicate` |
| 9 | The model gave its label to no other field. A label names one field, so the model did not know which; the same field of the two parties (`ICE` for both tax ids) is allowed. | `same_label` |
| 10 | An address has no `:` and no tax id or contact label (`ICE`, `Tél` …): where the rules end an address. The rules' label lists only serve to refuse here, never to find a value. | `not_address` |
| 11 | An address holds no other field's value | `holds_other` |

A kept value has:

- its page and box: the words it covers, cut in proportion to the characters when it starts or
  ends inside a word (`PO-12` in `Réf:PO-12`);
- confidence 0.5 × the reading confidence of those words (0.5 on native text), always below the
  0.80 of `ok`;
- status **`uncertain`**, never `ok`, with a `model_proposed_value` warning ("… was proposed by
  the local model, under a label the rules do not know; please check.").

The model never replaces or changes a value found by the rules, never fills a line item, and
never adds a value that is not printed. Checks 6 to 11 were added during development. Each one
answers a wrong value the model gave on sets 1 to 3 or on the test page (see *Development
measure*). The thresholds (15 pt, 8 and 3 line heights) are those of the first version and
were not tuned.

## When the model cannot answer

If Ollama is unreachable, the model is missing, the timeout passes or the answer is not a
JSON object, the document keeps the rules' result. It gets an `extraction_note` issue, for
example "Local model not used: Ollama unreachable: ConnectError.". If personal data cannot be
masked (detector not loaded), nothing is sent and the note says "personal data masking
unavailable". The request never fails because of the model.

## Privacy and security

- Only masked text leaves the extraction, and only to a server on this machine or the compose
  network: `DOC_SERVICE_OLLAMA_URL` must be `http(s)` to `localhost`, `127.0.0.1`, `::1` or
  `ollama`, without path. Anything else stops the service at start.
- `DOC_SERVICE_LLM_FALLBACK=true` with `DOC_SERVICE_PII_MASKING=false` stops the service at
  start.
- The prompt and the answer are never logged. Error messages name the cause, never the content
  (tested). The log line of an extraction gives counts and time only:
  `model asked 4 field(s), kept 2, 1830 ms`, `model not needed`, `model failed (...)` or
  `model off`.
- Prompt injection: the document is marked as data, but this is not relied upon. Whatever the
  model answers, a value is kept only if it is printed and labelled on the page, and it is
  always `uncertain`. An instruction hidden in a document can at worst make the model propose
  a printed value under a printed label, which a reviewer then sees as a value to check.

## Settings

| Environment variable | Default | Meaning |
|---|---|---|
| `DOC_SERVICE_LLM_FALLBACK` | `false` | Ask the local model for the header fields the rules miss; needs `DOC_SERVICE_PII_MASKING=true` |
| `DOC_SERVICE_OLLAMA_URL` | `http://localhost:11434` | Local Ollama server (this machine or the compose's `ollama` service) |
| `DOC_SERVICE_OLLAMA_MODEL` | `phi3.5:3.8b` | Model asked, already pulled on the server |
| `DOC_SERVICE_LLM_TIMEOUT_S` | `120` | Longest wait for one answer, in seconds |

The service does not contact Ollama at start: a server or model missing shows on the first
extraction, as a note.

```powershell
ollama pull phi3.5:3.8b
```

```powershell
$env:DOC_SERVICE_LLM_FALLBACK = "true"
```

```powershell
uvicorn doc_service.app.main:app --port 8001
```

Request settings: temperature 0, seed 1, context 8,192 tokens, at most 768 tokens of answer.
The page text sent is cut at 12,000 characters (the first pages of a long document).

**Answers are not exactly repeatable.** With these settings, the same document has received a
different answer depending on the requests sent before it. For example, the due date of
`EVAL3-INV-05` was proposed as its invoice date in one run and refused in another. Runs on
the same set can therefore differ by a few values.

## Development measure (sets 1 to 3, never set 4)

`python -m doc_service.tools.evaluate_eval_set <set> --model phi3.5:3.8b`, the final version.
Development data: sets 1 to 3 were each run once for their reported result before
([evaluation.md](evaluation.md)).

| Set | Documents sent to the model | Fields asked | Values kept | Correct | Wrong | Invented | Model time per call (median / max) |
|---|---|---|---|---|---|---|---|
| 1 | 24 | 38 | 0 | - | - | - | 3.7 s / 7.6 s |
| 2 | 22 | 36 | 0 | - | - | - | 3.7 s / 10.2 s |
| 3 | 28 | 141 | 45 | 45 | 0 | 0 | 5.5 s / 8.9 s |

- Sets 1 and 2: the rules, improved on them, already find nearly everything. The model's
  proposals there were all refused, rightly: the right value under another field, the other
  party's value, or a value already found.
- Set 3 (its labels unknown to the rules): mandatory-field accuracy goes from 687/1,486
  (46.2 %) with the rules only to 729/1,486 (49.1 %) with the model. Silent errors (21) and
  invented values (9) are unchanged: they come from the rules, and the model never replaces
  a rules value. Refused proposals: `no_label` 27, `no_answer` 24, `not_printed` 12,
  `no_party` 10, `duplicate` 8, `other_party` 6, `same_label` 5, `wrong_type` 3,
  `placeholder` 1.
- Most of set 3's gap remains: the rules find no line item or party without a known heading
  or column title (the model is not asked for those), and 10 of its 38 documents are
  classified `unknown` or as another type.
- Wrong values seen while the checks were written, each answered by a check:
  - an amount per VAT rate taken as the VAT total (set 1), now not asked because the rules
    declined it;
  - a due date proposed as the invoice date, its label also given to the due date (set 3):
    `same_label`;
  - the buyer's tax id line as its address (test page): `not_address`.

  In one run of all three sets in a row, the same due date was proposed without the
  shared label and was kept, wrongly but flagged (see *Answers are not exactly repeatable*).

## Set 4 (frozen, run once in each configuration)

Run once in each configuration of the frozen protocol ([evaluation.md](evaluation.md), set
4), 4 December 2026, after the code, tests and this document were final. The field rules are
those of the freeze commit (`f57bd81`), apart from `"model"` added to the list of methods. Raw
outputs: [evaluation_run_set4_rules.txt](evaluation_run_set4_rules.txt) (A) and
[evaluation_run_set4_model.txt](evaluation_run_set4_model.txt) (B).

| Configuration | Mandatory fields correct | Native | Scans | Silent errors | Invented | Time per document (native / scan) |
|---|---|---|---|---|---|---|
| A. rules only | 511/1,462 **35.0 %** | 421/1,248 (33.7 %) | 90/214 (42.1 %) | 9 | 2 | 0.02 s / 2.65 s |
| B. rules + `phi3.5:3.8b` | 547/1,462 **37.4 %** | 451/1,248 (36.1 %) | 96/214 (44.9 %) | 9 | 4 | 4.46 s / 7.98 s |

**Target of 95 % not met, with or without the model.** The model adds 36 correct mandatory
fields (+2.4 points). It adds no silent error; it adds 2 invented values, both flagged.

The model in B:

- 35 calls (the 3 documents classified `unknown` are not sent), 0 failed, 133 fields asked;
- 43 values kept: **40 correct, 1 wrong, 2 invented**, all `uncertain` with their issue;
- refused proposals: `no_label` 26, `no_answer` 20, `other_party` 12, `not_printed` 12,
  `duplicate` 11, `no_party` 7, `placeholder` 2;
- time per call: median 4.4 s, max 8.4 s.

Causes of the 3 values that are not right:

- `EVAL4-PO-06`, supplier name `Acquéreur`. This is the buyer's heading, printed under the
  supplier's block; the rules had not found the supplier (heading `Société prestataire`
  unknown to them). A name has no type check: any printed text under a printed label passes
  checks 3 and 6.
- `EVAL4-PO-07` and its scan, invoice date `2026-09-10`. The rules classify this order as an
  invoice (as in A). The model then gave the order date, printed as `Date commande : 10 sept.
  2026`, as the invoice date, which an order does not have. Value and label are printed; the
  error comes from the document type.

Where the remaining gap comes from (A; B changes at most the header fields):

- of the 951 mandatory fields not correct in A, **839 are line items** (837 missed, 2 silent
  errors): unknown column titles, and the model is never asked for lines;
- 59 header fields, 31 party fields (6 of them silent errors), 22 totals (3 printed but not
  read as amounts, `EVAL4-INV-09`);
- 5 documents get the wrong type: 3 `unknown` (`EVAL4-GRN-05`, `EVAL4-INV-07`, `EVAL4-PO-03`),
  and the order `EVAL4-PO-07`, read as an invoice, with its scan.

Silent errors of A, unchanged in B (the model never replaces a rules value):

- supplier names taken from the title (`NOTE DE FACTURATION` on `EVAL4-INV-06` and its scan,
  `Billing Statement` on `EVAL4-INV-14`) or from another company's block (`EVAL4-GRN-01`, with
  its address);
- two buyer names glued by OCR (`LaitièreAzrou`, `HorizonDistribution`);
- two line descriptions taken from the reference column.

The invented values of A: the order's own number given as its PO reference on `EVAL4-PO-07`
and its scan, after the wrong type.

No change was made between the two runs or after them on set 4's account.

## Tests

- `tests/test_assist.py`: a built page and a scripted model. It covers:
  - every check and refusal reason, placeholders, word edges, label positions, party blocks
    (page, column, distance), names before their block, malformed answers;
  - what is asked and what is not (declined fields, other types, nothing missing);
  - masked text only in the prompt, document markers, text cut, answer schema;
  - box cutting, confidence, `uncertain` status and issue;
  - model and masking failures;
  - the Ollama client (request, URL allowlist, every failure, no content in errors);
  - settings, the app factory, the API log line, the pipeline;
  - a leak guard: no string of set 4's variants is in the fallback's code or prompt.
- Marked `integration`, against the local Ollama (skipped when the server or the model is
  missing):

  ```powershell
  python -m pytest doc_service/tests/test_assist.py -m integration
  ```

  One JSON answer, then the test page: every value kept must be the right one. This test found
  the `not_address` case: `phi3.5` proposed the buyer's tax id line as its address.
- A mutation run puts 72 deliberate faults in the fallback, the client, the settings, the app
  factory, the route and the issue. These tests catch all of them. Five survived the first
  run and were answered by new tests, or by removing a sort that changed nothing.

## Limits

- One line per value: an address printed over several lines is not found (`not_printed`),
  except for one line of it.
- The labels must be printed next to their value: a label in a table header far above, or in
  another column, does not count. The value is refused, even when the model was right.
- The model can still give a wrong field for a printed and labelled value. The checks do not
  know what a label means (`Exigible le` names a due date). Such a value is `uncertain` with
  its issue, never `ok`.
- Header fields only, and only for documents classified as invoice, order or receipt: the type
  of an `unknown` document is not asked.
- Time: one call per document with a missing field, about 2 to 8 s on an RTX 4060 Laptop
  (8 GB) once the model is loaded, about 30 s more for the first call after loading. On CPU
  only, expect much longer.
- Only `phi3.5:3.8b` has been measured. Another model needs its own measure.
