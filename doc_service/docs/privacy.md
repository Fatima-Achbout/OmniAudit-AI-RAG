# Personal data masking (step 9c)

Specification §6.2: detect personal data (names, phones, personal bank details) before text
is sent to the local model, and keep a separate, protected correspondence if re-identification
is needed. Choice of tools: [decisions/pii_masking.md](decisions/pii_masking.md).

**Read the results before relying on it**: on the frozen test set, 85.8 % of the personal
values were masked, and only 66.7 % of the person names. Masked text can still hold personal
data (see [Results](#results) and [Consumer guidance](#consumer-guidance)).

## What is masked, and where

The **page text** returned by `GET /documents/{id}/pages` (native or OCR text): it is the text a
service would send to a model. Four types:

| Type | Placeholder | Found by |
|---|---|---|
| Person name | `<PERSON_n>` | civility title (`M.`, `Mme`, `Mr`, `Ms`, `Dr`...) then a name; person label (`Réceptionné par`, `Received by`, `Livré par`, `Contact :`, `Chauffeur :`...) then two capitalised words or more; a line holding only such a name; names proposed by the spaCy model, kept after checks (below) |
| Phone | `<PHONE_n>` | Presidio's recogniser on `phonenumbers` (numbers valid in their region), kept when written as a phone (`+212...`, `06...`, `(0)5...`) or announced by a phone word on the line (`Tél`, `GSM`, `Fax`, `Mobile`...); dates and document numbers dropped |
| E-mail | `<EMAIL_n>` | plain pattern (no network lookup) |
| Bank account | `<BANK_ACCOUNT_n>` | IBAN of any country (ISO 13616 check), Moroccan RIB (24 digits, grouped 3-3-16-2, 3-3-4-4-4-4-2 or together; key not checked), French RIB (key checked) |

Checks of a name proposed by the model: two words or more, all capitalised (`Karim Alaoui`,
`ALAOUI Karim`), at least one in title case, none from the document vocabulary (the label
dictionaries of the classifier and the field extractor, plus organisation and address words such
as `SARL`, `Groupe`, `Banque`, `Magasin`, `Avenue`); not followed by a legal form (`... SARL`);
not after a street word (`boulevard Mohammed VI`); not on a line with an amount (a table row) or
a 5-digit postcode (an address).

**Not masked, on purpose**: company names, tax ids (ICE, IF, RC), company addresses, amounts,
dates and document numbers. They identify businesses, not people, and the audit needs them. The
extracted fields (`GET /documents/{id}`) are not masked either: they are the audit data.

All bank accounts are masked, not only "personal" ones: the text alone cannot tell a sole
trader's account from a company's, and the analysis does not need the number itself.

## Placeholders and the correspondence table

- Numbered per document and per type, in order of appearance. The same value keeps the same
  placeholder on every page of the document: `SALMA BENNANI` and `Salma Bennani` are both
  `<PERSON_1>`; `06 61 23 45 67` and `+212 6 61 23 45 67` are both `<PHONE_1>` (last 9 digits
  compared). A model reading the text can still tell two people apart.
- The table from placeholder to original value is kept in `PiiVault`
  (`app/privacy/masking.py`), **apart from the stored results**, in memory, bounded like the
  result store (`DOC_SERVICE_STORE_SIZE`). It is never logged (its `repr` shows counts only) and
  never returned by the API.
- Re-identification (`PiiVault.reidentify(document_id, text)`) is available **inside the
  process only**. An HTTP endpoint needs authentication first, which the service does not have
  yet (see [api.md](api.md), Limits). When results move to MinIO (step 9b), the table must stay
  in a separate, access-restricted, encrypted place, or not be persisted at all.

## API

```json
{
  "document_id": "DOC-GRN",
  "masked": true,
  "masked_values": {"PERSON": 1},
  "pages": [{"number": 1, "...": "...", "text": "...\nRéceptionné par : M. <PERSON_1>\n..."}]
}
```

- `masked`: true when masking ran; false only when it is turned off
  (`DOC_SERVICE_PII_MASKING=false`, local debugging).
- `masked_values`: distinct values replaced, per type.
- **Fail closed**: if the detector cannot load (a spaCy model missing), extraction still works
  and returns its result, but `GET /pages` answers `503 pii_masking_unavailable` for that
  document: the text is withheld, never sent unmasked.
- The service log gives counts only (`1 personal value(s) masked`), never a value.

## Running offline

The spaCy models are Python packages installed from `requirements.txt` (pinned wheels with
their SHA-256). At run time nothing is downloaded:

- Presidio is given the two small models explicitly (its default would load, and download, a
  large English model);
- a missing model is refused (`PiiDetectionError`) before Presidio can try to download it;
- Presidio's e-mail and URL recognisers, which use `tldextract` (it may fetch the public suffix
  list), are not registered.

Two tests check this with network connections refused (`tests/test_privacy.py`).

Cost: the models load on the first extraction after start (3.4 to 4.0 s measured), then
detection takes 30 to 80 ms per page (in-process measure; the evaluation runs below average 58
to 74 ms per page).

## Evaluation

### Sets

Annotated by construction (`tools/make_pii_eval.py`): the page text of the synthetic documents
already in the repository (native PDFs only, read by the service's own reader), with lines of
personal data inserted at random line breaks, and lines that look like personal data but are not
(`Contact : Service comptabilité`, `Réf. client : CL-2026-0412`) to measure over-masking. The
three values the evaluation-set generator writes itself (`Karim Alaoui`, its phone, its RIB) are
annotated too.

| Set | Source documents | Pages | Values | Person | Phone | E-mail | Bank |
|---|---|---|---|---|---|---|---|
| `pii_dev` | samples, eval, eval2 (64 documents) | 75 | 255 | 116 | 52 | 31 | 56 |
| `pii_test` | eval3 (30 documents) | 35 | 162 | 66 | 53 | 15 | 28 |

The two sets share no name, no e-mail domain, no bank name, no phone or account format and no
sentence. The test set has formats the dev set has not: names with an initial (`K. Benjelloun`),
`Prénom NOM`, names inside a sentence, Moroccan IBANs, French RIBs, `+212 (0)5...`,
`06.12.34.56.78`, French numbers, and other decoys (`Approved by: Purchasing Department`).

### Metric (fixed before the first run, `tools/evaluate_pii.py`)

- **masked**: every character of a true value is inside a detected span, whatever its type;
  **partly**: some are (part of the value leaks); **missed**: none are. **Masking recall** =
  masked / all values: what does not leak.
- **typed**: masked by a span of the right type.
- **over-masking**: detected spans touching no true value (text hidden from the analysis for
  nothing); **precision** = detected spans touching a true value / all detected spans.

### Protocol

1. The detector was written from the design above, then both sets were generated, before the
   detector had run on any of their texts. Before writing the rules, the lines of the generated
   documents that hold personal data (all sets, eval3 included) were listed, and the small
   spaCy model was tried on samples and two documents of set 1.
2. Rules corrected on `pii_dev` only.
3. `pii_test` frozen by commit `d167a0f` (with the code, the generator and the metric), then run
   once. Its result is reported as is. SHA-256 of the file as committed (LF line endings; a
   Windows checkout with `core.autocrlf` shows CRLF and another hash):
   `630abbc339a80756066b94c7b53b51e30ee98a7a3033ba568e71f1323778ad0a`, checked with
   `git show d167a0f:doc_service/data/pii_test/pages.json | sha256sum`. A test checks that the
   committed sets are what the generator produces.

### Results

**Development set** (`pii_dev`), first run: masking recall 95.3 % (243 / 255), names 89.7 %,
precision 92.7 % (19 over-masked spans). Corrected on it: dates and identifiers taken for phones
(`05-01-2027`, `004954159444272`), `Main Warehouse` taken for a name (organisation words added,
also for `Coopérative Laitière Saïss`, which the new name-only-line rule would have taken), a
place name in an address line (`Aït Melloul`), names alone on a line missed (rule added). After the corrections: 100 % recall, 100 % precision. **This says
nothing about other documents**: the rules were corrected on these texts.

**Test set** (`pii_test`), single run ([privacy_run_test.txt](privacy_run_test.txt)):

| Type | Values | Masked | Partly | Missed | Recall | Over-masked |
|---|---|---|---|---|---|---|
| Person | 66 | 44 | 1 | 21 | **66.7 %** | 1 |
| Phone | 53 | 52 | 0 | 1 | 98.1 % | 0 |
| E-mail | 15 | 15 | 0 | 0 | 100.0 % | 0 |
| Bank account | 28 | 28 | 0 | 0 | 100.0 % | 0 |
| **All** | **162** | **139** | **1** | **22** | **85.8 %** | **1** |

Precision 99.3 % (140 / 141 detected spans). Every masked value had the right type. Time: models
loaded in 3.5 s, 74 ms per page.

### Causes of what leaked

| Cause | Values | Example |
|---|---|---|
| Name written with an initial: the name pattern needs words of two letters or more; this format was not in the dev set | 15 (14 missed, 1 partly) | `Prepared by K. Benjelloun`; `Visa du responsable : M. Sqalli` (here `M.` was read as "Monsieur": `Sqalli` masked, the initial left) |
| Name inside a sentence, after a verb rather than a label, not tagged by the small model | 5 | `Pour toute question, contactez SMITH Meryem au ...` |
| Name followed by something else on its line: the name-only-line rule needs the whole line | 2 | `Hicham Martin — ouazzani.khadija@...` |
| Phone in an unallocated range: `phonenumbers` only accepts numbers valid in their region (the generator drew random digits) | 1 | `+212686069178` |

Names written in full: 44 masked out of 51 (86.3 %). Names with an initial: none fully masked.

Over-masked: `Sidi Ghanem` in `Zone industrielle Sidi Ghanem, lot 77` (a place name built on a
person's name; the street-word check looks at the previous word only, `industrielle`).

These causes are not corrected in this step: correcting them on `pii_test` would make it
development data, like the field-extraction test sets (docs/evaluation.md), and a new frozen set
would be needed to measure the result.

## Consumer guidance

- Masked text **reduces** personal data, it does not guarantee its absence: on the test set, 14 %
  of the values leaked, mostly names. Keep the masked text on the local network and send it to
  the local model only, as the specification plans.
- A placeholder is a value, not a gap: `Réceptionné par : M. <PERSON_1>` means a named person
  signed. Do not ask the model to guess who.
- Do not use the page text to compare bank details between documents: the placeholders are
  numbered per document. Compare the extracted fields instead.

## Limits

- Names: written with an initial, inside running sentences without a label, or sharing their
  line with other text are often missed (see causes). Names of a single word are found only after
  a civility title.
- A company named after a person (`Ets Karim Alaoui SARL`) is kept, by rule: it is a company
  name.
- Phones: only numbers valid in their region (MA, FR, ES, BE, GB, US, DE, IT for national
  formats; any country with `+`); a mistyped number, or one written without `+`, `0` or `(` and
  without a phone word on its line, is not masked.
- Bank accounts: any 24-digit number in the Moroccan RIB layouts is masked (key not checked), so
  another identifier with that shape would be over-masked; IBAN and French RIB are checked.
- Addresses of individuals are not masked (company addresses are kept on purpose, and the text
  alone cannot tell them apart).
- One language model per page (French unless the page has more English function words).
- **OCR text is not in the evaluation** (native PDFs only): OCR errors in a name or a number can
  make it missed.
- The evaluation is synthetic and its sentences were written by the author of the rules; real
  documents will vary more.
- The correspondence table lives in memory: lost on restart, readable in the process only.
