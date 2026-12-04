# Values, statuses and checks (step 7)

`process_pdf` (`app/pipeline.py`) runs the whole extraction: read the PDF (native text or OCR),
classify it, find the printed text of each field (step 6), then **type the values, set the
statuses, check consistency and list the issues** (`app/validation/`). Its output is the
`ExtractionResult` of the [contract](document_contract.md).

```python
from doc_service.app.pipeline import process_pdf

result = process_pdf(pdf_bytes, "DOC-INV-0001")
result.document.totals.total_incl_tax.value  # Decimal("7428.00")
result.issues  # what the reviewer should look at
```

## Reading the printed text (`parse.py`)

| Type | Accepted | Result |
|---|---|---|
| Amount, quantity | `6 190,00`, `6.190,00`, `6,190.00`, `6'190.00`, `1 200,00 MAD`, `-12,00`, `45` | `Decimal`, printed decimals kept (`45,00` → `45.00`, `7,5` → `7.5`) |
| Tax rate | `20 %`, `5,5 %`, `20` | at least 2 decimals (`20.00`, `5.50`) |
| Date | `20/11/2026`, `20.11.2026`, `20-11-26`, `2026-11-20`, `5 décembre 2026`, `1er déc. 2026`, `lundi 5 janvier 2026`, `December 5, 2026`, `Nov 20th, 2026` | ISO date; numeric dates are read **day first** |
| Currency | ISO 4217 codes, `DH`, `DHS`, `Dhs`, `dirham(s)` → `MAD`, `€`/`euro(s)` → `EUR`, `£` → `GBP` | ISO code |
| Text | anything | spaces collapsed, nothing else changed |

Thousands separators must form groups of 3 digits (`6 19,00` is not read). Nothing is guessed
silently; a reading that needs an interpretation is kept but flagged:

| Case | Example | Reading | Issue |
|---|---|---|---|
| One separator followed by exactly 3 digits | `1,250` | `1.250` (decimal), could be `1250` | `ambiguous_value` |
| Numeric date valid only month first | `12/25/2026` | `2026-12-25` | `ambiguous_value` |
| `$` (dollar of several countries) | `$` | `USD` | `ambiguous_value` |
| OCR text with letters drawn like digits: `O`/`o` → 0, `I`/`l`/`\|` → 1 | `1O` | `10` | `ocr_correction` |

The OCR repair applies only to OCR text that cannot be read as it is and contains at least one
real digit. `B`/`8` and `S`/`5` are not repaired: the shapes differ enough for the reading to
stay doubtful, so `7 42B,00` is `invalid`.

## Status of each field (`build.py`)

