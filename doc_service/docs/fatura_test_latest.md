# FATURA Development Latest Run (`test` split, 1250 invoices)

- **Updated:** `2026-12-20 17:13:19 UTC` *(overwritten automatically on every run)*
- **Documents:** `1250` (`types={'invoice': 1248, 'unknown': 2}`)
- **Overall Accuracy:** **`92.0%`** (`6722 / 7303`)
- **Latency:** median **`2.06 s`**, max **`3.54 s`**

## Per-Field Accuracy

| Field | Scored | Accuracy | Correct | Correct (Flagged) | Wrong (Silent) | Wrong (Flagged) | Invalid | Missed |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `document.buyer.name` | 925 | **98.7%** | 913 | 0 | 2 | 1 | 0 | 9 |
| `document.currency` | 404 | **94.3%** | 381 | 0 | 0 | 0 | 0 | 23 |
| `document.due_date` | 725 | **99.0%** | 368 | 350 | 0 | 0 | 0 | 7 |
| `document.invoice_date` | 1225 | **99.8%** | 873 | 350 | 0 | 0 | 0 | 2 |
| `document.invoice_number` | 1100 | **99.6%** | 1096 | 0 | 0 | 1 | 0 | 3 |
| `document.po_reference` | 175 | **100.0%** | 175 | 0 | 0 | 0 | 0 | 0 |
| `document.supplier.name` | 850 | **49.8%** | 423 | 0 | 10 | 76 | 0 | 341 |
| `document.totals.total_excl_tax` | 624 | **98.9%** | 396 | 221 | 0 | 0 | 5 | 2 |
| `document.totals.total_incl_tax` | 875 | **92.9%** | 536 | 277 | 0 | 0 | 0 | 62 |
| `document.totals.total_tax` | 400 | **90.8%** | 124 | 239 | 0 | 0 | 0 | 37 |
| **ALL SCORED FIELDS** | **7303** | **92.0%** | **5285** | **1437** | **12** | **78** | **5** | **486** |

## Per-Document Results

