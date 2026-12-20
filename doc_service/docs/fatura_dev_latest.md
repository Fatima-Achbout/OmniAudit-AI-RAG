# FATURA Development Latest Run (`dev` split, 1250 invoices)

- **Updated:** `2026-12-20 13:14:29 UTC` *(overwritten automatically on every run)*
- **Documents:** `1250` (`types={'invoice': 1249, 'unknown': 1}`)
- **Overall Accuracy:** **`92.2%`** (`6730 / 7300`)
- **Latency:** median **`2.02 s`**, max **`533.75 s`**

## Per-Field Accuracy

| Field | Scored | Accuracy | Correct | Correct (Flagged) | Wrong (Silent) | Wrong (Flagged) | Invalid | Missed |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `document.buyer.name` | 925 | **99.0%** | 916 | 0 | 0 | 0 | 0 | 9 |
| `document.currency` | 402 | **94.8%** | 381 | 0 | 0 | 0 | 0 | 21 |
| `document.due_date` | 725 | **99.0%** | 340 | 378 | 0 | 0 | 0 | 7 |
| `document.invoice_date` | 1225 | **99.8%** | 845 | 378 | 0 | 0 | 0 | 2 |
| `document.invoice_number` | 1100 | **99.5%** | 1095 | 0 | 0 | 3 | 0 | 2 |
| `document.po_reference` | 175 | **100.0%** | 175 | 0 | 0 | 0 | 0 | 0 |
| `document.supplier.name` | 850 | **49.8%** | 422 | 1 | 9 | 74 | 0 | 344 |
| `document.totals.total_excl_tax` | 623 | **99.2%** | 397 | 221 | 0 | 0 | 4 | 1 |
| `document.totals.total_incl_tax` | 875 | **93.1%** | 538 | 277 | 0 | 0 | 0 | 60 |
| `document.totals.total_tax` | 400 | **91.5%** | 128 | 238 | 0 | 0 | 0 | 34 |
| **ALL SCORED FIELDS** | **7300** | **92.2%** | **5237** | **1493** | **9** | **77** | **4** | **480** |

## Per-Document Results

