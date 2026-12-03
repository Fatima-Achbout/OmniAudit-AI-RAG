# Field extraction (step 6)

The values, statuses and checks built from this output (step 7) are in
[validation.md](validation.md).

`extract_fields` (`app/fields/extract.py`) takes the reading layer's output (native text or
OCR) and the document type (step 5), and returns, for every field it finds, the **printed
text**, its page and box, the text source, a confidence and the method used.

```python
from doc_service.app.classification.classifier import classify
from doc_service.app.extraction.document import read_document
from doc_service.app.fields.extract import extract_fields

content = read_document(pdf_bytes)
result = extract_fields(content, classify(content))
result.fields["document.totals.total_incl_tax"]
# FieldCandidate(raw_text="7 428,00", page=1, bbox=(519.97, 382.37, 555.0, 394.76),
#                source="native_text", confidence=1.0, method="totals")
result.line_count  # 3
result.notes  # why something was left out, e.g. several VAT amounts without a total
```

Paths follow the contract (`document.lines[1].quantity`) and are derived from the Pydantic
models, so the extractor and the contract cannot drift apart. Step 7
([validation.md](validation.md)) turns the printed text into typed values (`Decimal`, dates,
ISO currency), sets the statuses and checks consistency.

**Nothing is computed or guessed.** A field without a printed value is absent from `fields`
(it becomes `missing` at step 7, never zero); totals are never recomputed from the lines; two
VAT amounts are never added up to make a VAT total.

## How fields are found

The reading layer's lines are first regrouped into **visual rows** (same vertical position,
read left to right). OCR does not return lines in reading order, and on a skewed scan a value
sits a few points above or below its label; rows are rebuilt from geometry for both.

| Part | Rule | Method |
|---|---|---|
| Numbers, dates, PO reference, currency | Label at the start of a segment (e.g. `Facture N°`, `Date d'échéance`, `Votre commande`, `Devise`); the value follows on the same segment (`Facture n° : FAC/1`), else is the next segment to its right, else the aligned segment just below | `label_inline`, `label_right`, `label_below` |
| Buyer | Heading `Client`, `Facturé à`, `Acheteur`, `Bill to`, ... (or `Client : Name`); name below, then address lines and tax id while the block stays aligned | `party_block` |
| Supplier | Heading `Fournisseur`, `Vendeur`, `Supplier`, ... if present; otherwise the letterhead: first text at the top 30 % of page 1 that is not the title or a label | `party_block`, `letterhead` |
| Line items | Header row naming at least 3 columns (`Réf.`, `Désignation`, `Qté`, `Unité`, `P.U. HT`, `TVA`, `Total HT`, `Qté reçue`, ...); each cell goes to the column it overlaps; a row is an item if it has a quantity or a line total; a description-only row right under an item continues its description; the header may repeat on the next page | `table` |
| Totals | Totals label (`Total HT`, `TVA`, `Total TTC`, `Net à payer`, `Subtotal`, ...) below the table; the value is the rightmost amount on its row | `totals` |

Labels are matched on normalised text (case, accents and punctuation ignored), longest label
first (`Date d'échéance` is a due date, not a `Date`), per document type (`Commande N°` is the
PO number on an order and the PO reference on an invoice). The dictionaries are in
`app/fields/labels.py` (French and English).

Rules that keep wrong values out:

- a value must fit its kind: ids and dates contain a digit, a currency is one short code;
- without `:`, a value after its label in the same segment must start like a value, otherwise
  the label continues (`Date de livraison 12/11/2026` is not an invoice date);
- a label may have lost its spaces in OCR (`BonN°` for `Bon N°`) or be glued to its value
  (`ICE:001234567000089`), but must end on a word boundary (`Bonne` is not `Bon N°`); a glued
  value's box is cut in proportion to the characters, so its confidence is lowered by 10 %;
- the table ends at a totals label, a page number (`Page 1/2`), a vertical gap of more than 3
  line heights, or a row that is neither an item nor a wrapped description;