```text
FATURA-T01-I175    type=invoice            scored 6/6  3.54s
FATURA-T01-I176    type=invoice            scored 5/5  2.56s
FATURA-T01-I177    type=invoice            scored 5/5  2.85s
FATURA-T01-I178    type=invoice            scored 5/5  2.66s
FATURA-T01-I179    type=invoice            scored 5/5  2.55s
FATURA-T01-I180    type=invoice            scored 6/6  2.41s
FATURA-T01-I181    type=invoice            scored 6/6  2.56s
FATURA-T01-I182    type=invoice            scored 6/6  2.58s
FATURA-T01-I183    type=invoice            scored 6/6  2.91s
FATURA-T01-I184    type=invoice            scored 5/5  2.61s
FATURA-T01-I185    type=invoice            scored 6/6  2.47s
FATURA-T01-I186    type=invoice            scored 6/6  2.44s
FATURA-T01-I187    type=invoice            scored 5/5  2.40s
FATURA-T01-I188    type=invoice            scored 5/5  2.73s
FATURA-T01-I189    type=invoice            scored 6/6  2.75s
FATURA-T01-I190    type=invoice            scored 6/6  2.63s
FATURA-T01-I191    type=invoice            scored 6/6  2.55s
FATURA-T01-I192    type=invoice            scored 6/6  1.88s
FATURA-T01-I193    type=invoice            scored 6/6  2.22s
FATURA-T01-I194    type=invoice            scored 6/6  2.41s
FATURA-T01-I195    type=invoice            scored 5/5  2.69s
FATURA-T01-I196    type=invoice            scored 6/6  2.45s
FATURA-T01-I197    type=invoice            scored 6/6  2.40s
FATURA-T01-I198    type=invoice            scored 5/5  2.43s
FATURA-T01-I199    type=invoice            scored 5/5  2.63s
FATURA-T02-I175    type=invoice            scored 5/6  2.00s
FATURA-T02-I176    type=invoice            scored 5/6  1.90s
FATURA-T02-I177    type=invoice            scored 5/6  1.85s
FATURA-T02-I178    type=invoice            scored 5/6  1.97s
FATURA-T02-I179    type=invoice            scored 5/6  2.00s
FATURA-T02-I180    type=invoice            scored 5/6  1.78s
FATURA-T02-I181    type=invoice            scored 5/6  2.04s
FATURA-T02-I182    type=invoice            scored 5/6  1.70s
FATURA-T02-I183    type=invoice            scored 5/6  1.99s
FATURA-T02-I184    type=invoice            scored 5/6  1.99s
FATURA-T02-I185    type=invoice            scored 5/6  1.95s
FATURA-T02-I186    type=invoice            scored 5/6  2.12s
FATURA-T02-I187    type=invoice            scored 5/6  1.91s
FATURA-T02-I188    type=invoice            scored 5/6  1.95s
FATURA-T02-I189    type=invoice            scored 5/6  1.97s
FATURA-T02-I190    type=invoice            scored 5/6  1.91s
FATURA-T02-I191    type=invoice            scored 5/6  1.83s
FATURA-T02-I192    type=invoice            scored 5/6  2.02s
FATURA-T02-I193    type=invoice            scored 5/6  1.97s
FATURA-T02-I194    type=invoice            scored 5/6  2.12s
FATURA-T02-I195    type=invoice            scored 5/6  2.02s
FATURA-T02-I196    type=invoice            scored 5/6  1.92s
FATURA-T02-I197    type=invoice            scored 5/6  2.11s
FATURA-T02-I198    type=invoice            scored 5/6  1.79s
FATURA-T02-I199    type=invoice            scored 5/6  1.99s
FATURA-T03-I175    type=invoice            scored 8/8  2.08s
FATURA-T03-I176    type=invoice            scored 8/8  2.19s
FATURA-T03-I177    type=invoice            scored 9/9  2.23s
FATURA-T03-I178    type=invoice            scored 9/9  2.17s
FATURA-T03-I179    type=invoice            scored 8/8  2.35s
FATURA-T03-I180    type=invoice            scored 9/9  2.00s
FATURA-T03-I181    type=invoice            scored 9/9  2.08s
FATURA-T03-I182    type=invoice            scored 9/9  2.20s
FATURA-T03-I183    type=invoice            scored 8/8  2.36s
FATURA-T03-I184    type=invoice            scored 9/9  2.25s
FATURA-T03-I185    type=invoice            scored 9/9  2.18s
FATURA-T03-I186    type=invoice            scored 9/9  2.42s
FATURA-T03-I187    type=invoice            scored 8/9  2.49s
FATURA-T03-I188    type=invoice            scored 8/8  2.13s
FATURA-T03-I189    type=invoice            scored 8/8  1.89s
FATURA-T03-I190    type=invoice            scored 9/9  1.98s
FATURA-T03-I191    type=invoice            scored 8/8  2.18s
FATURA-T03-I192    type=invoice            scored 9/9  2.25s
FATURA-T03-I193    type=invoice            scored 9/9  2.32s
FATURA-T03-I194    type=invoice            scored 9/9  2.29s
FATURA-T03-I195    type=invoice            scored 8/8  2.21s
FATURA-T03-I196    type=invoice            scored 8/9  2.24s
FATURA-T03-I197    type=invoice            scored 9/9  2.34s
FATURA-T03-I198    type=invoice            scored 9/9  2.40s
FATURA-T03-I199    type=invoice            scored 9/9  1.94s
FATURA-T04-I175    type=invoice            scored 5/5  1.86s
FATURA-T04-I176    type=invoice            scored 5/5  1.97s
FATURA-T04-I177    type=invoice            scored 5/5  2.23s
FATURA-T04-I178    type=invoice            scored 5/5  2.13s
FATURA-T04-I179    type=invoice            scored 5/5  2.04s
FATURA-T04-I180    type=invoice            scored 5/5  2.03s
FATURA-T04-I181    type=invoice            scored 5/5  2.11s
FATURA-T04-I182    type=invoice            scored 5/5  2.08s
FATURA-T04-I183    type=invoice            scored 5/5  1.86s
FATURA-T04-I184    type=invoice            scored 5/5  1.75s
FATURA-T04-I185    type=invoice            scored 5/5  2.10s
FATURA-T04-I186    type=invoice            scored 5/5  1.80s
FATURA-T04-I187    type=invoice            scored 5/5  1.81s
FATURA-T04-I188    type=invoice            scored 5/5  1.85s
FATURA-T04-I189    type=invoice            scored 5/5  2.00s
FATURA-T04-I190    type=invoice            scored 5/5  2.24s
FATURA-T04-I191    type=invoice            scored 5/5  1.93s
FATURA-T04-I192    type=invoice            scored 5/5  2.11s
FATURA-T04-I193    type=invoice            scored 5/5  1.81s
FATURA-T04-I194    type=invoice            scored 5/5  1.91s
FATURA-T04-I195    type=invoice            scored 5/5  1.72s
FATURA-T04-I196    type=invoice            scored 5/5  1.97s
FATURA-T04-I197    type=invoice            scored 5/5  1.84s
FATURA-T04-I198    type=invoice            scored 5/5  1.92s
FATURA-T04-I199    type=invoice            scored 5/5  1.85s
FATURA-T05-I175    type=invoice            scored 7/8  2.16s
FATURA-T05-I176    type=invoice            scored 7/8  2.25s
FATURA-T05-I177    type=invoice            scored 5/7  2.26s
FATURA-T05-I178    type=invoice            scored 7/8  2.25s
FATURA-T05-I179    type=invoice            scored 7/8  2.18s
FATURA-T05-I180    type=invoice            scored 7/8  2.33s
FATURA-T05-I181    type=invoice            scored 7/8  2.34s
FATURA-T05-I182    type=invoice            scored 7/8  2.27s
FATURA-T05-I183    type=invoice            scored 7/8  2.32s
FATURA-T05-I184    type=invoice            scored 5/7  2.16s
FATURA-T05-I185    type=invoice            scored 7/8  2.47s
FATURA-T05-I186    type=invoice            scored 5/7  2.31s
FATURA-T05-I187    type=invoice            scored 7/8  2.29s
FATURA-T05-I188    type=invoice            scored 6/7  2.18s
FATURA-T05-I189    type=invoice            scored 5/7  2.10s
FATURA-T05-I190    type=invoice            scored 7/8  2.18s
FATURA-T05-I191    type=invoice            scored 7/8  2.21s
FATURA-T05-I192    type=invoice            scored 7/8  2.37s
FATURA-T05-I193    type=invoice            scored 7/8  2.17s
FATURA-T05-I194    type=invoice            scored 7/8  2.14s
FATURA-T05-I195    type=invoice            scored 5/7  2.08s
FATURA-T05-I196    type=invoice            scored 7/8  2.22s
FATURA-T05-I197    type=invoice            scored 7/8  2.02s
FATURA-T05-I198    type=invoice            scored 7/8  2.22s
FATURA-T05-I199    type=invoice            scored 7/8  2.18s
FATURA-T06-I175    type=invoice            scored 9/9  2.19s
FATURA-T06-I176    type=invoice            scored 8/8  1.86s
FATURA-T06-I177    type=invoice            scored 9/9  1.81s
FATURA-T06-I178    type=invoice            scored 8/8  2.32s
FATURA-T06-I179    type=invoice            scored 9/9  2.29s
FATURA-T06-I180    type=invoice            scored 8/8  1.96s
FATURA-T06-I181    type=invoice            scored 9/9  2.16s
FATURA-T06-I182    type=invoice            scored 8/8  2.07s
FATURA-T06-I183    type=invoice            scored 8/8  2.17s
FATURA-T06-I184    type=invoice            scored 9/9  2.04s
FATURA-T06-I185    type=invoice            scored 8/8  2.01s
FATURA-T06-I186    type=invoice            scored 8/8  1.91s
FATURA-T06-I187    type=invoice            scored 8/8  2.32s
FATURA-T06-I188    type=invoice            scored 9/9  2.03s
FATURA-T06-I189    type=invoice            scored 9/9  2.34s
FATURA-T06-I190    type=invoice            scored 9/9  2.23s
FATURA-T06-I191    type=invoice            scored 8/8  2.32s
FATURA-T06-I192    type=invoice            scored 8/8  2.11s
FATURA-T06-I193    type=invoice            scored 8/8  1.98s
FATURA-T06-I194    type=invoice            scored 9/9  1.86s
FATURA-T06-I195    type=invoice            scored 8/8  2.06s
FATURA-T06-I196    type=invoice            scored 8/8  2.17s
FATURA-T06-I197    type=invoice            scored 9/9  1.89s
FATURA-T06-I198    type=invoice            scored 9/9  1.83s
FATURA-T06-I199    type=invoice            scored 8/8  2.21s
FATURA-T07-I175    type=invoice            scored 7/7  2.00s
FATURA-T07-I176    type=invoice            scored 7/7  1.92s
FATURA-T07-I177    type=invoice            scored 8/8  1.85s
FATURA-T07-I178    type=invoice            scored 8/8  2.05s
FATURA-T07-I179    type=invoice            scored 8/8  1.95s
FATURA-T07-I180    type=invoice            scored 7/7  1.82s
FATURA-T07-I181    type=invoice            scored 8/8  1.96s
FATURA-T07-I182    type=invoice            scored 7/7  1.66s
FATURA-T07-I183    type=invoice            scored 7/7  1.84s
FATURA-T07-I184    type=invoice            scored 7/7  1.73s
FATURA-T07-I185    type=invoice            scored 8/8  1.95s
FATURA-T07-I186    type=invoice            scored 7/7  2.05s
FATURA-T07-I187    type=invoice            scored 7/7  1.73s
FATURA-T07-I188    type=invoice            scored 8/8  1.73s
FATURA-T07-I189    type=invoice            scored 7/7  1.84s
FATURA-T07-I190    type=invoice            scored 7/7  1.91s
FATURA-T07-I191    type=invoice            scored 7/7  1.87s
FATURA-T07-I192    type=invoice            scored 7/7  1.92s
FATURA-T07-I193    type=invoice            scored 7/7  1.92s
FATURA-T07-I194    type=invoice            scored 8/8  1.98s
FATURA-T07-I195    type=invoice            scored 7/7  1.66s
FATURA-T07-I196    type=invoice            scored 7/7  1.93s
FATURA-T07-I197    type=invoice            scored 8/8  2.01s
FATURA-T07-I198    type=invoice            scored 7/7  1.92s
FATURA-T07-I199    type=invoice            scored 7/7  1.98s
FATURA-T08-I175    type=invoice            scored 7/7  2.65s
FATURA-T08-I176    type=invoice            scored 8/8  2.52s
FATURA-T08-I177    type=invoice            scored 7/7  2.85s
FATURA-T08-I178    type=invoice            scored 7/7  2.81s
FATURA-T08-I179    type=invoice            scored 7/7  2.60s
FATURA-T08-I180    type=invoice            scored 7/7  2.81s
FATURA-T08-I181    type=invoice            scored 7/7  2.55s
FATURA-T08-I182    type=invoice            scored 8/8  2.42s
FATURA-T08-I183    type=invoice            scored 7/7  2.82s
FATURA-T08-I184    type=invoice            scored 8/8  2.29s
FATURA-T08-I185    type=invoice            scored 8/8  2.38s
FATURA-T08-I186    type=invoice            scored 7/7  2.83s
FATURA-T08-I187    type=invoice            scored 7/7  2.35s
FATURA-T08-I188    type=invoice            scored 7/7  2.66s
FATURA-T08-I189    type=invoice            scored 7/7  2.61s
FATURA-T08-I190    type=invoice            scored 7/7  2.55s
FATURA-T08-I191    type=invoice            scored 7/7  2.24s
FATURA-T08-I192    type=invoice            scored 7/7  2.61s
FATURA-T08-I193    type=invoice            scored 7/7  2.58s
FATURA-T08-I194    type=invoice            scored 8/8  2.65s
FATURA-T08-I195    type=invoice            scored 7/7  2.58s
FATURA-T08-I196    type=invoice            scored 7/7  2.64s
FATURA-T08-I197    type=invoice            scored 6/7  2.61s
FATURA-T08-I198    type=invoice            scored 7/7  2.45s
FATURA-T08-I199    type=invoice            scored 7/7  2.52s
FATURA-T09-I175    type=invoice            scored 3/5  1.92s
FATURA-T09-I176    type=invoice            scored 5/6  2.10s
FATURA-T09-I177    type=invoice            scored 5/6  1.87s
FATURA-T09-I178    type=invoice            scored 5/6  1.73s
FATURA-T09-I179    type=invoice            scored 4/5  1.87s
FATURA-T09-I180    type=invoice            scored 5/6  2.10s
FATURA-T09-I181    type=invoice            scored 5/6  2.13s
FATURA-T09-I182    type=invoice            scored 5/6  1.90s
FATURA-T09-I183    type=invoice            scored 4/5  1.98s
FATURA-T09-I184    type=invoice            scored 5/6  2.01s
FATURA-T09-I185    type=invoice            scored 5/6  2.08s
FATURA-T09-I186    type=invoice            scored 4/5  1.97s
FATURA-T09-I187    type=invoice            scored 5/6  2.08s
FATURA-T09-I188    type=invoice            scored 4/5  2.10s
FATURA-T09-I189    type=invoice            scored 5/6  2.06s
FATURA-T09-I190    type=invoice            scored 5/6  1.88s
FATURA-T09-I191    type=invoice            scored 4/5  1.75s
FATURA-T09-I192    type=invoice            scored 5/6  1.97s
FATURA-T09-I193    type=invoice            scored 4/5  1.96s
FATURA-T09-I194    type=invoice            scored 5/6  1.88s
FATURA-T09-I195    type=invoice            scored 5/6  2.05s
FATURA-T09-I196    type=invoice            scored 5/6  1.90s
FATURA-T09-I197    type=invoice            scored 5/6  1.87s
FATURA-T09-I198    type=invoice            scored 4/5  1.90s
FATURA-T09-I199    type=invoice            scored 4/5  1.94s
FATURA-T10-I175    type=invoice            scored 5/6  2.46s
FATURA-T10-I176    type=invoice            scored 5/6  2.63s
FATURA-T10-I177    type=invoice            scored 5/6  2.49s
FATURA-T10-I178    type=invoice            scored 5/6  2.11s
FATURA-T10-I179    type=invoice            scored 5/6  2.30s
FATURA-T10-I180    type=invoice            scored 5/6  2.20s
FATURA-T10-I181    type=invoice            scored 5/6  2.17s
FATURA-T10-I182    type=invoice            scored 5/6  2.54s
FATURA-T10-I183    type=invoice            scored 5/6  2.19s
FATURA-T10-I184    type=invoice            scored 5/6  2.27s
FATURA-T10-I185    type=invoice            scored 5/6  2.37s
FATURA-T10-I186    type=invoice            scored 5/6  2.13s
FATURA-T10-I187    type=invoice            scored 5/6  2.62s
FATURA-T10-I188    type=invoice            scored 5/6  2.51s
FATURA-T10-I189    type=invoice            scored 5/6  2.46s
FATURA-T10-I190    type=invoice            scored 5/6  2.28s
FATURA-T10-I191    type=invoice            scored 5/6  2.36s
FATURA-T10-I192    type=invoice            scored 5/6  2.41s
FATURA-T10-I193    type=invoice            scored 5/6  2.39s
FATURA-T10-I194    type=invoice            scored 5/6  2.22s
FATURA-T10-I195    type=invoice            scored 5/6  2.46s
FATURA-T10-I196    type=invoice            scored 5/6  2.42s
FATURA-T10-I197    type=invoice            scored 5/6  2.30s
FATURA-T10-I198    type=invoice            scored 5/6  2.20s
FATURA-T10-I199    type=invoice            scored 5/6  2.19s
FATURA-T11-I175    type=invoice            scored 3/5  2.30s
FATURA-T11-I176    type=invoice            scored 3/5  2.13s
FATURA-T11-I177    type=invoice            scored 3/5  1.95s
FATURA-T11-I178    type=invoice            scored 3/5  2.10s
FATURA-T11-I179    type=invoice            scored 3/5  1.93s
FATURA-T11-I180    type=invoice            scored 3/5  2.41s
FATURA-T11-I181    type=invoice            scored 3/5  1.84s
FATURA-T11-I182    type=invoice            scored 3/5  2.04s
FATURA-T11-I183    type=invoice            scored 3/5  2.15s
FATURA-T11-I184    type=invoice            scored 3/5  2.05s
FATURA-T11-I185    type=invoice            scored 3/5  2.22s
FATURA-T11-I186    type=invoice            scored 3/5  2.00s
FATURA-T11-I187    type=invoice            scored 3/5  1.85s
FATURA-T11-I188    type=invoice            scored 3/5  2.11s
FATURA-T11-I189    type=invoice            scored 3/5  2.06s
FATURA-T11-I190    type=invoice            scored 3/5  1.98s
FATURA-T11-I191    type=invoice            scored 3/5  1.94s
FATURA-T11-I192    type=invoice            scored 3/5  2.16s
FATURA-T11-I193    type=invoice            scored 3/5  1.84s
FATURA-T11-I194    type=invoice            scored 3/5  2.11s
FATURA-T11-I195    type=invoice            scored 3/5  1.79s
FATURA-T11-I196    type=invoice            scored 3/5  1.99s
FATURA-T11-I197    type=invoice            scored 3/5  1.87s
FATURA-T11-I198    type=invoice            scored 3/5  1.78s
FATURA-T11-I199    type=invoice            scored 3/5  2.07s
FATURA-T12-I175    type=invoice            scored 6/7  2.87s
FATURA-T12-I176    type=invoice            scored 7/8  2.43s
FATURA-T12-I177    type=invoice            scored 6/7  2.53s
FATURA-T12-I178    type=invoice            scored 6/7  2.50s
FATURA-T12-I179    type=invoice            scored 7/8  3.05s
FATURA-T12-I180    type=invoice            scored 7/8  2.50s
FATURA-T12-I181    type=invoice            scored 7/8  2.66s
FATURA-T12-I182    type=invoice            scored 7/8  2.63s
FATURA-T12-I183    type=invoice            scored 7/8  2.31s
FATURA-T12-I184    type=invoice            scored 7/8  2.85s
FATURA-T12-I185    type=invoice            scored 6/7  2.48s
FATURA-T12-I186    type=invoice            scored 7/8  2.90s
FATURA-T12-I187    type=invoice            scored 7/8  2.32s
FATURA-T12-I188    type=invoice            scored 7/8  2.29s
FATURA-T12-I189    type=invoice            scored 7/8  2.75s
FATURA-T12-I190    type=invoice            scored 6/7  2.48s
FATURA-T12-I191    type=invoice            scored 7/8  2.61s
FATURA-T12-I192    type=invoice            scored 7/8  2.36s
FATURA-T12-I193    type=invoice            scored 7/8  2.38s
FATURA-T12-I194    type=invoice            scored 7/8  2.49s
FATURA-T12-I195    type=invoice            scored 7/8  2.37s
FATURA-T12-I196    type=invoice            scored 7/8  2.60s
FATURA-T12-I197    type=invoice            scored 6/7  2.72s
FATURA-T12-I198    type=invoice            scored 7/8  2.48s
FATURA-T12-I199    type=invoice            scored 6/7  2.61s
FATURA-T13-I175    type=invoice            scored 3/4  2.13s
FATURA-T13-I176    type=invoice            scored 3/4  2.00s
FATURA-T13-I177    type=invoice            scored 3/4  2.34s
FATURA-T13-I178    type=invoice            scored 3/4  2.59s
FATURA-T13-I179    type=invoice            scored 3/4  2.52s
FATURA-T13-I180    type=invoice            scored 3/4  2.21s
FATURA-T13-I181    type=invoice            scored 3/4  2.61s
FATURA-T13-I182    type=invoice            scored 3/4  2.33s
FATURA-T13-I183    type=invoice            scored 3/4  2.58s
FATURA-T13-I184    type=invoice            scored 3/4  2.30s
FATURA-T13-I185    type=invoice            scored 3/4  2.52s
FATURA-T13-I186    type=invoice            scored 3/4  2.30s
FATURA-T13-I187    type=invoice            scored 3/4  2.64s
FATURA-T13-I188    type=invoice            scored 3/4  2.48s
FATURA-T13-I189    type=invoice            scored 3/4  2.41s
FATURA-T13-I190    type=invoice            scored 3/4  2.02s
FATURA-T13-I191    type=invoice            scored 3/4  2.39s
FATURA-T13-I192    type=invoice            scored 3/4  2.06s
FATURA-T13-I193    type=invoice            scored 3/4  2.17s
FATURA-T13-I194    type=invoice            scored 3/4  2.49s
FATURA-T13-I195    type=invoice            scored 3/4  2.04s
FATURA-T13-I196    type=invoice            scored 3/4  1.93s
FATURA-T13-I197    type=invoice            scored 3/4  2.69s
FATURA-T13-I198    type=invoice            scored 3/4  2.40s
FATURA-T13-I199    type=invoice            scored 3/4  2.32s
FATURA-T14-I175    type=invoice            scored 6/6  2.27s
FATURA-T14-I176    type=invoice            scored 6/6  2.33s
FATURA-T14-I177    type=invoice            scored 6/6  2.10s
FATURA-T14-I178    type=invoice            scored 6/6  2.37s
FATURA-T14-I179    type=invoice            scored 6/6  2.26s
FATURA-T14-I180    type=invoice            scored 6/6  2.19s
FATURA-T14-I181    type=invoice            scored 6/6  1.98s
FATURA-T14-I182    type=invoice            scored 6/6  2.35s
FATURA-T14-I183    type=invoice            scored 6/6  1.97s
FATURA-T14-I184    type=invoice            scored 6/6  2.02s
FATURA-T14-I185    type=invoice            scored 6/6  2.05s
FATURA-T14-I186    type=invoice            scored 6/6  2.42s
FATURA-T14-I187    type=invoice            scored 6/6  2.10s
FATURA-T14-I188    type=invoice            scored 6/6  2.21s
FATURA-T14-I189    type=invoice            scored 6/6  2.41s
FATURA-T14-I190    type=invoice            scored 6/6  2.00s
FATURA-T14-I191    type=invoice            scored 6/6  2.35s
FATURA-T14-I192    type=invoice            scored 6/6  1.99s
FATURA-T14-I193    type=invoice            scored 6/6  2.07s
FATURA-T14-I194    type=invoice            scored 6/6  2.01s
FATURA-T14-I195    type=invoice            scored 6/6  2.07s
FATURA-T14-I196    type=invoice            scored 6/6  2.21s
FATURA-T14-I197    type=invoice            scored 6/6  2.21s
FATURA-T14-I198    type=invoice            scored 6/6  2.29s
FATURA-T14-I199    type=invoice            scored 6/6  2.10s
FATURA-T15-I175    type=invoice            scored 5/5  2.13s
FATURA-T15-I176    type=invoice            scored 5/5  1.90s
FATURA-T15-I177    type=invoice            scored 5/5  1.95s
FATURA-T15-I178    type=invoice            scored 4/4  1.92s
FATURA-T15-I179    type=invoice            scored 4/4  1.81s
FATURA-T15-I180    type=invoice            scored 4/4  1.84s
FATURA-T15-I181    type=invoice            scored 5/5  1.83s
FATURA-T15-I182    type=invoice            scored 4/4  1.93s
FATURA-T15-I183    type=invoice            scored 5/5  2.15s
FATURA-T15-I184    type=invoice            scored 5/5  1.83s
FATURA-T15-I185    type=invoice            scored 5/5  2.09s
FATURA-T15-I186    type=invoice            scored 5/5  1.86s
FATURA-T15-I187    type=invoice            scored 5/5  2.03s
FATURA-T15-I188    type=invoice            scored 5/5  2.07s
FATURA-T15-I189    type=invoice            scored 4/4  1.99s
FATURA-T15-I190    type=invoice            scored 5/5  1.86s
FATURA-T15-I191    type=invoice            scored 5/5  2.09s
FATURA-T15-I192    type=invoice            scored 4/4  1.84s
FATURA-T15-I193    type=invoice            scored 4/4  2.09s
FATURA-T15-I194    type=invoice            scored 4/4  1.95s
FATURA-T15-I195    type=invoice            scored 4/4  2.03s
FATURA-T15-I196    type=invoice            scored 5/5  2.03s
FATURA-T15-I197    type=invoice            scored 5/5  2.01s
FATURA-T15-I198    type=invoice            scored 4/4  2.05s
FATURA-T15-I199    type=invoice            scored 5/5  2.03s
FATURA-T16-I175    type=invoice            scored 6/6  1.92s
FATURA-T16-I176    type=invoice            scored 6/6  2.03s
FATURA-T16-I177    type=invoice            scored 6/6  1.85s
FATURA-T16-I178    type=invoice            scored 6/6  2.02s
FATURA-T16-I179    type=invoice            scored 6/6  1.99s
FATURA-T16-I180    type=invoice            scored 6/6  1.79s
FATURA-T16-I181    type=invoice            scored 6/6  1.87s
FATURA-T16-I182    type=invoice            scored 5/5  2.05s
FATURA-T16-I183    type=invoice            scored 6/6  1.98s
FATURA-T16-I184    type=invoice            scored 6/6  2.07s
FATURA-T16-I185    type=invoice            scored 6/6  1.98s
FATURA-T16-I186    type=invoice            scored 6/6  1.90s
FATURA-T16-I187    type=invoice            scored 6/6  1.95s
FATURA-T16-I188    type=invoice            scored 6/6  1.97s
FATURA-T16-I189    type=invoice            scored 6/6  2.04s
FATURA-T16-I190    type=invoice            scored 6/6  2.11s
FATURA-T16-I191    type=invoice            scored 6/6  2.00s
FATURA-T16-I192    type=invoice            scored 6/6  2.04s
FATURA-T16-I193    type=invoice            scored 6/6  2.01s
FATURA-T16-I194    type=invoice            scored 6/6  1.91s
FATURA-T16-I195    type=invoice            scored 6/6  2.12s
FATURA-T16-I196    type=invoice            scored 6/6  2.02s
FATURA-T16-I197    type=invoice            scored 6/6  2.05s
FATURA-T16-I198    type=invoice            scored 6/6  1.90s
FATURA-T16-I199    type=invoice            scored 6/6  1.97s
FATURA-T17-I175    type=invoice            scored 7/7  1.97s
FATURA-T17-I176    type=invoice            scored 7/7  2.32s
FATURA-T17-I177    type=invoice            scored 6/7  2.06s
FATURA-T17-I178    type=invoice            scored 7/7  2.11s
FATURA-T17-I179    type=invoice            scored 7/7  2.01s
FATURA-T17-I180    type=invoice            scored 6/7  2.11s
FATURA-T17-I181    type=invoice            scored 7/7  2.10s
FATURA-T17-I182    type=invoice            scored 7/7  2.11s
FATURA-T17-I183    type=invoice            scored 7/7  2.05s
FATURA-T17-I184    type=invoice            scored 6/7  1.94s
FATURA-T17-I185    type=invoice            scored 7/7  2.03s
FATURA-T17-I186    type=invoice            scored 7/7  2.18s
FATURA-T17-I187    type=invoice            scored 7/7  2.07s
FATURA-T17-I188    type=invoice            scored 7/7  2.22s
FATURA-T17-I189    type=invoice            scored 7/7  2.07s
FATURA-T17-I190    type=invoice            scored 7/7  2.18s
FATURA-T17-I191    type=invoice            scored 7/7  1.99s
FATURA-T17-I192    type=invoice            scored 7/7  2.14s
FATURA-T17-I193    type=invoice            scored 7/7  2.02s
FATURA-T17-I194    type=invoice            scored 7/7  2.08s
FATURA-T17-I195    type=invoice            scored 7/7  2.02s
FATURA-T17-I196    type=invoice            scored 7/7  1.96s
FATURA-T17-I197    type=invoice            scored 7/7  2.11s
FATURA-T17-I198    type=invoice            scored 7/7  2.06s
FATURA-T17-I199    type=invoice            scored 7/7  1.97s
FATURA-T18-I175    type=invoice            scored 6/7  1.97s
FATURA-T18-I176    type=invoice            scored 6/7  2.05s
FATURA-T18-I177    type=invoice            scored 6/7  2.08s
FATURA-T18-I178    type=invoice            scored 6/7  2.08s
FATURA-T18-I179    type=invoice            scored 5/6  2.10s
FATURA-T18-I180    type=invoice            scored 5/6  2.06s
FATURA-T18-I181    type=invoice            scored 6/7  2.03s
FATURA-T18-I182    type=invoice            scored 5/6  1.93s
FATURA-T18-I183    type=invoice            scored 5/6  2.01s
FATURA-T18-I184    type=invoice            scored 5/6  1.89s
FATURA-T18-I185    type=invoice            scored 5/6  1.95s
FATURA-T18-I186    type=invoice            scored 6/7  2.03s
FATURA-T18-I187    type=invoice            scored 6/7  1.95s
FATURA-T18-I188    type=invoice            scored 5/6  1.83s
FATURA-T18-I189    type=invoice            scored 6/7  1.88s
FATURA-T18-I190    type=invoice            scored 6/7  2.02s
FATURA-T18-I191    type=invoice            scored 5/6  2.07s
FATURA-T18-I192    type=invoice            scored 6/7  1.92s
FATURA-T18-I193    type=invoice            scored 6/7  1.98s
FATURA-T18-I194    type=invoice            scored 6/7  2.14s
FATURA-T18-I195    type=invoice            scored 6/7  1.99s
FATURA-T18-I196    type=invoice            scored 5/6  1.88s
FATURA-T18-I197    type=invoice            scored 6/7  2.08s
FATURA-T18-I198    type=invoice            scored 6/7  2.04s
FATURA-T18-I199    type=invoice            scored 5/6  2.02s
FATURA-T19-I175    type=invoice            scored 5/5  1.75s
FATURA-T19-I176    type=invoice            scored 5/5  1.70s
FATURA-T19-I177    type=invoice            scored 5/5  2.04s
FATURA-T19-I178    type=invoice            scored 5/5  1.97s
FATURA-T19-I179    type=invoice            scored 5/5  1.93s
FATURA-T19-I180    type=invoice            scored 5/5  2.00s
FATURA-T19-I181    type=invoice            scored 5/5  1.70s
FATURA-T19-I182    type=invoice            scored 5/5  1.92s
FATURA-T19-I183    type=invoice            scored 5/5  1.73s
FATURA-T19-I184    type=invoice            scored 5/5  1.81s
FATURA-T19-I185    type=invoice            scored 5/5  1.87s
FATURA-T19-I186    type=invoice            scored 5/5  2.01s
FATURA-T19-I187    type=invoice            scored 5/5  2.03s
FATURA-T19-I188    type=invoice            scored 5/5  1.81s
FATURA-T19-I189    type=invoice            scored 5/5  1.71s
FATURA-T19-I190    type=invoice            scored 5/5  1.79s
FATURA-T19-I191    type=invoice            scored 5/5  2.03s
FATURA-T19-I192    type=invoice            scored 5/5  1.85s
FATURA-T19-I193    type=invoice            scored 5/5  2.05s
FATURA-T19-I194    type=invoice            scored 5/5  2.06s
FATURA-T19-I195    type=invoice            scored 5/5  1.99s
FATURA-T19-I196    type=invoice            scored 5/5  1.71s
FATURA-T19-I197    type=invoice            scored 5/5  2.14s
FATURA-T19-I198    type=invoice            scored 5/5  2.04s
FATURA-T19-I199    type=invoice            scored 5/5  1.93s
FATURA-T20-I175    type=invoice            scored 5/5  1.91s
FATURA-T20-I176    type=invoice            scored 4/4  1.96s
FATURA-T20-I177    type=invoice            scored 4/4  1.72s
FATURA-T20-I178    type=invoice            scored 4/4  1.81s
FATURA-T20-I179    type=invoice            scored 4/4  1.72s
FATURA-T20-I180    type=invoice            scored 4/4  1.65s
FATURA-T20-I181    type=invoice            scored 5/5  1.70s
FATURA-T20-I182    type=invoice            scored 5/5  1.85s
FATURA-T20-I183    type=invoice            scored 5/5  1.67s
FATURA-T20-I184    type=invoice            scored 4/4  1.65s
FATURA-T20-I185    type=invoice            scored 5/5  1.83s
FATURA-T20-I186    type=invoice            scored 5/5  1.65s
FATURA-T20-I187    type=invoice            scored 5/5  1.74s
FATURA-T20-I188    type=invoice            scored 5/5  1.84s
FATURA-T20-I189    type=invoice            scored 5/5  1.94s
FATURA-T20-I190    type=invoice            scored 5/5  1.62s
FATURA-T20-I191    type=invoice            scored 4/4  1.84s
FATURA-T20-I192    type=invoice            scored 5/5  1.97s
FATURA-T20-I193    type=invoice            scored 5/5  1.76s
FATURA-T20-I194    type=invoice            scored 5/5  1.59s
FATURA-T20-I195    type=invoice            scored 4/4  1.83s
FATURA-T20-I196    type=invoice            scored 5/5  1.87s
FATURA-T20-I197    type=invoice            scored 5/5  1.99s
FATURA-T20-I198    type=invoice            scored 5/5  1.68s
FATURA-T20-I199    type=invoice            scored 4/4  2.04s
FATURA-T21-I175    type=invoice            scored 6/7  2.22s
FATURA-T21-I176    type=invoice            scored 5/6  2.32s
FATURA-T21-I177    type=invoice            scored 6/7  2.30s
FATURA-T21-I178    type=invoice            scored 5/6  2.16s
FATURA-T21-I179    type=invoice            scored 5/6  2.00s
FATURA-T21-I180    type=invoice            scored 5/6  2.18s
FATURA-T21-I181    type=invoice            scored 5/6  2.14s
FATURA-T21-I182    type=invoice            scored 5/6  1.92s
FATURA-T21-I183    type=invoice            scored 5/6  2.03s
FATURA-T21-I184    type=invoice            scored 5/6  1.91s
FATURA-T21-I185    type=invoice            scored 5/6  2.03s
FATURA-T21-I186    type=invoice            scored 6/7  1.91s
FATURA-T21-I187    type=invoice            scored 5/6  1.91s
FATURA-T21-I188    type=invoice            scored 5/6  2.10s
FATURA-T21-I189    type=invoice            scored 6/7  2.01s
FATURA-T21-I190    type=invoice            scored 5/6  1.96s
FATURA-T21-I191    type=invoice            scored 5/6  1.98s
FATURA-T21-I192    type=invoice            scored 5/6  2.03s
FATURA-T21-I193    type=invoice            scored 5/6  2.13s
FATURA-T21-I194    type=invoice            scored 5/6  2.09s
FATURA-T21-I195    type=invoice            scored 5/6  2.03s
FATURA-T21-I196    type=invoice            scored 5/6  2.06s
FATURA-T21-I197    type=invoice            scored 5/6  2.22s
FATURA-T21-I198    type=invoice            scored 5/6  2.11s
FATURA-T21-I199    type=invoice            scored 5/6  2.07s
FATURA-T22-I175    type=invoice            scored 5/5  1.77s
FATURA-T22-I176    type=invoice            scored 5/5  1.78s
FATURA-T22-I177    type=invoice            scored 5/5  1.94s
FATURA-T22-I178    type=invoice            scored 5/5  1.86s
FATURA-T22-I179    type=invoice            scored 5/5  1.86s
FATURA-T22-I180    type=invoice            scored 5/5  1.94s
FATURA-T22-I181    type=invoice            scored 5/5  1.96s
FATURA-T22-I182    type=invoice            scored 5/5  1.66s
FATURA-T22-I183    type=invoice            scored 5/5  1.72s
FATURA-T22-I184    type=invoice            scored 5/5  2.17s
FATURA-T22-I185    type=invoice            scored 5/5  1.99s
FATURA-T22-I186    type=invoice            scored 5/5  1.82s
FATURA-T22-I187    type=invoice            scored 5/5  1.87s
FATURA-T22-I188    type=invoice            scored 5/5  1.84s
FATURA-T22-I189    type=invoice            scored 5/5  1.89s
FATURA-T22-I190    type=invoice            scored 5/5  1.77s
FATURA-T22-I191    type=invoice            scored 5/5  2.04s
FATURA-T22-I192    type=invoice            scored 5/5  1.81s
FATURA-T22-I193    type=invoice            scored 5/5  1.82s
FATURA-T22-I194    type=invoice            scored 5/5  1.73s
FATURA-T22-I195    type=invoice            scored 5/5  1.79s
FATURA-T22-I196    type=invoice            scored 5/5  1.91s
FATURA-T22-I197    type=invoice            scored 5/5  1.70s
FATURA-T22-I198    type=invoice            scored 5/5  1.91s
FATURA-T22-I199    type=invoice            scored 5/5  2.02s
FATURA-T23-I175    type=invoice            scored 5/6  1.81s
FATURA-T23-I176    type=invoice            scored 5/6  1.92s
FATURA-T23-I177    type=invoice            scored 4/5  1.92s
FATURA-T23-I178    type=invoice            scored 4/5  2.01s
FATURA-T23-I179    type=invoice            scored 4/5  2.15s
FATURA-T23-I180    type=invoice            scored 4/5  2.00s
FATURA-T23-I181    type=invoice            scored 4/5  1.88s
FATURA-T23-I182    type=invoice            scored 5/6  2.16s
FATURA-T23-I183    type=invoice            scored 5/6  1.67s
FATURA-T23-I184    type=invoice            scored 5/6  2.19s
FATURA-T23-I185    type=invoice            scored 5/6  1.83s
FATURA-T23-I186    type=invoice            scored 4/5  1.92s
FATURA-T23-I187    type=invoice            scored 5/6  1.83s
FATURA-T23-I188    type=invoice            scored 5/6  2.22s
FATURA-T23-I189    type=invoice            scored 4/5  2.06s
FATURA-T23-I190    type=invoice            scored 5/6  1.84s
FATURA-T23-I191    type=invoice            scored 5/6  1.83s
FATURA-T23-I192    type=invoice            scored 5/6  1.90s
FATURA-T23-I193    type=invoice            scored 5/6  2.08s
FATURA-T23-I194    type=invoice            scored 5/6  1.98s
FATURA-T23-I195    type=invoice            scored 5/6  2.13s
FATURA-T23-I196    type=invoice            scored 5/6  1.86s
FATURA-T23-I197    type=invoice            scored 4/5  1.96s
FATURA-T23-I198    type=invoice            scored 5/6  1.94s
FATURA-T23-I199    type=invoice            scored 5/6  1.84s
FATURA-T24-I175    type=invoice            scored 4/5  2.25s
FATURA-T24-I176    type=invoice            scored 4/5  2.21s
FATURA-T24-I177    type=invoice            scored 4/5  1.85s
FATURA-T24-I178    type=invoice            scored 4/5  2.22s
FATURA-T24-I179    type=invoice            scored 4/5  2.20s
FATURA-T24-I180    type=invoice            scored 4/5  2.48s
FATURA-T24-I181    type=invoice            scored 4/5  2.31s
FATURA-T24-I182    type=invoice            scored 4/5  2.07s
FATURA-T24-I183    type=invoice            scored 4/5  1.79s
FATURA-T24-I184    type=invoice            scored 4/5  2.25s
FATURA-T24-I185    type=invoice            scored 4/5  2.36s
FATURA-T24-I186    type=invoice            scored 4/5  2.26s
FATURA-T24-I187    type=invoice            scored 4/5  1.90s
FATURA-T24-I188    type=invoice            scored 4/5  2.24s
FATURA-T24-I189    type=invoice            scored 4/5  1.84s
FATURA-T24-I190    type=invoice            scored 4/5  1.89s
FATURA-T24-I191    type=invoice            scored 4/5  2.12s
FATURA-T24-I192    type=invoice            scored 4/5  2.01s
FATURA-T24-I193    type=invoice            scored 4/5  1.71s
FATURA-T24-I194    type=invoice            scored 4/5  2.01s
FATURA-T24-I195    type=invoice            scored 4/5  2.23s
FATURA-T24-I196    type=invoice            scored 4/5  1.95s
FATURA-T24-I197    type=invoice            scored 4/5  2.02s
FATURA-T24-I198    type=invoice            scored 4/5  2.38s
FATURA-T24-I199    type=invoice            scored 4/5  2.25s
FATURA-T25-I175    type=invoice            scored 6/7  2.03s
FATURA-T25-I176    type=invoice            scored 6/7  2.16s
FATURA-T25-I177    type=invoice            scored 6/7  2.13s
FATURA-T25-I178    type=invoice            scored 6/7  2.14s
FATURA-T25-I179    type=invoice            scored 6/7  2.13s
FATURA-T25-I180    type=invoice            scored 6/7  2.04s
FATURA-T25-I181    type=invoice            scored 6/7  2.03s
FATURA-T25-I182    type=invoice            scored 6/7  2.00s
FATURA-T25-I183    type=invoice            scored 6/7  2.16s
FATURA-T25-I184    type=invoice            scored 6/7  2.05s
FATURA-T25-I185    type=invoice            scored 6/7  2.15s
FATURA-T25-I186    type=invoice            scored 6/7  2.06s
FATURA-T25-I187    type=invoice            scored 6/7  2.25s
FATURA-T25-I188    type=invoice            scored 6/7  2.09s
FATURA-T25-I189    type=invoice            scored 6/7  2.18s
FATURA-T25-I190    type=invoice            scored 6/7  2.11s
FATURA-T25-I191    type=invoice            scored 6/7  2.14s
FATURA-T25-I192    type=invoice            scored 6/7  1.97s
FATURA-T25-I193    type=invoice            scored 6/7  2.07s
FATURA-T25-I194    type=invoice            scored 6/7  2.13s
FATURA-T25-I195    type=invoice            scored 6/7  1.82s
FATURA-T25-I196    type=invoice            scored 6/7  1.87s
FATURA-T25-I197    type=unknown            scored 0/7  1.75s
FATURA-T25-I198    type=invoice            scored 6/7  1.76s
FATURA-T25-I199    type=invoice            scored 6/7  2.00s
FATURA-T26-I175    type=invoice            scored 4/4  1.91s
FATURA-T26-I176    type=invoice            scored 4/4  2.08s
FATURA-T26-I177    type=invoice            scored 4/4  1.83s
FATURA-T26-I178    type=invoice            scored 4/4  1.88s
FATURA-T26-I179    type=invoice            scored 4/4  2.05s
FATURA-T26-I180    type=invoice            scored 4/4  1.88s
FATURA-T26-I181    type=invoice            scored 4/4  1.74s
FATURA-T26-I182    type=invoice            scored 4/4  2.11s
FATURA-T26-I183    type=invoice            scored 4/4  2.23s
FATURA-T26-I184    type=invoice            scored 4/4  2.14s
FATURA-T26-I185    type=invoice            scored 4/4  2.06s
FATURA-T26-I186    type=invoice            scored 4/4  2.26s
FATURA-T26-I187    type=invoice            scored 4/4  2.22s
FATURA-T26-I188    type=invoice            scored 4/4  2.21s
FATURA-T26-I189    type=invoice            scored 3/4  2.11s
FATURA-T26-I190    type=invoice            scored 4/4  2.22s
FATURA-T26-I191    type=invoice            scored 4/4  1.96s
FATURA-T26-I192    type=invoice            scored 4/4  2.34s
FATURA-T26-I193    type=invoice            scored 4/4  2.19s
FATURA-T26-I194    type=invoice            scored 3/4  2.17s
FATURA-T26-I195    type=invoice            scored 4/4  1.72s
FATURA-T26-I196    type=invoice            scored 4/4  2.06s
FATURA-T26-I197    type=invoice            scored 4/4  1.76s
FATURA-T26-I198    type=invoice            scored 4/4  2.14s
FATURA-T26-I199    type=invoice            scored 4/4  1.82s
FATURA-T27-I175    type=invoice            scored 3/3  2.06s
FATURA-T27-I176    type=invoice            scored 3/3  2.32s
FATURA-T27-I177    type=invoice            scored 3/3  1.98s
FATURA-T27-I178    type=invoice            scored 3/3  2.05s
FATURA-T27-I179    type=invoice            scored 3/3  2.07s
FATURA-T27-I180    type=invoice            scored 3/3  2.19s
FATURA-T27-I181    type=invoice            scored 3/3  1.90s
FATURA-T27-I182    type=invoice            scored 3/3  2.19s
FATURA-T27-I183    type=invoice            scored 3/3  2.11s
FATURA-T27-I184    type=invoice            scored 3/3  2.00s
FATURA-T27-I185    type=invoice            scored 3/3  1.84s
FATURA-T27-I186    type=invoice            scored 3/3  1.96s
FATURA-T27-I187    type=invoice            scored 3/3  2.03s
FATURA-T27-I188    type=invoice            scored 3/3  2.17s
FATURA-T27-I189    type=invoice            scored 3/3  1.80s
FATURA-T27-I190    type=invoice            scored 3/3  1.97s
FATURA-T27-I191    type=invoice            scored 3/3  2.20s
FATURA-T27-I192    type=invoice            scored 3/3  2.05s
FATURA-T27-I193    type=invoice            scored 3/3  1.83s
FATURA-T27-I194    type=invoice            scored 3/3  1.89s
FATURA-T27-I195    type=invoice            scored 3/3  1.88s
FATURA-T27-I196    type=invoice            scored 3/3  2.25s
FATURA-T27-I197    type=invoice            scored 3/3  2.19s
FATURA-T27-I198    type=invoice            scored 3/3  1.99s
FATURA-T27-I199    type=invoice            scored 3/3  2.20s
FATURA-T28-I175    type=invoice            scored 5/5  2.02s
FATURA-T28-I176    type=invoice            scored 5/5  2.24s
FATURA-T28-I177    type=invoice            scored 5/5  2.04s
FATURA-T28-I178    type=invoice            scored 5/5  2.04s
FATURA-T28-I179    type=invoice            scored 5/5  2.12s
FATURA-T28-I180    type=invoice            scored 5/5  2.19s
FATURA-T28-I181    type=invoice            scored 5/5  1.88s
FATURA-T28-I182    type=invoice            scored 5/5  1.80s
FATURA-T28-I183    type=invoice            scored 5/5  2.03s
FATURA-T28-I184    type=invoice            scored 5/5  1.80s
FATURA-T28-I185    type=invoice            scored 5/5  2.02s
FATURA-T28-I186    type=invoice            scored 5/5  1.97s
FATURA-T28-I187    type=invoice            scored 5/5  2.04s
FATURA-T28-I188    type=invoice            scored 5/5  2.08s
FATURA-T28-I189    type=invoice            scored 5/5  1.86s
FATURA-T28-I190    type=invoice            scored 5/5  1.98s
FATURA-T28-I191    type=invoice            scored 5/5  1.81s
FATURA-T28-I192    type=invoice            scored 5/5  1.97s
FATURA-T28-I193    type=invoice            scored 5/5  2.10s
FATURA-T28-I194    type=invoice            scored 5/5  2.04s
FATURA-T28-I195    type=invoice            scored 5/5  1.87s
FATURA-T28-I196    type=invoice            scored 5/5  1.88s
FATURA-T28-I197    type=invoice            scored 5/5  2.03s
FATURA-T28-I198    type=invoice            scored 5/5  1.86s
FATURA-T28-I199    type=invoice            scored 5/5  1.84s
FATURA-T29-I175    type=invoice            scored 4/5  2.53s
FATURA-T29-I176    type=invoice            scored 6/6  2.35s
FATURA-T29-I177    type=invoice            scored 6/6  2.48s
FATURA-T29-I178    type=invoice            scored 6/6  2.41s
FATURA-T29-I179    type=invoice            scored 6/6  2.28s
FATURA-T29-I180    type=invoice            scored 5/5  2.22s
FATURA-T29-I181    type=invoice            scored 6/6  2.33s
FATURA-T29-I182    type=invoice            scored 6/6  2.44s
FATURA-T29-I183    type=invoice            scored 5/5  2.45s
FATURA-T29-I184    type=invoice            scored 6/6  2.11s
FATURA-T29-I185    type=invoice            scored 5/5  2.29s
FATURA-T29-I186    type=invoice            scored 6/6  2.52s
FATURA-T29-I187    type=invoice            scored 6/6  2.41s
FATURA-T29-I188    type=invoice            scored 5/5  2.31s
FATURA-T29-I189    type=invoice            scored 6/6  2.53s
FATURA-T29-I190    type=invoice            scored 6/6  2.18s
FATURA-T29-I191    type=invoice            scored 6/6  2.31s
FATURA-T29-I192    type=invoice            scored 5/5  2.21s
FATURA-T29-I193    type=invoice            scored 5/5  2.62s
FATURA-T29-I194    type=invoice            scored 4/5  2.19s
FATURA-T29-I195    type=invoice            scored 5/5  2.34s
FATURA-T29-I196    type=invoice            scored 6/6  2.82s
FATURA-T29-I197    type=invoice            scored 5/5  3.14s
FATURA-T29-I198    type=invoice            scored 6/6  2.90s
FATURA-T29-I199    type=invoice            scored 5/5  2.30s
FATURA-T30-I175    type=invoice            scored 4/4  2.36s
FATURA-T30-I176    type=invoice            scored 4/4  1.93s
FATURA-T30-I177    type=invoice            scored 4/4  1.51s
FATURA-T30-I178    type=invoice            scored 4/4  1.69s
FATURA-T30-I179    type=invoice            scored 4/4  2.05s
FATURA-T30-I180    type=invoice            scored 4/4  2.55s
FATURA-T30-I181    type=invoice            scored 4/4  1.85s
FATURA-T30-I182    type=invoice            scored 4/4  2.16s
FATURA-T30-I183    type=invoice            scored 4/4  2.23s
FATURA-T30-I184    type=invoice            scored 3/3  2.17s
FATURA-T30-I185    type=invoice            scored 3/3  2.24s
FATURA-T30-I186    type=invoice            scored 4/4  2.11s
FATURA-T30-I187    type=invoice            scored 3/3  2.02s
FATURA-T30-I188    type=invoice            scored 4/4  2.37s
FATURA-T30-I189    type=invoice            scored 4/4  2.39s
FATURA-T30-I190    type=invoice            scored 3/3  2.41s
FATURA-T30-I191    type=invoice            scored 4/4  1.90s
FATURA-T30-I192    type=invoice            scored 4/4  2.13s
FATURA-T30-I193    type=invoice            scored 4/4  1.95s
FATURA-T30-I194    type=invoice            scored 4/4  2.20s
FATURA-T30-I195    type=invoice            scored 4/4  1.95s
FATURA-T30-I196    type=invoice            scored 4/4  2.08s
FATURA-T30-I197    type=invoice            scored 4/4  2.18s
FATURA-T30-I198    type=invoice            scored 3/3  2.46s
FATURA-T30-I199    type=invoice            scored 3/3  2.14s
FATURA-T31-I175    type=invoice            scored 7/7  1.96s
FATURA-T31-I176    type=invoice            scored 6/6  2.14s
FATURA-T31-I177    type=invoice            scored 7/7  2.34s
FATURA-T31-I178    type=invoice            scored 7/7  1.67s
FATURA-T31-I179    type=invoice            scored 7/7  1.93s
FATURA-T31-I180    type=invoice            scored 7/7  2.17s
FATURA-T31-I181    type=invoice            scored 7/7  1.79s
FATURA-T31-I182    type=invoice            scored 7/7  1.78s
FATURA-T31-I183    type=invoice            scored 7/7  1.93s
FATURA-T31-I184    type=invoice            scored 7/7  1.54s
FATURA-T31-I185    type=invoice            scored 6/6  1.21s
FATURA-T31-I186    type=invoice            scored 7/7  1.36s
FATURA-T31-I187    type=invoice            scored 7/7  2.04s
FATURA-T31-I188    type=invoice            scored 6/6  1.90s
FATURA-T31-I189    type=invoice            scored 7/7  2.05s
FATURA-T31-I190    type=invoice            scored 6/6  2.05s
FATURA-T31-I191    type=invoice            scored 6/6  2.08s
FATURA-T31-I192    type=invoice            scored 7/7  2.24s
FATURA-T31-I193    type=invoice            scored 7/7  2.01s
FATURA-T31-I194    type=invoice            scored 7/7  2.11s
FATURA-T31-I195    type=invoice            scored 7/7  1.94s
FATURA-T31-I196    type=invoice            scored 6/6  2.05s
FATURA-T31-I197    type=invoice            scored 7/7  2.33s
FATURA-T31-I198    type=invoice            scored 7/7  1.71s
FATURA-T31-I199    type=invoice            scored 7/7  1.26s
FATURA-T32-I175    type=invoice            scored 5/6  1.71s
FATURA-T32-I176    type=invoice            scored 5/6  2.13s
FATURA-T32-I177    type=invoice            scored 5/6  1.83s
FATURA-T32-I178    type=invoice            scored 5/6  1.88s
FATURA-T32-I179    type=invoice            scored 5/6  2.20s
FATURA-T32-I180    type=invoice            scored 5/6  2.24s
FATURA-T32-I181    type=invoice            scored 5/6  2.16s
FATURA-T32-I182    type=invoice            scored 5/6  2.20s
FATURA-T32-I183    type=invoice            scored 5/6  2.28s
FATURA-T32-I184    type=invoice            scored 5/6  2.35s
FATURA-T32-I185    type=invoice            scored 5/6  2.30s
FATURA-T32-I186    type=invoice            scored 5/6  1.76s
FATURA-T32-I187    type=invoice            scored 5/6  1.44s
FATURA-T32-I188    type=invoice            scored 5/6  1.39s
FATURA-T32-I189    type=invoice            scored 5/6  2.06s
FATURA-T32-I190    type=invoice            scored 5/6  2.06s
FATURA-T32-I191    type=invoice            scored 5/6  1.79s
FATURA-T32-I192    type=invoice            scored 5/6  2.02s
FATURA-T32-I193    type=invoice            scored 5/6  2.23s
FATURA-T32-I194    type=invoice            scored 5/6  2.11s
FATURA-T32-I195    type=invoice            scored 5/6  1.90s
FATURA-T32-I196    type=invoice            scored 5/6  1.81s
FATURA-T32-I197    type=invoice            scored 5/6  1.89s
FATURA-T32-I198    type=invoice            scored 5/6  2.28s
FATURA-T32-I199    type=invoice            scored 5/6  1.92s
FATURA-T33-I175    type=invoice            scored 5/6  2.00s
FATURA-T33-I176    type=invoice            scored 5/6  1.87s
FATURA-T33-I177    type=invoice            scored 5/6  1.93s
FATURA-T33-I178    type=invoice            scored 5/6  1.79s
FATURA-T33-I179    type=invoice            scored 5/6  1.82s
FATURA-T33-I180    type=invoice            scored 6/7  1.86s
FATURA-T33-I181    type=invoice            scored 5/6  1.85s
FATURA-T33-I182    type=invoice            scored 6/7  1.97s
FATURA-T33-I183    type=invoice            scored 6/7  1.98s
FATURA-T33-I184    type=invoice            scored 5/6  1.99s
FATURA-T33-I185    type=invoice            scored 5/6  1.87s
FATURA-T33-I186    type=invoice            scored 4/6  2.13s
FATURA-T33-I187    type=invoice            scored 6/7  2.18s
FATURA-T33-I188    type=invoice            scored 5/6  1.76s
FATURA-T33-I189    type=invoice            scored 5/6  1.97s
FATURA-T33-I190    type=invoice            scored 5/6  1.85s
FATURA-T33-I191    type=invoice            scored 5/6  1.94s
FATURA-T33-I192    type=invoice            scored 5/6  1.81s
FATURA-T33-I193    type=invoice            scored 5/6  1.85s
FATURA-T33-I194    type=invoice            scored 5/6  1.88s
FATURA-T33-I195    type=invoice            scored 5/6  1.92s
FATURA-T33-I196    type=invoice            scored 5/6  1.93s
FATURA-T33-I197    type=invoice            scored 5/6  1.99s
FATURA-T33-I198    type=invoice            scored 5/6  2.16s
FATURA-T33-I199    type=invoice            scored 5/6  1.82s
FATURA-T34-I175    type=invoice            scored 3/3  2.10s
FATURA-T34-I176    type=invoice            scored 3/3  1.78s
FATURA-T34-I177    type=invoice            scored 3/3  1.94s
FATURA-T34-I178    type=invoice            scored 3/3  2.19s
FATURA-T34-I179    type=invoice            scored 3/3  1.89s
FATURA-T34-I180    type=invoice            scored 3/3  2.17s
FATURA-T34-I181    type=invoice            scored 3/3  2.06s
FATURA-T34-I182    type=invoice            scored 3/3  2.04s
FATURA-T34-I183    type=invoice            scored 3/3  1.93s
FATURA-T34-I184    type=invoice            scored 3/3  2.21s
FATURA-T34-I185    type=invoice            scored 3/3  2.06s
FATURA-T34-I186    type=invoice            scored 3/3  1.63s
FATURA-T34-I187    type=invoice            scored 3/3  1.34s
FATURA-T34-I188    type=invoice            scored 3/3  2.16s
FATURA-T34-I189    type=invoice            scored 3/3  1.94s
FATURA-T34-I190    type=invoice            scored 3/3  2.10s
FATURA-T34-I191    type=invoice            scored 3/3  1.99s
FATURA-T34-I192    type=invoice            scored 3/3  2.08s
FATURA-T34-I193    type=invoice            scored 3/3  1.82s
FATURA-T34-I194    type=invoice            scored 3/3  2.17s
FATURA-T34-I195    type=invoice            scored 3/3  2.17s
FATURA-T34-I196    type=invoice            scored 3/3  2.03s
FATURA-T34-I197    type=invoice            scored 3/3  2.06s
FATURA-T34-I198    type=invoice            scored 3/3  1.90s
FATURA-T34-I199    type=invoice            scored 2/3  2.03s
FATURA-T35-I175    type=invoice            scored 3/4  2.36s
FATURA-T35-I176    type=invoice            scored 3/5  2.33s
FATURA-T35-I177    type=invoice            scored 3/4  2.21s
FATURA-T35-I178    type=invoice            scored 3/4  2.07s
FATURA-T35-I179    type=invoice            scored 3/5  2.18s
FATURA-T35-I180    type=invoice            scored 3/5  2.48s
FATURA-T35-I181    type=invoice            scored 3/4  2.52s
FATURA-T35-I182    type=invoice            scored 3/4  2.48s
FATURA-T35-I183    type=invoice            scored 3/4  2.32s
FATURA-T35-I184    type=invoice            scored 3/5  2.29s
FATURA-T35-I185    type=invoice            scored 3/5  2.35s
FATURA-T35-I186    type=invoice            scored 3/5  2.46s
FATURA-T35-I187    type=invoice            scored 3/4  2.27s
FATURA-T35-I188    type=invoice            scored 3/5  2.11s
FATURA-T35-I189    type=invoice            scored 3/4  2.12s
FATURA-T35-I190    type=invoice            scored 3/5  2.37s
FATURA-T35-I191    type=invoice            scored 3/5  2.24s
FATURA-T35-I192    type=invoice            scored 3/5  2.28s
FATURA-T35-I193    type=invoice            scored 3/5  2.32s
FATURA-T35-I194    type=invoice            scored 3/5  2.23s
FATURA-T35-I195    type=invoice            scored 3/5  2.24s
FATURA-T35-I196    type=invoice            scored 3/4  2.27s
FATURA-T35-I197    type=invoice            scored 3/5  2.50s
FATURA-T35-I198    type=invoice            scored 3/4  2.48s
FATURA-T35-I199    type=invoice            scored 3/4  2.12s
FATURA-T36-I175    type=invoice            scored 4/4  2.46s
FATURA-T36-I176    type=invoice            scored 4/4  1.99s
FATURA-T36-I177    type=invoice            scored 3/4  2.09s
FATURA-T36-I178    type=invoice            scored 4/4  1.87s
FATURA-T36-I179    type=invoice            scored 4/4  1.89s
FATURA-T36-I180    type=invoice            scored 5/5  2.21s
FATURA-T36-I181    type=invoice            scored 5/5  1.96s
FATURA-T36-I182    type=invoice            scored 4/4  1.82s
FATURA-T36-I183    type=invoice            scored 4/4  1.78s
FATURA-T36-I184    type=invoice            scored 5/5  1.69s
FATURA-T36-I185    type=invoice            scored 4/4  1.80s
FATURA-T36-I186    type=invoice            scored 4/4  2.08s
FATURA-T36-I187    type=invoice            scored 5/5  1.93s
FATURA-T36-I188    type=invoice            scored 5/5  2.00s
FATURA-T36-I189    type=invoice            scored 5/5  2.19s
FATURA-T36-I190    type=invoice            scored 5/5  2.01s
FATURA-T36-I191    type=invoice            scored 5/5  2.13s
FATURA-T36-I192    type=invoice            scored 5/5  1.92s
FATURA-T36-I193    type=invoice            scored 4/4  1.79s
FATURA-T36-I194    type=invoice            scored 5/5  1.90s
FATURA-T36-I195    type=invoice            scored 5/5  2.07s
FATURA-T36-I196    type=invoice            scored 5/5  2.02s
FATURA-T36-I197    type=invoice            scored 5/5  1.84s
FATURA-T36-I198    type=invoice            scored 5/5  2.00s
FATURA-T36-I199    type=invoice            scored 4/4  1.83s
FATURA-T37-I175    type=invoice            scored 7/7  1.80s
FATURA-T37-I176    type=invoice            scored 7/7  1.72s
FATURA-T37-I177    type=invoice            scored 7/7  1.65s
FATURA-T37-I178    type=invoice            scored 6/6  1.67s
FATURA-T37-I179    type=invoice            scored 7/7  1.81s
FATURA-T37-I180    type=invoice            scored 7/7  1.73s
FATURA-T37-I181    type=invoice            scored 7/7  1.66s
FATURA-T37-I182    type=invoice            scored 7/7  1.80s
FATURA-T37-I183    type=invoice            scored 7/7  1.59s
FATURA-T37-I184    type=invoice            scored 7/7  1.58s
FATURA-T37-I185    type=invoice            scored 7/7  1.68s
FATURA-T37-I186    type=invoice            scored 7/7  2.04s
FATURA-T37-I187    type=invoice            scored 6/7  1.87s
FATURA-T37-I188    type=invoice            scored 6/6  1.75s
FATURA-T37-I189    type=invoice            scored 7/7  1.60s
FATURA-T37-I190    type=invoice            scored 6/6  1.75s
FATURA-T37-I191    type=invoice            scored 7/7  1.61s
FATURA-T37-I192    type=invoice            scored 7/7  1.79s
FATURA-T37-I193    type=invoice            scored 7/7  1.82s
FATURA-T37-I194    type=invoice            scored 6/6  1.56s
FATURA-T37-I195    type=invoice            scored 7/7  1.82s
FATURA-T37-I196    type=invoice            scored 6/6  1.71s
FATURA-T37-I197    type=invoice            scored 7/7  1.72s
FATURA-T37-I198    type=invoice            scored 7/7  1.64s
FATURA-T37-I199    type=invoice            scored 7/7  1.71s
FATURA-T38-I175    type=invoice            scored 4/4  2.28s
FATURA-T38-I176    type=invoice            scored 5/5  2.35s
FATURA-T38-I177    type=invoice            scored 4/4  2.16s
FATURA-T38-I178    type=invoice            scored 4/4  2.24s
FATURA-T38-I179    type=invoice            scored 4/4  2.39s
FATURA-T38-I180    type=invoice            scored 4/4  2.30s
FATURA-T38-I181    type=invoice            scored 4/4  2.27s
FATURA-T38-I182    type=invoice            scored 5/5  2.16s
FATURA-T38-I183    type=invoice            scored 5/5  2.32s
FATURA-T38-I184    type=invoice            scored 4/4  2.27s
FATURA-T38-I185    type=invoice            scored 5/5  2.23s
FATURA-T38-I186    type=invoice            scored 4/4  2.16s
FATURA-T38-I187    type=invoice            scored 5/5  2.22s
FATURA-T38-I188    type=invoice            scored 4/4  2.16s
FATURA-T38-I189    type=invoice            scored 5/5  2.34s
FATURA-T38-I190    type=invoice            scored 5/5  1.89s
FATURA-T38-I191    type=invoice            scored 5/5  2.37s
FATURA-T38-I192    type=invoice            scored 5/5  2.12s
FATURA-T38-I193    type=invoice            scored 5/5  2.35s
FATURA-T38-I194    type=invoice            scored 5/5  1.90s
FATURA-T38-I195    type=invoice            scored 4/4  2.46s
FATURA-T38-I196    type=invoice            scored 5/5  2.52s
FATURA-T38-I197    type=invoice            scored 5/5  2.29s
FATURA-T38-I198    type=invoice            scored 5/5  2.23s
FATURA-T38-I199    type=invoice            scored 4/4  2.56s
FATURA-T39-I175    type=invoice            scored 5/5  1.90s
FATURA-T39-I176    type=invoice            scored 5/5  2.14s
FATURA-T39-I177    type=invoice            scored 5/5  2.36s
FATURA-T39-I178    type=invoice            scored 5/5  2.30s
FATURA-T39-I179    type=invoice            scored 5/5  1.99s
FATURA-T39-I180    type=invoice            scored 5/5  2.25s
FATURA-T39-I181    type=invoice            scored 5/5  2.29s
FATURA-T39-I182    type=invoice            scored 5/5  2.15s
FATURA-T39-I183    type=invoice            scored 5/5  2.24s
FATURA-T39-I184    type=invoice            scored 5/5  2.33s
FATURA-T39-I185    type=invoice            scored 5/5  1.87s
FATURA-T39-I186    type=invoice            scored 5/5  2.10s
FATURA-T39-I187    type=invoice            scored 5/5  2.22s
FATURA-T39-I188    type=invoice            scored 5/5  2.08s
FATURA-T39-I189    type=invoice            scored 5/5  2.14s
FATURA-T39-I190    type=invoice            scored 5/5  2.13s
FATURA-T39-I191    type=invoice            scored 5/5  2.25s
FATURA-T39-I192    type=invoice            scored 5/5  2.16s
FATURA-T39-I193    type=invoice            scored 5/5  2.21s
FATURA-T39-I194    type=invoice            scored 5/5  2.19s
FATURA-T39-I195    type=invoice            scored 5/5  2.20s
FATURA-T39-I196    type=invoice            scored 5/5  2.10s
FATURA-T39-I197    type=invoice            scored 5/5  2.21s
FATURA-T39-I198    type=invoice            scored 5/5  2.24s
FATURA-T39-I199    type=invoice            scored 5/5  2.30s
FATURA-T40-I175    type=invoice            scored 8/8  1.90s
FATURA-T40-I176    type=invoice            scored 8/8  1.95s
FATURA-T40-I177    type=invoice            scored 8/8  1.81s
FATURA-T40-I178    type=invoice            scored 7/7  2.01s
FATURA-T40-I179    type=invoice            scored 7/7  2.13s
FATURA-T40-I180    type=invoice            scored 8/8  1.74s
FATURA-T40-I181    type=invoice            scored 8/8  1.98s
FATURA-T40-I182    type=invoice            scored 7/7  1.77s
FATURA-T40-I183    type=invoice            scored 8/8  1.99s
FATURA-T40-I184    type=invoice            scored 8/8  1.76s
FATURA-T40-I185    type=invoice            scored 8/8  1.94s
FATURA-T40-I186    type=invoice            scored 8/8  1.94s
FATURA-T40-I187    type=invoice            scored 8/8  2.17s
FATURA-T40-I188    type=invoice            scored 7/8  2.02s
FATURA-T40-I189    type=invoice            scored 8/8  2.04s
FATURA-T40-I190    type=invoice            scored 7/7  1.97s
FATURA-T40-I191    type=invoice            scored 8/8  1.67s
FATURA-T40-I192    type=invoice            scored 8/8  2.08s
FATURA-T40-I193    type=invoice            scored 8/8  2.03s
FATURA-T40-I194    type=invoice            scored 8/8  1.87s
FATURA-T40-I195    type=invoice            scored 8/8  2.11s
FATURA-T40-I196    type=invoice            scored 7/7  1.83s
FATURA-T40-I197    type=invoice            scored 8/8  2.10s
FATURA-T40-I198    type=invoice            scored 8/8  1.81s
FATURA-T40-I199    type=invoice            scored 8/8  1.84s
FATURA-T41-I175    type=invoice            scored 6/7  2.23s
FATURA-T41-I176    type=invoice            scored 6/7  2.19s
FATURA-T41-I177    type=invoice            scored 6/7  2.32s
FATURA-T41-I178    type=invoice            scored 6/7  2.04s
FATURA-T41-I179    type=invoice            scored 6/7  2.01s
FATURA-T41-I180    type=invoice            scored 6/7  2.40s
FATURA-T41-I181    type=invoice            scored 5/6  2.19s
FATURA-T41-I182    type=invoice            scored 6/7  2.17s
FATURA-T41-I183    type=invoice            scored 6/7  1.95s
FATURA-T41-I184    type=invoice            scored 5/6  1.93s
FATURA-T41-I185    type=invoice            scored 6/7  2.49s
FATURA-T41-I186    type=invoice            scored 5/6  1.96s
FATURA-T41-I187    type=invoice            scored 6/7  2.19s
FATURA-T41-I188    type=invoice            scored 6/7  2.35s
FATURA-T41-I189    type=invoice            scored 6/7  2.40s
FATURA-T41-I190    type=invoice            scored 5/6  2.26s
FATURA-T41-I191    type=invoice            scored 5/6  2.08s
FATURA-T41-I192    type=invoice            scored 6/7  2.22s
FATURA-T41-I193    type=invoice            scored 6/7  2.11s
FATURA-T41-I194    type=invoice            scored 5/6  2.31s
FATURA-T41-I195    type=invoice            scored 6/7  2.04s
FATURA-T41-I196    type=invoice            scored 5/6  2.11s
FATURA-T41-I197    type=invoice            scored 6/7  1.89s
FATURA-T41-I198    type=invoice            scored 6/7  1.91s
FATURA-T41-I199    type=invoice            scored 5/7  1.91s
FATURA-T42-I175    type=invoice            scored 6/6  1.92s
FATURA-T42-I176    type=invoice            scored 6/6  1.72s
FATURA-T42-I177    type=invoice            scored 6/6  1.83s
FATURA-T42-I178    type=invoice            scored 6/6  1.90s
FATURA-T42-I179    type=invoice            scored 6/6  1.96s
FATURA-T42-I180    type=invoice            scored 6/6  1.97s
FATURA-T42-I181    type=invoice            scored 6/6  1.94s
FATURA-T42-I182    type=invoice            scored 6/6  1.81s
FATURA-T42-I183    type=invoice            scored 6/6  1.98s
FATURA-T42-I184    type=invoice            scored 6/6  1.85s
FATURA-T42-I185    type=invoice            scored 6/6  1.64s
FATURA-T42-I186    type=invoice            scored 6/6  1.94s
FATURA-T42-I187    type=invoice            scored 6/6  1.76s
FATURA-T42-I188    type=invoice            scored 6/6  1.92s
FATURA-T42-I189    type=invoice            scored 6/6  1.90s
FATURA-T42-I190    type=invoice            scored 6/6  1.73s
FATURA-T42-I191    type=invoice            scored 6/6  1.70s
FATURA-T42-I192    type=invoice            scored 6/6  1.58s
FATURA-T42-I193    type=invoice            scored 6/6  1.83s
FATURA-T42-I194    type=invoice            scored 6/6  1.72s
FATURA-T42-I195    type=invoice            scored 6/6  1.89s
FATURA-T42-I196    type=invoice            scored 6/6  1.90s
FATURA-T42-I197    type=invoice            scored 6/6  1.87s
FATURA-T42-I198    type=invoice            scored 6/6  1.93s
FATURA-T42-I199    type=invoice            scored 6/6  1.83s
FATURA-T43-I175    type=invoice            scored 5/6  2.18s
FATURA-T43-I176    type=invoice            scored 7/7  2.23s
FATURA-T43-I177    type=invoice            scored 7/7  2.07s
FATURA-T43-I178    type=invoice            scored 7/7  2.05s
FATURA-T43-I179    type=invoice            scored 7/7  1.97s
FATURA-T43-I180    type=invoice            scored 7/7  2.09s
FATURA-T43-I181    type=invoice            scored 6/6  1.99s
FATURA-T43-I182    type=invoice            scored 6/6  1.93s
FATURA-T43-I183    type=invoice            scored 7/7  1.89s
FATURA-T43-I184    type=invoice            scored 6/6  2.13s
FATURA-T43-I185    type=invoice            scored 7/7  2.03s
FATURA-T43-I186    type=invoice            scored 6/6  1.85s
FATURA-T43-I187    type=invoice            scored 6/6  2.03s
FATURA-T43-I188    type=invoice            scored 7/7  1.92s
FATURA-T43-I189    type=invoice            scored 7/7  1.94s
FATURA-T43-I190    type=invoice            scored 6/6  2.03s
FATURA-T43-I191    type=invoice            scored 6/6  1.80s
FATURA-T43-I192    type=invoice            scored 6/6  1.90s
FATURA-T43-I193    type=invoice            scored 7/7  1.93s
FATURA-T43-I194    type=invoice            scored 6/6  2.06s
FATURA-T43-I195    type=invoice            scored 7/7  1.91s
FATURA-T43-I196    type=invoice            scored 7/7  1.80s
FATURA-T43-I197    type=invoice            scored 6/6  1.81s
FATURA-T43-I198    type=invoice            scored 6/7  1.98s
FATURA-T43-I199    type=invoice            scored 7/7  1.94s
FATURA-T44-I175    type=invoice            scored 6/6  1.91s
FATURA-T44-I176    type=invoice            scored 7/7  1.84s
FATURA-T44-I177    type=invoice            scored 7/7  1.95s
FATURA-T44-I178    type=invoice            scored 7/7  1.96s
FATURA-T44-I179    type=invoice            scored 7/7  1.79s
FATURA-T44-I180    type=invoice            scored 7/7  1.84s
FATURA-T44-I181    type=invoice            scored 7/7  1.81s
FATURA-T44-I182    type=invoice            scored 6/6  1.94s
FATURA-T44-I183    type=invoice            scored 7/7  1.95s
FATURA-T44-I184    type=invoice            scored 6/6  1.76s
FATURA-T44-I185    type=invoice            scored 6/6  1.77s
FATURA-T44-I186    type=invoice            scored 6/6  1.73s
FATURA-T44-I187    type=invoice            scored 6/6  1.74s
FATURA-T44-I188    type=invoice            scored 7/7  1.75s
FATURA-T44-I189    type=invoice            scored 7/7  1.56s
FATURA-T44-I190    type=invoice            scored 6/6  1.60s
FATURA-T44-I191    type=invoice            scored 6/6  2.03s
FATURA-T44-I192    type=invoice            scored 7/7  1.91s
FATURA-T44-I193    type=invoice            scored 6/6  2.10s
FATURA-T44-I194    type=invoice            scored 6/6  1.98s
FATURA-T44-I195    type=invoice            scored 7/7  2.05s
FATURA-T44-I196    type=invoice            scored 7/7  1.96s
FATURA-T44-I197    type=invoice            scored 7/7  1.84s
FATURA-T44-I198    type=invoice            scored 6/6  2.05s
FATURA-T44-I199    type=invoice            scored 7/7  1.80s
FATURA-T45-I175    type=invoice            scored 4/5  2.29s
FATURA-T45-I176    type=invoice            scored 4/5  2.07s
FATURA-T45-I177    type=invoice            scored 4/5  2.18s
FATURA-T45-I178    type=invoice            scored 4/5  2.00s
FATURA-T45-I179    type=invoice            scored 4/5  2.36s
FATURA-T45-I180    type=invoice            scored 4/5  2.39s
FATURA-T45-I181    type=invoice            scored 4/5  2.38s
FATURA-T45-I182    type=invoice            scored 4/5  2.21s
FATURA-T45-I183    type=invoice            scored 4/5  2.10s
FATURA-T45-I184    type=invoice            scored 4/5  1.99s
FATURA-T45-I185    type=invoice            scored 4/5  2.09s
FATURA-T45-I186    type=invoice            scored 4/5  2.12s
FATURA-T45-I187    type=invoice            scored 4/5  2.12s
FATURA-T45-I188    type=invoice            scored 4/5  2.15s
FATURA-T45-I189    type=invoice            scored 4/5  2.28s
FATURA-T45-I190    type=invoice            scored 4/5  2.07s
FATURA-T45-I191    type=invoice            scored 4/5  2.03s
FATURA-T45-I192    type=invoice            scored 4/5  2.03s
FATURA-T45-I193    type=invoice            scored 4/5  2.14s
FATURA-T45-I194    type=invoice            scored 4/5  2.37s
FATURA-T45-I195    type=invoice            scored 4/5  2.15s
FATURA-T45-I196    type=invoice            scored 4/5  2.19s
FATURA-T45-I197    type=invoice            scored 4/5  2.28s
FATURA-T45-I198    type=invoice            scored 4/5  2.34s
FATURA-T45-I199    type=invoice            scored 4/5  2.32s
FATURA-T46-I175    type=invoice            scored 7/8  2.15s
FATURA-T46-I176    type=invoice            scored 7/8  2.33s
FATURA-T46-I177    type=invoice            scored 7/8  2.61s
FATURA-T46-I178    type=invoice            scored 7/8  2.61s
FATURA-T46-I179    type=invoice            scored 7/8  2.06s
FATURA-T46-I180    type=invoice            scored 7/8  2.46s
FATURA-T46-I181    type=invoice            scored 7/8  2.51s
FATURA-T46-I182    type=invoice            scored 7/8  2.17s
FATURA-T46-I183    type=invoice            scored 7/8  2.40s
FATURA-T46-I184    type=invoice            scored 7/8  2.20s
FATURA-T46-I185    type=invoice            scored 7/8  2.12s
FATURA-T46-I186    type=invoice            scored 7/8  1.95s
FATURA-T46-I187    type=invoice            scored 7/8  1.79s
FATURA-T46-I188    type=invoice            scored 7/8  2.15s
FATURA-T46-I189    type=invoice            scored 7/8  2.34s
FATURA-T46-I190    type=invoice            scored 7/8  2.54s
FATURA-T46-I191    type=invoice            scored 7/8  2.22s
FATURA-T46-I192    type=invoice            scored 7/8  2.56s
FATURA-T46-I193    type=invoice            scored 7/8  2.05s
FATURA-T46-I194    type=invoice            scored 7/8  2.36s
FATURA-T46-I195    type=invoice            scored 7/8  2.43s
FATURA-T46-I196    type=invoice            scored 7/8  1.90s
FATURA-T46-I197    type=invoice            scored 7/8  2.85s
FATURA-T46-I198    type=invoice            scored 7/8  2.74s
FATURA-T46-I199    type=invoice            scored 7/8  2.48s
FATURA-T47-I175    type=invoice            scored 6/6  2.12s
FATURA-T47-I176    type=invoice            scored 7/7  1.95s
FATURA-T47-I177    type=invoice            scored 6/6  1.92s
FATURA-T47-I178    type=invoice            scored 6/6  2.12s
FATURA-T47-I179    type=invoice            scored 7/7  2.12s
FATURA-T47-I180    type=invoice            scored 7/7  1.94s
FATURA-T47-I181    type=invoice            scored 6/6  2.17s
FATURA-T47-I182    type=invoice            scored 7/7  1.95s
FATURA-T47-I183    type=invoice            scored 7/7  2.16s
FATURA-T47-I184    type=invoice            scored 6/6  1.84s
FATURA-T47-I185    type=invoice            scored 7/7  1.78s
FATURA-T47-I186    type=invoice            scored 6/6  2.00s
FATURA-T47-I187    type=invoice            scored 7/7  1.81s
FATURA-T47-I188    type=invoice            scored 6/6  1.75s
FATURA-T47-I189    type=invoice            scored 7/7  1.97s
FATURA-T47-I190    type=invoice            scored 6/6  1.79s
FATURA-T47-I191    type=invoice            scored 7/7  2.06s
FATURA-T47-I192    type=invoice            scored 6/6  2.23s
FATURA-T47-I193    type=invoice            scored 6/6  1.79s
FATURA-T47-I194    type=invoice            scored 7/7  1.88s
FATURA-T47-I195    type=invoice            scored 6/6  1.89s
FATURA-T47-I196    type=invoice            scored 6/6  1.65s
FATURA-T47-I197    type=invoice            scored 7/7  1.86s
FATURA-T47-I198    type=invoice            scored 6/6  1.72s
FATURA-T47-I199    type=invoice            scored 7/7  1.94s
FATURA-T48-I175    type=unknown            scored 0/7  2.52s
FATURA-T48-I176    type=invoice            scored 6/7  2.40s
FATURA-T48-I177    type=invoice            scored 6/7  2.41s
FATURA-T48-I178    type=invoice            scored 6/7  2.38s
FATURA-T48-I179    type=invoice            scored 6/7  2.45s
FATURA-T48-I180    type=invoice            scored 5/6  2.26s
FATURA-T48-I181    type=invoice            scored 6/7  2.22s
FATURA-T48-I182    type=invoice            scored 6/7  2.20s
FATURA-T48-I183    type=invoice            scored 6/7  2.25s
FATURA-T48-I184    type=invoice            scored 6/7  2.15s
FATURA-T48-I185    type=invoice            scored 6/7  2.33s
FATURA-T48-I186    type=invoice            scored 5/6  2.65s
FATURA-T48-I187    type=invoice            scored 5/6  2.60s
FATURA-T48-I188    type=invoice            scored 5/6  2.53s
FATURA-T48-I189    type=invoice            scored 5/6  1.93s
FATURA-T48-I190    type=invoice            scored 6/7  1.89s
FATURA-T48-I191    type=invoice            scored 6/7  2.57s
FATURA-T48-I192    type=invoice            scored 6/7  2.40s
FATURA-T48-I193    type=invoice            scored 6/7  2.62s
FATURA-T48-I194    type=invoice            scored 5/6  2.38s
FATURA-T48-I195    type=invoice            scored 6/7  2.24s
FATURA-T48-I196    type=invoice            scored 5/6  2.48s
FATURA-T48-I197    type=invoice            scored 5/6  2.70s
FATURA-T48-I198    type=invoice            scored 5/6  2.14s
FATURA-T48-I199    type=invoice            scored 6/7  2.50s
FATURA-T49-I175    type=invoice            scored 4/4  2.22s
FATURA-T49-I176    type=invoice            scored 4/4  2.19s
FATURA-T49-I177    type=invoice            scored 4/4  2.40s
FATURA-T49-I178    type=invoice            scored 4/4  2.31s
FATURA-T49-I179    type=invoice            scored 4/4  2.21s
FATURA-T49-I180    type=invoice            scored 4/4  2.40s
FATURA-T49-I181    type=invoice            scored 4/4  2.52s
FATURA-T49-I182    type=invoice            scored 4/4  2.38s
FATURA-T49-I183    type=invoice            scored 4/4  2.14s
FATURA-T49-I184    type=invoice            scored 4/4  2.20s
FATURA-T49-I185    type=invoice            scored 4/4  2.24s
FATURA-T49-I186    type=invoice            scored 4/4  2.25s
FATURA-T49-I187    type=invoice            scored 4/4  2.35s
FATURA-T49-I188    type=invoice            scored 4/4  2.24s
FATURA-T49-I189    type=invoice            scored 4/4  2.09s
FATURA-T49-I190    type=invoice            scored 4/4  2.15s
FATURA-T49-I191    type=invoice            scored 4/4  2.21s
FATURA-T49-I192    type=invoice            scored 4/4  2.23s
FATURA-T49-I193    type=invoice            scored 4/4  2.15s
FATURA-T49-I194    type=invoice            scored 4/4  2.12s
FATURA-T49-I195    type=invoice            scored 4/4  2.10s
FATURA-T49-I196    type=invoice            scored 4/4  2.11s
FATURA-T49-I197    type=invoice            scored 4/4  2.21s
FATURA-T49-I198    type=invoice            scored 4/4  2.18s
FATURA-T49-I199    type=invoice            scored 4/4  2.37s
FATURA-T50-I175    type=invoice            scored 7/7  2.75s
FATURA-T50-I176    type=invoice            scored 4/7  2.74s
FATURA-T50-I177    type=invoice            scored 7/7  3.04s
FATURA-T50-I178    type=invoice            scored 4/7  2.55s
FATURA-T50-I179    type=invoice            scored 6/6  2.97s
FATURA-T50-I180    type=invoice            scored 4/7  2.37s
FATURA-T50-I181    type=invoice            scored 6/6  2.79s
FATURA-T50-I182    type=invoice            scored 4/7  2.64s
FATURA-T50-I183    type=invoice            scored 4/7  2.61s
FATURA-T50-I184    type=invoice            scored 6/6  2.81s
FATURA-T50-I185    type=invoice            scored 7/7  2.00s
FATURA-T50-I186    type=invoice            scored 4/7  2.23s
FATURA-T50-I187    type=invoice            scored 7/7  2.99s
FATURA-T50-I188    type=invoice            scored 4/7  2.81s
FATURA-T50-I189    type=invoice            scored 4/6  2.32s
FATURA-T50-I190    type=invoice            scored 4/7  2.50s
FATURA-T50-I191    type=invoice            scored 7/7  2.43s
FATURA-T50-I192    type=invoice            scored 7/7  2.95s
FATURA-T50-I193    type=invoice            scored 6/6  2.83s
FATURA-T50-I194    type=invoice            scored 7/7  2.72s
FATURA-T50-I195    type=invoice            scored 4/6  2.77s
FATURA-T50-I196    type=invoice            scored 5/6  2.68s
FATURA-T50-I197    type=invoice            scored 4/6  2.62s
FATURA-T50-I198    type=invoice            scored 7/7  2.73s
FATURA-T50-I199    type=invoice            scored 6/6  2.70s
```