```text
FATURA-T01-I150    type=invoice            scored 5/5  5.97s
FATURA-T01-I151    type=invoice            scored 5/5  2.64s
FATURA-T01-I152    type=invoice            scored 5/5  2.56s
FATURA-T01-I153    type=invoice            scored 6/6  2.49s
FATURA-T01-I154    type=invoice            scored 5/5  2.41s
FATURA-T01-I155    type=invoice            scored 6/6  2.54s
FATURA-T01-I156    type=invoice            scored 5/5  2.52s
FATURA-T01-I157    type=invoice            scored 5/5  2.78s
FATURA-T01-I158    type=invoice            scored 6/6  2.32s
FATURA-T01-I159    type=invoice            scored 6/6  2.30s
FATURA-T01-I160    type=invoice            scored 5/5  2.33s
FATURA-T01-I161    type=invoice            scored 6/6  2.33s
FATURA-T01-I162    type=invoice            scored 5/5  2.47s
FATURA-T01-I163    type=invoice            scored 6/6  2.39s
FATURA-T01-I164    type=invoice            scored 6/6  2.29s
FATURA-T01-I165    type=invoice            scored 6/6  2.65s
FATURA-T01-I166    type=invoice            scored 6/6  2.41s
FATURA-T01-I167    type=invoice            scored 6/6  2.33s
FATURA-T01-I168    type=invoice            scored 6/6  2.14s
FATURA-T01-I169    type=invoice            scored 6/6  2.35s
FATURA-T01-I170    type=invoice            scored 6/6  1.94s
FATURA-T01-I171    type=invoice            scored 6/6  2.40s
FATURA-T01-I172    type=invoice            scored 5/5  2.60s
FATURA-T01-I173    type=invoice            scored 5/5  2.51s
FATURA-T01-I174    type=invoice            scored 6/6  2.50s
FATURA-T02-I150    type=invoice            scored 5/6  2.03s
FATURA-T02-I151    type=invoice            scored 5/6  2.15s
FATURA-T02-I152    type=invoice            scored 5/6  2.13s
FATURA-T02-I153    type=invoice            scored 5/6  1.88s
FATURA-T02-I154    type=invoice            scored 5/6  2.01s
FATURA-T02-I155    type=invoice            scored 5/6  1.94s
FATURA-T02-I156    type=invoice            scored 5/6  2.05s
FATURA-T02-I157    type=invoice            scored 5/6  1.89s
FATURA-T02-I158    type=invoice            scored 5/6  1.84s
FATURA-T02-I159    type=invoice            scored 5/6  2.13s
FATURA-T02-I160    type=invoice            scored 5/6  1.95s
FATURA-T02-I161    type=invoice            scored 5/6  1.98s
FATURA-T02-I162    type=invoice            scored 5/6  1.92s
FATURA-T02-I163    type=invoice            scored 5/6  2.10s
FATURA-T02-I164    type=invoice            scored 5/6  1.90s
FATURA-T02-I165    type=invoice            scored 5/6  1.85s
FATURA-T02-I166    type=invoice            scored 5/6  1.88s
FATURA-T02-I167    type=invoice            scored 5/6  2.04s
FATURA-T02-I168    type=invoice            scored 5/6  2.04s
FATURA-T02-I169    type=invoice            scored 5/6  1.97s
FATURA-T02-I170    type=invoice            scored 5/6  2.08s
FATURA-T02-I171    type=invoice            scored 5/6  1.74s
FATURA-T02-I172    type=invoice            scored 5/6  1.98s
FATURA-T02-I173    type=invoice            scored 5/6  2.04s
FATURA-T02-I174    type=invoice            scored 5/6  2.04s
FATURA-T03-I150    type=invoice            scored 9/9  2.36s
FATURA-T03-I151    type=invoice            scored 9/9  2.24s
FATURA-T03-I152    type=invoice            scored 8/8  2.12s
FATURA-T03-I153    type=invoice            scored 8/8  2.45s
FATURA-T03-I154    type=invoice            scored 9/9  2.18s
FATURA-T03-I155    type=invoice            scored 9/9  2.14s
FATURA-T03-I156    type=invoice            scored 9/9  2.39s
FATURA-T03-I157    type=invoice            scored 8/8  2.28s
FATURA-T03-I158    type=invoice            scored 8/9  2.22s
FATURA-T03-I159    type=invoice            scored 9/9  2.25s
FATURA-T03-I160    type=invoice            scored 8/8  2.09s
FATURA-T03-I161    type=invoice            scored 9/9  2.23s
FATURA-T03-I162    type=invoice            scored 8/8  2.14s
FATURA-T03-I163    type=invoice            scored 8/8  2.22s
FATURA-T03-I164    type=invoice            scored 8/8  2.17s
FATURA-T03-I165    type=invoice            scored 9/9  2.04s
FATURA-T03-I166    type=invoice            scored 9/9  1.88s
FATURA-T03-I167    type=invoice            scored 9/9  2.40s
FATURA-T03-I168    type=invoice            scored 9/9  2.12s
FATURA-T03-I169    type=invoice            scored 8/8  2.11s
FATURA-T03-I170    type=invoice            scored 9/9  2.24s
FATURA-T03-I171    type=invoice            scored 9/9  2.23s
FATURA-T03-I172    type=invoice            scored 8/8  2.43s
FATURA-T03-I173    type=invoice            scored 9/9  2.07s
FATURA-T03-I174    type=invoice            scored 9/9  2.26s
FATURA-T04-I150    type=invoice            scored 5/5  1.78s
FATURA-T04-I151    type=invoice            scored 5/5  1.84s
FATURA-T04-I152    type=invoice            scored 5/5  1.89s
FATURA-T04-I153    type=invoice            scored 5/5  2.15s
FATURA-T04-I154    type=invoice            scored 5/5  2.00s
FATURA-T04-I155    type=invoice            scored 5/5  2.04s
FATURA-T04-I156    type=invoice            scored 5/5  2.27s
FATURA-T04-I157    type=invoice            scored 5/5  1.92s
FATURA-T04-I158    type=invoice            scored 5/5  2.12s
FATURA-T04-I159    type=invoice            scored 5/5  2.18s
FATURA-T04-I160    type=invoice            scored 5/5  1.93s
FATURA-T04-I161    type=invoice            scored 5/5  2.09s
FATURA-T04-I162    type=invoice            scored 5/5  1.91s
FATURA-T04-I163    type=invoice            scored 5/5  2.07s
FATURA-T04-I164    type=invoice            scored 5/5  1.71s
FATURA-T04-I165    type=invoice            scored 5/5  1.78s
FATURA-T04-I166    type=invoice            scored 5/5  2.00s
FATURA-T04-I167    type=invoice            scored 5/5  2.14s
FATURA-T04-I168    type=invoice            scored 5/5  2.04s
FATURA-T04-I169    type=invoice            scored 5/5  1.86s
FATURA-T04-I170    type=invoice            scored 5/5  2.16s
FATURA-T04-I171    type=invoice            scored 5/5  2.03s
FATURA-T04-I172    type=invoice            scored 5/5  2.03s
FATURA-T04-I173    type=invoice            scored 5/5  1.93s
FATURA-T04-I174    type=invoice            scored 5/5  1.92s
FATURA-T05-I150    type=invoice            scored 7/8  2.28s
FATURA-T05-I151    type=invoice            scored 7/8  2.09s
FATURA-T05-I152    type=invoice            scored 7/8  2.26s
FATURA-T05-I153    type=invoice            scored 7/8  2.46s
FATURA-T05-I154    type=invoice            scored 5/7  2.14s
FATURA-T05-I155    type=invoice            scored 6/7  2.15s
FATURA-T05-I156    type=invoice            scored 7/8  1.98s
FATURA-T05-I157    type=invoice            scored 4/7  2.07s
FATURA-T05-I158    type=invoice            scored 7/8  2.07s
FATURA-T05-I159    type=invoice            scored 7/8  2.06s
FATURA-T05-I160    type=invoice            scored 7/8  2.34s
FATURA-T05-I161    type=invoice            scored 5/7  2.16s
FATURA-T05-I162    type=invoice            scored 7/8  2.03s
FATURA-T05-I163    type=invoice            scored 7/8  2.58s
FATURA-T05-I164    type=invoice            scored 7/8  2.36s
FATURA-T05-I165    type=invoice            scored 5/7  2.10s
FATURA-T05-I166    type=invoice            scored 7/8  2.32s
FATURA-T05-I167    type=invoice            scored 7/8  2.33s
FATURA-T05-I168    type=invoice            scored 6/7  2.15s
FATURA-T05-I169    type=invoice            scored 7/8  2.19s
FATURA-T05-I170    type=invoice            scored 7/8  2.18s
FATURA-T05-I171    type=invoice            scored 7/8  2.04s
FATURA-T05-I172    type=invoice            scored 6/7  2.37s
FATURA-T05-I173    type=invoice            scored 7/8  2.18s
FATURA-T05-I174    type=invoice            scored 7/8  2.01s
FATURA-T06-I150    type=invoice            scored 8/8  1.96s
FATURA-T06-I151    type=invoice            scored 8/8  2.01s
FATURA-T06-I152    type=invoice            scored 9/9  2.10s
FATURA-T06-I153    type=invoice            scored 9/9  2.03s
FATURA-T06-I154    type=invoice            scored 9/9  2.06s
FATURA-T06-I155    type=invoice            scored 9/9  1.85s
FATURA-T06-I156    type=invoice            scored 8/8  1.86s
FATURA-T06-I157    type=invoice            scored 9/9  1.90s
FATURA-T06-I158    type=invoice            scored 8/8  2.18s
FATURA-T06-I159    type=invoice            scored 9/9  2.06s
FATURA-T06-I160    type=invoice            scored 9/9  1.82s
FATURA-T06-I161    type=invoice            scored 9/9  2.20s
FATURA-T06-I162    type=invoice            scored 9/9  2.04s
FATURA-T06-I163    type=invoice            scored 9/9  2.12s
FATURA-T06-I164    type=invoice            scored 8/8  2.13s
FATURA-T06-I165    type=invoice            scored 8/8  1.78s
FATURA-T06-I166    type=invoice            scored 8/9  1.98s
FATURA-T06-I167    type=invoice            scored 9/9  1.93s
FATURA-T06-I168    type=invoice            scored 9/9  2.21s
FATURA-T06-I169    type=invoice            scored 9/9  1.72s
FATURA-T06-I170    type=invoice            scored 9/9  2.22s
FATURA-T06-I171    type=invoice            scored 9/9  1.85s
FATURA-T06-I172    type=invoice            scored 8/8  1.92s
FATURA-T06-I173    type=invoice            scored 9/9  1.98s
FATURA-T06-I174    type=invoice            scored 8/8  2.11s
FATURA-T07-I150    type=invoice            scored 7/7  1.91s
FATURA-T07-I151    type=invoice            scored 7/7  1.85s
FATURA-T07-I152    type=invoice            scored 7/7  1.98s
FATURA-T07-I153    type=invoice            scored 7/7  1.75s
FATURA-T07-I154    type=invoice            scored 7/7  1.79s
FATURA-T07-I155    type=invoice            scored 7/7  1.98s
FATURA-T07-I156    type=invoice            scored 7/7  1.65s
FATURA-T07-I157    type=invoice            scored 7/7  1.86s
FATURA-T07-I158    type=invoice            scored 8/8  1.72s
FATURA-T07-I159    type=invoice            scored 7/7  1.83s
FATURA-T07-I160    type=invoice            scored 7/7  2.09s
FATURA-T07-I161    type=invoice            scored 7/7  1.81s
FATURA-T07-I162    type=invoice            scored 8/8  1.76s
FATURA-T07-I163    type=invoice            scored 6/6  1.94s
FATURA-T07-I164    type=invoice            scored 7/7  2.10s
FATURA-T07-I165    type=invoice            scored 7/7  2.01s
FATURA-T07-I166    type=invoice            scored 8/8  1.86s
FATURA-T07-I167    type=invoice            scored 7/7  1.97s
FATURA-T07-I168    type=invoice            scored 7/7  1.84s
FATURA-T07-I169    type=invoice            scored 7/7  1.99s
FATURA-T07-I170    type=invoice            scored 6/7  2.04s
FATURA-T07-I171    type=invoice            scored 7/7  1.83s
FATURA-T07-I172    type=invoice            scored 7/7  1.97s
FATURA-T07-I173    type=invoice            scored 7/7  1.86s
FATURA-T07-I174    type=invoice            scored 7/7  1.89s
FATURA-T08-I150    type=invoice            scored 7/7  2.73s
FATURA-T08-I151    type=invoice            scored 7/7  2.82s
FATURA-T08-I152    type=invoice            scored 7/7  2.69s
FATURA-T08-I153    type=invoice            scored 7/7  2.69s
FATURA-T08-I154    type=invoice            scored 8/8  2.65s
FATURA-T08-I155    type=invoice            scored 7/7  2.56s
FATURA-T08-I156    type=invoice            scored 7/7  2.47s
FATURA-T08-I157    type=invoice            scored 7/7  2.55s
FATURA-T08-I158    type=invoice            scored 8/8  2.49s
FATURA-T08-I159    type=invoice            scored 7/7  2.34s
FATURA-T08-I160    type=invoice            scored 7/7  2.54s
FATURA-T08-I161    type=invoice            scored 7/7  2.83s
FATURA-T08-I162    type=invoice            scored 7/7  2.66s
FATURA-T08-I163    type=invoice            scored 7/7  2.43s
FATURA-T08-I164    type=invoice            scored 7/7  2.58s
FATURA-T08-I165    type=invoice            scored 7/7  2.70s
FATURA-T08-I166    type=invoice            scored 7/7  2.75s
FATURA-T08-I167    type=invoice            scored 8/8  2.41s
FATURA-T08-I168    type=invoice            scored 8/8  2.70s
FATURA-T08-I169    type=invoice            scored 7/7  2.57s
FATURA-T08-I170    type=invoice            scored 7/7  2.67s
FATURA-T08-I171    type=invoice            scored 7/7  2.75s
FATURA-T08-I172    type=invoice            scored 8/8  2.53s
FATURA-T08-I173    type=invoice            scored 7/7  2.84s
FATURA-T08-I174    type=invoice            scored 8/8  2.28s
FATURA-T09-I150    type=invoice            scored 4/5  2.00s
FATURA-T09-I151    type=invoice            scored 4/5  1.75s
FATURA-T09-I152    type=invoice            scored 4/5  2.11s
FATURA-T09-I153    type=invoice            scored 4/5  2.10s
FATURA-T09-I154    type=invoice            scored 5/6  1.90s
FATURA-T09-I155    type=invoice            scored 5/6  2.04s
FATURA-T09-I156    type=invoice            scored 5/6  2.07s
FATURA-T09-I157    type=invoice            scored 4/5  2.01s
FATURA-T09-I158    type=invoice            scored 5/6  2.20s
FATURA-T09-I159    type=invoice            scored 4/5  1.96s
FATURA-T09-I160    type=invoice            scored 5/6  2.03s
FATURA-T09-I161    type=invoice            scored 4/5  2.14s
FATURA-T09-I162    type=invoice            scored 4/5  2.00s
FATURA-T09-I163    type=invoice            scored 4/5  2.04s
FATURA-T09-I164    type=invoice            scored 5/6  2.15s
FATURA-T09-I165    type=invoice            scored 4/5  1.95s
FATURA-T09-I166    type=invoice            scored 5/6  1.96s
FATURA-T09-I167    type=invoice            scored 5/6  1.78s
FATURA-T09-I168    type=invoice            scored 5/6  1.98s
FATURA-T09-I169    type=invoice            scored 5/6  1.89s
FATURA-T09-I170    type=invoice            scored 5/6  1.89s
FATURA-T09-I171    type=invoice            scored 5/6  1.93s
FATURA-T09-I172    type=invoice            scored 5/6  2.14s
FATURA-T09-I173    type=invoice            scored 5/6  2.00s
FATURA-T09-I174    type=invoice            scored 5/6  2.18s
FATURA-T10-I150    type=invoice            scored 4/6  2.54s
FATURA-T10-I151    type=invoice            scored 5/6  2.40s
FATURA-T10-I152    type=invoice            scored 5/6  2.38s
FATURA-T10-I153    type=invoice            scored 5/6  2.43s
FATURA-T10-I154    type=invoice            scored 5/6  2.50s
FATURA-T10-I155    type=invoice            scored 5/6  2.35s
FATURA-T10-I156    type=invoice            scored 5/6  2.36s
FATURA-T10-I157    type=invoice            scored 5/6  2.42s
FATURA-T10-I158    type=invoice            scored 5/6  2.52s
FATURA-T10-I159    type=invoice            scored 5/6  2.22s
FATURA-T10-I160    type=invoice            scored 5/6  2.30s
FATURA-T10-I161    type=invoice            scored 5/6  2.44s
FATURA-T10-I162    type=invoice            scored 5/6  2.37s
FATURA-T10-I163    type=invoice            scored 5/6  2.31s
FATURA-T10-I164    type=invoice            scored 5/6  2.09s
FATURA-T10-I165    type=invoice            scored 5/6  2.22s
FATURA-T10-I166    type=invoice            scored 5/6  2.47s
FATURA-T10-I167    type=invoice            scored 5/6  2.25s
FATURA-T10-I168    type=invoice            scored 5/6  2.63s
FATURA-T10-I169    type=invoice            scored 5/6  2.40s
FATURA-T10-I170    type=invoice            scored 4/6  2.37s
FATURA-T10-I171    type=invoice            scored 5/6  2.19s
FATURA-T10-I172    type=invoice            scored 5/6  2.30s
FATURA-T10-I173    type=invoice            scored 5/6  2.44s
FATURA-T10-I174    type=invoice            scored 5/6  2.53s
FATURA-T11-I150    type=invoice            scored 3/5  2.17s
FATURA-T11-I151    type=invoice            scored 3/5  2.14s
FATURA-T11-I152    type=invoice            scored 3/5  2.13s
FATURA-T11-I153    type=invoice            scored 3/5  2.18s
FATURA-T11-I154    type=invoice            scored 3/5  1.92s
FATURA-T11-I155    type=invoice            scored 3/5  2.17s
FATURA-T11-I156    type=invoice            scored 3/5  2.15s
FATURA-T11-I157    type=invoice            scored 3/5  2.22s
FATURA-T11-I158    type=invoice            scored 3/5  2.11s
FATURA-T11-I159    type=invoice            scored 3/5  1.93s
FATURA-T11-I160    type=invoice            scored 3/5  2.06s
FATURA-T11-I161    type=invoice            scored 3/5  2.15s
FATURA-T11-I162    type=invoice            scored 3/5  2.24s
FATURA-T11-I163    type=invoice            scored 3/5  2.14s
FATURA-T11-I164    type=invoice            scored 3/5  1.83s
FATURA-T11-I165    type=invoice            scored 3/5  2.06s
FATURA-T11-I166    type=invoice            scored 3/5  1.90s
FATURA-T11-I167    type=invoice            scored 3/5  2.06s
FATURA-T11-I168    type=invoice            scored 3/5  2.05s
FATURA-T11-I169    type=invoice            scored 3/5  2.00s
FATURA-T11-I170    type=invoice            scored 3/5  2.00s
FATURA-T11-I171    type=invoice            scored 3/5  1.97s
FATURA-T11-I172    type=invoice            scored 3/5  2.22s
FATURA-T11-I173    type=invoice            scored 3/5  2.17s
FATURA-T11-I174    type=invoice            scored 3/5  1.96s
FATURA-T12-I150    type=invoice            scored 7/8  2.86s
FATURA-T12-I151    type=invoice            scored 6/7  2.69s
FATURA-T12-I152    type=invoice            scored 7/8  2.66s
FATURA-T12-I153    type=invoice            scored 7/8  2.30s
FATURA-T12-I154    type=invoice            scored 7/8  2.56s
FATURA-T12-I155    type=invoice            scored 6/7  2.64s
FATURA-T12-I156    type=invoice            scored 7/8  2.63s
FATURA-T12-I157    type=invoice            scored 7/8  2.60s
FATURA-T12-I158    type=invoice            scored 6/7  2.93s
FATURA-T12-I159    type=invoice            scored 7/8  2.69s
FATURA-T12-I160    type=invoice            scored 7/8  2.61s
FATURA-T12-I161    type=invoice            scored 7/8  2.66s
FATURA-T12-I162    type=invoice            scored 7/8  2.81s
FATURA-T12-I163    type=invoice            scored 7/8  2.51s
FATURA-T12-I164    type=invoice            scored 7/8  2.61s
FATURA-T12-I165    type=invoice            scored 6/7  2.44s
FATURA-T12-I166    type=invoice            scored 7/8  2.49s
FATURA-T12-I167    type=invoice            scored 7/8  2.53s
FATURA-T12-I168    type=invoice            scored 6/7  2.36s
FATURA-T12-I169    type=invoice            scored 6/7  2.44s
FATURA-T12-I170    type=invoice            scored 6/7  2.52s
FATURA-T12-I171    type=invoice            scored 6/7  2.79s
FATURA-T12-I172    type=invoice            scored 7/8  2.78s
FATURA-T12-I173    type=invoice            scored 7/8  1.96s
FATURA-T12-I174    type=invoice            scored 7/8  533.75s
FATURA-T13-I150    type=invoice            scored 3/4  1.99s
FATURA-T13-I151    type=invoice            scored 3/4  1.82s
FATURA-T13-I152    type=invoice            scored 3/4  1.97s
FATURA-T13-I153    type=invoice            scored 3/4  1.72s
FATURA-T13-I154    type=invoice            scored 3/4  2.07s
FATURA-T13-I155    type=invoice            scored 3/4  1.47s
FATURA-T13-I156    type=invoice            scored 3/4  1.55s
FATURA-T13-I157    type=invoice            scored 3/4  1.25s
FATURA-T13-I158    type=invoice            scored 3/4  1.49s
FATURA-T13-I159    type=invoice            scored 3/4  1.19s
FATURA-T13-I160    type=invoice            scored 3/4  1.65s
FATURA-T13-I161    type=invoice            scored 3/4  1.47s
FATURA-T13-I162    type=invoice            scored 3/4  1.92s
FATURA-T13-I163    type=invoice            scored 3/4  1.72s
FATURA-T13-I164    type=invoice            scored 3/4  1.91s
FATURA-T13-I165    type=invoice            scored 3/4  1.21s
FATURA-T13-I166    type=invoice            scored 3/4  1.41s
FATURA-T13-I167    type=invoice            scored 2/4  1.52s
FATURA-T13-I168    type=invoice            scored 3/4  1.25s
FATURA-T13-I169    type=invoice            scored 3/4  1.55s
FATURA-T13-I170    type=invoice            scored 3/4  1.47s
FATURA-T13-I171    type=invoice            scored 3/4  1.51s
FATURA-T13-I172    type=invoice            scored 3/4  1.34s
FATURA-T13-I173    type=invoice            scored 3/4  1.67s
FATURA-T13-I174    type=invoice            scored 3/4  1.48s
FATURA-T14-I150    type=invoice            scored 6/6  1.49s
FATURA-T14-I151    type=invoice            scored 6/6  1.49s
FATURA-T14-I152    type=invoice            scored 6/6  1.49s
FATURA-T14-I153    type=invoice            scored 6/6  1.46s
FATURA-T14-I154    type=invoice            scored 6/6  1.40s
FATURA-T14-I155    type=invoice            scored 6/6  1.52s
FATURA-T14-I156    type=invoice            scored 6/6  1.62s
FATURA-T14-I157    type=invoice            scored 6/6  1.50s
FATURA-T14-I158    type=invoice            scored 6/6  1.46s
FATURA-T14-I159    type=invoice            scored 6/6  1.49s
FATURA-T14-I160    type=invoice            scored 6/6  1.45s
FATURA-T14-I161    type=invoice            scored 6/6  1.32s
FATURA-T14-I162    type=invoice            scored 6/6  1.33s
FATURA-T14-I163    type=invoice            scored 6/6  1.37s
FATURA-T14-I164    type=invoice            scored 5/6  1.34s
FATURA-T14-I165    type=invoice            scored 6/6  1.33s
FATURA-T14-I166    type=invoice            scored 6/6  1.34s
FATURA-T14-I167    type=invoice            scored 6/6  1.42s
FATURA-T14-I168    type=invoice            scored 6/6  1.34s
FATURA-T14-I169    type=invoice            scored 6/6  1.36s
FATURA-T14-I170    type=invoice            scored 6/6  1.25s
FATURA-T14-I171    type=invoice            scored 6/6  1.29s
FATURA-T14-I172    type=invoice            scored 6/6  1.25s
FATURA-T14-I173    type=invoice            scored 6/6  1.19s
FATURA-T14-I174    type=invoice            scored 6/6  1.24s
FATURA-T15-I150    type=invoice            scored 5/5  1.23s
FATURA-T15-I151    type=invoice            scored 5/5  1.14s
FATURA-T15-I152    type=invoice            scored 4/4  1.04s
FATURA-T15-I153    type=invoice            scored 5/5  1.18s
FATURA-T15-I154    type=invoice            scored 5/5  1.15s
FATURA-T15-I155    type=invoice            scored 5/5  1.05s
FATURA-T15-I156    type=invoice            scored 4/4  1.19s
FATURA-T15-I157    type=invoice            scored 5/5  1.04s
FATURA-T15-I158    type=invoice            scored 5/5  1.05s
FATURA-T15-I159    type=invoice            scored 5/5  1.10s
FATURA-T15-I160    type=invoice            scored 4/4  1.03s
FATURA-T15-I161    type=invoice            scored 5/5  1.11s
FATURA-T15-I162    type=invoice            scored 5/5  1.14s
FATURA-T15-I163    type=invoice            scored 5/5  1.07s
FATURA-T15-I164    type=invoice            scored 5/5  1.71s
FATURA-T15-I165    type=invoice            scored 4/4  2.04s
FATURA-T15-I166    type=invoice            scored 5/5  1.90s
FATURA-T15-I167    type=invoice            scored 5/5  1.77s
FATURA-T15-I168    type=invoice            scored 5/5  1.65s
FATURA-T15-I169    type=invoice            scored 4/4  1.78s
FATURA-T15-I170    type=invoice            scored 5/5  1.70s
FATURA-T15-I171    type=invoice            scored 5/5  1.72s
FATURA-T15-I172    type=invoice            scored 5/5  1.77s
FATURA-T15-I173    type=invoice            scored 5/5  1.93s
FATURA-T15-I174    type=invoice            scored 4/4  1.96s
FATURA-T16-I150    type=invoice            scored 6/6  1.82s
FATURA-T16-I151    type=invoice            scored 6/6  1.96s
FATURA-T16-I152    type=invoice            scored 6/6  2.10s
FATURA-T16-I153    type=invoice            scored 6/6  2.02s
FATURA-T16-I154    type=invoice            scored 6/6  1.82s
FATURA-T16-I155    type=invoice            scored 6/6  1.89s
FATURA-T16-I156    type=invoice            scored 6/6  1.76s
FATURA-T16-I157    type=invoice            scored 6/6  1.78s
FATURA-T16-I158    type=invoice            scored 6/6  1.72s
FATURA-T16-I159    type=invoice            scored 6/6  1.97s
FATURA-T16-I160    type=invoice            scored 6/6  1.77s
FATURA-T16-I161    type=invoice            scored 6/6  1.88s
FATURA-T16-I162    type=invoice            scored 6/6  1.80s
FATURA-T16-I163    type=invoice            scored 6/6  1.77s
FATURA-T16-I164    type=invoice            scored 6/6  1.90s
FATURA-T16-I165    type=invoice            scored 6/6  1.79s
FATURA-T16-I166    type=invoice            scored 6/6  1.96s
FATURA-T16-I167    type=invoice            scored 6/6  1.95s
FATURA-T16-I168    type=invoice            scored 5/6  1.84s
FATURA-T16-I169    type=invoice            scored 6/6  1.73s
FATURA-T16-I170    type=invoice            scored 6/6  1.78s
FATURA-T16-I171    type=invoice            scored 6/6  1.71s
FATURA-T16-I172    type=invoice            scored 6/6  1.97s
FATURA-T16-I173    type=invoice            scored 6/6  1.88s
FATURA-T16-I174    type=invoice            scored 6/6  1.91s
FATURA-T17-I150    type=invoice            scored 7/7  1.86s
FATURA-T17-I151    type=invoice            scored 7/7  1.87s
FATURA-T17-I152    type=invoice            scored 7/7  2.01s
FATURA-T17-I153    type=invoice            scored 7/7  1.86s
FATURA-T17-I154    type=invoice            scored 7/7  2.18s
FATURA-T17-I155    type=invoice            scored 7/7  1.99s
FATURA-T17-I156    type=invoice            scored 7/7  2.05s
FATURA-T17-I157    type=invoice            scored 7/7  2.03s
FATURA-T17-I158    type=invoice            scored 6/7  1.78s
FATURA-T17-I159    type=invoice            scored 7/7  1.99s
FATURA-T17-I160    type=invoice            scored 7/7  1.86s
FATURA-T17-I161    type=invoice            scored 7/7  2.09s
FATURA-T17-I162    type=invoice            scored 7/7  2.17s
FATURA-T17-I163    type=invoice            scored 7/7  2.04s
FATURA-T17-I164    type=invoice            scored 7/7  2.07s
FATURA-T17-I165    type=invoice            scored 7/7  2.04s
FATURA-T17-I166    type=invoice            scored 7/7  1.97s
FATURA-T17-I167    type=invoice            scored 7/7  2.17s
FATURA-T17-I168    type=invoice            scored 7/7  2.03s
FATURA-T17-I169    type=invoice            scored 7/7  1.94s
FATURA-T17-I170    type=invoice            scored 6/7  2.12s
FATURA-T17-I171    type=invoice            scored 7/7  2.13s
FATURA-T17-I172    type=invoice            scored 7/7  2.26s
FATURA-T17-I173    type=invoice            scored 7/7  1.95s
FATURA-T17-I174    type=invoice            scored 7/7  2.08s
FATURA-T18-I150    type=invoice            scored 5/6  2.02s
FATURA-T18-I151    type=invoice            scored 5/6  2.12s
FATURA-T18-I152    type=invoice            scored 6/7  1.97s
FATURA-T18-I153    type=invoice            scored 5/6  2.11s
FATURA-T18-I154    type=invoice            scored 5/6  2.16s
FATURA-T18-I155    type=invoice            scored 6/7  2.03s
FATURA-T18-I156    type=invoice            scored 6/7  2.03s
FATURA-T18-I157    type=invoice            scored 5/6  1.78s
FATURA-T18-I158    type=invoice            scored 6/7  1.96s
FATURA-T18-I159    type=invoice            scored 6/7  1.94s
FATURA-T18-I160    type=invoice            scored 6/7  1.82s
FATURA-T18-I161    type=invoice            scored 6/7  2.04s
FATURA-T18-I162    type=invoice            scored 6/7  2.11s
FATURA-T18-I163    type=invoice            scored 5/6  1.98s
FATURA-T18-I164    type=invoice            scored 6/7  1.90s
FATURA-T18-I165    type=invoice            scored 6/7  2.02s
FATURA-T18-I166    type=invoice            scored 6/7  2.04s
FATURA-T18-I167    type=invoice            scored 6/7  2.10s
FATURA-T18-I168    type=invoice            scored 6/7  2.06s
FATURA-T18-I169    type=invoice            scored 5/6  2.04s
FATURA-T18-I170    type=invoice            scored 5/6  1.81s
FATURA-T18-I171    type=invoice            scored 5/6  1.96s
FATURA-T18-I172    type=invoice            scored 5/6  1.99s
FATURA-T18-I173    type=invoice            scored 5/6  2.02s
FATURA-T18-I174    type=invoice            scored 6/7  1.98s
FATURA-T19-I150    type=invoice            scored 5/5  1.77s
FATURA-T19-I151    type=invoice            scored 5/5  1.89s
FATURA-T19-I152    type=invoice            scored 5/5  1.95s
FATURA-T19-I153    type=invoice            scored 5/5  1.96s
FATURA-T19-I154    type=invoice            scored 5/5  1.80s
FATURA-T19-I155    type=invoice            scored 5/5  1.99s
FATURA-T19-I156    type=invoice            scored 5/5  1.78s
FATURA-T19-I157    type=invoice            scored 5/5  1.74s
FATURA-T19-I158    type=invoice            scored 5/5  1.92s
FATURA-T19-I159    type=invoice            scored 5/5  1.75s
FATURA-T19-I160    type=invoice            scored 5/5  1.89s
FATURA-T19-I161    type=invoice            scored 5/5  2.01s
FATURA-T19-I162    type=invoice            scored 5/5  1.95s
FATURA-T19-I163    type=invoice            scored 5/5  1.80s
FATURA-T19-I164    type=invoice            scored 5/5  1.77s
FATURA-T19-I165    type=invoice            scored 5/5  1.89s
FATURA-T19-I166    type=invoice            scored 5/5  1.92s
FATURA-T19-I167    type=invoice            scored 5/5  1.90s
FATURA-T19-I168    type=invoice            scored 5/5  1.80s
FATURA-T19-I169    type=invoice            scored 5/5  1.98s
FATURA-T19-I170    type=invoice            scored 5/5  1.76s
FATURA-T19-I171    type=invoice            scored 5/5  1.87s
FATURA-T19-I172    type=invoice            scored 5/5  1.85s
FATURA-T19-I173    type=invoice            scored 5/5  1.76s
FATURA-T19-I174    type=invoice            scored 5/5  1.85s
FATURA-T20-I150    type=invoice            scored 5/5  1.70s
FATURA-T20-I151    type=invoice            scored 5/5  1.94s
FATURA-T20-I152    type=invoice            scored 4/4  1.77s
FATURA-T20-I153    type=invoice            scored 5/5  1.74s
FATURA-T20-I154    type=invoice            scored 4/4  1.79s
FATURA-T20-I155    type=invoice            scored 5/5  1.68s
FATURA-T20-I156    type=invoice            scored 4/4  1.57s
FATURA-T20-I157    type=invoice            scored 4/4  1.80s
FATURA-T20-I158    type=invoice            scored 4/4  1.87s
FATURA-T20-I159    type=invoice            scored 5/5  1.86s
FATURA-T20-I160    type=invoice            scored 5/5  1.91s
FATURA-T20-I161    type=invoice            scored 5/5  1.97s
FATURA-T20-I162    type=invoice            scored 5/5  1.61s
FATURA-T20-I163    type=invoice            scored 5/5  1.89s
FATURA-T20-I164    type=invoice            scored 5/5  1.79s
FATURA-T20-I165    type=invoice            scored 5/5  1.80s
FATURA-T20-I166    type=invoice            scored 5/5  1.81s
FATURA-T20-I167    type=invoice            scored 5/5  1.86s
FATURA-T20-I168    type=invoice            scored 5/5  1.97s
FATURA-T20-I169    type=invoice            scored 5/5  1.95s
FATURA-T20-I170    type=invoice            scored 5/5  1.69s
FATURA-T20-I171    type=invoice            scored 5/5  1.97s
FATURA-T20-I172    type=invoice            scored 5/5  1.56s
FATURA-T20-I173    type=invoice            scored 5/5  1.82s
FATURA-T20-I174    type=invoice            scored 5/5  1.55s
FATURA-T21-I150    type=invoice            scored 5/6  2.24s
FATURA-T21-I151    type=invoice            scored 6/7  2.05s
FATURA-T21-I152    type=invoice            scored 6/7  1.89s
FATURA-T21-I153    type=invoice            scored 5/6  2.01s
FATURA-T21-I154    type=invoice            scored 6/7  1.93s
FATURA-T21-I155    type=invoice            scored 5/6  2.19s
FATURA-T21-I156    type=invoice            scored 5/6  2.10s
FATURA-T21-I157    type=invoice            scored 5/6  1.97s
FATURA-T21-I158    type=invoice            scored 5/6  2.16s
FATURA-T21-I159    type=invoice            scored 5/6  2.11s
FATURA-T21-I160    type=invoice            scored 5/6  2.03s
FATURA-T21-I161    type=invoice            scored 5/6  1.96s
FATURA-T21-I162    type=invoice            scored 5/6  1.88s
FATURA-T21-I163    type=invoice            scored 5/6  2.11s
FATURA-T21-I164    type=invoice            scored 5/6  1.96s
FATURA-T21-I165    type=invoice            scored 6/7  2.06s
FATURA-T21-I166    type=invoice            scored 5/6  1.80s
FATURA-T21-I167    type=invoice            scored 5/6  2.12s
FATURA-T21-I168    type=invoice            scored 5/6  2.01s
FATURA-T21-I169    type=invoice            scored 5/6  1.91s
FATURA-T21-I170    type=invoice            scored 5/6  2.24s
FATURA-T21-I171    type=invoice            scored 5/6  1.99s
FATURA-T21-I172    type=invoice            scored 6/7  2.06s
FATURA-T21-I173    type=invoice            scored 5/6  1.93s
FATURA-T21-I174    type=invoice            scored 5/6  1.96s
FATURA-T22-I150    type=invoice            scored 5/5  1.75s
FATURA-T22-I151    type=invoice            scored 5/5  1.78s
FATURA-T22-I152    type=invoice            scored 5/5  1.96s
FATURA-T22-I153    type=invoice            scored 5/5  1.78s
FATURA-T22-I154    type=invoice            scored 5/5  1.72s
FATURA-T22-I155    type=invoice            scored 5/5  1.92s
FATURA-T22-I156    type=invoice            scored 5/5  1.94s
FATURA-T22-I157    type=invoice            scored 5/5  1.81s
FATURA-T22-I158    type=invoice            scored 5/5  1.67s
FATURA-T22-I159    type=invoice            scored 5/5  2.01s
FATURA-T22-I160    type=invoice            scored 5/5  1.98s
FATURA-T22-I161    type=invoice            scored 5/5  1.92s
FATURA-T22-I162    type=invoice            scored 5/5  1.88s
FATURA-T22-I163    type=invoice            scored 5/5  1.84s
FATURA-T22-I164    type=invoice            scored 5/5  1.93s
FATURA-T22-I165    type=invoice            scored 5/5  1.82s
FATURA-T22-I166    type=invoice            scored 5/5  1.79s
FATURA-T22-I167    type=invoice            scored 5/5  1.79s
FATURA-T22-I168    type=invoice            scored 5/5  1.85s
FATURA-T22-I169    type=invoice            scored 5/5  1.62s
FATURA-T22-I170    type=invoice            scored 5/5  1.80s
FATURA-T22-I171    type=invoice            scored 5/5  1.90s
FATURA-T22-I172    type=invoice            scored 5/5  1.88s
FATURA-T22-I173    type=invoice            scored 5/5  1.74s
FATURA-T22-I174    type=invoice            scored 5/5  1.84s
FATURA-T23-I150    type=invoice            scored 4/5  1.83s
FATURA-T23-I151    type=invoice            scored 4/5  2.06s
FATURA-T23-I152    type=invoice            scored 4/5  1.81s
FATURA-T23-I153    type=invoice            scored 5/6  1.78s
FATURA-T23-I154    type=invoice            scored 5/6  2.02s
FATURA-T23-I155    type=invoice            scored 5/6  1.94s
FATURA-T23-I156    type=invoice            scored 5/6  1.82s
FATURA-T23-I157    type=invoice            scored 4/5  1.88s
FATURA-T23-I158    type=invoice            scored 5/6  2.09s
FATURA-T23-I159    type=invoice            scored 4/5  1.83s
FATURA-T23-I160    type=invoice            scored 5/6  1.89s
FATURA-T23-I161    type=invoice            scored 5/6  1.75s
FATURA-T23-I162    type=invoice            scored 4/5  1.24s
FATURA-T23-I163    type=invoice            scored 5/6  1.21s
FATURA-T23-I164    type=invoice            scored 5/6  1.23s
FATURA-T23-I165    type=invoice            scored 5/6  1.84s
FATURA-T23-I166    type=invoice            scored 5/6  2.02s
FATURA-T23-I167    type=invoice            scored 5/6  1.94s
FATURA-T23-I168    type=invoice            scored 5/6  1.78s
FATURA-T23-I169    type=invoice            scored 4/5  1.87s
FATURA-T23-I170    type=invoice            scored 5/6  1.92s
FATURA-T23-I171    type=invoice            scored 5/6  2.02s
FATURA-T23-I172    type=invoice            scored 5/6  2.14s
FATURA-T23-I173    type=invoice            scored 4/5  1.91s
FATURA-T23-I174    type=invoice            scored 5/6  1.77s
FATURA-T24-I150    type=invoice            scored 4/5  1.93s
FATURA-T24-I151    type=invoice            scored 4/5  2.14s
FATURA-T24-I152    type=invoice            scored 4/5  2.23s
FATURA-T24-I153    type=invoice            scored 4/5  2.20s
FATURA-T24-I154    type=invoice            scored 4/5  2.19s
FATURA-T24-I155    type=invoice            scored 4/5  2.23s
FATURA-T24-I156    type=invoice            scored 4/5  2.01s
FATURA-T24-I157    type=invoice            scored 4/5  2.27s
FATURA-T24-I158    type=invoice            scored 4/5  1.82s
FATURA-T24-I159    type=invoice            scored 4/5  1.93s
FATURA-T24-I160    type=invoice            scored 4/5  2.18s
FATURA-T24-I161    type=invoice            scored 4/5  2.27s
FATURA-T24-I162    type=invoice            scored 4/5  2.24s
FATURA-T24-I163    type=invoice            scored 4/5  2.19s
FATURA-T24-I164    type=invoice            scored 4/5  1.89s
FATURA-T24-I165    type=invoice            scored 4/5  1.89s
FATURA-T24-I166    type=invoice            scored 4/5  2.03s
FATURA-T24-I167    type=invoice            scored 4/5  1.81s
FATURA-T24-I168    type=invoice            scored 4/5  2.04s
FATURA-T24-I169    type=invoice            scored 4/5  1.94s
FATURA-T24-I170    type=invoice            scored 4/5  2.00s
FATURA-T24-I171    type=invoice            scored 4/5  2.22s
FATURA-T24-I172    type=invoice            scored 4/5  2.08s
FATURA-T24-I173    type=invoice            scored 4/5  2.03s
FATURA-T24-I174    type=invoice            scored 4/5  2.14s
FATURA-T25-I150    type=invoice            scored 6/7  1.97s
FATURA-T25-I151    type=invoice            scored 6/7  1.97s
FATURA-T25-I152    type=invoice            scored 6/7  1.86s
FATURA-T25-I153    type=invoice            scored 6/7  2.08s
FATURA-T25-I154    type=invoice            scored 6/7  2.01s
FATURA-T25-I155    type=invoice            scored 6/7  1.96s
FATURA-T25-I156    type=invoice            scored 6/7  2.02s
FATURA-T25-I157    type=invoice            scored 6/7  1.86s
FATURA-T25-I158    type=invoice            scored 6/7  2.08s
FATURA-T25-I159    type=invoice            scored 6/7  2.00s
FATURA-T25-I160    type=invoice            scored 6/7  2.15s
FATURA-T25-I161    type=invoice            scored 6/7  2.09s
FATURA-T25-I162    type=invoice            scored 6/7  1.92s
FATURA-T25-I163    type=invoice            scored 6/7  2.00s
FATURA-T25-I164    type=invoice            scored 6/7  2.14s
FATURA-T25-I165    type=invoice            scored 6/7  1.83s
FATURA-T25-I166    type=invoice            scored 6/7  2.13s
FATURA-T25-I167    type=unknown            scored 0/7  1.87s
FATURA-T25-I168    type=invoice            scored 6/7  2.09s
FATURA-T25-I169    type=invoice            scored 6/7  2.02s
FATURA-T25-I170    type=invoice            scored 6/7  1.76s
FATURA-T25-I171    type=invoice            scored 6/7  2.14s
FATURA-T25-I172    type=invoice            scored 6/7  2.23s
FATURA-T25-I173    type=invoice            scored 6/7  2.10s
FATURA-T25-I174    type=invoice            scored 6/7  1.99s
FATURA-T26-I150    type=invoice            scored 4/4  1.67s
FATURA-T26-I151    type=invoice            scored 4/4  2.19s
FATURA-T26-I152    type=invoice            scored 4/4  1.74s
FATURA-T26-I153    type=invoice            scored 4/4  1.97s
FATURA-T26-I154    type=invoice            scored 4/4  2.10s
FATURA-T26-I155    type=invoice            scored 4/4  2.16s
FATURA-T26-I156    type=invoice            scored 3/4  2.00s
FATURA-T26-I157    type=invoice            scored 4/4  2.02s
FATURA-T26-I158    type=invoice            scored 4/4  2.15s
FATURA-T26-I159    type=invoice            scored 4/4  1.72s
FATURA-T26-I160    type=invoice            scored 4/4  1.95s
FATURA-T26-I161    type=invoice            scored 4/4  1.95s
FATURA-T26-I162    type=invoice            scored 4/4  1.94s
FATURA-T26-I163    type=invoice            scored 4/4  1.76s
FATURA-T26-I164    type=invoice            scored 4/4  2.01s
FATURA-T26-I165    type=invoice            scored 4/4  2.09s
FATURA-T26-I166    type=invoice            scored 4/4  2.14s
FATURA-T26-I167    type=invoice            scored 4/4  2.15s
FATURA-T26-I168    type=invoice            scored 4/4  2.02s
FATURA-T26-I169    type=invoice            scored 4/4  2.12s
FATURA-T26-I170    type=invoice            scored 4/4  1.98s
FATURA-T26-I171    type=invoice            scored 4/4  1.86s
FATURA-T26-I172    type=invoice            scored 4/4  2.07s
FATURA-T26-I173    type=invoice            scored 4/4  2.07s
FATURA-T26-I174    type=invoice            scored 4/4  2.07s
FATURA-T27-I150    type=invoice            scored 3/3  1.81s
FATURA-T27-I151    type=invoice            scored 3/3  1.94s
FATURA-T27-I152    type=invoice            scored 3/3  1.96s
FATURA-T27-I153    type=invoice            scored 3/3  2.06s
FATURA-T27-I154    type=invoice            scored 3/3  1.90s
FATURA-T27-I155    type=invoice            scored 3/3  1.94s
FATURA-T27-I156    type=invoice            scored 3/3  2.14s
FATURA-T27-I157    type=invoice            scored 3/3  2.06s
FATURA-T27-I158    type=invoice            scored 3/3  1.98s
FATURA-T27-I159    type=invoice            scored 3/3  1.93s
FATURA-T27-I160    type=invoice            scored 3/3  2.08s
FATURA-T27-I161    type=invoice            scored 3/3  1.93s
FATURA-T27-I162    type=invoice            scored 3/3  2.01s
FATURA-T27-I163    type=invoice            scored 3/3  1.81s
FATURA-T27-I164    type=invoice            scored 3/3  2.03s
FATURA-T27-I165    type=invoice            scored 3/3  2.15s
FATURA-T27-I166    type=invoice            scored 3/3  1.98s
FATURA-T27-I167    type=invoice            scored 3/3  1.85s
FATURA-T27-I168    type=invoice            scored 3/3  1.89s
FATURA-T27-I169    type=invoice            scored 3/3  2.14s
FATURA-T27-I170    type=invoice            scored 3/3  2.10s
FATURA-T27-I171    type=invoice            scored 3/3  2.20s
FATURA-T27-I172    type=invoice            scored 3/3  1.91s
FATURA-T27-I173    type=invoice            scored 3/3  1.91s
FATURA-T27-I174    type=invoice            scored 3/3  2.04s
FATURA-T28-I150    type=invoice            scored 5/5  1.91s
FATURA-T28-I151    type=invoice            scored 4/5  1.96s
FATURA-T28-I152    type=invoice            scored 5/5  1.86s
FATURA-T28-I153    type=invoice            scored 5/5  2.05s
FATURA-T28-I154    type=invoice            scored 5/5  1.86s
FATURA-T28-I155    type=invoice            scored 5/5  1.84s
FATURA-T28-I156    type=invoice            scored 5/5  1.96s
FATURA-T28-I157    type=invoice            scored 5/5  2.07s
FATURA-T28-I158    type=invoice            scored 5/5  1.90s
FATURA-T28-I159    type=invoice            scored 5/5  1.89s
FATURA-T28-I160    type=invoice            scored 5/5  1.92s
FATURA-T28-I161    type=invoice            scored 5/5  1.95s
FATURA-T28-I162    type=invoice            scored 5/5  1.84s
FATURA-T28-I163    type=invoice            scored 5/5  1.99s
FATURA-T28-I164    type=invoice            scored 5/5  1.99s
FATURA-T28-I165    type=invoice            scored 5/5  1.90s
FATURA-T28-I166    type=invoice            scored 5/5  1.83s
FATURA-T28-I167    type=invoice            scored 5/5  1.77s
FATURA-T28-I168    type=invoice            scored 5/5  1.89s
FATURA-T28-I169    type=invoice            scored 5/5  1.81s
FATURA-T28-I170    type=invoice            scored 5/5  1.98s
FATURA-T28-I171    type=invoice            scored 5/5  1.91s
FATURA-T28-I172    type=invoice            scored 5/5  1.76s
FATURA-T28-I173    type=invoice            scored 5/5  1.78s
FATURA-T28-I174    type=invoice            scored 5/5  1.78s
FATURA-T29-I150    type=invoice            scored 5/5  2.46s
FATURA-T29-I151    type=invoice            scored 6/6  2.38s
FATURA-T29-I152    type=invoice            scored 6/6  2.34s
FATURA-T29-I153    type=invoice            scored 6/6  2.14s
FATURA-T29-I154    type=invoice            scored 5/5  2.40s
FATURA-T29-I155    type=invoice            scored 6/6  2.44s
FATURA-T29-I156    type=invoice            scored 6/6  2.38s
FATURA-T29-I157    type=invoice            scored 5/5  2.45s
FATURA-T29-I158    type=invoice            scored 5/5  2.26s
FATURA-T29-I159    type=invoice            scored 6/6  2.32s
FATURA-T29-I160    type=invoice            scored 6/6  2.33s
FATURA-T29-I161    type=invoice            scored 5/5  2.25s
FATURA-T29-I162    type=invoice            scored 5/5  2.24s
FATURA-T29-I163    type=invoice            scored 6/6  2.28s
FATURA-T29-I164    type=invoice            scored 6/6  2.38s
FATURA-T29-I165    type=invoice            scored 5/5  2.27s
FATURA-T29-I166    type=invoice            scored 6/6  2.12s
FATURA-T29-I167    type=invoice            scored 6/6  2.46s
FATURA-T29-I168    type=invoice            scored 6/6  2.28s
FATURA-T29-I169    type=invoice            scored 6/6  2.37s
FATURA-T29-I170    type=invoice            scored 5/5  2.45s
FATURA-T29-I171    type=invoice            scored 6/6  2.35s
FATURA-T29-I172    type=invoice            scored 6/6  2.50s
FATURA-T29-I173    type=invoice            scored 5/5  2.42s
FATURA-T29-I174    type=invoice            scored 6/6  2.40s
FATURA-T30-I150    type=invoice            scored 4/4  2.12s
FATURA-T30-I151    type=invoice            scored 4/4  2.24s
FATURA-T30-I152    type=invoice            scored 4/4  2.12s
FATURA-T30-I153    type=invoice            scored 4/4  2.07s
FATURA-T30-I154    type=invoice            scored 4/4  2.11s
FATURA-T30-I155    type=invoice            scored 3/3  1.85s
FATURA-T30-I156    type=invoice            scored 4/4  2.14s
FATURA-T30-I157    type=invoice            scored 4/4  2.02s
FATURA-T30-I158    type=invoice            scored 3/3  2.05s
FATURA-T30-I159    type=invoice            scored 4/4  1.75s
FATURA-T30-I160    type=invoice            scored 3/3  2.04s
FATURA-T30-I161    type=invoice            scored 3/3  1.97s
FATURA-T30-I162    type=invoice            scored 4/4  2.44s
FATURA-T30-I163    type=invoice            scored 4/4  2.16s
FATURA-T30-I164    type=invoice            scored 3/3  2.19s
FATURA-T30-I165    type=invoice            scored 4/4  2.08s
FATURA-T30-I166    type=invoice            scored 3/3  2.04s
FATURA-T30-I167    type=invoice            scored 3/3  2.02s
FATURA-T30-I168    type=invoice            scored 4/4  2.17s
FATURA-T30-I169    type=invoice            scored 4/4  1.91s
FATURA-T30-I170    type=invoice            scored 4/4  2.09s
FATURA-T30-I171    type=invoice            scored 3/3  2.01s
FATURA-T30-I172    type=invoice            scored 3/3  1.95s
FATURA-T30-I173    type=invoice            scored 3/3  2.04s
FATURA-T30-I174    type=invoice            scored 3/3  2.19s
FATURA-T31-I150    type=invoice            scored 7/7  1.86s
FATURA-T31-I151    type=invoice            scored 6/6  1.90s
FATURA-T31-I152    type=invoice            scored 6/6  1.91s
FATURA-T31-I153    type=invoice            scored 7/7  2.14s
FATURA-T31-I154    type=invoice            scored 6/6  2.08s
FATURA-T31-I155    type=invoice            scored 7/7  2.03s
FATURA-T31-I156    type=invoice            scored 6/6  1.87s
FATURA-T31-I157    type=invoice            scored 6/6  1.85s
FATURA-T31-I158    type=invoice            scored 6/6  2.00s
FATURA-T31-I159    type=invoice            scored 6/6  1.92s
FATURA-T31-I160    type=invoice            scored 7/7  1.98s
FATURA-T31-I161    type=invoice            scored 7/7  1.90s
FATURA-T31-I162    type=invoice            scored 7/7  1.82s
FATURA-T31-I163    type=invoice            scored 6/6  2.12s
FATURA-T31-I164    type=invoice            scored 6/6  2.09s
FATURA-T31-I165    type=invoice            scored 7/7  1.87s
FATURA-T31-I166    type=invoice            scored 7/7  1.90s
FATURA-T31-I167    type=invoice            scored 7/7  1.98s
FATURA-T31-I168    type=invoice            scored 7/7  1.95s
FATURA-T31-I169    type=invoice            scored 7/7  1.87s
FATURA-T31-I170    type=invoice            scored 7/7  2.01s
FATURA-T31-I171    type=invoice            scored 7/7  2.19s
FATURA-T31-I172    type=invoice            scored 7/7  2.04s
FATURA-T31-I173    type=invoice            scored 7/7  1.89s
FATURA-T31-I174    type=invoice            scored 6/6  1.94s
FATURA-T32-I150    type=invoice            scored 5/6  1.97s
FATURA-T32-I151    type=invoice            scored 5/6  1.74s
FATURA-T32-I152    type=invoice            scored 5/6  1.97s
FATURA-T32-I153    type=invoice            scored 5/6  2.11s
FATURA-T32-I154    type=invoice            scored 5/6  2.11s
FATURA-T32-I155    type=invoice            scored 5/6  2.25s
FATURA-T32-I156    type=invoice            scored 5/6  2.03s
FATURA-T32-I157    type=invoice            scored 5/6  2.09s
FATURA-T32-I158    type=invoice            scored 5/6  1.93s
FATURA-T32-I159    type=invoice            scored 5/6  2.01s
FATURA-T32-I160    type=invoice            scored 5/6  1.78s
FATURA-T32-I161    type=invoice            scored 5/6  1.96s
FATURA-T32-I162    type=invoice            scored 5/6  1.90s
FATURA-T32-I163    type=invoice            scored 5/6  1.99s
FATURA-T32-I164    type=invoice            scored 5/6  2.06s
FATURA-T32-I165    type=invoice            scored 5/6  2.19s
FATURA-T32-I166    type=invoice            scored 5/6  2.15s
FATURA-T32-I167    type=invoice            scored 5/6  2.06s
FATURA-T32-I168    type=invoice            scored 5/6  2.04s
FATURA-T32-I169    type=invoice            scored 5/6  2.13s
FATURA-T32-I170    type=invoice            scored 5/6  2.20s
FATURA-T32-I171    type=invoice            scored 5/6  1.91s
FATURA-T32-I172    type=invoice            scored 5/6  2.17s
FATURA-T32-I173    type=invoice            scored 5/6  1.95s
FATURA-T32-I174    type=invoice            scored 5/6  1.85s
FATURA-T33-I150    type=invoice            scored 5/6  1.89s
FATURA-T33-I151    type=invoice            scored 5/6  2.01s
FATURA-T33-I152    type=invoice            scored 5/6  1.90s
FATURA-T33-I153    type=invoice            scored 5/6  1.90s
FATURA-T33-I154    type=invoice            scored 5/6  2.00s
FATURA-T33-I155    type=invoice            scored 5/6  2.06s
FATURA-T33-I156    type=invoice            scored 6/7  1.96s
FATURA-T33-I157    type=invoice            scored 5/6  2.15s
FATURA-T33-I158    type=invoice            scored 5/6  1.86s
FATURA-T33-I159    type=invoice            scored 5/6  1.88s
FATURA-T33-I160    type=invoice            scored 6/7  1.87s
FATURA-T33-I161    type=invoice            scored 5/6  1.77s
FATURA-T33-I162    type=invoice            scored 5/6  1.94s
FATURA-T33-I163    type=invoice            scored 5/6  1.83s
FATURA-T33-I164    type=invoice            scored 5/6  1.93s
FATURA-T33-I165    type=invoice            scored 5/6  1.90s
FATURA-T33-I166    type=invoice            scored 5/6  1.77s
FATURA-T33-I167    type=invoice            scored 5/6  1.99s
FATURA-T33-I168    type=invoice            scored 5/6  1.81s
FATURA-T33-I169    type=invoice            scored 5/6  1.92s
FATURA-T33-I170    type=invoice            scored 5/6  1.85s
FATURA-T33-I171    type=invoice            scored 5/6  1.80s
FATURA-T33-I172    type=invoice            scored 5/6  2.01s
FATURA-T33-I173    type=invoice            scored 5/6  1.76s
FATURA-T33-I174    type=invoice            scored 5/6  2.05s
FATURA-T34-I150    type=invoice            scored 3/3  2.15s
FATURA-T34-I151    type=invoice            scored 3/3  1.98s
FATURA-T34-I152    type=invoice            scored 3/3  1.90s
FATURA-T34-I153    type=invoice            scored 3/3  1.73s
FATURA-T34-I154    type=invoice            scored 3/3  1.73s
FATURA-T34-I155    type=invoice            scored 3/3  2.19s
FATURA-T34-I156    type=invoice            scored 3/3  1.98s
FATURA-T34-I157    type=invoice            scored 3/3  2.15s
FATURA-T34-I158    type=invoice            scored 3/3  2.13s
FATURA-T34-I159    type=invoice            scored 3/3  2.16s
FATURA-T34-I160    type=invoice            scored 3/3  2.08s
FATURA-T34-I161    type=invoice            scored 3/3  1.98s
FATURA-T34-I162    type=invoice            scored 3/3  2.16s
FATURA-T34-I163    type=invoice            scored 3/3  2.25s
FATURA-T34-I164    type=invoice            scored 3/3  1.92s
FATURA-T34-I165    type=invoice            scored 3/3  1.93s
FATURA-T34-I166    type=invoice            scored 3/3  1.76s
FATURA-T34-I167    type=invoice            scored 3/3  2.00s
FATURA-T34-I168    type=invoice            scored 3/3  2.18s
FATURA-T34-I169    type=invoice            scored 3/3  2.20s
FATURA-T34-I170    type=invoice            scored 3/3  2.08s
FATURA-T34-I171    type=invoice            scored 3/3  2.07s
FATURA-T34-I172    type=invoice            scored 3/3  2.17s
FATURA-T34-I173    type=invoice            scored 3/3  2.03s
FATURA-T34-I174    type=invoice            scored 3/3  2.07s
FATURA-T35-I150    type=invoice            scored 3/5  2.33s
FATURA-T35-I151    type=invoice            scored 3/5  2.24s
FATURA-T35-I152    type=invoice            scored 3/5  2.29s
FATURA-T35-I153    type=invoice            scored 3/5  2.39s
FATURA-T35-I154    type=invoice            scored 3/5  2.26s
FATURA-T35-I155    type=invoice            scored 3/4  2.41s
FATURA-T35-I156    type=invoice            scored 3/5  2.34s
FATURA-T35-I157    type=invoice            scored 3/4  2.42s
FATURA-T35-I158    type=invoice            scored 3/4  2.14s
FATURA-T35-I159    type=invoice            scored 3/5  2.02s
FATURA-T35-I160    type=invoice            scored 3/4  2.15s
FATURA-T35-I161    type=invoice            scored 3/4  2.18s
FATURA-T35-I162    type=invoice            scored 3/5  2.32s
FATURA-T35-I163    type=invoice            scored 3/5  2.20s
FATURA-T35-I164    type=invoice            scored 3/4  2.21s
FATURA-T35-I165    type=invoice            scored 3/4  2.35s
FATURA-T35-I166    type=invoice            scored 3/5  2.20s
FATURA-T35-I167    type=invoice            scored 3/4  2.14s
FATURA-T35-I168    type=invoice            scored 3/4  2.21s
FATURA-T35-I169    type=invoice            scored 3/4  2.33s
FATURA-T35-I170    type=invoice            scored 3/5  1.93s
FATURA-T35-I171    type=invoice            scored 3/4  2.38s
FATURA-T35-I172    type=invoice            scored 3/5  2.41s
FATURA-T35-I173    type=invoice            scored 2/5  2.03s
FATURA-T35-I174    type=invoice            scored 3/5  2.30s
FATURA-T36-I150    type=invoice            scored 5/5  2.19s
FATURA-T36-I151    type=invoice            scored 5/5  2.09s
FATURA-T36-I152    type=invoice            scored 5/5  2.21s
FATURA-T36-I153    type=invoice            scored 4/4  2.06s
FATURA-T36-I154    type=invoice            scored 5/5  2.05s
FATURA-T36-I155    type=invoice            scored 5/5  1.98s
FATURA-T36-I156    type=invoice            scored 5/5  2.24s
FATURA-T36-I157    type=invoice            scored 5/5  2.07s
FATURA-T36-I158    type=invoice            scored 5/5  2.14s
FATURA-T36-I159    type=invoice            scored 5/5  2.01s
FATURA-T36-I160    type=invoice            scored 5/5  1.82s
FATURA-T36-I161    type=invoice            scored 5/5  1.25s
FATURA-T36-I162    type=invoice            scored 5/5  2.80s
FATURA-T36-I163    type=invoice            scored 5/5  1.83s
FATURA-T36-I164    type=invoice            scored 5/5  1.62s
FATURA-T36-I165    type=invoice            scored 5/5  1.89s
FATURA-T36-I166    type=invoice            scored 5/5  1.49s
FATURA-T36-I167    type=invoice            scored 5/5  1.37s
FATURA-T36-I168    type=invoice            scored 5/5  1.62s
FATURA-T36-I169    type=invoice            scored 5/5  1.74s
FATURA-T36-I170    type=invoice            scored 4/5  1.62s
FATURA-T36-I171    type=invoice            scored 5/5  1.58s
FATURA-T36-I172    type=invoice            scored 4/4  1.45s
FATURA-T36-I173    type=invoice            scored 4/4  1.37s
FATURA-T36-I174    type=invoice            scored 4/4  1.38s
FATURA-T37-I150    type=invoice            scored 7/7  1.22s
FATURA-T37-I151    type=invoice            scored 7/7  1.07s
FATURA-T37-I152    type=invoice            scored 7/7  1.09s
FATURA-T37-I153    type=invoice            scored 7/7  1.10s
FATURA-T37-I154    type=invoice            scored 6/6  1.30s
FATURA-T37-I155    type=invoice            scored 7/7  1.19s
FATURA-T37-I156    type=invoice            scored 7/7  1.17s
FATURA-T37-I157    type=invoice            scored 7/7  1.14s
FATURA-T37-I158    type=invoice            scored 7/7  1.20s
FATURA-T37-I159    type=invoice            scored 7/7  1.08s
FATURA-T37-I160    type=invoice            scored 7/7  1.06s
FATURA-T37-I161    type=invoice            scored 7/7  1.07s
FATURA-T37-I162    type=invoice            scored 7/7  1.22s
FATURA-T37-I163    type=invoice            scored 7/7  1.18s
FATURA-T37-I164    type=invoice            scored 6/6  1.06s
FATURA-T37-I165    type=invoice            scored 7/7  1.04s
FATURA-T37-I166    type=invoice            scored 6/7  1.11s
FATURA-T37-I167    type=invoice            scored 6/6  1.18s
FATURA-T37-I168    type=invoice            scored 6/6  1.24s
FATURA-T37-I169    type=invoice            scored 7/7  1.23s
FATURA-T37-I170    type=invoice            scored 6/6  1.25s
FATURA-T37-I171    type=invoice            scored 7/7  1.15s
FATURA-T37-I172    type=invoice            scored 6/6  1.24s
FATURA-T37-I173    type=invoice            scored 6/6  1.21s
FATURA-T37-I174    type=invoice            scored 6/6  1.25s
FATURA-T38-I150    type=invoice            scored 5/5  1.65s
FATURA-T38-I151    type=invoice            scored 5/5  1.62s
FATURA-T38-I152    type=invoice            scored 5/5  1.51s
FATURA-T38-I153    type=invoice            scored 4/4  1.59s
FATURA-T38-I154    type=invoice            scored 4/4  1.49s
FATURA-T38-I155    type=invoice            scored 4/4  1.60s
FATURA-T38-I156    type=invoice            scored 4/4  1.52s
FATURA-T38-I157    type=invoice            scored 5/5  1.47s
FATURA-T38-I158    type=invoice            scored 5/5  1.57s
FATURA-T38-I159    type=invoice            scored 4/4  1.52s
FATURA-T38-I160    type=invoice            scored 5/5  1.61s
FATURA-T38-I161    type=invoice            scored 5/5  1.26s
FATURA-T38-I162    type=invoice            scored 4/4  1.35s
FATURA-T38-I163    type=invoice            scored 5/5  1.43s
FATURA-T38-I164    type=invoice            scored 5/5  1.45s
FATURA-T38-I165    type=invoice            scored 5/5  1.52s
FATURA-T38-I166    type=invoice            scored 4/4  1.65s
FATURA-T38-I167    type=invoice            scored 5/5  1.45s
FATURA-T38-I168    type=invoice            scored 5/5  1.67s
FATURA-T38-I169    type=invoice            scored 5/5  1.61s
FATURA-T38-I170    type=invoice            scored 5/5  1.58s
FATURA-T38-I171    type=invoice            scored 5/5  1.37s
FATURA-T38-I172    type=invoice            scored 4/4  1.51s
FATURA-T38-I173    type=invoice            scored 5/5  1.39s
FATURA-T38-I174    type=invoice            scored 5/5  1.59s
FATURA-T39-I150    type=invoice            scored 5/5  1.32s
FATURA-T39-I151    type=invoice            scored 5/5  2.05s
FATURA-T39-I152    type=invoice            scored 5/5  2.07s
FATURA-T39-I153    type=invoice            scored 5/5  2.07s
FATURA-T39-I154    type=invoice            scored 5/5  2.11s
FATURA-T39-I155    type=invoice            scored 5/5  2.14s
FATURA-T39-I156    type=invoice            scored 5/5  2.29s
FATURA-T39-I157    type=invoice            scored 5/5  2.19s
FATURA-T39-I158    type=invoice            scored 5/5  2.11s
FATURA-T39-I159    type=invoice            scored 5/5  1.96s
FATURA-T39-I160    type=invoice            scored 5/5  2.15s
FATURA-T39-I161    type=invoice            scored 5/5  2.51s
FATURA-T39-I162    type=invoice            scored 5/5  2.06s
FATURA-T39-I163    type=invoice            scored 5/5  2.19s
FATURA-T39-I164    type=invoice            scored 5/5  2.00s
FATURA-T39-I165    type=invoice            scored 5/5  2.14s
FATURA-T39-I166    type=invoice            scored 5/5  2.27s
FATURA-T39-I167    type=invoice            scored 5/5  2.11s
FATURA-T39-I168    type=invoice            scored 5/5  2.02s
FATURA-T39-I169    type=invoice            scored 5/5  1.89s
FATURA-T39-I170    type=invoice            scored 5/5  2.28s
FATURA-T39-I171    type=invoice            scored 5/5  1.87s
FATURA-T39-I172    type=invoice            scored 5/5  2.05s
FATURA-T39-I173    type=invoice            scored 5/5  1.98s
FATURA-T39-I174    type=invoice            scored 5/5  2.07s
FATURA-T40-I150    type=invoice            scored 8/8  1.96s
FATURA-T40-I151    type=invoice            scored 7/7  1.84s
FATURA-T40-I152    type=invoice            scored 8/8  1.83s
FATURA-T40-I153    type=invoice            scored 7/7  2.23s
FATURA-T40-I154    type=invoice            scored 8/8  1.96s
FATURA-T40-I155    type=invoice            scored 8/8  2.15s
FATURA-T40-I156    type=invoice            scored 7/7  2.00s
FATURA-T40-I157    type=invoice            scored 7/7  2.19s
FATURA-T40-I158    type=invoice            scored 7/7  2.17s
FATURA-T40-I159    type=invoice            scored 7/7  2.20s
FATURA-T40-I160    type=invoice            scored 8/8  2.27s
FATURA-T40-I161    type=invoice            scored 7/7  2.30s
FATURA-T40-I162    type=invoice            scored 8/8  2.13s
FATURA-T40-I163    type=invoice            scored 8/8  2.08s
FATURA-T40-I164    type=invoice            scored 8/8  2.04s
FATURA-T40-I165    type=invoice            scored 7/7  2.13s
FATURA-T40-I166    type=invoice            scored 7/7  1.94s
FATURA-T40-I167    type=invoice            scored 8/8  2.06s
FATURA-T40-I168    type=invoice            scored 8/8  1.89s
FATURA-T40-I169    type=invoice            scored 7/7  2.07s
FATURA-T40-I170    type=invoice            scored 8/8  2.10s
FATURA-T40-I171    type=invoice            scored 8/8  2.00s
FATURA-T40-I172    type=invoice            scored 7/7  2.01s
FATURA-T40-I173    type=invoice            scored 8/8  2.21s
FATURA-T40-I174    type=invoice            scored 8/8  2.14s
FATURA-T41-I150    type=invoice            scored 6/7  2.04s
FATURA-T41-I151    type=invoice            scored 5/6  2.14s
FATURA-T41-I152    type=invoice            scored 5/6  2.42s
FATURA-T41-I153    type=invoice            scored 5/6  2.30s
FATURA-T41-I154    type=invoice            scored 5/6  2.11s
FATURA-T41-I155    type=invoice            scored 6/7  2.29s
FATURA-T41-I156    type=invoice            scored 5/6  2.00s
FATURA-T41-I157    type=invoice            scored 6/7  1.98s
FATURA-T41-I158    type=invoice            scored 5/6  2.03s
FATURA-T41-I159    type=invoice            scored 6/7  2.22s
FATURA-T41-I160    type=invoice            scored 5/6  2.30s
FATURA-T41-I161    type=invoice            scored 6/7  1.82s
FATURA-T41-I162    type=invoice            scored 6/7  2.19s
FATURA-T41-I163    type=invoice            scored 6/7  2.02s
FATURA-T41-I164    type=invoice            scored 6/7  2.10s
FATURA-T41-I165    type=invoice            scored 6/7  2.23s
FATURA-T41-I166    type=invoice            scored 6/7  2.21s
FATURA-T41-I167    type=invoice            scored 5/6  2.13s
FATURA-T41-I168    type=invoice            scored 6/7  2.16s
FATURA-T41-I169    type=invoice            scored 6/7  2.36s
FATURA-T41-I170    type=invoice            scored 6/7  2.04s
FATURA-T41-I171    type=invoice            scored 6/7  2.40s
FATURA-T41-I172    type=invoice            scored 6/7  2.04s
FATURA-T41-I173    type=invoice            scored 6/7  2.14s
FATURA-T41-I174    type=invoice            scored 6/7  2.21s
FATURA-T42-I150    type=invoice            scored 6/6  1.75s
FATURA-T42-I151    type=invoice            scored 6/6  2.00s
FATURA-T42-I152    type=invoice            scored 6/6  1.77s
FATURA-T42-I153    type=invoice            scored 6/6  2.00s
FATURA-T42-I154    type=invoice            scored 6/6  1.83s
FATURA-T42-I155    type=invoice            scored 6/6  2.08s
FATURA-T42-I156    type=invoice            scored 6/6  1.84s
FATURA-T42-I157    type=invoice            scored 6/6  1.81s
FATURA-T42-I158    type=invoice            scored 6/6  1.82s
FATURA-T42-I159    type=invoice            scored 6/6  2.40s
FATURA-T42-I160    type=invoice            scored 6/6  1.99s
FATURA-T42-I161    type=invoice            scored 6/6  2.30s
FATURA-T42-I162    type=invoice            scored 6/6  2.07s
FATURA-T42-I163    type=invoice            scored 6/6  2.39s
FATURA-T42-I164    type=invoice            scored 6/6  2.22s
FATURA-T42-I165    type=invoice            scored 6/6  2.24s
FATURA-T42-I166    type=invoice            scored 6/6  2.07s
FATURA-T42-I167    type=invoice            scored 6/6  1.85s
FATURA-T42-I168    type=invoice            scored 6/6  2.12s
FATURA-T42-I169    type=invoice            scored 6/6  1.78s
FATURA-T42-I170    type=invoice            scored 6/6  2.28s
FATURA-T42-I171    type=invoice            scored 6/6  2.20s
FATURA-T42-I172    type=invoice            scored 6/6  2.03s
FATURA-T42-I173    type=invoice            scored 6/6  2.04s
FATURA-T42-I174    type=invoice            scored 6/6  2.16s
FATURA-T43-I150    type=invoice            scored 6/6  2.22s
FATURA-T43-I151    type=invoice            scored 6/6  2.60s
FATURA-T43-I152    type=invoice            scored 6/6  2.51s
FATURA-T43-I153    type=invoice            scored 7/7  2.50s
FATURA-T43-I154    type=invoice            scored 7/7  2.48s
FATURA-T43-I155    type=invoice            scored 6/6  2.55s
FATURA-T43-I156    type=invoice            scored 6/6  2.31s
FATURA-T43-I157    type=invoice            scored 6/6  2.20s
FATURA-T43-I158    type=invoice            scored 7/7  2.13s
FATURA-T43-I159    type=invoice            scored 7/7  1.88s
FATURA-T43-I160    type=invoice            scored 7/7  1.98s
FATURA-T43-I161    type=invoice            scored 7/7  2.22s
FATURA-T43-I162    type=invoice            scored 7/7  1.89s
FATURA-T43-I163    type=invoice            scored 6/7  2.06s
FATURA-T43-I164    type=invoice            scored 7/7  2.88s
FATURA-T43-I165    type=invoice            scored 7/7  2.30s
FATURA-T43-I166    type=invoice            scored 6/6  2.10s
FATURA-T43-I167    type=invoice            scored 7/7  2.31s
FATURA-T43-I168    type=invoice            scored 7/7  2.01s
FATURA-T43-I169    type=invoice            scored 7/7  1.68s
FATURA-T43-I170    type=invoice            scored 7/7  2.95s
FATURA-T43-I171    type=invoice            scored 6/6  3.29s
FATURA-T43-I172    type=invoice            scored 6/6  3.02s
FATURA-T43-I173    type=invoice            scored 7/7  2.53s
FATURA-T43-I174    type=invoice            scored 6/6  2.35s
FATURA-T44-I150    type=invoice            scored 7/7  1.97s
FATURA-T44-I151    type=invoice            scored 7/7  1.98s
FATURA-T44-I152    type=invoice            scored 6/6  1.98s
FATURA-T44-I153    type=invoice            scored 7/7  1.85s
FATURA-T44-I154    type=invoice            scored 6/6  1.78s
FATURA-T44-I155    type=invoice            scored 7/7  1.87s
FATURA-T44-I156    type=invoice            scored 7/7  1.70s
FATURA-T44-I157    type=invoice            scored 7/7  1.97s
FATURA-T44-I158    type=invoice            scored 7/7  1.82s
FATURA-T44-I159    type=invoice            scored 7/7  2.05s
FATURA-T44-I160    type=invoice            scored 7/7  1.61s
FATURA-T44-I161    type=invoice            scored 7/7  1.68s
FATURA-T44-I162    type=invoice            scored 6/6  1.85s
FATURA-T44-I163    type=invoice            scored 6/6  1.83s
FATURA-T44-I164    type=invoice            scored 7/7  1.88s
FATURA-T44-I165    type=invoice            scored 7/7  1.81s
FATURA-T44-I166    type=invoice            scored 6/6  2.02s
FATURA-T44-I167    type=invoice            scored 6/6  1.87s
FATURA-T44-I168    type=invoice            scored 6/6  1.86s
FATURA-T44-I169    type=invoice            scored 6/6  1.97s
FATURA-T44-I170    type=invoice            scored 7/7  1.93s
FATURA-T44-I171    type=invoice            scored 6/6  1.90s
FATURA-T44-I172    type=invoice            scored 6/6  1.89s
FATURA-T44-I173    type=invoice            scored 7/7  2.14s
FATURA-T44-I174    type=invoice            scored 6/6  1.81s
FATURA-T45-I150    type=invoice            scored 4/5  2.14s
FATURA-T45-I151    type=invoice            scored 4/5  2.10s
FATURA-T45-I152    type=invoice            scored 4/5  2.11s
FATURA-T45-I153    type=invoice            scored 3/5  2.03s
FATURA-T45-I154    type=invoice            scored 4/5  2.39s
FATURA-T45-I155    type=invoice            scored 4/5  1.96s
FATURA-T45-I156    type=invoice            scored 4/5  2.17s
FATURA-T45-I157    type=invoice            scored 4/5  2.12s
FATURA-T45-I158    type=invoice            scored 4/5  2.00s
FATURA-T45-I159    type=invoice            scored 4/5  2.20s
FATURA-T45-I160    type=invoice            scored 4/5  1.82s
FATURA-T45-I161    type=invoice            scored 4/5  2.14s
FATURA-T45-I162    type=invoice            scored 4/5  2.16s
FATURA-T45-I163    type=invoice            scored 4/5  2.10s
FATURA-T45-I164    type=invoice            scored 4/5  2.20s
FATURA-T45-I165    type=invoice            scored 4/5  2.16s
FATURA-T45-I166    type=invoice            scored 4/5  1.89s
FATURA-T45-I167    type=invoice            scored 4/5  1.72s
FATURA-T45-I168    type=invoice            scored 4/5  1.74s
FATURA-T45-I169    type=invoice            scored 4/5  2.25s
FATURA-T45-I170    type=invoice            scored 4/5  2.29s
FATURA-T45-I171    type=invoice            scored 4/5  2.08s
FATURA-T45-I172    type=invoice            scored 4/5  2.18s
FATURA-T45-I173    type=invoice            scored 4/5  1.81s
FATURA-T45-I174    type=invoice            scored 4/5  2.18s
FATURA-T46-I150    type=invoice            scored 7/8  2.29s
FATURA-T46-I151    type=invoice            scored 7/8  2.14s
FATURA-T46-I152    type=invoice            scored 7/8  2.23s
FATURA-T46-I153    type=invoice            scored 7/8  2.07s
FATURA-T46-I154    type=invoice            scored 7/8  2.38s
FATURA-T46-I155    type=invoice            scored 7/8  1.97s
FATURA-T46-I156    type=invoice            scored 7/8  2.39s
FATURA-T46-I157    type=invoice            scored 6/7  2.09s
FATURA-T46-I158    type=invoice            scored 7/8  2.37s
FATURA-T46-I159    type=invoice            scored 7/8  2.32s
FATURA-T46-I160    type=invoice            scored 7/8  2.29s
FATURA-T46-I161    type=invoice            scored 7/8  2.22s
FATURA-T46-I162    type=invoice            scored 7/8  1.99s
FATURA-T46-I163    type=invoice            scored 7/8  2.08s
FATURA-T46-I164    type=invoice            scored 7/8  2.21s
FATURA-T46-I165    type=invoice            scored 7/8  2.32s
FATURA-T46-I166    type=invoice            scored 7/8  2.51s
FATURA-T46-I167    type=invoice            scored 7/8  2.03s
FATURA-T46-I168    type=invoice            scored 7/8  2.26s
FATURA-T46-I169    type=invoice            scored 7/8  2.34s
FATURA-T46-I170    type=invoice            scored 7/8  2.28s
FATURA-T46-I171    type=invoice            scored 7/8  1.97s
FATURA-T46-I172    type=invoice            scored 7/8  2.01s
FATURA-T46-I173    type=invoice            scored 7/8  2.06s
FATURA-T46-I174    type=invoice            scored 7/8  2.00s
FATURA-T47-I150    type=invoice            scored 7/7  1.75s
FATURA-T47-I151    type=invoice            scored 7/7  1.88s
FATURA-T47-I152    type=invoice            scored 7/7  1.78s
FATURA-T47-I153    type=invoice            scored 7/7  1.86s
FATURA-T47-I154    type=invoice            scored 6/6  1.93s
FATURA-T47-I155    type=invoice            scored 7/7  1.77s
FATURA-T47-I156    type=invoice            scored 7/7  1.93s
FATURA-T47-I157    type=invoice            scored 6/6  1.86s
FATURA-T47-I158    type=invoice            scored 7/7  1.77s
FATURA-T47-I159    type=invoice            scored 7/7  1.81s
FATURA-T47-I160    type=invoice            scored 7/7  1.77s
FATURA-T47-I161    type=invoice            scored 7/7  1.74s
FATURA-T47-I162    type=invoice            scored 7/7  1.88s
FATURA-T47-I163    type=invoice            scored 6/6  1.55s
FATURA-T47-I164    type=invoice            scored 7/7  1.59s
FATURA-T47-I165    type=invoice            scored 7/7  1.54s
FATURA-T47-I166    type=invoice            scored 7/7  1.48s
FATURA-T47-I167    type=invoice            scored 6/6  2.07s
FATURA-T47-I168    type=invoice            scored 7/7  1.80s
FATURA-T47-I169    type=invoice            scored 6/6  1.80s
FATURA-T47-I170    type=invoice            scored 7/7  1.87s
FATURA-T47-I171    type=invoice            scored 6/6  1.78s
FATURA-T47-I172    type=invoice            scored 6/6  1.89s
FATURA-T47-I173    type=invoice            scored 6/6  2.04s
FATURA-T47-I174    type=invoice            scored 7/7  1.90s
FATURA-T48-I150    type=invoice            scored 6/7  2.36s
FATURA-T48-I151    type=invoice            scored 6/7  2.30s
FATURA-T48-I152    type=invoice            scored 6/7  2.17s
FATURA-T48-I153    type=invoice            scored 5/6  2.03s
FATURA-T48-I154    type=invoice            scored 6/7  2.35s
FATURA-T48-I155    type=invoice            scored 5/6  2.24s
FATURA-T48-I156    type=invoice            scored 5/6  2.59s
FATURA-T48-I157    type=invoice            scored 6/7  2.14s
FATURA-T48-I158    type=invoice            scored 6/7  2.28s
FATURA-T48-I159    type=invoice            scored 6/7  2.28s
FATURA-T48-I160    type=invoice            scored 5/6  2.02s
FATURA-T48-I161    type=invoice            scored 5/6  2.30s
FATURA-T48-I162    type=invoice            scored 6/7  2.20s
FATURA-T48-I163    type=invoice            scored 5/6  2.22s
FATURA-T48-I164    type=invoice            scored 5/6  2.25s
FATURA-T48-I165    type=invoice            scored 6/7  2.65s
FATURA-T48-I166    type=invoice            scored 6/7  2.55s
FATURA-T48-I167    type=invoice            scored 6/7  2.33s
FATURA-T48-I168    type=invoice            scored 5/6  2.50s
FATURA-T48-I169    type=invoice            scored 5/6  2.35s
FATURA-T48-I170    type=invoice            scored 6/7  2.61s
FATURA-T48-I171    type=invoice            scored 5/6  2.81s
FATURA-T48-I172    type=invoice            scored 5/6  2.33s
FATURA-T48-I173    type=invoice            scored 5/6  2.50s
FATURA-T48-I174    type=invoice            scored 6/7  2.49s
FATURA-T49-I150    type=invoice            scored 4/4  2.06s
FATURA-T49-I151    type=invoice            scored 4/4  1.97s
FATURA-T49-I152    type=invoice            scored 4/4  2.12s
FATURA-T49-I153    type=invoice            scored 4/4  2.28s
FATURA-T49-I154    type=invoice            scored 4/4  2.00s
FATURA-T49-I155    type=invoice            scored 4/4  1.96s
FATURA-T49-I156    type=invoice            scored 4/4  2.21s
FATURA-T49-I157    type=invoice            scored 4/4  2.30s
FATURA-T49-I158    type=invoice            scored 4/4  2.25s
FATURA-T49-I159    type=invoice            scored 4/4  2.20s
FATURA-T49-I160    type=invoice            scored 4/4  2.27s
FATURA-T49-I161    type=invoice            scored 4/4  2.11s
FATURA-T49-I162    type=invoice            scored 4/4  2.01s
FATURA-T49-I163    type=invoice            scored 4/4  2.26s
FATURA-T49-I164    type=invoice            scored 4/4  2.23s
FATURA-T49-I165    type=invoice            scored 4/4  2.10s
FATURA-T49-I166    type=invoice            scored 3/4  2.39s
FATURA-T49-I167    type=invoice            scored 4/4  2.05s
FATURA-T49-I168    type=invoice            scored 4/4  2.06s
FATURA-T49-I169    type=invoice            scored 4/4  2.22s
FATURA-T49-I170    type=invoice            scored 3/4  2.25s
FATURA-T49-I171    type=invoice            scored 4/4  2.26s
FATURA-T49-I172    type=invoice            scored 4/4  2.26s
FATURA-T49-I173    type=invoice            scored 4/4  1.95s
FATURA-T49-I174    type=invoice            scored 4/4  2.21s
FATURA-T50-I150    type=invoice            scored 6/6  2.56s
FATURA-T50-I151    type=invoice            scored 4/7  2.30s
FATURA-T50-I152    type=invoice            scored 7/7  2.42s
FATURA-T50-I153    type=invoice            scored 6/6  2.29s
FATURA-T50-I154    type=invoice            scored 6/6  2.61s
FATURA-T50-I155    type=invoice            scored 4/7  2.46s
FATURA-T50-I156    type=invoice            scored 7/7  2.46s
FATURA-T50-I157    type=invoice            scored 4/7  2.45s
FATURA-T50-I158    type=invoice            scored 7/7  2.65s
FATURA-T50-I159    type=invoice            scored 4/7  2.71s
FATURA-T50-I160    type=invoice            scored 7/7  2.53s
FATURA-T50-I161    type=invoice            scored 7/7  2.50s
FATURA-T50-I162    type=invoice            scored 4/6  2.34s
FATURA-T50-I163    type=invoice            scored 5/6  2.49s
FATURA-T50-I164    type=invoice            scored 6/6  2.62s
FATURA-T50-I165    type=invoice            scored 4/7  2.25s
FATURA-T50-I166    type=invoice            scored 6/6  2.58s
FATURA-T50-I167    type=invoice            scored 4/7  2.42s
FATURA-T50-I168    type=invoice            scored 4/6  2.42s
FATURA-T50-I169    type=invoice            scored 6/6  2.27s
FATURA-T50-I170    type=invoice            scored 6/6  2.42s
FATURA-T50-I171    type=invoice            scored 6/6  2.94s
FATURA-T50-I172    type=invoice            scored 4/7  2.31s
FATURA-T50-I173    type=invoice            scored 7/7  2.61s
FATURA-T50-I174    type=invoice            scored 7/7  2.80s
```

