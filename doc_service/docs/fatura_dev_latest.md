# FATURA — données de développement (`dev`, 500 factures)

> Les 92,0 % correspondent aux données utilisées pour ajuster les règles.
> Ce score ne mesure pas la performance sur un test indépendant.
> Voir le [résultat historique de l’échantillon gelé](fatura_run.txt).

- **Updated:** `2026-12-18 04:13:19 UTC` *(overwritten automatically on every run)*
- **Documents:** `500` (`types={'invoice': 500}`)
- **Overall Accuracy:** **`92.0%`** (`2702 / 2936`)
- **Latency:** median **`2.02 s`**, max **`6.00 s`**

## Per-Field Accuracy

| Field | Scored | Accuracy | Correct | Correct (Flagged) | Wrong (Silent) | Wrong (Flagged) | Invalid | Missed |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `document.buyer.name` | 361 | **98.9%** | 357 | 0 | 0 | 0 | 0 | 4 |
| `document.currency` | 164 | **93.3%** | 153 | 0 | 0 | 0 | 0 | 11 |
| `document.due_date` | 287 | **99.3%** | 136 | 149 | 0 | 0 | 0 | 2 |
| `document.invoice_date` | 491 | **99.8%** | 341 | 149 | 0 | 0 | 0 | 1 |
| `document.invoice_number` | 432 | **99.3%** | 429 | 0 | 0 | 2 | 0 | 1 |
| `document.po_reference` | 73 | **100.0%** | 73 | 0 | 0 | 0 | 0 | 0 |
| `document.supplier.name` | 344 | **52.0%** | 178 | 1 | 5 | 25 | 0 | 135 |
| `document.totals.total_excl_tax` | 250 | **99.6%** | 151 | 98 | 0 | 0 | 1 | 0 |
| `document.totals.total_incl_tax` | 358 | **91.9%** | 213 | 116 | 0 | 0 | 0 | 29 |
| `document.totals.total_tax` | 176 | **89.8%** | 54 | 104 | 0 | 0 | 0 | 18 |
| **ALL SCORED FIELDS** | **2936** | **92.0%** | **2085** | **617** | **5** | **27** | **1** | **201** |

## Per-Document Results