- a party block stops at a label (`Tél :`, `Email :`) and takes at most 3 address lines,
  joined with spaces;
- several VAT amounts without a single explicit VAT total (`Total TVA`) leave `total_tax`
  empty, with a note; repeated subtotals keep the last one, with a note.

## Confidence

`confidence` = reading confidence (lowest word score; 1.0 for native text) × method factor:
1.0 for labels on the same row, table cells and totals; 0.95 for a party block; 0.9 for a value
below its label; 0.85 for the letterhead; × 0.9 again for a value glued to its label. These are
provisional constants that rank the methods, not measured probabilities; at step 7 a field below
0.80 is `uncertain` ([validation.md](validation.md)).

## Measured result

`app/evaluation/field_accuracy.py` judges every field of the contract model:

| Outcome | Meaning |
|---|---|
| `correct` | printed text exact and box within tolerance, or absent and not found |
| `wrong_text` | something found, but not the printed text |
| `wrong_box` | printed text exact, box elsewhere |
| `missed` | printed but not found |
| `invented` | not printed but found (including lines beyond the real ones): the worst error |

```powershell
doc_service\.venv\Scripts\python.exe -m doc_service.tools.evaluate_fields
```

| Sample | Fields | Correct | Errors |
|---|---|---|---|
| `DOC-INV-0001` | 35 | 35 | |
| `DOC-INV-0002` (2 pages, 26 lines, buyer tax id absent) | 196 | 196 | |
| `DOC-PO-0001` | 34 | 34 | |
| `DOC-GRN-0001` | 18 | 18 | |
| `DOC-INV-0001-SCAN` (OCR) | 35 | 33 | 2 `wrong_box`: `20 %` boxes 3.5 pt short (OCR, see step 4) |
| `DOC-GRN-0001-SCAN` (OCR) | 18 | 18 | |
| **Native** | **283** | **283** | 0 invented |
| **OCR** | **53** | **51** | 0 wrong text, 0 invented |

The three `ICE:...` values that OCR glued to their label (step 4) are recovered here.

**These samples are a development set, not a test set.** They were generated by this project,
they share two layouts, and the rules were written and corrected while looking at them; the
result shows that the rules work on these layouts, not how they generalise. Two bugs were found
this way and fixed with general rules: a `Page 1/2` footer read as a table line (now: page
numbers and large gaps end the table) and `BonN°` not matched on a scan (now: labels may lose
their spaces). An independent annotated set (other layouts, real documents if available) is
needed to measure the specification's target (≥ 95 % of mandatory fields). On the separate
test set of step 9 the rules reach 72.2 %: the target is not met, see
[evaluation.md](evaluation.md) for the causes.

The rules are also checked on built cases (`tests/test_fields.py`): label variants, glued and
spaceless labels, longer labels mistaken for values, values of the wrong kind, parties with and
without headings, address stops, table ends (totals, page number, gap), wrapped descriptions,
tables over two pages, goods received notes, VAT never added up, absent totals. Disabling any
of these rules makes at least one test fail.

## Limits

- Tables need a header row naming 3 columns; a table without a header, or continued on a page
  without a repeated header, is not read (note `document.lines: No table header row found.`).
- Cells are assigned by horizontal overlap with the header; strongly misaligned columns or
  merged cells can go to the wrong column.
- The letterhead rule assumes the supplier is printed first at the top of page 1; a logo
  without text, or a buyer printed above the supplier without headings, defeats it.
- A multi-line address is joined with spaces; a block without alignment is not followed.
- French and English labels only. A label spelled differently (`Nº de pièce`, `Ref. client`)
  is not found and the field is missed (never invented). The specification's next stage, a local
  LLM (Ollama) for the fields the rules miss, is not implemented yet.
- `raw_text` is the printed text; the values (`7 428,00` → `7428.00`, `5 décembre 2026` →
  `2026-12-05`) are parsed at step 7 ([validation.md](validation.md)).