## Failure Details (570 fields)

| Document | Field | Outcome | Expected | Found |
| :--- | :--- | :--- | :--- | :--- |
| `FATURA-T02-I150` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I151` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I152` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I153` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I154` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I155` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I156` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I157` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I158` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I159` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I160` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I161` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I162` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I163` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I164` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I165` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I166` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I167` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I168` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I169` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I170` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I171` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I172` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I173` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I174` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T03-I158` | `document.due_date` | `missed` | `2007-05-30` | `None` |
| `FATURA-T05-I150` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I151` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I152` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I153` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I154` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I154` | `document.totals.total_excl_tax` | `invalid` | `348.42` | `None` |
| `FATURA-T05-I155` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I156` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I157` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I157` | `document.buyer.name` | `missed` | `James Wright` | `None` |
| `FATURA-T05-I157` | `document.totals.total_excl_tax` | `invalid` | `803.20` | `None` |
| `FATURA-T05-I158` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I159` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I160` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I161` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I161` | `document.totals.total_excl_tax` | `invalid` | `700.09` | `None` |
| `FATURA-T05-I162` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I163` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I164` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I165` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I165` | `document.totals.total_excl_tax` | `invalid` | `643.60` | `None` |
| `FATURA-T05-I166` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I167` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I168` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I169` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I170` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I171` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I172` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I173` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I174` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T06-I166` | `document.invoice_number` | `missed` | `INV47896174` | `None` |
| `FATURA-T07-I170` | `document.buyer.name` | `missed` | `Judy Jackson` | `None` |
| `FATURA-T09-I150` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I151` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I152` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I153` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I154` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I155` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I156` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I157` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I158` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I159` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I160` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I161` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I162` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I163` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I164` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I165` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I166` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I167` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I168` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I169` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I170` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I171` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I172` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I173` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I174` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T10-I150` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I150` | `document.buyer.name` | `missed` | `Tommy Smith` | `None` |
| `FATURA-T10-I151` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I152` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I153` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I154` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I155` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I156` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I157` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I158` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I159` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I160` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I161` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I162` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I163` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I164` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I165` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I166` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I167` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I168` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I169` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I170` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I170` | `document.buyer.name` | `missed` | `James Smith` | `None` |
| `FATURA-T10-I171` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I172` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I173` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I174` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T11-I150` | `document.totals.total_incl_tax` | `missed` | `1318.61` | `None` |
| `FATURA-T11-I150` | `document.totals.total_tax` | `missed` | `64.45` | `None` |
| `FATURA-T11-I151` | `document.totals.total_incl_tax` | `missed` | `235.27` | `None` |
| `FATURA-T11-I151` | `document.totals.total_tax` | `missed` | `7.69` | `None` |
| `FATURA-T11-I152` | `document.totals.total_incl_tax` | `missed` | `272.54` | `None` |
| `FATURA-T11-I152` | `document.totals.total_tax` | `missed` | `10.65` | `None` |
| `FATURA-T11-I153` | `document.totals.total_incl_tax` | `missed` | `294.44` | `None` |
| `FATURA-T11-I153` | `document.totals.total_tax` | `missed` | `12.21` | `None` |
| `FATURA-T11-I154` | `document.totals.total_incl_tax` | `missed` | `318.34` | `None` |
| `FATURA-T11-I154` | `document.totals.total_tax` | `missed` | `20.96` | `None` |
| `FATURA-T11-I155` | `document.totals.total_incl_tax` | `missed` | `631.38` | `None` |
| `FATURA-T11-I155` | `document.totals.total_tax` | `missed` | `31.64` | `None` |
| `FATURA-T11-I156` | `document.totals.total_incl_tax` | `missed` | `792.65` | `None` |
| `FATURA-T11-I156` | `document.totals.total_tax` | `missed` | `25.51` | `None` |
| `FATURA-T11-I157` | `document.totals.total_incl_tax` | `missed` | `386.21` | `None` |
| `FATURA-T11-I157` | `document.totals.total_tax` | `missed` | `20.10` | `None` |
| `FATURA-T11-I158` | `document.totals.total_incl_tax` | `missed` | `798.68` | `None` |
| `FATURA-T11-I158` | `document.totals.total_tax` | `missed` | `38.54` | `None` |
| `FATURA-T11-I159` | `document.totals.total_incl_tax` | `missed` | `267.90` | `None` |
| `FATURA-T11-I159` | `document.totals.total_tax` | `missed` | `17.83` | `None` |
| `FATURA-T11-I160` | `document.totals.total_incl_tax` | `missed` | `552.34` | `None` |
| `FATURA-T11-I160` | `document.totals.total_tax` | `missed` | `21.50` | `None` |
| `FATURA-T11-I161` | `document.totals.total_incl_tax` | `missed` | `451.45` | `None` |
| `FATURA-T11-I161` | `document.totals.total_tax` | `missed` | `27.60` | `None` |
| `FATURA-T11-I162` | `document.totals.total_incl_tax` | `missed` | `646.52` | `None` |
| `FATURA-T11-I162` | `document.totals.total_tax` | `missed` | `28.36` | `None` |
| `FATURA-T11-I163` | `document.totals.total_incl_tax` | `missed` | `339.81` | `None` |
| `FATURA-T11-I163` | `document.totals.total_tax` | `missed` | `21.20` | `None` |
| `FATURA-T11-I164` | `document.totals.total_incl_tax` | `missed` | `725.83` | `None` |
| `FATURA-T11-I164` | `document.totals.total_tax` | `missed` | `44.27` | `None` |
| `FATURA-T11-I165` | `document.totals.total_incl_tax` | `missed` | `1082.91` | `None` |
| `FATURA-T11-I165` | `document.totals.total_tax` | `missed` | `46.02` | `None` |
| `FATURA-T11-I166` | `document.totals.total_incl_tax` | `missed` | `861.26` | `None` |
| `FATURA-T11-I166` | `document.totals.total_tax` | `missed` | `28.15` | `None` |
| `FATURA-T11-I167` | `document.totals.total_incl_tax` | `missed` | `386.92` | `None` |
| `FATURA-T11-I167` | `document.totals.total_tax` | `missed` | `14.67` | `None` |
| `FATURA-T11-I168` | `document.totals.total_incl_tax` | `missed` | `847.25` | `None` |
| `FATURA-T11-I168` | `document.totals.total_tax` | `missed` | `51.59` | `None` |
| `FATURA-T11-I169` | `document.totals.total_incl_tax` | `missed` | `766.91` | `None` |
| `FATURA-T11-I169` | `document.totals.total_tax` | `missed` | `46.15` | `None` |
| `FATURA-T11-I170` | `document.totals.total_incl_tax` | `missed` | `147.05` | `None` |
| `FATURA-T11-I170` | `document.totals.total_tax` | `missed` | `4.73` | `None` |
| `FATURA-T11-I171` | `document.totals.total_incl_tax` | `missed` | `742.37` | `None` |
| `FATURA-T11-I171` | `document.totals.total_tax` | `missed` | `29.36` | `None` |
| `FATURA-T11-I172` | `document.totals.total_incl_tax` | `missed` | `330.81` | `None` |
| `FATURA-T11-I172` | `document.totals.total_tax` | `missed` | `12.44` | `None` |
| `FATURA-T11-I173` | `document.totals.total_incl_tax` | `missed` | `826.41` | `None` |
| `FATURA-T11-I173` | `document.totals.total_tax` | `missed` | `48.59` | `None` |
| `FATURA-T11-I174` | `document.totals.total_incl_tax` | `missed` | `1147.89` | `None` |
| `FATURA-T11-I174` | `document.totals.total_tax` | `missed` | `70.53` | `None` |
| `FATURA-T12-I150` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I151` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I152` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I153` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I154` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I155` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I156` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I157` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I158` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I159` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I160` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I161` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I162` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I163` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I164` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I165` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I166` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I167` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I168` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I169` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I170` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I171` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I172` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I173` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I174` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T13-I150` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I151` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I152` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I153` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I154` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I155` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGD` |
| `FATURA-T13-I156` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I157` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I158` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I159` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I160` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I161` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I162` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I163` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I164` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I165` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I166` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I167` | `document.due_date` | `missed` | `2007-06-09` | `None` |
| `FATURA-T13-I167` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I168` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I169` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I170` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I171` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I172` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I173` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I174` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T14-I164` | `document.buyer.name` | `missed` | `Jordan Smith` | `None` |
| `FATURA-T16-I168` | `document.invoice_number` | `wrong_flagged` | `INV74149988` | `696 Thompson Forest` |
| `FATURA-T17-I158` | `document.invoice_date` | `missed` | `2014-07-09` | `None` |
| `FATURA-T17-I170` | `document.invoice_number` | `wrong_flagged` | `8Y4M6d-418` | `5776 Whitney Meadow` |
| `FATURA-T18-I150` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I151` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I152` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I153` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I154` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I155` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I156` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I157` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I158` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I159` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I160` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I161` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I162` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I163` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I164` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I165` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I166` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I167` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I168` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I169` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I170` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I171` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I172` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I173` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I174` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T21-I150` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I151` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I152` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I153` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I154` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I155` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I156` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I157` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I158` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I159` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I160` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I161` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I162` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I163` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I164` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I165` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I166` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I167` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I168` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I169` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I170` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I171` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I172` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I173` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I174` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T23-I150` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I151` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I152` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I153` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I154` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I155` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I156` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I157` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I158` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I159` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I160` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I161` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I162` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I163` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I164` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I165` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I166` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I167` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I168` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I169` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I170` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I171` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I172` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I173` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I174` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T24-I150` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I151` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I152` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I153` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I154` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I155` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I156` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I157` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I158` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I159` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I160` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I161` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I162` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I163` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I164` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I165` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I166` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I167` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I168` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I169` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I170` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I171` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I172` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I173` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I174` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T25-I150` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I151` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I152` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I153` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I154` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I155` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I156` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I157` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I158` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I159` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I160` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I161` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I162` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I163` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I164` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I165` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I166` | `document.supplier.name` | `wrong_flagged` | `Kelly-Moss` | `Ssite. . : :om/` |
| `FATURA-T25-I167` | `document.invoice_number` | `missed` | `5Y4M6d-333` | `None` |
| `FATURA-T25-I167` | `document.invoice_date` | `missed` | `2006-01-17` | `None` |
| `FATURA-T25-I167` | `document.due_date` | `missed` | `2004-03-05` | `None` |
| `FATURA-T25-I167` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I167` | `document.buyer.name` | `missed` | `Nicholas Torres` | `None` |
| `FATURA-T25-I167` | `document.totals.total_incl_tax` | `missed` | `343.12` | `None` |
| `FATURA-T25-I167` | `document.totals.total_excl_tax` | `missed` | `345.01` | `None` |
| `FATURA-T25-I168` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I169` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I170` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I171` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I172` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I173` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I174` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T26-I156` | `document.due_date` | `missed` | `2022-06-09` | `None` |
| `FATURA-T28-I151` | `document.buyer.name` | `missed` | `James Taylor` | `None` |
| `FATURA-T32-I150` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I151` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I152` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I153` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I154` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I155` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I156` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I157` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I158` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I159` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I160` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I161` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I162` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I163` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I164` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I165` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I166` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I167` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I168` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I169` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I170` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I171` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I172` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I173` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I174` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T33-I150` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an r an rpeaz` |
| `FATURA-T33-I151` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an ur eaz` |
| `FATURA-T33-I152` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I153` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn r an rpeaz` |
| `FATURA-T33-I154` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn r an rpeaz` |
| `FATURA-T33-I155` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an ur eaz` |
| `FATURA-T33-I156` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I157` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an ur nn upeaz` |
| `FATURA-T33-I158` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I159` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I160` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I161` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I162` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an ur eaz` |
| `FATURA-T33-I163` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I164` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I165` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I166` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn r an rpeaz` |
| `FATURA-T33-I167` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn r an rpeaz` |
| `FATURA-T33-I168` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I169` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I170` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I171` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn urr an ur eaz` |
| `FATURA-T33-I172` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I173` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I174` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn ur nn upeaz` |
| `FATURA-T35-I150` | `document.totals.total_incl_tax` | `missed` | `810.63` | `None` |
| `FATURA-T35-I150` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I151` | `document.totals.total_incl_tax` | `missed` | `1015.87` | `None` |
| `FATURA-T35-I151` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I152` | `document.totals.total_incl_tax` | `missed` | `731.93` | `None` |
| `FATURA-T35-I152` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I153` | `document.totals.total_incl_tax` | `missed` | `740.54` | `None` |
| `FATURA-T35-I153` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I154` | `document.totals.total_incl_tax` | `missed` | `1467.75` | `None` |
| `FATURA-T35-I154` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I155` | `document.totals.total_incl_tax` | `missed` | `302.17` | `None` |
| `FATURA-T35-I156` | `document.totals.total_incl_tax` | `missed` | `813.19` | `None` |
| `FATURA-T35-I156` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I157` | `document.totals.total_incl_tax` | `missed` | `536.59` | `None` |
| `FATURA-T35-I158` | `document.totals.total_incl_tax` | `missed` | `685.48` | `None` |
| `FATURA-T35-I159` | `document.totals.total_incl_tax` | `missed` | `667.13` | `None` |
| `FATURA-T35-I159` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I160` | `document.totals.total_incl_tax` | `missed` | `437.90` | `None` |
| `FATURA-T35-I161` | `document.totals.total_incl_tax` | `missed` | `635.34` | `None` |
| `FATURA-T35-I162` | `document.totals.total_incl_tax` | `missed` | `764.36` | `None` |
| `FATURA-T35-I162` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I163` | `document.totals.total_incl_tax` | `missed` | `1296.64` | `None` |
| `FATURA-T35-I163` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I164` | `document.totals.total_incl_tax` | `missed` | `613.61` | `None` |
| `FATURA-T35-I165` | `document.totals.total_incl_tax` | `missed` | `824.76` | `None` |
| `FATURA-T35-I166` | `document.totals.total_incl_tax` | `missed` | `264.71` | `None` |
| `FATURA-T35-I166` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I167` | `document.totals.total_incl_tax` | `missed` | `825.16` | `None` |
| `FATURA-T35-I168` | `document.totals.total_incl_tax` | `missed` | `550.62` | `None` |
| `FATURA-T35-I169` | `document.totals.total_incl_tax` | `missed` | `448.42` | `None` |
| `FATURA-T35-I170` | `document.totals.total_incl_tax` | `missed` | `446.18` | `None` |
| `FATURA-T35-I170` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I171` | `document.totals.total_incl_tax` | `missed` | `929.24` | `None` |
| `FATURA-T35-I172` | `document.totals.total_incl_tax` | `missed` | `469.64` | `None` |
| `FATURA-T35-I172` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I173` | `document.buyer.name` | `missed` | `Tamara Thomas` | `None` |
| `FATURA-T35-I173` | `document.totals.total_incl_tax` | `missed` | `107.44` | `None` |
| `FATURA-T35-I173` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I174` | `document.totals.total_incl_tax` | `missed` | `623.21` | `None` |
| `FATURA-T35-I174` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T36-I170` | `document.buyer.name` | `missed` | `Douglas Clark` | `None` |
| `FATURA-T37-I166` | `document.due_date` | `missed` | `2002-06-09` | `None` |
| `FATURA-T41-I150` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I151` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I152` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I153` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I154` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I155` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I156` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I157` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I158` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I159` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I160` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I161` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I162` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I163` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I164` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I165` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I166` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I167` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I168` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I169` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I170` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I171` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I172` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I173` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I174` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T43-I163` | `document.due_date` | `missed` | `2011-07-09` | `None` |
| `FATURA-T45-I150` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I151` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I152` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I153` | `document.invoice_number` | `wrong_flagged` | `INV/29-06/778` | `07924 Daniel View` |
| `FATURA-T45-I153` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I154` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I155` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I156` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I157` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I158` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I159` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I160` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I161` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I162` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I163` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I164` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I165` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I166` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I167` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I168` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I169` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I170` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I171` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I172` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I173` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I174` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T46-I150` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I151` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I152` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I153` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I154` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I155` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I156` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I157` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I158` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I159` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I160` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I161` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I162` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I163` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I164` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I165` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I166` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I167` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I168` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I169` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I170` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I171` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I172` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I173` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I174` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T48-I150` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I151` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I152` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I153` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I154` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I155` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I156` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I157` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I158` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I159` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I160` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I161` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I162` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I163` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I164` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I165` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I166` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I167` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I168` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I169` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I170` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I171` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I172` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I173` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I174` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T49-I166` | `document.supplier.name` | `missed` | `Robinson-Carson` | `None` |
| `FATURA-T49-I170` | `document.supplier.name` | `missed` | `Robinson-Carson` | `None` |
| `FATURA-T50-I151` | `document.totals.total_incl_tax` | `missed` | `556.59` | `None` |
| `FATURA-T50-I151` | `document.totals.total_tax` | `missed` | `32.78` | `None` |
| `FATURA-T50-I151` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I155` | `document.totals.total_incl_tax` | `missed` | `1155.53` | `None` |
| `FATURA-T50-I155` | `document.totals.total_tax` | `missed` | `66.23` | `None` |
| `FATURA-T50-I155` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I157` | `document.totals.total_incl_tax` | `missed` | `992.22` | `None` |
| `FATURA-T50-I157` | `document.totals.total_tax` | `missed` | `66.15` | `None` |
| `FATURA-T50-I157` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I159` | `document.totals.total_incl_tax` | `missed` | `810.66` | `None` |
| `FATURA-T50-I159` | `document.totals.total_tax` | `missed` | `50.62` | `None` |
| `FATURA-T50-I159` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I162` | `document.totals.total_incl_tax` | `missed` | `383.57` | `None` |
| `FATURA-T50-I162` | `document.totals.total_tax` | `missed` | `20.03` | `None` |
| `FATURA-T50-I163` | `document.due_date` | `missed` | `2015-10-14` | `None` |
| `FATURA-T50-I165` | `document.totals.total_incl_tax` | `missed` | `408.01` | `None` |
| `FATURA-T50-I165` | `document.totals.total_tax` | `missed` | `20.14` | `None` |
| `FATURA-T50-I165` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I167` | `document.totals.total_incl_tax` | `missed` | `535.83` | `None` |
| `FATURA-T50-I167` | `document.totals.total_tax` | `missed` | `32.83` | `None` |
| `FATURA-T50-I167` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I168` | `document.totals.total_incl_tax` | `missed` | `650.87` | `None` |
| `FATURA-T50-I168` | `document.totals.total_tax` | `missed` | `24.80` | `None` |
| `FATURA-T50-I172` | `document.totals.total_incl_tax` | `missed` | `273.98` | `None` |
| `FATURA-T50-I172` | `document.totals.total_tax` | `missed` | `13.43` | `None` |
| `FATURA-T50-I172` | `document.currency` | `missed` | `USD` | `None` |