## Failure Details (581 fields)

| Document | Field | Outcome | Expected | Found |
| :--- | :--- | :--- | :--- | :--- |
| `FATURA-T02-I175` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I176` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I177` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I178` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I179` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I180` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I181` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I182` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I183` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I184` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I185` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I186` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I187` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I188` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I189` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I190` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I191` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I192` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I193` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I194` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I195` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I196` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I197` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I198` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I199` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T03-I187` | `document.buyer.name` | `wrong_flagged` | `Karen Norris` | `Kar rnn N ris` |
| `FATURA-T03-I196` | `document.buyer.name` | `wrong_silent` | `Ian Valdez` | `lan Valdez` |
| `FATURA-T05-I175` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I176` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I177` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I177` | `document.totals.total_excl_tax` | `invalid` | `829.53` | `None` |
| `FATURA-T05-I178` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I179` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I180` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I181` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I182` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I183` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I184` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I184` | `document.totals.total_excl_tax` | `invalid` | `494.90` | `None` |
| `FATURA-T05-I185` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I186` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I186` | `document.totals.total_excl_tax` | `invalid` | `495.75` | `None` |
| `FATURA-T05-I187` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I188` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I189` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I189` | `document.totals.total_excl_tax` | `invalid` | `545.17` | `None` |
| `FATURA-T05-I190` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I191` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I192` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I193` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I194` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I195` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I195` | `document.totals.total_excl_tax` | `invalid` | `398.58` | `None` |
| `FATURA-T05-I196` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I197` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I198` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I199` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T08-I197` | `document.buyer.name` | `missed` | `Jimmy Johnson` | `None` |
| `FATURA-T09-I175` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I175` | `document.buyer.name` | `missed` | `Diana Wilson` | `None` |
| `FATURA-T09-I176` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I177` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I178` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I179` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I180` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I181` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I182` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I183` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I184` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I185` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I186` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I187` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I188` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I189` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I190` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I191` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I192` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I193` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I194` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I195` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I196` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I197` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I198` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I199` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T10-I175` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I176` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I177` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I178` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I179` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I180` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I181` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I182` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I183` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I184` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I185` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I186` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I187` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I188` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I189` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I190` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I191` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I192` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I193` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I194` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I195` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I196` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I197` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I198` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I199` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T11-I175` | `document.totals.total_incl_tax` | `missed` | `984.51` | `None` |
| `FATURA-T11-I175` | `document.totals.total_tax` | `missed` | `64.10` | `None` |
| `FATURA-T11-I176` | `document.totals.total_incl_tax` | `missed` | `572.35` | `None` |
| `FATURA-T11-I176` | `document.totals.total_tax` | `missed` | `26.32` | `None` |
| `FATURA-T11-I177` | `document.totals.total_incl_tax` | `missed` | `627.37` | `None` |
| `FATURA-T11-I177` | `document.totals.total_tax` | `missed` | `36.53` | `None` |
| `FATURA-T11-I178` | `document.totals.total_incl_tax` | `missed` | `846.93` | `None` |
| `FATURA-T11-I178` | `document.totals.total_tax` | `missed` | `57.71` | `None` |
| `FATURA-T11-I179` | `document.totals.total_incl_tax` | `missed` | `1123.52` | `None` |
| `FATURA-T11-I179` | `document.totals.total_tax` | `missed` | `55.52` | `None` |
| `FATURA-T11-I180` | `document.totals.total_incl_tax` | `missed` | `1122.32` | `None` |
| `FATURA-T11-I180` | `document.totals.total_tax` | `missed` | `71.77` | `None` |
| `FATURA-T11-I181` | `document.totals.total_incl_tax` | `missed` | `542.70` | `None` |
| `FATURA-T11-I181` | `document.totals.total_tax` | `missed` | `33.56` | `None` |
| `FATURA-T11-I182` | `document.totals.total_incl_tax` | `missed` | `206.83` | `None` |
| `FATURA-T11-I182` | `document.totals.total_tax` | `missed` | `11.52` | `None` |
| `FATURA-T11-I183` | `document.totals.total_incl_tax` | `missed` | `375.96` | `None` |
| `FATURA-T11-I183` | `document.totals.total_tax` | `missed` | `17.53` | `None` |
| `FATURA-T11-I184` | `document.totals.total_incl_tax` | `missed` | `357.32` | `None` |
| `FATURA-T11-I184` | `document.totals.total_tax` | `missed` | `18.91` | `None` |
| `FATURA-T11-I185` | `document.totals.total_incl_tax` | `missed` | `734.66` | `None` |
| `FATURA-T11-I185` | `document.totals.total_tax` | `missed` | `44.37` | `None` |
| `FATURA-T11-I186` | `document.totals.total_incl_tax` | `missed` | `235.58` | `None` |
| `FATURA-T11-I186` | `document.totals.total_tax` | `missed` | `7.21` | `None` |
| `FATURA-T11-I187` | `document.totals.total_incl_tax` | `missed` | `547.18` | `None` |
| `FATURA-T11-I187` | `document.totals.total_tax` | `missed` | `24.14` | `None` |
| `FATURA-T11-I188` | `document.totals.total_incl_tax` | `missed` | `669.30` | `None` |
| `FATURA-T11-I188` | `document.totals.total_tax` | `missed` | `25.31` | `None` |
| `FATURA-T11-I189` | `document.totals.total_incl_tax` | `missed` | `946.63` | `None` |
| `FATURA-T11-I189` | `document.totals.total_tax` | `missed` | `32.42` | `None` |
| `FATURA-T11-I190` | `document.totals.total_incl_tax` | `missed` | `218.40` | `None` |
| `FATURA-T11-I190` | `document.totals.total_tax` | `missed` | `8.91` | `None` |
| `FATURA-T11-I191` | `document.totals.total_incl_tax` | `missed` | `205.81` | `None` |
| `FATURA-T11-I191` | `document.totals.total_tax` | `missed` | `12.56` | `None` |
| `FATURA-T11-I192` | `document.totals.total_incl_tax` | `missed` | `1028.32` | `None` |
| `FATURA-T11-I192` | `document.totals.total_tax` | `missed` | `66.08` | `None` |
| `FATURA-T11-I193` | `document.totals.total_incl_tax` | `missed` | `848.91` | `None` |
| `FATURA-T11-I193` | `document.totals.total_tax` | `missed` | `33.73` | `None` |
| `FATURA-T11-I194` | `document.totals.total_incl_tax` | `missed` | `1216.18` | `None` |
| `FATURA-T11-I194` | `document.totals.total_tax` | `missed` | `56.76` | `None` |
| `FATURA-T11-I195` | `document.totals.total_incl_tax` | `missed` | `1151.79` | `None` |
| `FATURA-T11-I195` | `document.totals.total_tax` | `missed` | `35.68` | `None` |
| `FATURA-T11-I196` | `document.totals.total_incl_tax` | `missed` | `349.91` | `None` |
| `FATURA-T11-I196` | `document.totals.total_tax` | `missed` | `17.39` | `None` |
| `FATURA-T11-I197` | `document.totals.total_incl_tax` | `missed` | `434.86` | `None` |
| `FATURA-T11-I197` | `document.totals.total_tax` | `missed` | `27.38` | `None` |
| `FATURA-T11-I198` | `document.totals.total_incl_tax` | `missed` | `516.23` | `None` |
| `FATURA-T11-I198` | `document.totals.total_tax` | `missed` | `34.67` | `None` |
| `FATURA-T11-I199` | `document.totals.total_incl_tax` | `missed` | `526.74` | `None` |
| `FATURA-T11-I199` | `document.totals.total_tax` | `missed` | `23.77` | `None` |
| `FATURA-T12-I175` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I176` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I177` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I178` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I179` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I180` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I181` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I182` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I183` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I184` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I185` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I186` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I187` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I188` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I189` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I190` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I191` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I192` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I193` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I194` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I195` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I196` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I197` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I198` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I199` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T13-I175` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I176` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I177` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I178` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I179` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I180` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I181` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I182` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I183` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I184` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I185` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I186` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I187` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGO` |
| `FATURA-T13-I188` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I189` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I190` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I191` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I192` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I193` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I194` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGD` |
| `FATURA-T13-I195` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I196` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I197` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I198` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I199` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T17-I177` | `document.supplier.name` | `wrong_flagged` | `Berg, Ward and Wright` | `Ber g ' ght` |
| `FATURA-T17-I180` | `document.invoice_number` | `wrong_flagged` | `INV/80-17/034` | `5776 Whitney Meadow` |
| `FATURA-T17-I184` | `document.supplier.name` | `wrong_flagged` | `Berg, Ward and Wright` | `Ber g ' ght` |
| `FATURA-T18-I175` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I176` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I177` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I178` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I179` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I180` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I181` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I182` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I183` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I184` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I185` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I186` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I187` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I188` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I189` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I190` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I191` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I192` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I193` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I194` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I195` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I196` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I197` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I198` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I199` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T21-I175` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I176` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I177` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I178` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I179` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I180` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I181` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I182` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I183` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I184` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I185` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I186` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I187` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I188` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I189` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I190` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I191` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I192` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I193` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I194` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I195` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I196` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I197` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I198` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I199` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T23-I175` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I176` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I177` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I178` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I179` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I180` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I181` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I182` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I183` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I184` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I185` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I186` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I187` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I188` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I189` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I190` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I191` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I192` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I193` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I194` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I195` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I196` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I197` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I198` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I199` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T24-I175` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I176` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I177` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I178` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I179` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I180` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I181` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I182` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I183` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I184` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I185` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I186` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I187` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I188` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I189` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I190` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I191` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I192` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I193` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I194` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I195` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I196` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I197` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I198` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I199` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T25-I175` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I176` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I177` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I178` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I179` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I180` | `document.supplier.name` | `wrong_flagged` | `Kelly-Moss` | `Ssite. . .:om/` |
| `FATURA-T25-I181` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I182` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I183` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I184` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I185` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I186` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I187` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I188` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I189` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I190` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I191` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I192` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I193` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I194` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I195` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I196` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I197` | `document.invoice_number` | `missed` | `7Y8M1d-121` | `None` |
| `FATURA-T25-I197` | `document.invoice_date` | `missed` | `1999-12-13` | `None` |
| `FATURA-T25-I197` | `document.due_date` | `missed` | `2014-07-26` | `None` |
| `FATURA-T25-I197` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I197` | `document.buyer.name` | `missed` | `John Ramsey` | `None` |
| `FATURA-T25-I197` | `document.totals.total_incl_tax` | `missed` | `47.76` | `None` |
| `FATURA-T25-I197` | `document.totals.total_excl_tax` | `missed` | `46.88` | `None` |
| `FATURA-T25-I198` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I199` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T26-I189` | `document.due_date` | `missed` | `2005-06-09` | `None` |
| `FATURA-T26-I194` | `document.due_date` | `missed` | `2019-05-30` | `None` |
| `FATURA-T29-I175` | `document.buyer.name` | `wrong_silent` | `Ian Wood` | `lan Wood` |
| `FATURA-T29-I194` | `document.buyer.name` | `missed` | `Juan Jones` | `None` |
| `FATURA-T32-I175` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I176` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I177` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I178` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I179` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I180` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I181` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I182` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I183` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I184` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I185` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I186` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I187` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I188` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I189` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I190` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I191` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I192` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I193` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I194` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I195` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I196` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I197` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I198` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I199` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T33-I175` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I176` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I177` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I178` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `urn a rr nd rpeaz` |
| `FATURA-T33-I179` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn r an rpeaz` |
| `FATURA-T33-I180` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I181` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I182` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur nn upeaz` |
| `FATURA-T33-I183` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I184` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r an rpeaz` |
| `FATURA-T33-I185` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I186` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I186` | `document.buyer.name` | `missed` | `Jared Scott` | `None` |
| `FATURA-T33-I187` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an ur eaz` |
| `FATURA-T33-I188` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I189` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `urn a r ad urpeaz` |
| `FATURA-T33-I190` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I191` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I192` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an urr an u eaz` |
| `FATURA-T33-I193` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I194` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I195` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an ur an upeaz` |
| `FATURA-T33-I196` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn r an rpeaz` |
| `FATURA-T33-I197` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I198` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I199` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an r an rpeaz` |
| `FATURA-T34-I199` | `document.invoice_number` | `missed` | `INV47353258` | `None` |
| `FATURA-T35-I175` | `document.totals.total_incl_tax` | `missed` | `836.31` | `None` |
| `FATURA-T35-I176` | `document.totals.total_incl_tax` | `missed` | `595.87` | `None` |
| `FATURA-T35-I176` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I177` | `document.totals.total_incl_tax` | `missed` | `281.54` | `None` |
| `FATURA-T35-I178` | `document.totals.total_incl_tax` | `missed` | `539.38` | `None` |
| `FATURA-T35-I179` | `document.totals.total_incl_tax` | `missed` | `619.67` | `None` |
| `FATURA-T35-I179` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I180` | `document.totals.total_incl_tax` | `missed` | `581.39` | `None` |
| `FATURA-T35-I180` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I181` | `document.totals.total_incl_tax` | `missed` | `640.22` | `None` |
| `FATURA-T35-I182` | `document.totals.total_incl_tax` | `missed` | `1024.20` | `None` |
| `FATURA-T35-I183` | `document.totals.total_incl_tax` | `missed` | `751.41` | `None` |
| `FATURA-T35-I184` | `document.totals.total_incl_tax` | `missed` | `981.83` | `None` |
| `FATURA-T35-I184` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I185` | `document.totals.total_incl_tax` | `missed` | `685.07` | `None` |
| `FATURA-T35-I185` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I186` | `document.totals.total_incl_tax` | `missed` | `1119.06` | `None` |
| `FATURA-T35-I186` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I187` | `document.totals.total_incl_tax` | `missed` | `893.80` | `None` |
| `FATURA-T35-I188` | `document.totals.total_incl_tax` | `missed` | `907.47` | `None` |
| `FATURA-T35-I188` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I189` | `document.totals.total_incl_tax` | `missed` | `135.56` | `None` |
| `FATURA-T35-I190` | `document.totals.total_incl_tax` | `missed` | `575.67` | `None` |
| `FATURA-T35-I190` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I191` | `document.totals.total_incl_tax` | `missed` | `144.49` | `None` |
| `FATURA-T35-I191` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I192` | `document.totals.total_incl_tax` | `missed` | `511.80` | `None` |
| `FATURA-T35-I192` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I193` | `document.totals.total_incl_tax` | `missed` | `333.13` | `None` |
| `FATURA-T35-I193` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I194` | `document.totals.total_incl_tax` | `missed` | `149.52` | `None` |
| `FATURA-T35-I194` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I195` | `document.totals.total_incl_tax` | `missed` | `594.07` | `None` |
| `FATURA-T35-I195` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I196` | `document.totals.total_incl_tax` | `missed` | `522.94` | `None` |
| `FATURA-T35-I197` | `document.totals.total_incl_tax` | `missed` | `788.68` | `None` |
| `FATURA-T35-I197` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I198` | `document.totals.total_incl_tax` | `missed` | `430.84` | `None` |
| `FATURA-T35-I199` | `document.totals.total_incl_tax` | `missed` | `358.03` | `None` |
| `FATURA-T36-I177` | `document.buyer.name` | `missed` | `Jared Tran` | `None` |
| `FATURA-T37-I187` | `document.due_date` | `missed` | `2012-05-09` | `None` |
| `FATURA-T40-I188` | `document.buyer.name` | `missed` | `Todd Walton PhD` | `None` |
| `FATURA-T41-I175` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I176` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I177` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I178` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I179` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I180` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I181` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I182` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I183` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I184` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I185` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I186` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I187` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I188` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I189` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I190` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I191` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I192` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I193` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I194` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I195` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I196` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I197` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I198` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I199` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I199` | `document.buyer.name` | `missed` | `Jordan Tucker` | `None` |
| `FATURA-T43-I175` | `document.due_date` | `missed` | `2016-01-09` | `None` |
| `FATURA-T43-I198` | `document.due_date` | `missed` | `2022-07-09` | `None` |
| `FATURA-T45-I175` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I176` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I177` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I178` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I179` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I180` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I181` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I182` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I183` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I184` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I185` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I186` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I187` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I188` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I189` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I190` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I191` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I192` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I193` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I194` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I195` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I196` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I197` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I198` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I199` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T46-I175` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I176` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I177` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I178` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I179` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I180` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I181` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I182` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I183` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I184` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I185` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I186` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I187` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I188` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I189` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I190` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I191` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I192` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I193` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I194` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I195` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I196` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I197` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I198` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I199` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T48-I175` | `document.invoice_number` | `missed` | `INV94996471` | `None` |
| `FATURA-T48-I175` | `document.invoice_date` | `missed` | `2020-10-27` | `None` |
| `FATURA-T48-I175` | `document.due_date` | `missed` | `2006-04-27` | `None` |
| `FATURA-T48-I175` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I175` | `document.buyer.name` | `missed` | `Samantha Morales` | `None` |
| `FATURA-T48-I175` | `document.totals.total_excl_tax` | `missed` | `893.69` | `None` |
| `FATURA-T48-I175` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T48-I176` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I177` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I178` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I179` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I180` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I181` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I182` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I183` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I184` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I185` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I186` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I187` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I188` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I189` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I190` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I191` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I192` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I193` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I194` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I195` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I196` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I197` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I198` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I199` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T50-I176` | `document.totals.total_incl_tax` | `missed` | `636.18` | `None` |
| `FATURA-T50-I176` | `document.totals.total_tax` | `missed` | `26.50` | `None` |
| `FATURA-T50-I176` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I178` | `document.totals.total_incl_tax` | `missed` | `699.10` | `None` |
| `FATURA-T50-I178` | `document.totals.total_tax` | `missed` | `22.56` | `None` |
| `FATURA-T50-I178` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I180` | `document.totals.total_incl_tax` | `missed` | `202.47` | `None` |
| `FATURA-T50-I180` | `document.totals.total_tax` | `missed` | `12.34` | `None` |
| `FATURA-T50-I180` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I182` | `document.totals.total_incl_tax` | `missed` | `427.73` | `None` |
| `FATURA-T50-I182` | `document.totals.total_tax` | `missed` | `16.57` | `None` |
| `FATURA-T50-I182` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I183` | `document.totals.total_incl_tax` | `missed` | `314.18` | `None` |
| `FATURA-T50-I183` | `document.totals.total_tax` | `missed` | `17.29` | `None` |
| `FATURA-T50-I183` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I186` | `document.totals.total_incl_tax` | `missed` | `819.40` | `None` |
| `FATURA-T50-I186` | `document.totals.total_tax` | `missed` | `47.72` | `None` |
| `FATURA-T50-I186` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I188` | `document.totals.total_incl_tax` | `missed` | `583.02` | `None` |
| `FATURA-T50-I188` | `document.totals.total_tax` | `missed` | `33.39` | `None` |
| `FATURA-T50-I188` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I189` | `document.totals.total_incl_tax` | `missed` | `137.67` | `None` |
| `FATURA-T50-I189` | `document.totals.total_tax` | `missed` | `7.00` | `None` |
| `FATURA-T50-I190` | `document.totals.total_incl_tax` | `missed` | `597.89` | `None` |
| `FATURA-T50-I190` | `document.totals.total_tax` | `missed` | `24.76` | `None` |
| `FATURA-T50-I190` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I195` | `document.totals.total_incl_tax` | `missed` | `966.87` | `None` |
| `FATURA-T50-I195` | `document.totals.total_tax` | `missed` | `47.25` | `None` |
| `FATURA-T50-I196` | `document.totals.total_tax` | `missed` | `10.68` | `None` |
| `FATURA-T50-I197` | `document.totals.total_incl_tax` | `missed` | `421.46` | `None` |
| `FATURA-T50-I197` | `document.totals.total_tax` | `missed` | `22.50` | `None` |