| Situation | Status | Issue (severity) |
|---|---|---|
| Not found | `missing` (value `null`, never zero) | `missing_field` (`warning` if required, else `info`) |
| Found but unreadable as its type | `invalid` (printed text and box kept) | `unparsable_amount`, `unparsable_date`, `unknown_currency` (`error`) |
| Read with an interpretation (table above) | `uncertain` | `ocr_correction` or `ambiguous_value` (`warning`) |
| Proposed by the local model ([assist.md](assist.md)) | `uncertain` (confidence 0.5 or less) | `model_proposed_value` (`warning`), instead of `low_confidence` |
| Table cell of a column named by an assumed position ([fields.md](fields.md)) | `uncertain` | `column_guessed` (`warning`), instead of `low_confidence` |
| Header value under a label the rules do not know, named from the words of that label ([fields.md](fields.md#header-labels-the-dictionaries-do-not-know)) | `uncertain` | `label_guessed` (`warning`), instead of `low_confidence` |
| Confidence below 0.80 | `uncertain` | `low_confidence` (`warning`) |
| Involved in a failed check (below) | `uncertain` | the check's issue (`warning`) |
| Otherwise | `ok` | |

`confidence` is the reading confidence from step 6 (OCR score × method factor; 1.0 for a
native label on the same row), reported with 2 decimals; the status is decided on the
reported value, so a field shown at 0.80 is `ok`. A field can have several issues (for example
`ocr_correction` and `low_confidence`).

**Required fields** (`rules.py`), for which `missing` is a `warning`:

| Type | Required |
|---|---|
| Invoice | number, date, due date, PO reference, supplier name and tax id, buyer name, currency, totals; per line: description, quantity, unit price, line total |
| Purchase order | number, date, supplier name and tax id, buyer name, currency, totals; per line: description, quantity, unit price, line total |
| Goods received note | number, date, PO reference, supplier name; per line: description, quantity received |

## Consistency checks (`checks.py`)

Only readable values (`ok` or `uncertain`) enter a check; a check with a `missing` or
`invalid` input is skipped (that field already has its issue). A failed check **changes no
value**: the printed values stay as printed, the `ok` fields involved become `uncertain`, and
a `warning` issue explains the gap.

| Check | Documents | Issue | Fields made `uncertain` |
|---|---|---|---|
| quantity × unit price, rounded to the cent (half up) = line total | invoice, PO | `line_total_mismatch` | the 3 fields of the line |
| sum of line totals = total excluding tax | invoice, PO | `subtotal_mismatch` | total excluding tax |
| tax computed from the lines = total tax | invoice, PO | `tax_mismatch` | total tax |
| total excluding tax + total tax = total including tax | invoice, PO | `total_mismatch` | the 3 totals |
| due date ≥ invoice date; expected delivery ≥ order date | invoice, PO | `date_order` | both dates |

For the tax, three rounding practices are correct accounting and may differ by a few cents:
tax rounded once for the document, once per rate, or once per line. A printed total equal to
any of them is consistent (no tolerance otherwise).

## Other issues

| Code | Severity | When |
|---|---|---|
| `unknown_document_type` | `warning` | no type recognised (`document` is `null`) |
| `low_type_confidence` | `warning` | invoice, PO or GRN detected with confidence below 0.80 (labels only, or a contradiction) |
| `no_lines` | `warning` | no line item found |
| `extraction_note` | `info` | why step 6 left something out (no table header, several VAT amounts without a total, repeated subtotal) |

Issues are listed in this order: document type, fields in contract order, `no_lines`, checks,
notes.

## Measured result

`app/evaluation/value_accuracy.py` compares the final value of every field (JSON form, so the
printed decimals and the date reading are checked too) with the ground truth. What matters for
the audit is whether an error is flagged or silent:

| Outcome | Meaning |
|---|---|
| `correct` | right value and `ok`, or absent and `missing` |
| `correct_flagged` | right value, but `uncertain` (reviewed needlessly) |
| `wrong_flagged` | wrong value, `uncertain` |
| `wrong_silent` | wrong value reported `ok`: the worst error |
| `invalid` / `missed` | printed but unreadable / not found |
| `invented` | not printed but given a value |

```powershell
doc_service\.venv\Scripts\python.exe -m doc_service.tools.evaluate_values
```

| Sample | Fields | Correct | Flagged | Silent errors |
|---|---|---|---|---|
| `DOC-INV-0001`, `DOC-INV-0002`, `DOC-PO-0001`, `DOC-GRN-0001` | 283 | 283 | 0 | 0 |
| `DOC-INV-0001-SCAN` (OCR) | 35 | 30 | 5 `correct_flagged` | 0 |
| `DOC-GRN-0001-SCAN` (OCR) | 18 | 17 | 1 `correct_flagged` | 0 |

Native samples give no issue except the one field really absent (`DOC-INV-0002` has no buyer
tax id: `missing_field`, `info`). On the scans every value is right; 6 are flagged
`low_confidence` because the OCR score of the word is low (0.53 to 0.76) although the reading
is exact. A passed check (for example the line totals adding up to the printed subtotal)
corroborates such values, but it does not raise their status: the OCR scores are not
calibrated probabilities, and promoting a value on a check would need a measure on independent
documents first.

**These samples are a development set, not a test set** (see [fields.md](fields.md)): they
show that the rules work on these layouts, not how they generalise. The rules are also checked
on built cases (`tests/test_parse.py`, `tests/test_validation.py`): every format above, the
unreadable and ambiguous cases, each status and issue, each check failing and passing, checks
skipped on unreadable inputs, the three tax roundings. Disabling any rule makes at least one
test fail.

## Examples

The three clean examples (`docs/examples/invoice.json`, `purchase_order.json`,
`goods_received_note.json`) are the service's own output on their sample PDFs, written by
`python -m doc_service.tools.make_examples`; a test fails if they differ from the output.
`invoice_scanned_with_issues.json` remains an illustration (the clean scans do not show these
failures), but a test checks that the rules produce exactly its statuses, values and issues
from the printed text, boxes and confidences it shows.

## Limits

- French and English formats only; other date orders (year-month-day without dashes, US
  dates that are also valid day first such as `04/01/2027`) are read with the French
  convention.
- The tax check assumes the tax is computed on the line totals by rate; discounts, shipping
  costs or withholding printed between the lines and the totals are reported as mismatches
  (to review), not understood.
- No check across documents (invoice against PO and GRN): that is the audit service's job
  (Engineer 3).
- Confidence values are provisional ranks (step 6), not measured probabilities.
- On layouts unlike the development samples, a status `ok` is not proof: the separate test
  set of step 9 found 74 wrong values reported `ok` out of 2,160 fields, 58 of them on one
  receipt printing ordered and received quantities side by side (the ordered quantity is read
  as received); see [evaluation.md](evaluation.md).
