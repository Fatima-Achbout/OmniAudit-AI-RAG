# Decision note: personal data masking (step 9c)

Status: decided for `doc_service`, to be confirmed by the team. The specification (§6.2, step
5 "Protection : masquage PII", stack "Presidio + règles dédiées") asks to detect personal data
(names, phones, personal bank details) before text is sent to the local model, and to keep a
separate, protected correspondence if re-identification is needed.

## Decision

- **Presidio Analyzer 2.2** (`presidio-analyzer`, MIT) as the detection framework, with
  **spaCy 3.8** (MIT) and its **small** models: `fr_core_news_sm` (LGPL-LR, linguistic
  resources, 26 MB installed) and `en_core_web_sm` (MIT, 15 MB). Phone numbers come from
  Presidio's recogniser on `phonenumbers` (Apache-2.0).
- **Dedicated rules** (`app/privacy/rules.py`, `recognizers.py`) next to the model: names after
  a civility title or a person label, lines holding only a name, checks of the names proposed
  by the model, phone shape, IBAN (ISO 13616 check), Moroccan RIB (24 digits), French RIB (key
  checked), e-mail pattern.
- **Pseudonyms** numbered per document (`<PERSON_1>`, `<PHONE_2>`), the same value keeping the
  same placeholder on every page; the table is kept in a separate in-memory vault.
- **Masked by default**, on the page text only (`GET /documents/{id}/pages`).

## Why

- Presidio is the tool named by the specification. It runs locally, takes our recognisers in
  its registry, and merges their results.
- The small spaCy models were measured on our documents before writing the rules (load 2.2 s,
  18 to 68 ms per document). Alone, they tag column labels (`Réf`, `Montant HT`), product words
  (`Câble`) and company names (`Médina Papeterie SARL`) as persons, but they also find names
  that no context announces. Hence the rules: the model proposes, the rules check.
- Presidio's default configuration loads `en_core_web_lg` (a model of several hundred MB) and
  downloads it when missing; its e-mail recogniser uses `tldextract`, which may fetch the public
  suffix list. The service configures Presidio explicitly instead: listed models only, its own
  e-mail pattern, and a missing model refused rather than downloaded. A test checks this with
  network connections refused.
- Placeholders keep the text readable for the model ("received by `<PERSON_1>`") and let it
  tell two people apart, without the values.

## Not retained

- **Larger spaCy models** (`md`, `lg`): not measured. They may find more names but weigh tens
  to hundreds of MB, and the false positives seen with the small models come from the document
  vocabulary, which a larger model would not necessarily avoid.
- **Presidio Anonymizer**: not needed; replacing spans by numbered placeholders is a few lines
  (`app/privacy/masking.py`) and keeps the numbering consistent across pages.
- **Masking the extracted fields** (`GET /documents/{id}`): the fields are company data needed
  for the audit (party names, tax ids, addresses, amounts); see [../privacy.md](../privacy.md)
  for the limit this leaves (a sole trader's name is a person's name).
- **A re-identification endpoint**: not before the service has authentication; the vault is
  readable inside the process only.

## Measured

Annotated synthetic sets, each frozen test set run once: see [../privacy.md](../privacy.md).
First test set: masking recall 85.8 %, names 66.7 %, precision 99.3 %. Rules then corrected on
the development sets, and a second test set, frozen before the corrections, run once: masking
recall 92.2 % (89.4 % of the inserted values), names 88.1 %, bank accounts 88.9 %, precision
92.8 %. Names are still the weak point: they are found from their context, and a label the
rules do not know leaves them to the small model.