```text
FATURA-T01-I151    type=invoice            scored 5/5  6.00s
FATURA-T01-I152    type=invoice            scored 5/5  2.53s
FATURA-T01-I153    type=invoice            scored 6/6  2.47s
FATURA-T01-I156    type=invoice            scored 5/5  2.61s
FATURA-T01-I158    type=invoice            scored 6/6  2.28s
FATURA-T01-I159    type=invoice            scored 6/6  2.29s
FATURA-T01-I163    type=invoice            scored 6/6  2.33s
FATURA-T01-I164    type=invoice            scored 6/6  2.35s
FATURA-T01-I165    type=invoice            scored 6/6  2.33s
FATURA-T01-I173    type=invoice            scored 5/5  2.55s
FATURA-T01-I174    type=invoice            scored 6/6  2.37s
FATURA-T02-I150    type=invoice            scored 5/6  2.09s
FATURA-T02-I153    type=invoice            scored 5/6  1.84s
FATURA-T02-I161    type=invoice            scored 5/6  1.89s
FATURA-T02-I164    type=invoice            scored 5/6  2.07s
FATURA-T02-I165    type=invoice            scored 5/6  1.95s
FATURA-T02-I167    type=invoice            scored 5/6  1.90s
FATURA-T02-I168    type=invoice            scored 5/6  1.86s
FATURA-T02-I170    type=invoice            scored 5/6  1.98s
FATURA-T03-I151    type=invoice            scored 9/9  2.33s
FATURA-T03-I152    type=invoice            scored 8/8  2.11s
FATURA-T03-I154    type=invoice            scored 9/9  2.24s
FATURA-T03-I158    type=invoice            scored 8/9  2.12s
FATURA-T03-I159    type=invoice            scored 9/9  2.05s
FATURA-T03-I160    type=invoice            scored 8/8  1.98s
FATURA-T03-I161    type=invoice            scored 9/9  2.01s
FATURA-T03-I162    type=invoice            scored 8/8  2.17s
FATURA-T03-I164    type=invoice            scored 8/8  1.97s
FATURA-T03-I165    type=invoice            scored 9/9  1.95s
FATURA-T03-I169    type=invoice            scored 8/8  2.03s
FATURA-T03-I170    type=invoice            scored 9/9  2.12s
FATURA-T03-I171    type=invoice            scored 9/9  2.15s
FATURA-T03-I174    type=invoice            scored 9/9  2.25s
FATURA-T04-I150    type=invoice            scored 5/5  1.82s
FATURA-T04-I152    type=invoice            scored 5/5  1.95s
FATURA-T04-I157    type=invoice            scored 5/5  1.68s
FATURA-T04-I158    type=invoice            scored 5/5  2.05s
FATURA-T04-I163    type=invoice            scored 5/5  1.96s
FATURA-T04-I168    type=invoice            scored 5/5  1.95s
FATURA-T04-I169    type=invoice            scored 5/5  1.75s
FATURA-T04-I170    type=invoice            scored 5/5  2.06s
FATURA-T04-I171    type=invoice            scored 5/5  2.28s
FATURA-T05-I152    type=invoice            scored 7/8  2.22s
FATURA-T05-I155    type=invoice            scored 6/7  2.21s
FATURA-T05-I156    type=invoice            scored 7/8  2.13s
FATURA-T05-I159    type=invoice            scored 7/8  2.15s
FATURA-T05-I160    type=invoice            scored 7/8  2.35s
FATURA-T05-I161    type=invoice            scored 5/7  2.21s
FATURA-T05-I164    type=invoice            scored 7/8  2.23s
FATURA-T05-I168    type=invoice            scored 6/7  2.28s
FATURA-T05-I170    type=invoice            scored 7/8  2.07s
FATURA-T05-I172    type=invoice            scored 6/7  2.27s
FATURA-T05-I174    type=invoice            scored 7/8  1.95s
FATURA-T06-I155    type=invoice            scored 9/9  1.99s
FATURA-T06-I156    type=invoice            scored 8/8  1.77s
FATURA-T06-I158    type=invoice            scored 8/8  2.09s
FATURA-T06-I159    type=invoice            scored 9/9  1.99s
FATURA-T06-I160    type=invoice            scored 9/9  1.96s
FATURA-T06-I162    type=invoice            scored 9/9  1.96s
FATURA-T06-I163    type=invoice            scored 9/9  2.09s
FATURA-T06-I166    type=invoice            scored 8/9  1.97s
FATURA-T06-I167    type=invoice            scored 9/9  1.83s
FATURA-T06-I170    type=invoice            scored 9/9  2.13s
FATURA-T06-I171    type=invoice            scored 9/9  1.84s
FATURA-T07-I151    type=invoice            scored 7/7  1.92s
FATURA-T07-I152    type=invoice            scored 7/7  1.92s
FATURA-T07-I154    type=invoice            scored 7/7  1.75s
FATURA-T07-I158    type=invoice            scored 8/8  1.67s
FATURA-T07-I159    type=invoice            scored 7/7  1.88s
FATURA-T07-I161    type=invoice            scored 7/7  1.84s
FATURA-T07-I163    type=invoice            scored 6/6  1.88s
FATURA-T07-I165    type=invoice            scored 7/7  1.97s
FATURA-T07-I166    type=invoice            scored 8/8  1.64s
FATURA-T07-I168    type=invoice            scored 7/7  1.67s
FATURA-T07-I170    type=invoice            scored 6/7  1.95s
FATURA-T08-I150    type=invoice            scored 7/7  2.66s
FATURA-T08-I153    type=invoice            scored 7/7  2.63s
FATURA-T08-I156    type=invoice            scored 7/7  2.38s
FATURA-T08-I157    type=invoice            scored 7/7  2.45s
FATURA-T08-I158    type=invoice            scored 8/8  2.55s
FATURA-T08-I161    type=invoice            scored 7/7  2.90s
FATURA-T08-I164    type=invoice            scored 7/7  2.60s
FATURA-T08-I165    type=invoice            scored 7/7  2.71s
FATURA-T08-I166    type=invoice            scored 7/7  2.63s
FATURA-T08-I168    type=invoice            scored 8/8  2.56s
FATURA-T08-I169    type=invoice            scored 7/7  2.79s
FATURA-T08-I172    type=invoice            scored 8/8  2.48s
FATURA-T08-I173    type=invoice            scored 7/7  2.89s
FATURA-T09-I150    type=invoice            scored 4/5  1.93s
FATURA-T09-I151    type=invoice            scored 4/5  1.69s
FATURA-T09-I154    type=invoice            scored 5/6  1.89s
FATURA-T09-I156    type=invoice            scored 5/6  2.03s
FATURA-T09-I158    type=invoice            scored 5/6  2.17s
FATURA-T09-I159    type=invoice            scored 4/5  1.94s
FATURA-T09-I165    type=invoice            scored 4/5  2.09s
FATURA-T09-I167    type=invoice            scored 5/6  1.83s
FATURA-T09-I168    type=invoice            scored 5/6  1.94s
FATURA-T09-I172    type=invoice            scored 5/6  2.11s
FATURA-T09-I173    type=invoice            scored 5/6  2.00s
FATURA-T09-I174    type=invoice            scored 5/6  1.97s
FATURA-T10-I152    type=invoice            scored 5/6  2.29s
FATURA-T10-I153    type=invoice            scored 5/6  2.28s
FATURA-T10-I154    type=invoice            scored 5/6  2.26s
FATURA-T10-I158    type=invoice            scored 5/6  2.36s
FATURA-T10-I159    type=invoice            scored 5/6  2.07s
FATURA-T10-I165    type=invoice            scored 5/6  2.03s
FATURA-T10-I167    type=invoice            scored 5/6  2.31s
FATURA-T10-I169    type=invoice            scored 5/6  2.39s
FATURA-T10-I172    type=invoice            scored 5/6  2.27s
FATURA-T11-I150    type=invoice            scored 3/5  2.15s
FATURA-T11-I152    type=invoice            scored 3/5  2.14s
FATURA-T11-I154    type=invoice            scored 3/5  1.72s
FATURA-T11-I155    type=invoice            scored 3/5  2.07s
FATURA-T11-I157    type=invoice            scored 3/5  2.20s
FATURA-T11-I160    type=invoice            scored 3/5  2.01s
FATURA-T11-I162    type=invoice            scored 3/5  2.22s
FATURA-T11-I167    type=invoice            scored 3/5  2.16s
FATURA-T11-I168    type=invoice            scored 3/5  2.02s
FATURA-T11-I170    type=invoice            scored 3/5  1.90s
FATURA-T11-I171    type=invoice            scored 3/5  1.88s
FATURA-T11-I173    type=invoice            scored 3/5  2.13s
FATURA-T12-I153    type=invoice            scored 7/8  2.46s
FATURA-T12-I158    type=invoice            scored 6/7  2.97s
FATURA-T12-I160    type=invoice            scored 7/8  2.66s
FATURA-T12-I162    type=invoice            scored 7/8  2.86s
FATURA-T12-I163    type=invoice            scored 7/8  2.54s
FATURA-T12-I166    type=invoice            scored 7/8  2.54s
FATURA-T12-I167    type=invoice            scored 7/8  2.55s
FATURA-T13-I153    type=invoice            scored 3/4  2.64s
FATURA-T13-I156    type=invoice            scored 3/4  2.54s
FATURA-T13-I157    type=invoice            scored 3/4  1.99s
FATURA-T13-I159    type=invoice            scored 3/4  1.92s
FATURA-T13-I162    type=invoice            scored 3/4  2.31s
FATURA-T13-I163    type=invoice            scored 3/4  2.34s
FATURA-T13-I165    type=invoice            scored 3/4  2.35s
FATURA-T13-I168    type=invoice            scored 3/4  2.19s
FATURA-T13-I171    type=invoice            scored 3/4  2.23s
FATURA-T13-I173    type=invoice            scored 3/4  2.29s
FATURA-T14-I151    type=invoice            scored 6/6  2.23s
FATURA-T14-I152    type=invoice            scored 6/6  2.07s
FATURA-T14-I155    type=invoice            scored 6/6  2.16s
FATURA-T14-I158    type=invoice            scored 6/6  2.27s
FATURA-T14-I159    type=invoice            scored 6/6  2.17s
FATURA-T14-I161    type=invoice            scored 6/6  2.06s
FATURA-T14-I163    type=invoice            scored 6/6  2.09s
FATURA-T14-I164    type=invoice            scored 5/6  2.10s
FATURA-T14-I165    type=invoice            scored 6/6  1.95s
FATURA-T14-I166    type=invoice            scored 6/6  2.01s
FATURA-T15-I150    type=invoice            scored 5/5  2.28s
FATURA-T15-I151    type=invoice            scored 5/5  1.94s
FATURA-T15-I153    type=invoice            scored 5/5  2.11s
FATURA-T15-I157    type=invoice            scored 5/5  1.84s
FATURA-T15-I158    type=invoice            scored 5/5  1.99s
FATURA-T15-I159    type=invoice            scored 5/5  2.04s
FATURA-T15-I162    type=invoice            scored 5/5  2.11s
FATURA-T15-I165    type=invoice            scored 4/4  2.13s
FATURA-T15-I166    type=invoice            scored 5/5  2.04s
FATURA-T15-I173    type=invoice            scored 5/5  2.07s
FATURA-T16-I150    type=invoice            scored 6/6  2.04s
FATURA-T16-I153    type=invoice            scored 6/6  2.13s
FATURA-T16-I163    type=invoice            scored 6/6  2.07s
FATURA-T16-I164    type=invoice            scored 6/6  1.83s
FATURA-T16-I166    type=invoice            scored 6/6  2.04s
FATURA-T16-I167    type=invoice            scored 6/6  2.10s
FATURA-T16-I168    type=invoice            scored 5/6  2.07s
FATURA-T16-I169    type=invoice            scored 6/6  2.01s
FATURA-T16-I174    type=invoice            scored 6/6  2.00s
FATURA-T17-I155    type=invoice            scored 7/7  1.97s
FATURA-T17-I157    type=invoice            scored 7/7  1.97s
FATURA-T17-I158    type=invoice            scored 6/7  1.94s
FATURA-T17-I159    type=invoice            scored 7/7  2.06s
FATURA-T17-I160    type=invoice            scored 7/7  2.06s
FATURA-T17-I161    type=invoice            scored 7/7  2.07s
FATURA-T17-I163    type=invoice            scored 7/7  2.15s
FATURA-T17-I166    type=invoice            scored 7/7  1.95s
FATURA-T17-I171    type=invoice            scored 7/7  2.02s
FATURA-T17-I172    type=invoice            scored 7/7  2.21s
FATURA-T18-I154    type=invoice            scored 5/6  2.06s
FATURA-T18-I157    type=invoice            scored 5/6  1.75s
FATURA-T18-I158    type=invoice            scored 6/7  2.02s
FATURA-T18-I160    type=invoice            scored 6/7  2.07s
FATURA-T18-I162    type=invoice            scored 6/7  2.17s
FATURA-T18-I163    type=invoice            scored 5/6  1.93s
FATURA-T18-I165    type=invoice            scored 6/7  2.12s
FATURA-T18-I169    type=invoice            scored 5/6  2.12s
FATURA-T18-I171    type=invoice            scored 5/6  2.08s
FATURA-T18-I172    type=invoice            scored 5/6  2.07s
FATURA-T18-I173    type=invoice            scored 5/6  2.05s
FATURA-T18-I174    type=invoice            scored 6/7  1.92s
FATURA-T19-I151    type=invoice            scored 5/5  1.80s
FATURA-T19-I152    type=invoice            scored 5/5  1.71s
FATURA-T19-I157    type=invoice            scored 5/5  1.81s
FATURA-T19-I160    type=invoice            scored 5/5  1.92s
FATURA-T19-I165    type=invoice            scored 5/5  2.23s
FATURA-T19-I166    type=invoice            scored 5/5  2.02s
FATURA-T19-I168    type=invoice            scored 5/5  1.79s
FATURA-T19-I169    type=invoice            scored 5/5  2.06s
FATURA-T19-I171    type=invoice            scored 5/5  1.94s
FATURA-T20-I151    type=invoice            scored 5/5  1.93s
FATURA-T20-I156    type=invoice            scored 4/4  1.74s
FATURA-T20-I162    type=invoice            scored 5/5  1.80s
FATURA-T20-I163    type=invoice            scored 5/5  2.05s
FATURA-T20-I165    type=invoice            scored 5/5  1.75s
FATURA-T20-I167    type=invoice            scored 5/5  1.91s
FATURA-T20-I168    type=invoice            scored 5/5  1.90s
FATURA-T20-I172    type=invoice            scored 5/5  1.59s
FATURA-T20-I173    type=invoice            scored 5/5  1.74s
FATURA-T21-I150    type=invoice            scored 5/6  2.24s
FATURA-T21-I151    type=invoice            scored 6/7  2.01s
FATURA-T21-I155    type=invoice            scored 5/6  2.05s
FATURA-T21-I157    type=invoice            scored 5/6  2.10s
FATURA-T21-I159    type=invoice            scored 5/6  2.12s
FATURA-T21-I161    type=invoice            scored 5/6  1.95s
FATURA-T21-I164    type=invoice            scored 5/6  1.91s
FATURA-T21-I167    type=invoice            scored 5/6  2.19s
FATURA-T21-I168    type=invoice            scored 5/6  2.05s
FATURA-T21-I170    type=invoice            scored 5/6  2.23s
FATURA-T21-I171    type=invoice            scored 5/6  2.14s
FATURA-T21-I173    type=invoice            scored 5/6  1.94s
FATURA-T22-I160    type=invoice            scored 5/5  1.86s
FATURA-T22-I163    type=invoice            scored 5/5  1.87s
FATURA-T22-I164    type=invoice            scored 5/5  1.95s
FATURA-T22-I166    type=invoice            scored 5/5  1.59s
FATURA-T22-I167    type=invoice            scored 5/5  1.82s
FATURA-T22-I168    type=invoice            scored 5/5  1.91s
FATURA-T22-I171    type=invoice            scored 5/5  1.78s
FATURA-T22-I173    type=invoice            scored 5/5  1.76s
FATURA-T22-I174    type=invoice            scored 5/5  1.96s
FATURA-T23-I150    type=invoice            scored 4/5  1.90s
FATURA-T23-I152    type=invoice            scored 4/5  1.87s
FATURA-T23-I153    type=invoice            scored 5/6  1.82s
FATURA-T23-I155    type=invoice            scored 5/6  2.01s
FATURA-T23-I156    type=invoice            scored 5/6  1.76s
FATURA-T23-I158    type=invoice            scored 5/6  1.91s
FATURA-T23-I163    type=invoice            scored 5/6  1.90s
FATURA-T23-I164    type=invoice            scored 5/6  1.80s
FATURA-T23-I165    type=invoice            scored 5/6  2.13s
FATURA-T23-I166    type=invoice            scored 5/6  2.01s
FATURA-T23-I167    type=invoice            scored 5/6  1.82s
FATURA-T23-I169    type=invoice            scored 4/5  1.80s
FATURA-T23-I170    type=invoice            scored 5/6  2.07s
FATURA-T23-I173    type=invoice            scored 4/5  1.86s
FATURA-T23-I174    type=invoice            scored 5/6  1.83s
FATURA-T24-I151    type=invoice            scored 4/5  2.17s
FATURA-T24-I153    type=invoice            scored 4/5  2.05s
FATURA-T24-I158    type=invoice            scored 4/5  1.76s
FATURA-T24-I165    type=invoice            scored 4/5  1.78s
FATURA-T24-I167    type=invoice            scored 4/5  1.85s
FATURA-T24-I168    type=invoice            scored 4/5  2.13s
FATURA-T24-I169    type=invoice            scored 4/5  1.79s
FATURA-T24-I171    type=invoice            scored 4/5  2.07s
FATURA-T24-I172    type=invoice            scored 4/5  2.30s
FATURA-T24-I173    type=invoice            scored 4/5  2.05s
FATURA-T25-I150    type=invoice            scored 6/7  1.94s
FATURA-T25-I151    type=invoice            scored 6/7  1.83s
FATURA-T25-I158    type=invoice            scored 6/7  1.87s
FATURA-T25-I159    type=invoice            scored 6/7  1.96s
FATURA-T25-I160    type=invoice            scored 6/7  2.07s
FATURA-T25-I161    type=invoice            scored 6/7  1.99s
FATURA-T25-I169    type=invoice            scored 6/7  2.02s
FATURA-T25-I170    type=invoice            scored 6/7  1.71s
FATURA-T26-I151    type=invoice            scored 4/4  1.92s
FATURA-T26-I154    type=invoice            scored 4/4  2.29s
FATURA-T26-I159    type=invoice            scored 4/4  1.62s
FATURA-T26-I160    type=invoice            scored 4/4  1.79s
FATURA-T26-I161    type=invoice            scored 4/4  2.05s
FATURA-T26-I163    type=invoice            scored 4/4  1.68s
FATURA-T26-I169    type=invoice            scored 4/4  2.14s
FATURA-T26-I171    type=invoice            scored 4/4  1.88s
FATURA-T26-I174    type=invoice            scored 4/4  1.93s
FATURA-T27-I152    type=invoice            scored 3/3  1.95s
FATURA-T27-I156    type=invoice            scored 3/3  2.07s
FATURA-T27-I160    type=invoice            scored 3/3  2.02s
FATURA-T27-I163    type=invoice            scored 3/3  1.83s
FATURA-T27-I164    type=invoice            scored 3/3  2.07s
FATURA-T27-I167    type=invoice            scored 3/3  1.86s
FATURA-T27-I169    type=invoice            scored 3/3  2.02s
FATURA-T27-I173    type=invoice            scored 3/3  1.86s
FATURA-T28-I150    type=invoice            scored 5/5  1.73s
FATURA-T28-I151    type=invoice            scored 4/5  1.82s
FATURA-T28-I152    type=invoice            scored 5/5  1.85s
FATURA-T28-I154    type=invoice            scored 5/5  1.69s
FATURA-T28-I157    type=invoice            scored 5/5  1.93s
FATURA-T28-I158    type=invoice            scored 5/5  1.77s
FATURA-T28-I160    type=invoice            scored 5/5  1.90s
FATURA-T28-I162    type=invoice            scored 5/5  1.86s
FATURA-T28-I164    type=invoice            scored 5/5  1.87s
FATURA-T28-I166    type=invoice            scored 5/5  1.75s
FATURA-T28-I167    type=invoice            scored 5/5  1.68s
FATURA-T28-I169    type=invoice            scored 5/5  1.71s
FATURA-T28-I170    type=invoice            scored 5/5  2.04s
FATURA-T28-I171    type=invoice            scored 5/5  1.88s
FATURA-T28-I173    type=invoice            scored 5/5  1.87s
FATURA-T29-I153    type=invoice            scored 6/6  2.12s
FATURA-T29-I154    type=invoice            scored 5/5  2.33s
FATURA-T29-I157    type=invoice            scored 5/5  2.48s
FATURA-T29-I163    type=invoice            scored 6/6  2.18s
FATURA-T29-I168    type=invoice            scored 6/6  2.30s
FATURA-T29-I170    type=invoice            scored 5/5  2.32s
FATURA-T29-I172    type=invoice            scored 6/6  2.61s
FATURA-T30-I150    type=invoice            scored 4/4  2.11s
FATURA-T30-I152    type=invoice            scored 4/4  1.98s
FATURA-T30-I158    type=invoice            scored 3/3  1.87s
FATURA-T30-I159    type=invoice            scored 4/4  1.74s
FATURA-T30-I160    type=invoice            scored 3/3  1.91s
FATURA-T30-I165    type=invoice            scored 4/4  1.94s
FATURA-T30-I166    type=invoice            scored 3/3  1.93s
FATURA-T30-I168    type=invoice            scored 4/4  1.93s
FATURA-T30-I171    type=invoice            scored 3/3  1.89s
FATURA-T30-I172    type=invoice            scored 3/3  1.86s
FATURA-T30-I173    type=invoice            scored 3/3  2.03s
FATURA-T31-I152    type=invoice            scored 6/6  1.71s
FATURA-T31-I153    type=invoice            scored 7/7  1.89s
FATURA-T31-I154    type=invoice            scored 6/6  2.04s
FATURA-T31-I158    type=invoice            scored 6/6  1.90s
FATURA-T31-I159    type=invoice            scored 6/6  1.76s
FATURA-T31-I160    type=invoice            scored 7/7  1.87s
FATURA-T31-I164    type=invoice            scored 6/6  1.97s
FATURA-T31-I165    type=invoice            scored 7/7  1.77s
FATURA-T31-I167    type=invoice            scored 7/7  1.84s
FATURA-T31-I169    type=invoice            scored 7/7  1.77s
FATURA-T31-I171    type=invoice            scored 7/7  1.99s
FATURA-T32-I150    type=invoice            scored 5/6  1.83s
FATURA-T32-I152    type=invoice            scored 5/6  1.75s
FATURA-T32-I153    type=invoice            scored 5/6  1.90s
FATURA-T32-I156    type=invoice            scored 5/6  2.01s
FATURA-T32-I157    type=invoice            scored 5/6  1.94s
FATURA-T32-I163    type=invoice            scored 5/6  2.02s
FATURA-T32-I164    type=invoice            scored 5/6  2.09s
FATURA-T32-I171    type=invoice            scored 5/6  1.86s
FATURA-T32-I173    type=invoice            scored 5/6  1.89s
FATURA-T33-I151    type=invoice            scored 5/6  1.84s
FATURA-T33-I152    type=invoice            scored 5/6  1.79s
FATURA-T33-I153    type=invoice            scored 5/6  1.82s
FATURA-T33-I160    type=invoice            scored 6/7  1.83s
FATURA-T33-I165    type=invoice            scored 5/6  1.73s
FATURA-T33-I167    type=invoice            scored 5/6  1.84s
FATURA-T33-I171    type=invoice            scored 5/6  1.84s
FATURA-T33-I174    type=invoice            scored 5/6  2.07s
FATURA-T34-I151    type=invoice            scored 3/3  1.95s
FATURA-T34-I158    type=invoice            scored 3/3  2.14s
FATURA-T34-I161    type=invoice            scored 3/3  1.77s
FATURA-T34-I166    type=invoice            scored 3/3  1.75s
FATURA-T34-I174    type=invoice            scored 3/3  2.01s
FATURA-T35-I153    type=invoice            scored 3/5  2.21s
FATURA-T35-I156    type=invoice            scored 3/5  2.29s
FATURA-T35-I159    type=invoice            scored 3/5  1.98s
FATURA-T35-I164    type=invoice            scored 3/4  2.22s
FATURA-T35-I165    type=invoice            scored 3/4  2.19s
FATURA-T35-I166    type=invoice            scored 3/5  2.04s
FATURA-T35-I167    type=invoice            scored 3/4  2.07s
FATURA-T35-I169    type=invoice            scored 3/4  2.12s
FATURA-T35-I170    type=invoice            scored 3/5  1.93s
FATURA-T35-I171    type=invoice            scored 3/4  2.20s
FATURA-T35-I173    type=invoice            scored 2/5  2.04s
FATURA-T36-I150    type=invoice            scored 5/5  1.98s
FATURA-T36-I152    type=invoice            scored 5/5  2.24s
FATURA-T36-I157    type=invoice            scored 5/5  2.01s
FATURA-T36-I158    type=invoice            scored 5/5  2.08s
FATURA-T36-I159    type=invoice            scored 5/5  1.95s
FATURA-T36-I160    type=invoice            scored 5/5  2.21s
FATURA-T36-I165    type=invoice            scored 5/5  2.25s
FATURA-T36-I172    type=invoice            scored 4/4  1.74s
FATURA-T37-I150    type=invoice            scored 7/7  1.83s
FATURA-T37-I152    type=invoice            scored 7/7  1.80s
FATURA-T37-I154    type=invoice            scored 6/6  1.87s
FATURA-T37-I157    type=invoice            scored 7/7  1.91s
FATURA-T37-I161    type=invoice            scored 7/7  1.82s
FATURA-T37-I168    type=invoice            scored 6/6  1.76s
FATURA-T37-I169    type=invoice            scored 7/7  1.66s
FATURA-T37-I170    type=invoice            scored 6/6  1.84s
FATURA-T37-I174    type=invoice            scored 6/6  1.60s
FATURA-T38-I153    type=invoice            scored 4/4  2.51s
FATURA-T38-I154    type=invoice            scored 4/4  2.00s
FATURA-T38-I155    type=invoice            scored 4/4  2.11s
FATURA-T38-I157    type=invoice            scored 5/5  2.00s
FATURA-T38-I159    type=invoice            scored 4/4  2.25s
FATURA-T38-I161    type=invoice            scored 5/5  2.29s
FATURA-T38-I162    type=invoice            scored 4/4  2.14s
FATURA-T38-I164    type=invoice            scored 5/5  2.06s
FATURA-T38-I165    type=invoice            scored 5/5  2.24s
FATURA-T38-I166    type=invoice            scored 4/4  2.41s
FATURA-T38-I170    type=invoice            scored 5/5  2.35s
FATURA-T38-I171    type=invoice            scored 5/5  2.20s
FATURA-T38-I172    type=invoice            scored 4/4  2.58s
FATURA-T38-I173    type=invoice            scored 5/5  2.05s
FATURA-T39-I150    type=invoice            scored 5/5  1.87s
FATURA-T39-I156    type=invoice            scored 5/5  2.14s
FATURA-T39-I158    type=invoice            scored 5/5  2.01s
FATURA-T39-I164    type=invoice            scored 5/5  2.11s
FATURA-T39-I168    type=invoice            scored 5/5  1.83s
FATURA-T39-I172    type=invoice            scored 5/5  2.05s
FATURA-T39-I173    type=invoice            scored 5/5  2.10s
FATURA-T40-I155    type=invoice            scored 8/8  1.94s
FATURA-T40-I157    type=invoice            scored 7/7  2.17s
FATURA-T40-I158    type=invoice            scored 7/7  2.16s
FATURA-T40-I167    type=invoice            scored 8/8  2.13s
FATURA-T40-I169    type=invoice            scored 7/7  2.01s
FATURA-T40-I170    type=invoice            scored 8/8  1.98s
FATURA-T40-I171    type=invoice            scored 8/8  1.89s
FATURA-T40-I173    type=invoice            scored 8/8  2.00s
FATURA-T41-I150    type=invoice            scored 6/7  2.16s
FATURA-T41-I157    type=invoice            scored 6/7  2.04s
FATURA-T41-I160    type=invoice            scored 5/6  2.17s
FATURA-T41-I162    type=invoice            scored 6/7  2.21s
FATURA-T41-I164    type=invoice            scored 6/7  2.00s
FATURA-T41-I165    type=invoice            scored 6/7  2.16s
FATURA-T41-I167    type=invoice            scored 5/6  2.11s
FATURA-T41-I172    type=invoice            scored 6/7  2.15s
FATURA-T42-I150    type=invoice            scored 6/6  1.70s
FATURA-T42-I159    type=invoice            scored 6/6  1.95s
FATURA-T42-I164    type=invoice            scored 6/6  1.84s
FATURA-T42-I166    type=invoice            scored 6/6  1.73s
FATURA-T42-I168    type=invoice            scored 6/6  1.99s
FATURA-T42-I170    type=invoice            scored 6/6  1.87s
FATURA-T42-I171    type=invoice            scored 6/6  1.98s
FATURA-T42-I174    type=invoice            scored 6/6  2.08s
FATURA-T43-I152    type=invoice            scored 6/6  2.11s
FATURA-T43-I153    type=invoice            scored 7/7  2.04s
FATURA-T43-I154    type=invoice            scored 7/7  2.09s
FATURA-T43-I157    type=invoice            scored 6/6  2.16s
FATURA-T43-I159    type=invoice            scored 7/7  1.90s
FATURA-T43-I164    type=invoice            scored 7/7  2.10s
FATURA-T43-I166    type=invoice            scored 6/6  1.93s
FATURA-T43-I169    type=invoice            scored 7/7  1.98s
FATURA-T44-I151    type=invoice            scored 7/7  1.86s
FATURA-T44-I152    type=invoice            scored 6/6  1.74s
FATURA-T44-I155    type=invoice            scored 7/7  1.75s
FATURA-T44-I158    type=invoice            scored 7/7  1.72s
FATURA-T44-I161    type=invoice            scored 7/7  1.89s
FATURA-T44-I163    type=invoice            scored 6/6  1.82s
FATURA-T44-I165    type=invoice            scored 7/7  1.94s
FATURA-T44-I166    type=invoice            scored 6/6  2.06s
FATURA-T44-I168    type=invoice            scored 6/6  1.77s
FATURA-T44-I170    type=invoice            scored 7/7  1.75s
FATURA-T44-I172    type=invoice            scored 6/6  1.81s
FATURA-T44-I173    type=invoice            scored 7/7  2.20s
FATURA-T44-I174    type=invoice            scored 6/6  1.78s
FATURA-T45-I152    type=invoice            scored 4/5  1.98s
FATURA-T45-I153    type=invoice            scored 3/5  2.04s
FATURA-T45-I154    type=invoice            scored 4/5  2.14s
FATURA-T45-I159    type=invoice            scored 4/5  1.97s
FATURA-T45-I165    type=invoice            scored 4/5  2.06s
FATURA-T45-I166    type=invoice            scored 4/5  1.87s
FATURA-T45-I171    type=invoice            scored 4/5  2.01s
FATURA-T45-I174    type=invoice            scored 4/5  2.05s
FATURA-T46-I155    type=invoice            scored 7/8  1.94s
FATURA-T46-I156    type=invoice            scored 7/8  2.31s
FATURA-T46-I157    type=invoice            scored 6/7  2.00s
FATURA-T46-I160    type=invoice            scored 7/8  2.40s
FATURA-T46-I161    type=invoice            scored 7/8  2.32s
FATURA-T46-I163    type=invoice            scored 7/8  2.20s
FATURA-T46-I165    type=invoice            scored 7/8  2.19s
FATURA-T46-I167    type=invoice            scored 7/8  2.24s
FATURA-T46-I169    type=invoice            scored 7/8  2.24s
FATURA-T46-I172    type=invoice            scored 7/8  2.07s
FATURA-T46-I174    type=invoice            scored 7/8  2.12s
FATURA-T47-I153    type=invoice            scored 7/7  1.93s
FATURA-T47-I154    type=invoice            scored 6/6  1.84s
FATURA-T47-I155    type=invoice            scored 7/7  1.77s
FATURA-T47-I158    type=invoice            scored 7/7  1.81s
FATURA-T47-I161    type=invoice            scored 7/7  1.46s
FATURA-T47-I163    type=invoice            scored 6/6  1.82s
FATURA-T47-I168    type=invoice            scored 7/7  1.74s
FATURA-T47-I169    type=invoice            scored 6/6  1.69s
FATURA-T47-I171    type=invoice            scored 6/6  1.72s
FATURA-T48-I156    type=invoice            scored 5/6  2.35s
FATURA-T48-I157    type=invoice            scored 6/7  2.14s
FATURA-T48-I163    type=invoice            scored 5/6  2.23s
FATURA-T48-I167    type=invoice            scored 6/7  2.36s
FATURA-T48-I168    type=invoice            scored 5/6  2.29s
FATURA-T48-I173    type=invoice            scored 5/6  2.22s
FATURA-T49-I151    type=invoice            scored 4/4  1.96s
FATURA-T49-I152    type=invoice            scored 4/4  2.09s
FATURA-T49-I154    type=invoice            scored 4/4  1.92s
FATURA-T49-I156    type=invoice            scored 4/4  2.30s
FATURA-T49-I158    type=invoice            scored 4/4  2.29s
FATURA-T49-I159    type=invoice            scored 4/4  2.18s
FATURA-T49-I160    type=invoice            scored 4/4  2.19s
FATURA-T49-I161    type=invoice            scored 4/4  1.97s
FATURA-T49-I162    type=invoice            scored 4/4  1.99s
FATURA-T49-I164    type=invoice            scored 4/4  2.00s
FATURA-T49-I166    type=invoice            scored 3/4  2.30s
FATURA-T49-I168    type=invoice            scored 4/4  2.05s
FATURA-T49-I169    type=invoice            scored 4/4  2.13s
FATURA-T49-I173    type=invoice            scored 4/4  2.05s
FATURA-T50-I151    type=invoice            scored 4/7  2.33s
FATURA-T50-I152    type=invoice            scored 7/7  2.33s
FATURA-T50-I154    type=invoice            scored 6/6  2.60s
FATURA-T50-I155    type=invoice            scored 4/7  2.53s
FATURA-T50-I157    type=invoice            scored 4/7  2.57s
FATURA-T50-I159    type=invoice            scored 4/7  2.55s
FATURA-T50-I163    type=invoice            scored 5/6  2.53s
FATURA-T50-I164    type=invoice            scored 6/6  2.78s
FATURA-T50-I167    type=invoice            scored 4/7  2.26s
FATURA-T50-I168    type=invoice            scored 4/6  2.22s
FATURA-T50-I169    type=invoice            scored 6/6  2.52s
FATURA-T50-I171    type=invoice            scored 6/6  2.56s
FATURA-T50-I173    type=invoice            scored 7/7  2.74s
FATURA-T50-I174    type=invoice            scored 7/7  2.67s
```

