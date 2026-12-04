# Personal data masking (step 9c)

Specification §6.2: detect personal data (names, phones, personal bank details) before text
is sent to the local model, and keep a separate, protected correspondence if re-identification
is needed. Choice of tools: [decisions/pii_masking.md](decisions/pii_masking.md).

**Read the results before relying on it.** On the latest frozen test set (`pii_test2`, run
once), 92.2 % of the personal values were masked (89.4 % of the values inserted for the test),
88.1 % of the person names, and 7.2 % of the masked spans hid something that was not personal.
Masked text can still hold personal data (see [Results](#results) and
[Consumer guidance](#consumer-guidance)).

## What is masked, and where

The **page text** returned by `GET /documents/{id}/pages` (native or OCR text): it is the text a
service would send to a model. Four types:

| Type | Placeholder | Found by |
|---|---|---|
| Person name | `<PERSON_n>` | see the name rules below |
| Phone | `<PHONE_n>` | Presidio's recogniser on `phonenumbers` (numbers of a possible length for their region, allocated range or not), kept when written as a phone (`+212...`, `06...`, `(0)5...`) or announced by a phone word on the line (`Tél`, `GSM`, `Fax`, `Mobile`...); dates, numbers of fewer than 8 digits and document numbers dropped |
| E-mail | `<EMAIL_n>` | plain pattern (no network lookup) |
| Bank account | `<BANK_ACCOUNT_n>` | IBAN of any country (ISO 13616 check), Moroccan RIB (24 digits, grouped 3-3-16-2, 3-3-4-4-4-4-2 or together; key not checked), French RIB (key checked) |

**Names.** A name is one to four capitalised words (`Karim Alaoui`, `ALAOUI Karim`; words in
capitals have three letters or more), particles allowed (`El Idrissi`, `EL IDRISSI`, `el Fassi`),
possibly after an initial (`K. Benjelloun`, `J.-P. Martin`); at least one word in title case;
no word from the document vocabulary (the label dictionaries of the classifier and the field
extractor, organisation words such as `SARL`, `Groupe`, `Banque`, `Magasin`, job titles such as
`Directeur`, address words such as `Avenue`, `Zone`, `Lot`). It is masked when found:

- after a civility title (`Mme`, `Mr`, `Ms`, `Dr`, `Monsieur`...); then one word is enough.
  **`M.` is masked with the name**, since it may be an initial (`M. Sqalli` for Meryem Sqalli) as
  well as "Monsieur": `Réceptionné par : M. Karim Alaoui` becomes `Réceptionné par : <PERSON_1>`;
- after a person label (`Réceptionné par`, `Received by`, `Livré par`, `Signé par`, `Attn`,
  `Contact :`, `Chauffeur :`, `Magasinier :`, `Responsable :`...);
- alone in a part of a line (under a signature, or `Hicham Martin — h.martin@...`; parts are
  split at dashes, bars and slashes between spaces, commas, semicolons, brackets and runs of
  spaces);
- inside a sentence, after a lower-case word (`contactez SMITH Meryem au ...`), unless it
  continues an organisation name (`Bank of Africa Agadir`) or an address word comes earlier in
  its part of the line (`Zone industrielle Sidi Ghanem`);
- proposed by the spaCy model, and then kept only with two words or more, not followed by a
  legal form (`... SARL`), not after an address word in its part of the line, not on a line with
  an amount (a table row) or a 5-digit postcode (an address).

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
  process only**: with the queue ([queue.md](queue.md)), inside the worker that extracted the
  document. There is no HTTP endpoint for it: the optional service key ([api.md](api.md))
  identifies a calling service, not a user allowed to see personal data; such a decision
  belongs to the backend's roles.
- With MinIO storage (step 9b, [storage.md](storage.md)) the table is **not persisted**: the
  bucket holds the masked text only, and after a restart stored text cannot be re-identified.
  Persisting it would need a separate, access-restricted, encrypted place.

## API

```json
{
  "document_id": "DOC-GRN",
  "masked": true,
  "masked_values": {"PERSON": 1},
  "pages": [{"number": 1, "...": "...", "text": "...\nRéceptionné par : <PERSON_1>\n..."}]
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
(`Contact : Service comptabilité`, `Code article : 0522001144`) to measure over-masking. The
three values the evaluation-set generator writes itself (`Karim Alaoui`, its phone, its RIB) are
annotated too; they repeat on many pages, so the recall on **inserted values only** is reported
as well (added to the metric before `pii_test2` was frozen).

| Set | Page text from | Pages | Values | Inserted | Person | Phone | E-mail | Bank | Role |
|---|---|---|---|---|---|---|---|---|---|
| `pii_dev` | samples, eval, eval2 (64 documents) | 75 | 255 | 183 | 116 | 52 | 31 | 56 | development |
| `pii_test` | eval3 (30 documents) | 35 | 162 | 120 | 66 | 53 | 15 | 28 | test, run once; development since |
| `pii_test2` | eval, eval2, eval3 (90 documents) | 105 | 436 | 322 | 194 | 105 | 38 | 99 | test, run once |

The sets share no name, no e-mail domain, no bank name, no phone or account format and no
inserted sentence (tests check the pools and the decoys). Each test set has formats the sets
before it have not: `pii_test` names with an initial, `Prénom NOM`, names inside a sentence,
Moroccan IBANs, French RIBs; `pii_test2` compound first names (`Fatima-Zahra`), new labels
(`Bénéficiaire :`, `Responsable du dépôt:`, `Interlocuteur commercial :`), two names on a line,
IBANs and RIBs without spaces or with dashes, Spanish IBANs, `00212 ...`, `(+212) 522 ...`,
`+212 6-12-...`, mobile numbers in `07`, upper-case e-mail addresses, and new decoys. The page
text of `pii_test2` comes from documents already seen; only its inserted lines are new.

### Metric (fixed before the first run, `tools/evaluate_pii.py`)

- **masked**: every character of a true value is inside a detected span, whatever its type;
  **partly**: some are (part of the value leaks); **missed**: none are. **Masking recall** =
  masked / all values: what does not leak.
- **typed**: masked by a span of the right type.
- **over-masking**: detected spans touching no true value (text hidden from the analysis for
  nothing); **precision** = detected spans touching a true value / all detected spans.
- **inserted values only**: the masking recall without the three values the documents carry.

### Protocol

1. The detector was written from the design, then `pii_dev` and `pii_test` were generated,
   before the detector had run on any of their texts. Before writing the rules, the lines of the
   generated documents that hold personal data (all sets, eval3 included) were listed, and the
   small spaCy model was tried on samples and two documents of set 1.
2. Rules corrected on `pii_dev` only.
3. `pii_test` frozen by commit `d167a0f`, run once (result commit `88814ab`).
4. `pii_test2` generated and frozen by commit `3786e2a`, **before** any rule was changed after
   that run.
5. Rules corrected on `pii_dev` and `pii_test` (commit `4586652`), never on `pii_test2`.
6. `pii_test2` run once. Its result is reported as is.

SHA-256 of the frozen files as committed (LF line endings; a Windows checkout with
`core.autocrlf` shows CRLF and another hash), checked with
`git show <commit>:doc_service/data/<set>/pages.json | sha256sum`:

| Set | Commit | SHA-256 |
|---|---|---|
| `pii_test` | `d167a0f` | `630abbc339a80756066b94c7b53b51e30ee98a7a3033ba568e71f1323778ad0a` |
| `pii_test2` | `3786e2a` | `c00eb4d83adbbb31454cc482c64fa8757b80e4b6b976f9892be741a957cd0b7e` |

A test checks that the committed sets are what the generator produces.

### Results

Single runs of the frozen test sets, with the rules of their time:

| Set (rules) | All values | Inserted only | Person | Phone | E-mail | Bank | Precision |
|---|---|---|---|---|---|---|---|
| `pii_test` (`d167a0f`) | 85.8 % (139/162) | not measured then | 66.7 % | 98.1 % | 100 % | 100 % | 99.3 % (1 over-mask) |
| `pii_test2` (`4586652`) | **92.2 % (402/436)** | **89.4 % (288/322)** | **88.1 %** | 100 % | 100 % | **88.9 %** | **92.8 % (31 over-masks)** |

Raw outputs: [privacy_run_test.txt](privacy_run_test.txt),
[privacy_run_test2.txt](privacy_run_test2.txt). Every masked value had the right type in both
runs.

Development sets, after the corrections: 100 % recall and 100 % precision on `pii_dev` and
`pii_test`. **This says nothing about other documents**: the rules were corrected on these texts.

#### `pii_test` (first test set): causes and corrections

| Cause on `pii_test` | Values | Correction (on `pii_dev` + `pii_test`) |
|---|---|---|
| Name written with an initial (`Prepared by K. Benjelloun`; `M. Sqalli`, where `M.` was read as "Monsieur") | 15 (14 missed, 1 partly) | initials allowed before a name; `M.` masked with the name |
| Name inside a sentence, after a verb rather than a label (`contactez SMITH Meryem au ...`) | 5 | names after a lower-case word |
| Name followed by something else on its line (`Hicham Martin — e-mail`) | 2 | names alone in a part of a line |
| Phone in an unallocated range (`+212686069178`) | 1 | `phonenumbers` leniency "possible" instead of "valid" |
| Over-mask: `Sidi Ghanem` in `Zone industrielle Sidi Ghanem, lot 77` | 1 | address word anywhere earlier in the part of the line |

The new rules then over-masked on the development sets, corrected there: `Full HD` (words in
capitals now need three letters, particles in capitals allowed: `EL IDRISSI`), reference
fragments and amounts taken for phones with the new leniency (`02-16` in `CHA-ERG-02-16`,
`067.00`: at least 8 digits now), `Africa Agadir` in `Bank of Africa Agadir` (organisation
names continued after `of`, `de`, `du`...), and `Le Directeur Général` (job titles added).

#### `pii_test2`: causes of what leaked or was over-masked (not corrected)

| Cause | Values | Example |
|---|---|---|
| Label unknown to the rules, and the small model did not tag the name | 14 of 21 `Bénéficiaire :` names | `Bénéficiaire : BROWN Pierre — RIB ...` |
| Label with a complement before its colon: `Responsable` is a label only when the colon follows it | 9 of 18 `Responsable du dépôt:` names | `Responsable du dépôt: F. Tahiri` |
| Moroccan RIB written with dashes, a layout the rules do not have | 11 of 11 | `050-466-4087762768767467-63` |
| Over-mask: an article code shaped like a national phone number | 11 | `Code article : 0522001144` |
| Over-mask: a department or carrier name, two capitalised words after a person label | 20 | `Checked by Quality Control` (9), `Livreur : Messagerie Express` (6), `Contact : Plateforme Ouest` (5) |

Names: 147 of the 170 inserted names masked (86.5 %); every name after a known label or a title,
in a sentence or alone on a line part was masked. Bank accounts: 39 of the 50 inserted (78.0 %);
all IBANs and RIBs with spaces or without separators were masked. The decoys `M. le Responsable
des achats`, `Madame la Directrice Financière`, `Réf. dossier : 2026/77/0612` and `Imprimé le
05.12.2026 à 10:42` were not masked.

The causes show where the rules stand: a name is found from its **context**, and a context the
rules do not know (a new label) is missed unless the small model finds the name; a department
named like a person (`Quality Control`) after a known label is masked. Correcting these on
`pii_test2` would make it development data too; a new frozen set would then be needed to
measure the result.

## Consumer guidance

- Masked text **reduces** personal data, it does not guarantee its absence: on the last test set
  about 8 % of the values leaked, mostly names after labels unknown to the rules and bank
  accounts in an unknown layout. Keep the masked text on the local network and send it to the
  local model only, as the specification plans.
- A placeholder is a value, not a gap: `Réceptionné par : <PERSON_1>` means a named person
  signed. Do not ask the model to guess who.
- Some text is masked although it is not personal (a department after `Checked by`, an article
  code shaped like a phone number): a placeholder may hide a business value. Read amounts,
  references and parties from the extracted fields, not from the page text.
- Do not use the page text to compare bank details between documents: the placeholders are
  numbered per document. Compare the extracted fields instead.

## Limits

- Names are found from their context: after a label the rules do not know, or a label followed
  by a complement (`Responsable du dépôt:`), a name is masked only if the small model tags it.
  Names of a single word are found only after a civility title.
- A department, service or carrier named with two capitalised words after a person label
  (`Livreur : Messagerie Express`) is masked as a person.
- A company named after a person (`Ets Karim Alaoui SARL`) is kept, by rule: it is a company
  name.
- Phones: numbers of a possible length for their region (MA, FR, ES, BE, GB, US, DE, IT for
  national formats; any country with `+` or `00`), 8 digits or more. A number written without
  `+`, `0` or `(` and without a phone word on its line is not masked; a 10-digit code starting
  with `0` (`0522001144`) is masked as a phone.
- Bank accounts: Moroccan RIBs written with dashes or dots are missed; any 24-digit number in
  the Moroccan RIB layouts is masked (key not checked), so another identifier with that shape
  would be over-masked; IBAN and French RIB are checked.
- Addresses of individuals are not masked (company addresses are kept on purpose, and the text
  alone cannot tell them apart).
- One language model per page (French unless the page has more English function words).
- **OCR text is not in the evaluation** (native PDFs only): OCR errors in a name or a number can
  make it missed.
- The evaluation is synthetic, its sentences were written by the author of the rules, and the
  page text of the test sets comes from documents already seen; real documents will vary more.
- The correspondence table lives in memory: lost on restart, readable in the process only (the
  worker's, with the queue).