## Failure Details (234 fields)

| Document | Field | Outcome | Expected | Found |
| :--- | :--- | :--- | :--- | :--- |
| `FATURA-T02-I150` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I153` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I161` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I164` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I165` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I167` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I168` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I170` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T03-I158` | `document.due_date` | `missed` | `2007-05-30` | `None` |
| `FATURA-T05-I152` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I155` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I156` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I159` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I160` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I161` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I161` | `document.totals.total_excl_tax` | `invalid` | `700.09` | `None` |
| `FATURA-T05-I164` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I168` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I170` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I172` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I174` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T06-I166` | `document.invoice_number` | `missed` | `INV47896174` | `None` |
| `FATURA-T07-I170` | `document.buyer.name` | `missed` | `Judy Jackson` | `None` |
| `FATURA-T09-I150` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I151` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I154` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I156` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I158` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I159` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I165` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I167` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I168` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I172` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I173` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I174` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T10-I152` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I153` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I154` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I158` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I159` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I165` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I167` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I169` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I172` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T11-I150` | `document.totals.total_incl_tax` | `missed` | `1318.61` | `None` |
| `FATURA-T11-I150` | `document.totals.total_tax` | `missed` | `64.45` | `None` |
| `FATURA-T11-I152` | `document.totals.total_incl_tax` | `missed` | `272.54` | `None` |
| `FATURA-T11-I152` | `document.totals.total_tax` | `missed` | `10.65` | `None` |
| `FATURA-T11-I154` | `document.totals.total_incl_tax` | `missed` | `318.34` | `None` |
| `FATURA-T11-I154` | `document.totals.total_tax` | `missed` | `20.96` | `None` |
| `FATURA-T11-I155` | `document.totals.total_incl_tax` | `missed` | `631.38` | `None` |
| `FATURA-T11-I155` | `document.totals.total_tax` | `missed` | `31.64` | `None` |
| `FATURA-T11-I157` | `document.totals.total_incl_tax` | `missed` | `386.21` | `None` |
| `FATURA-T11-I157` | `document.totals.total_tax` | `missed` | `20.10` | `None` |
| `FATURA-T11-I160` | `document.totals.total_incl_tax` | `missed` | `552.34` | `None` |
| `FATURA-T11-I160` | `document.totals.total_tax` | `missed` | `21.50` | `None` |
| `FATURA-T11-I162` | `document.totals.total_incl_tax` | `missed` | `646.52` | `None` |
| `FATURA-T11-I162` | `document.totals.total_tax` | `missed` | `28.36` | `None` |
| `FATURA-T11-I167` | `document.totals.total_incl_tax` | `missed` | `386.92` | `None` |
| `FATURA-T11-I167` | `document.totals.total_tax` | `missed` | `14.67` | `None` |
| `FATURA-T11-I168` | `document.totals.total_incl_tax` | `missed` | `847.25` | `None` |
| `FATURA-T11-I168` | `document.totals.total_tax` | `missed` | `51.59` | `None` |
| `FATURA-T11-I170` | `document.totals.total_incl_tax` | `missed` | `147.05` | `None` |
| `FATURA-T11-I170` | `document.totals.total_tax` | `missed` | `4.73` | `None` |
| `FATURA-T11-I171` | `document.totals.total_incl_tax` | `missed` | `742.37` | `None` |
| `FATURA-T11-I171` | `document.totals.total_tax` | `missed` | `29.36` | `None` |
| `FATURA-T11-I173` | `document.totals.total_incl_tax` | `missed` | `826.41` | `None` |
| `FATURA-T11-I173` | `document.totals.total_tax` | `missed` | `48.59` | `None` |
| `FATURA-T12-I153` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I158` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I160` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I162` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I163` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I166` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I167` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T13-I153` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I156` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I157` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I159` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I162` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I163` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I165` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I168` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I171` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I173` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T14-I164` | `document.buyer.name` | `missed` | `Jordan Smith` | `None` |
| `FATURA-T16-I168` | `document.invoice_number` | `wrong_flagged` | `INV74149988` | `696 Thompson Forest` |
| `FATURA-T17-I158` | `document.invoice_date` | `missed` | `2014-07-09` | `None` |
| `FATURA-T18-I154` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I157` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I158` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I160` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I162` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I163` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I165` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I169` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I171` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I172` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I173` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I174` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T21-I150` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I151` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I155` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I157` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I159` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I161` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I164` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I167` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I168` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I170` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I171` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I173` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T23-I150` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I152` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I153` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I155` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I156` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I158` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I163` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I164` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I165` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I166` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I167` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I169` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I170` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I173` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I174` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T24-I151` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I153` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I158` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I165` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I167` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I168` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I169` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I171` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I172` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I173` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T25-I150` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I151` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I158` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I159` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I160` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I161` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I169` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I170` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T28-I151` | `document.buyer.name` | `missed` | `James Taylor` | `None` |
| `FATURA-T32-I150` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I152` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I153` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I156` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I157` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I163` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I164` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I171` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I173` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T33-I151` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an ur eaz` |
| `FATURA-T33-I152` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I153` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn r an rpeaz` |
| `FATURA-T33-I160` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I165` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I167` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn r an rpeaz` |
| `FATURA-T33-I171` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn urr an ur eaz` |
| `FATURA-T33-I174` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn ur nn upeaz` |
| `FATURA-T35-I153` | `document.totals.total_incl_tax` | `missed` | `740.54` | `None` |
| `FATURA-T35-I153` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I156` | `document.totals.total_incl_tax` | `missed` | `813.19` | `None` |
| `FATURA-T35-I156` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I159` | `document.totals.total_incl_tax` | `missed` | `667.13` | `None` |
| `FATURA-T35-I159` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I164` | `document.totals.total_incl_tax` | `missed` | `613.61` | `None` |
| `FATURA-T35-I165` | `document.totals.total_incl_tax` | `missed` | `824.76` | `None` |
| `FATURA-T35-I166` | `document.totals.total_incl_tax` | `missed` | `264.71` | `None` |
| `FATURA-T35-I166` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I167` | `document.totals.total_incl_tax` | `missed` | `825.16` | `None` |
| `FATURA-T35-I169` | `document.totals.total_incl_tax` | `missed` | `448.42` | `None` |
| `FATURA-T35-I170` | `document.totals.total_incl_tax` | `missed` | `446.18` | `None` |
| `FATURA-T35-I170` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I171` | `document.totals.total_incl_tax` | `missed` | `929.24` | `None` |
| `FATURA-T35-I173` | `document.buyer.name` | `missed` | `Tamara Thomas` | `None` |
| `FATURA-T35-I173` | `document.totals.total_incl_tax` | `missed` | `107.44` | `None` |
| `FATURA-T35-I173` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T41-I150` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I157` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I160` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I162` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I164` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I165` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I167` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I172` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T45-I152` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I153` | `document.invoice_number` | `wrong_flagged` | `INV/29-06/778` | `07924 Daniel View` |
| `FATURA-T45-I153` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I154` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I159` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I165` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I166` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I171` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I174` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T46-I155` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I156` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I157` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I160` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I161` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I163` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I165` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I167` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I169` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I172` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I174` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T48-I156` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I157` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I163` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I167` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I168` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I173` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T49-I166` | `document.supplier.name` | `missed` | `Robinson-Carson` | `None` |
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
| `FATURA-T50-I163` | `document.due_date` | `missed` | `2015-10-14` | `None` |
| `FATURA-T50-I167` | `document.totals.total_incl_tax` | `missed` | `535.83` | `None` |
| `FATURA-T50-I167` | `document.totals.total_tax` | `missed` | `32.83` | `None` |
| `FATURA-T50-I167` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I168` | `document.totals.total_incl_tax` | `missed` | `650.87` | `None` |
| `FATURA-T50-I168` | `document.totals.total_tax` | `missed` | `24.80` | `None` |
