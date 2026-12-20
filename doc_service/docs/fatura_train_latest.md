# FATURA Development Latest Run (`train` split, 7500 invoices)

- **Updated:** `2026-12-20 16:24:10 UTC` *(overwritten automatically on every run)*
- **Documents:** `7500` (`types={'invoice': 7487, 'unknown': 13}`)
- **Overall Accuracy:** **`92.0%`** (`40407 / 43900`)
- **Latency:** median **`1.17 s`**, max **`444.67 s`**

## Per-Field Accuracy

| Field | Scored | Accuracy | Correct | Correct (Flagged) | Wrong (Silent) | Wrong (Flagged) | Invalid | Missed |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `document.buyer.name` | 5550 | **99.0%** | 5495 | 1 | 4 | 7 | 0 | 43 |
| `document.currency` | 2505 | **94.2%** | 2360 | 0 | 0 | 0 | 0 | 145 |
| `document.due_date` | 4348 | **99.2%** | 2181 | 2134 | 0 | 0 | 0 | 33 |
| `document.invoice_date` | 7348 | **99.7%** | 5191 | 2134 | 0 | 0 | 0 | 23 |
| `document.invoice_number` | 6600 | **99.6%** | 6576 | 0 | 1 | 4 | 0 | 19 |
| `document.po_reference` | 1050 | **99.9%** | 1049 | 0 | 0 | 0 | 0 | 1 |
| `document.supplier.name` | 5100 | **49.9%** | 2532 | 11 | 65 | 439 | 0 | 2053 |
| `document.totals.total_excl_tax` | 3750 | **98.8%** | 2395 | 1309 | 0 | 0 | 36 | 10 |
| `document.totals.total_incl_tax` | 5249 | **92.8%** | 3225 | 1646 | 0 | 0 | 0 | 378 |
| `document.totals.total_tax` | 2400 | **90.3%** | 767 | 1401 | 0 | 0 | 0 | 232 |
| **ALL SCORED FIELDS** | **43900** | **92.0%** | **31771** | **8636** | **70** | **450** | **36** | **2937** |

## Per-Document Results

```text
FATURA-T01-I000    type=invoice            scored 6/6  5.67s
FATURA-T01-I001    type=invoice            scored 6/6  2.88s
FATURA-T01-I002    type=invoice            scored 6/6  2.60s
FATURA-T01-I003    type=invoice            scored 6/6  2.56s
FATURA-T01-I004    type=invoice            scored 5/5  2.42s
FATURA-T01-I005    type=invoice            scored 5/5  2.39s
FATURA-T01-I006    type=invoice            scored 6/6  2.48s
FATURA-T01-I007    type=invoice            scored 5/5  2.40s
FATURA-T01-I008    type=invoice            scored 6/6  2.50s
FATURA-T01-I009    type=invoice            scored 5/5  2.33s
FATURA-T01-I010    type=invoice            scored 6/6  2.33s
FATURA-T01-I011    type=invoice            scored 5/5  2.40s
FATURA-T01-I012    type=invoice            scored 6/6  2.36s
FATURA-T01-I013    type=invoice            scored 6/6  2.24s
FATURA-T01-I014    type=invoice            scored 5/5  2.38s
FATURA-T01-I015    type=invoice            scored 6/6  2.34s
FATURA-T01-I016    type=invoice            scored 5/5  2.28s
FATURA-T01-I017    type=invoice            scored 6/6  2.24s
FATURA-T01-I018    type=invoice            scored 5/5  2.58s
FATURA-T01-I019    type=invoice            scored 5/5  2.26s
FATURA-T01-I020    type=invoice            scored 6/6  2.42s
FATURA-T01-I021    type=invoice            scored 6/6  2.36s
FATURA-T01-I022    type=invoice            scored 6/6  2.31s
FATURA-T01-I023    type=invoice            scored 5/5  2.26s
FATURA-T01-I024    type=invoice            scored 6/6  2.22s
FATURA-T01-I025    type=invoice            scored 5/5  2.50s
FATURA-T01-I026    type=invoice            scored 6/6  2.32s
FATURA-T01-I027    type=invoice            scored 5/5  2.21s
FATURA-T01-I028    type=invoice            scored 5/5  2.51s
FATURA-T01-I029    type=invoice            scored 5/5  2.37s
FATURA-T01-I030    type=invoice            scored 6/6  2.09s
FATURA-T01-I031    type=invoice            scored 5/5  1.72s
FATURA-T01-I032    type=invoice            scored 6/6  2.25s
FATURA-T01-I033    type=invoice            scored 5/5  2.60s
FATURA-T01-I034    type=invoice            scored 6/6  2.56s
FATURA-T01-I035    type=invoice            scored 6/6  2.41s
FATURA-T01-I036    type=invoice            scored 6/6  2.47s
FATURA-T01-I037    type=invoice            scored 5/5  2.35s
FATURA-T01-I038    type=invoice            scored 5/5  2.34s
FATURA-T01-I039    type=invoice            scored 6/6  2.72s
FATURA-T01-I040    type=invoice            scored 5/5  2.92s
FATURA-T01-I041    type=invoice            scored 6/6  2.64s
FATURA-T01-I042    type=invoice            scored 5/5  2.57s
FATURA-T01-I043    type=invoice            scored 5/5  2.50s
FATURA-T01-I044    type=invoice            scored 5/5  2.21s
FATURA-T01-I045    type=invoice            scored 6/6  2.25s
FATURA-T01-I046    type=invoice            scored 6/6  2.75s
FATURA-T01-I047    type=invoice            scored 5/5  2.07s
FATURA-T01-I048    type=invoice            scored 6/6  2.67s
FATURA-T01-I049    type=invoice            scored 6/6  2.28s
FATURA-T01-I050    type=invoice            scored 6/6  2.46s
FATURA-T01-I051    type=invoice            scored 6/6  2.49s
FATURA-T01-I052    type=invoice            scored 5/5  2.39s
FATURA-T01-I053    type=invoice            scored 6/6  2.54s
FATURA-T01-I054    type=invoice            scored 6/6  2.51s
FATURA-T01-I055    type=invoice            scored 5/5  2.26s
FATURA-T01-I056    type=invoice            scored 6/6  2.38s
FATURA-T01-I057    type=invoice            scored 6/6  2.26s
FATURA-T01-I058    type=invoice            scored 5/5  2.16s
FATURA-T01-I059    type=invoice            scored 6/6  2.43s
FATURA-T01-I060    type=invoice            scored 6/6  2.42s
FATURA-T01-I061    type=invoice            scored 6/6  2.29s
FATURA-T01-I062    type=invoice            scored 6/6  2.36s
FATURA-T01-I063    type=invoice            scored 6/6  2.62s
FATURA-T01-I064    type=invoice            scored 6/6  2.77s
FATURA-T01-I065    type=invoice            scored 6/6  2.29s
FATURA-T01-I066    type=invoice            scored 5/5  2.07s
FATURA-T01-I067    type=invoice            scored 6/6  2.31s
FATURA-T01-I068    type=invoice            scored 6/6  2.42s
FATURA-T01-I069    type=invoice            scored 6/6  2.36s
FATURA-T01-I070    type=invoice            scored 6/6  2.17s
FATURA-T01-I071    type=invoice            scored 6/6  2.42s
FATURA-T01-I072    type=invoice            scored 6/6  2.12s
FATURA-T01-I073    type=invoice            scored 6/6  2.53s
FATURA-T01-I074    type=invoice            scored 6/6  2.49s
FATURA-T01-I075    type=invoice            scored 5/5  2.29s
FATURA-T01-I076    type=invoice            scored 6/6  2.61s
FATURA-T01-I077    type=invoice            scored 6/6  2.38s
FATURA-T01-I078    type=invoice            scored 6/6  2.51s
FATURA-T01-I079    type=invoice            scored 6/6  2.52s
FATURA-T01-I080    type=invoice            scored 6/6  2.38s
FATURA-T01-I081    type=invoice            scored 5/5  2.30s
FATURA-T01-I082    type=invoice            scored 5/6  2.39s
FATURA-T01-I083    type=invoice            scored 5/5  2.18s
FATURA-T01-I084    type=invoice            scored 6/6  2.61s
FATURA-T01-I085    type=invoice            scored 6/6  2.16s
FATURA-T01-I086    type=invoice            scored 5/5  2.42s
FATURA-T01-I087    type=invoice            scored 6/6  2.27s
FATURA-T01-I088    type=invoice            scored 6/6  2.25s
FATURA-T01-I089    type=invoice            scored 5/5  2.34s
FATURA-T01-I090    type=invoice            scored 6/6  2.64s
FATURA-T01-I091    type=invoice            scored 6/6  2.56s
FATURA-T01-I092    type=invoice            scored 6/6  2.33s
FATURA-T01-I093    type=invoice            scored 6/6  2.45s
FATURA-T01-I094    type=invoice            scored 5/5  2.53s
FATURA-T01-I095    type=invoice            scored 5/5  2.49s
FATURA-T01-I096    type=invoice            scored 5/5  2.51s
FATURA-T01-I097    type=invoice            scored 6/6  2.49s
FATURA-T01-I098    type=invoice            scored 6/6  2.51s
FATURA-T01-I099    type=invoice            scored 6/6  2.39s
FATURA-T01-I100    type=invoice            scored 6/6  2.30s
FATURA-T01-I101    type=invoice            scored 6/6  2.54s
FATURA-T01-I102    type=invoice            scored 6/6  2.19s
FATURA-T01-I103    type=invoice            scored 6/6  2.34s
FATURA-T01-I104    type=invoice            scored 6/6  2.33s
FATURA-T01-I105    type=invoice            scored 6/6  2.25s
FATURA-T01-I106    type=invoice            scored 6/6  2.41s
FATURA-T01-I107    type=invoice            scored 6/6  2.51s
FATURA-T01-I108    type=invoice            scored 6/6  2.44s
FATURA-T01-I109    type=invoice            scored 6/6  2.25s
FATURA-T01-I110    type=invoice            scored 5/5  2.51s
FATURA-T01-I111    type=invoice            scored 6/6  2.44s
FATURA-T01-I112    type=invoice            scored 5/5  2.40s
FATURA-T01-I113    type=invoice            scored 6/6  2.76s
FATURA-T01-I114    type=invoice            scored 6/6  2.55s
FATURA-T01-I115    type=invoice            scored 6/6  2.53s
FATURA-T01-I116    type=invoice            scored 6/6  2.43s
FATURA-T01-I117    type=invoice            scored 6/6  2.57s
FATURA-T01-I118    type=invoice            scored 5/5  2.34s
FATURA-T01-I119    type=invoice            scored 6/6  2.59s
FATURA-T01-I120    type=invoice            scored 6/6  2.73s
FATURA-T01-I121    type=invoice            scored 5/5  2.34s
FATURA-T01-I122    type=invoice            scored 5/5  2.46s
FATURA-T01-I123    type=invoice            scored 5/5  2.34s
FATURA-T01-I124    type=invoice            scored 5/5  2.37s
FATURA-T01-I125    type=invoice            scored 6/6  2.48s
FATURA-T01-I126    type=invoice            scored 5/5  2.49s
FATURA-T01-I127    type=invoice            scored 5/5  2.60s
FATURA-T01-I128    type=invoice            scored 6/6  2.54s
FATURA-T01-I129    type=invoice            scored 5/5  2.57s
FATURA-T01-I130    type=invoice            scored 6/6  2.64s
FATURA-T01-I131    type=invoice            scored 5/5  2.46s
FATURA-T01-I132    type=invoice            scored 6/6  2.46s
FATURA-T01-I133    type=invoice            scored 5/5  2.58s
FATURA-T01-I134    type=invoice            scored 6/6  2.47s
FATURA-T01-I135    type=invoice            scored 6/6  2.23s
FATURA-T01-I136    type=invoice            scored 6/6  2.06s
FATURA-T01-I137    type=invoice            scored 6/6  2.27s
FATURA-T01-I138    type=invoice            scored 6/6  2.26s
FATURA-T01-I139    type=invoice            scored 5/5  2.35s
FATURA-T01-I140    type=invoice            scored 5/5  2.37s
FATURA-T01-I141    type=invoice            scored 6/6  2.19s
FATURA-T01-I142    type=invoice            scored 5/5  2.50s
FATURA-T01-I143    type=invoice            scored 6/6  2.19s
FATURA-T01-I144    type=invoice            scored 6/6  2.34s
FATURA-T01-I145    type=invoice            scored 6/6  2.42s
FATURA-T01-I146    type=invoice            scored 6/6  2.15s
FATURA-T01-I147    type=invoice            scored 6/6  2.30s
FATURA-T01-I148    type=invoice            scored 6/6  2.41s
FATURA-T01-I149    type=invoice            scored 6/6  2.15s
FATURA-T02-I000    type=invoice            scored 5/6  1.86s
FATURA-T02-I001    type=invoice            scored 5/6  1.95s
FATURA-T02-I002    type=invoice            scored 5/6  2.02s
FATURA-T02-I003    type=invoice            scored 5/6  1.95s
FATURA-T02-I004    type=invoice            scored 5/6  1.98s
FATURA-T02-I005    type=invoice            scored 5/6  1.96s
FATURA-T02-I006    type=invoice            scored 5/6  2.06s
FATURA-T02-I007    type=invoice            scored 5/6  1.87s
FATURA-T02-I008    type=invoice            scored 5/6  1.81s
FATURA-T02-I009    type=invoice            scored 5/6  1.85s
FATURA-T02-I010    type=invoice            scored 5/6  1.84s
FATURA-T02-I011    type=invoice            scored 5/6  1.79s
FATURA-T02-I012    type=invoice            scored 5/6  1.88s
FATURA-T02-I013    type=invoice            scored 5/6  2.07s
FATURA-T02-I014    type=invoice            scored 5/6  1.86s
FATURA-T02-I015    type=invoice            scored 5/6  1.79s
FATURA-T02-I016    type=invoice            scored 5/6  2.05s
FATURA-T02-I017    type=invoice            scored 5/6  1.86s
FATURA-T02-I018    type=invoice            scored 5/6  1.92s
FATURA-T02-I019    type=invoice            scored 5/6  2.03s
FATURA-T02-I020    type=invoice            scored 5/6  1.95s
FATURA-T02-I021    type=invoice            scored 5/6  1.69s
FATURA-T02-I022    type=invoice            scored 5/6  1.95s
FATURA-T02-I023    type=invoice            scored 5/6  1.89s
FATURA-T02-I024    type=invoice            scored 5/6  2.06s
FATURA-T02-I025    type=invoice            scored 5/6  1.91s
FATURA-T02-I026    type=invoice            scored 5/6  1.83s
FATURA-T02-I027    type=invoice            scored 5/6  1.90s
FATURA-T02-I028    type=invoice            scored 5/6  1.81s
FATURA-T02-I029    type=invoice            scored 5/6  1.82s
FATURA-T02-I030    type=invoice            scored 5/6  1.80s
FATURA-T02-I031    type=invoice            scored 5/6  1.93s
FATURA-T02-I032    type=invoice            scored 5/6  1.78s
FATURA-T02-I033    type=invoice            scored 5/6  1.80s
FATURA-T02-I034    type=invoice            scored 5/6  1.96s
FATURA-T02-I035    type=invoice            scored 5/6  2.13s
FATURA-T02-I036    type=invoice            scored 5/6  2.00s
FATURA-T02-I037    type=invoice            scored 5/6  2.02s
FATURA-T02-I038    type=invoice            scored 5/6  2.03s
FATURA-T02-I039    type=invoice            scored 5/6  2.01s
FATURA-T02-I040    type=invoice            scored 5/6  1.82s
FATURA-T02-I041    type=invoice            scored 5/6  2.02s
FATURA-T02-I042    type=invoice            scored 5/6  1.95s
FATURA-T02-I043    type=invoice            scored 5/6  1.93s
FATURA-T02-I044    type=invoice            scored 5/6  1.73s
FATURA-T02-I045    type=invoice            scored 5/6  1.92s
FATURA-T02-I046    type=invoice            scored 5/6  2.18s
FATURA-T02-I047    type=invoice            scored 5/6  1.83s
FATURA-T02-I048    type=invoice            scored 5/6  2.14s
FATURA-T02-I049    type=invoice            scored 5/6  2.00s
FATURA-T02-I050    type=invoice            scored 5/6  1.83s
FATURA-T02-I051    type=invoice            scored 5/6  1.95s
FATURA-T02-I052    type=invoice            scored 5/6  1.92s
FATURA-T02-I053    type=invoice            scored 5/6  1.81s
FATURA-T02-I054    type=invoice            scored 5/6  1.87s
FATURA-T02-I055    type=invoice            scored 5/6  1.88s
FATURA-T02-I056    type=invoice            scored 5/6  1.88s
FATURA-T02-I057    type=invoice            scored 5/6  1.87s
FATURA-T02-I058    type=invoice            scored 5/6  1.89s
FATURA-T02-I059    type=invoice            scored 5/6  1.80s
FATURA-T02-I060    type=invoice            scored 5/6  1.94s
FATURA-T02-I061    type=invoice            scored 5/6  1.96s
FATURA-T02-I062    type=invoice            scored 5/6  1.90s
FATURA-T02-I063    type=invoice            scored 5/6  2.03s
FATURA-T02-I064    type=invoice            scored 5/6  1.84s
FATURA-T02-I065    type=invoice            scored 5/6  1.97s
FATURA-T02-I066    type=invoice            scored 5/6  1.96s
FATURA-T02-I067    type=invoice            scored 5/6  2.07s
FATURA-T02-I068    type=invoice            scored 5/6  1.90s
FATURA-T02-I069    type=invoice            scored 5/6  1.91s
FATURA-T02-I070    type=invoice            scored 5/6  1.79s
FATURA-T02-I071    type=invoice            scored 5/6  1.93s
FATURA-T02-I072    type=invoice            scored 5/6  1.77s
FATURA-T02-I073    type=invoice            scored 5/6  1.89s
FATURA-T02-I074    type=invoice            scored 5/6  1.98s
FATURA-T02-I075    type=invoice            scored 5/6  1.76s
FATURA-T02-I076    type=invoice            scored 5/6  1.96s
FATURA-T02-I077    type=invoice            scored 5/6  1.91s
FATURA-T02-I078    type=invoice            scored 5/6  1.82s
FATURA-T02-I079    type=invoice            scored 5/6  1.83s
FATURA-T02-I080    type=invoice            scored 5/6  1.78s
FATURA-T02-I081    type=invoice            scored 5/6  1.99s
FATURA-T02-I082    type=invoice            scored 5/6  1.89s
FATURA-T02-I083    type=invoice            scored 5/6  2.09s
FATURA-T02-I084    type=invoice            scored 5/6  1.97s
FATURA-T02-I085    type=invoice            scored 5/6  2.10s
FATURA-T02-I086    type=invoice            scored 5/6  2.07s
FATURA-T02-I087    type=invoice            scored 5/6  1.99s
FATURA-T02-I088    type=invoice            scored 5/6  1.95s
FATURA-T02-I089    type=invoice            scored 5/6  1.68s
FATURA-T02-I090    type=invoice            scored 5/6  1.76s
FATURA-T02-I091    type=invoice            scored 5/6  1.74s
FATURA-T02-I092    type=invoice            scored 5/6  1.74s
FATURA-T02-I093    type=invoice            scored 5/6  2.15s
FATURA-T02-I094    type=invoice            scored 5/6  1.97s
FATURA-T02-I095    type=invoice            scored 5/6  1.85s
FATURA-T02-I096    type=invoice            scored 5/6  1.95s
FATURA-T02-I097    type=invoice            scored 5/6  1.84s
FATURA-T02-I098    type=invoice            scored 5/6  1.96s
FATURA-T02-I099    type=invoice            scored 5/6  1.95s
FATURA-T02-I100    type=invoice            scored 5/6  1.96s
FATURA-T02-I101    type=invoice            scored 5/6  1.69s
FATURA-T02-I102    type=invoice            scored 5/6  1.83s
FATURA-T02-I103    type=invoice            scored 5/6  1.89s
FATURA-T02-I104    type=invoice            scored 5/6  1.84s
FATURA-T02-I105    type=invoice            scored 5/6  1.98s
FATURA-T02-I106    type=invoice            scored 5/6  1.92s
FATURA-T02-I107    type=invoice            scored 5/6  1.91s
FATURA-T02-I108    type=invoice            scored 5/6  1.86s
FATURA-T02-I109    type=invoice            scored 5/6  1.86s
FATURA-T02-I110    type=invoice            scored 5/6  1.85s
FATURA-T02-I111    type=invoice            scored 5/6  1.78s
FATURA-T02-I112    type=invoice            scored 5/6  1.78s
FATURA-T02-I113    type=invoice            scored 5/6  1.94s
FATURA-T02-I114    type=invoice            scored 5/6  1.78s
FATURA-T02-I115    type=invoice            scored 5/6  1.92s
FATURA-T02-I116    type=invoice            scored 5/6  1.76s
FATURA-T02-I117    type=invoice            scored 5/6  2.03s
FATURA-T02-I118    type=invoice            scored 5/6  1.90s
FATURA-T02-I119    type=invoice            scored 5/6  1.82s
FATURA-T02-I120    type=invoice            scored 5/6  2.09s
FATURA-T02-I121    type=invoice            scored 5/6  1.93s
FATURA-T02-I122    type=invoice            scored 5/6  1.94s
FATURA-T02-I123    type=invoice            scored 5/6  1.95s
FATURA-T02-I124    type=invoice            scored 5/6  1.77s
FATURA-T02-I125    type=invoice            scored 5/6  1.72s
FATURA-T02-I126    type=invoice            scored 5/6  1.95s
FATURA-T02-I127    type=invoice            scored 5/6  1.83s
FATURA-T02-I128    type=invoice            scored 5/6  2.01s
FATURA-T02-I129    type=invoice            scored 5/6  1.86s
FATURA-T02-I130    type=invoice            scored 5/6  1.84s
FATURA-T02-I131    type=invoice            scored 5/6  2.11s
FATURA-T02-I132    type=invoice            scored 5/6  2.11s
FATURA-T02-I133    type=invoice            scored 5/6  1.87s
FATURA-T02-I134    type=invoice            scored 5/6  1.75s
FATURA-T02-I135    type=invoice            scored 5/6  1.90s
FATURA-T02-I136    type=invoice            scored 5/6  1.87s
FATURA-T02-I137    type=invoice            scored 5/6  2.03s
FATURA-T02-I138    type=invoice            scored 5/6  1.98s
FATURA-T02-I139    type=invoice            scored 5/6  1.99s
FATURA-T02-I140    type=invoice            scored 5/6  2.14s
FATURA-T02-I141    type=invoice            scored 5/6  2.05s
FATURA-T02-I142    type=invoice            scored 5/6  1.81s
FATURA-T02-I143    type=invoice            scored 5/6  1.94s
FATURA-T02-I144    type=invoice            scored 5/6  1.85s
FATURA-T02-I145    type=invoice            scored 5/6  1.91s
FATURA-T02-I146    type=invoice            scored 5/6  1.84s
FATURA-T02-I147    type=invoice            scored 5/6  1.79s
FATURA-T02-I148    type=invoice            scored 5/6  1.86s
FATURA-T02-I149    type=invoice            scored 5/6  1.76s
FATURA-T03-I000    type=invoice            scored 8/8  2.50s
FATURA-T03-I001    type=invoice            scored 9/9  2.03s
FATURA-T03-I002    type=invoice            scored 9/9  2.14s
FATURA-T03-I003    type=invoice            scored 9/9  2.31s
FATURA-T03-I004    type=invoice            scored 9/9  2.34s
FATURA-T03-I005    type=invoice            scored 9/9  1.99s
FATURA-T03-I006    type=invoice            scored 9/9  2.02s
FATURA-T03-I007    type=invoice            scored 8/8  2.05s
FATURA-T03-I008    type=invoice            scored 9/9  1.82s
FATURA-T03-I009    type=invoice            scored 9/9  2.13s
FATURA-T03-I010    type=invoice            scored 9/9  2.08s
FATURA-T03-I011    type=invoice            scored 9/9  2.16s
FATURA-T03-I012    type=invoice            scored 8/8  2.25s
FATURA-T03-I013    type=invoice            scored 8/8  2.04s
FATURA-T03-I014    type=invoice            scored 9/9  1.90s
FATURA-T03-I015    type=invoice            scored 9/9  2.06s
FATURA-T03-I016    type=invoice            scored 9/9  1.97s
FATURA-T03-I017    type=invoice            scored 9/9  2.02s
FATURA-T03-I018    type=invoice            scored 8/8  2.13s
FATURA-T03-I019    type=invoice            scored 9/9  2.51s
FATURA-T03-I020    type=invoice            scored 8/8  2.30s
FATURA-T03-I021    type=invoice            scored 8/8  1.89s
FATURA-T03-I022    type=invoice            scored 9/9  1.94s
FATURA-T03-I023    type=invoice            scored 9/9  2.15s
FATURA-T03-I024    type=invoice            scored 9/9  2.22s
FATURA-T03-I025    type=invoice            scored 8/8  1.90s
FATURA-T03-I026    type=invoice            scored 8/8  2.19s
FATURA-T03-I027    type=invoice            scored 9/9  2.08s
FATURA-T03-I028    type=invoice            scored 9/9  1.84s
FATURA-T03-I029    type=invoice            scored 9/9  2.13s
FATURA-T03-I030    type=invoice            scored 8/8  2.23s
FATURA-T03-I031    type=invoice            scored 9/9  2.21s
FATURA-T03-I032    type=invoice            scored 9/9  2.21s
FATURA-T03-I033    type=invoice            scored 9/9  2.37s
FATURA-T03-I034    type=invoice            scored 9/9  2.18s
FATURA-T03-I035    type=invoice            scored 9/9  2.16s
FATURA-T03-I036    type=invoice            scored 8/9  1.95s
FATURA-T03-I037    type=invoice            scored 9/9  2.32s
FATURA-T03-I038    type=invoice            scored 9/9  1.86s
FATURA-T03-I039    type=invoice            scored 9/9  1.97s
FATURA-T03-I040    type=invoice            scored 9/9  2.11s
FATURA-T03-I041    type=invoice            scored 9/9  1.99s
FATURA-T03-I042    type=invoice            scored 9/9  2.19s
FATURA-T03-I043    type=invoice            scored 9/9  2.13s
FATURA-T03-I044    type=invoice            scored 9/9  2.09s
FATURA-T03-I045    type=invoice            scored 9/9  2.19s
FATURA-T03-I046    type=invoice            scored 9/9  2.34s
FATURA-T03-I047    type=invoice            scored 9/9  2.42s
FATURA-T03-I048    type=invoice            scored 8/8  2.37s
FATURA-T03-I049    type=invoice            scored 8/8  2.03s
FATURA-T03-I050    type=invoice            scored 9/9  2.29s
FATURA-T03-I051    type=invoice            scored 9/9  2.21s
FATURA-T03-I052    type=invoice            scored 9/9  1.91s
FATURA-T03-I053    type=invoice            scored 8/9  2.26s
FATURA-T03-I054    type=invoice            scored 9/9  2.18s
FATURA-T03-I055    type=invoice            scored 8/8  2.24s
FATURA-T03-I056    type=invoice            scored 9/9  2.05s
FATURA-T03-I057    type=invoice            scored 9/9  1.89s
FATURA-T03-I058    type=invoice            scored 9/9  1.61s
FATURA-T03-I059    type=invoice            scored 8/8  444.67s
FATURA-T03-I060    type=invoice            scored 9/9  2.31s
FATURA-T03-I061    type=invoice            scored 9/9  1.77s
FATURA-T03-I062    type=invoice            scored 9/9  2.02s
FATURA-T03-I063    type=invoice            scored 9/9  1.58s
FATURA-T03-I064    type=invoice            scored 9/9  1.38s
FATURA-T03-I065    type=invoice            scored 9/9  1.47s
FATURA-T03-I066    type=invoice            scored 8/8  1.33s
FATURA-T03-I067    type=invoice            scored 9/9  1.59s
FATURA-T03-I068    type=invoice            scored 8/8  1.55s
FATURA-T03-I069    type=invoice            scored 9/9  1.48s
FATURA-T03-I070    type=invoice            scored 9/9  1.40s
FATURA-T03-I071    type=invoice            scored 9/9  1.49s
FATURA-T03-I072    type=invoice            scored 9/9  1.40s
FATURA-T03-I073    type=invoice            scored 9/9  1.40s
FATURA-T03-I074    type=invoice            scored 9/9  1.59s
FATURA-T03-I075    type=invoice            scored 9/9  1.54s
FATURA-T03-I076    type=invoice            scored 8/8  1.38s
FATURA-T03-I077    type=invoice            scored 9/9  1.44s
FATURA-T03-I078    type=invoice            scored 9/9  1.57s
FATURA-T03-I079    type=invoice            scored 9/9  1.78s
FATURA-T03-I080    type=invoice            scored 9/9  1.87s
FATURA-T03-I081    type=invoice            scored 9/9  2.12s
FATURA-T03-I082    type=invoice            scored 8/9  1.36s
FATURA-T03-I083    type=invoice            scored 9/9  1.46s
FATURA-T03-I084    type=invoice            scored 9/9  1.58s
FATURA-T03-I085    type=invoice            scored 8/8  1.59s
FATURA-T03-I086    type=invoice            scored 8/8  1.48s
FATURA-T03-I087    type=invoice            scored 9/9  1.35s
FATURA-T03-I088    type=invoice            scored 8/8  1.45s
FATURA-T03-I089    type=invoice            scored 9/9  1.44s
FATURA-T03-I090    type=invoice            scored 9/9  1.24s
FATURA-T03-I091    type=invoice            scored 9/9  1.54s
FATURA-T03-I092    type=invoice            scored 9/9  1.24s
FATURA-T03-I093    type=invoice            scored 9/9  1.20s
FATURA-T03-I094    type=invoice            scored 9/9  1.19s
FATURA-T03-I095    type=invoice            scored 9/9  1.36s
FATURA-T03-I096    type=invoice            scored 9/9  1.24s
FATURA-T03-I097    type=invoice            scored 8/8  1.37s
FATURA-T03-I098    type=invoice            scored 8/8  1.22s
FATURA-T03-I099    type=invoice            scored 9/9  1.31s
FATURA-T03-I100    type=invoice            scored 9/9  1.31s
FATURA-T03-I101    type=invoice            scored 8/8  1.22s
FATURA-T03-I102    type=invoice            scored 8/8  1.39s
FATURA-T03-I103    type=invoice            scored 9/9  1.28s
FATURA-T03-I104    type=invoice            scored 9/9  1.24s
FATURA-T03-I105    type=invoice            scored 9/9  1.31s
FATURA-T03-I106    type=invoice            scored 9/9  1.33s
FATURA-T03-I107    type=invoice            scored 9/9  1.39s
FATURA-T03-I108    type=invoice            scored 8/8  1.24s
FATURA-T03-I109    type=invoice            scored 9/9  1.26s
FATURA-T03-I110    type=invoice            scored 9/9  1.19s
FATURA-T03-I111    type=invoice            scored 9/9  1.12s
FATURA-T03-I112    type=invoice            scored 9/9  1.35s
FATURA-T03-I113    type=invoice            scored 7/8  1.30s
FATURA-T03-I114    type=invoice            scored 9/9  1.54s
FATURA-T03-I115    type=invoice            scored 9/9  1.39s
FATURA-T03-I116    type=invoice            scored 9/9  1.20s
FATURA-T03-I117    type=invoice            scored 9/9  1.29s
FATURA-T03-I118    type=invoice            scored 9/9  1.33s
FATURA-T03-I119    type=invoice            scored 8/8  1.42s
FATURA-T03-I120    type=invoice            scored 8/8  1.18s
FATURA-T03-I121    type=invoice            scored 9/9  1.25s
FATURA-T03-I122    type=invoice            scored 9/9  1.82s
FATURA-T03-I123    type=invoice            scored 9/9  2.46s
FATURA-T03-I124    type=invoice            scored 9/9  2.11s
FATURA-T03-I125    type=invoice            scored 9/9  1.92s
FATURA-T03-I126    type=invoice            scored 8/8  2.32s
FATURA-T03-I127    type=invoice            scored 9/9  1.87s
FATURA-T03-I128    type=invoice            scored 9/9  1.80s
FATURA-T03-I129    type=invoice            scored 9/9  2.14s
FATURA-T03-I130    type=invoice            scored 8/8  2.01s
FATURA-T03-I131    type=invoice            scored 9/9  1.98s
FATURA-T03-I132    type=invoice            scored 9/9  1.79s
FATURA-T03-I133    type=invoice            scored 8/8  2.02s
FATURA-T03-I134    type=invoice            scored 9/9  2.00s
FATURA-T03-I135    type=invoice            scored 9/9  2.04s
FATURA-T03-I136    type=invoice            scored 9/9  2.04s
FATURA-T03-I137    type=invoice            scored 9/9  2.04s
FATURA-T03-I138    type=invoice            scored 9/9  2.15s
FATURA-T03-I139    type=invoice            scored 9/9  2.36s
FATURA-T03-I140    type=invoice            scored 8/8  1.88s
FATURA-T03-I141    type=invoice            scored 9/9  2.15s
FATURA-T03-I142    type=invoice            scored 9/9  2.04s
FATURA-T03-I143    type=invoice            scored 9/9  1.77s
FATURA-T03-I144    type=invoice            scored 9/9  2.03s
FATURA-T03-I145    type=invoice            scored 9/9  2.24s
FATURA-T03-I146    type=invoice            scored 8/8  2.18s
FATURA-T03-I147    type=invoice            scored 8/8  2.22s
FATURA-T03-I148    type=invoice            scored 9/9  2.27s
FATURA-T03-I149    type=invoice            scored 8/8  1.89s
FATURA-T04-I000    type=invoice            scored 5/5  1.78s
FATURA-T04-I001    type=invoice            scored 5/5  1.86s
FATURA-T04-I002    type=invoice            scored 5/5  1.83s
FATURA-T04-I003    type=invoice            scored 5/5  1.87s
FATURA-T04-I004    type=invoice            scored 5/5  1.98s
FATURA-T04-I005    type=invoice            scored 5/5  1.91s
FATURA-T04-I006    type=invoice            scored 5/5  1.84s
FATURA-T04-I007    type=invoice            scored 5/5  1.83s
FATURA-T04-I008    type=invoice            scored 5/5  1.96s
FATURA-T04-I009    type=invoice            scored 5/5  1.80s
FATURA-T04-I010    type=invoice            scored 5/5  1.76s
FATURA-T04-I011    type=invoice            scored 5/5  1.82s
FATURA-T04-I012    type=invoice            scored 5/5  1.88s
FATURA-T04-I013    type=invoice            scored 5/5  1.88s
FATURA-T04-I014    type=invoice            scored 5/5  2.10s
FATURA-T04-I015    type=invoice            scored 5/5  1.81s
FATURA-T04-I016    type=invoice            scored 5/5  1.91s
FATURA-T04-I017    type=invoice            scored 5/5  1.84s
FATURA-T04-I018    type=invoice            scored 5/5  1.70s
FATURA-T04-I019    type=invoice            scored 5/5  1.88s
FATURA-T04-I020    type=invoice            scored 5/5  1.93s
FATURA-T04-I021    type=invoice            scored 4/5  1.89s
FATURA-T04-I022    type=invoice            scored 5/5  2.05s
FATURA-T04-I023    type=invoice            scored 5/5  2.07s
FATURA-T04-I024    type=invoice            scored 5/5  2.07s
FATURA-T04-I025    type=invoice            scored 5/5  2.09s
FATURA-T04-I026    type=invoice            scored 5/5  2.03s
FATURA-T04-I027    type=invoice            scored 5/5  1.70s
FATURA-T04-I028    type=invoice            scored 5/5  1.94s
FATURA-T04-I029    type=invoice            scored 5/5  1.97s
FATURA-T04-I030    type=invoice            scored 5/5  1.93s
FATURA-T04-I031    type=invoice            scored 5/5  2.12s
FATURA-T04-I032    type=invoice            scored 5/5  1.90s
FATURA-T04-I033    type=invoice            scored 5/5  1.77s
FATURA-T04-I034    type=invoice            scored 5/5  2.07s
FATURA-T04-I035    type=invoice            scored 5/5  1.71s
FATURA-T04-I036    type=invoice            scored 5/5  1.62s
FATURA-T04-I037    type=invoice            scored 5/5  2.03s
FATURA-T04-I038    type=invoice            scored 5/5  1.85s
FATURA-T04-I039    type=invoice            scored 5/5  1.82s
FATURA-T04-I040    type=invoice            scored 4/5  1.85s
FATURA-T04-I041    type=invoice            scored 5/5  1.78s
FATURA-T04-I042    type=invoice            scored 5/5  1.95s
FATURA-T04-I043    type=invoice            scored 5/5  1.90s
FATURA-T04-I044    type=invoice            scored 5/5  1.84s
FATURA-T04-I045    type=invoice            scored 5/5  1.92s
FATURA-T04-I046    type=invoice            scored 5/5  2.05s
FATURA-T04-I047    type=invoice            scored 5/5  2.28s
FATURA-T04-I048    type=invoice            scored 5/5  2.20s
FATURA-T04-I049    type=invoice            scored 5/5  2.02s
FATURA-T04-I050    type=invoice            scored 5/5  2.07s
FATURA-T04-I051    type=invoice            scored 5/5  1.45s
FATURA-T04-I052    type=invoice            scored 5/5  1.50s
FATURA-T04-I053    type=invoice            scored 5/5  1.66s
FATURA-T04-I054    type=invoice            scored 5/5  1.72s
FATURA-T04-I055    type=invoice            scored 5/5  2.01s
FATURA-T04-I056    type=invoice            scored 5/5  2.01s
FATURA-T04-I057    type=invoice            scored 5/5  1.79s
FATURA-T04-I058    type=invoice            scored 5/5  1.64s
FATURA-T04-I059    type=invoice            scored 5/5  1.73s
FATURA-T04-I060    type=invoice            scored 5/5  2.08s
FATURA-T04-I061    type=invoice            scored 5/5  1.82s
FATURA-T04-I062    type=invoice            scored 5/5  1.88s
FATURA-T04-I063    type=invoice            scored 5/5  1.83s
FATURA-T04-I064    type=invoice            scored 5/5  1.92s
FATURA-T04-I065    type=invoice            scored 5/5  2.06s
FATURA-T04-I066    type=invoice            scored 5/5  2.16s
FATURA-T04-I067    type=invoice            scored 5/5  1.80s
FATURA-T04-I068    type=invoice            scored 5/5  1.88s
FATURA-T04-I069    type=invoice            scored 5/5  2.11s
FATURA-T04-I070    type=invoice            scored 5/5  2.16s
FATURA-T04-I071    type=invoice            scored 5/5  1.85s
FATURA-T04-I072    type=invoice            scored 5/5  1.39s
FATURA-T04-I073    type=invoice            scored 5/5  1.63s
FATURA-T04-I074    type=invoice            scored 5/5  1.52s
FATURA-T04-I075    type=invoice            scored 5/5  1.73s
FATURA-T04-I076    type=invoice            scored 5/5  1.85s
FATURA-T04-I077    type=invoice            scored 5/5  1.92s
FATURA-T04-I078    type=invoice            scored 5/5  1.78s
FATURA-T04-I079    type=invoice            scored 5/5  1.79s
FATURA-T04-I080    type=invoice            scored 5/5  1.77s
FATURA-T04-I081    type=invoice            scored 5/5  2.03s
FATURA-T04-I082    type=invoice            scored 5/5  1.91s
FATURA-T04-I083    type=invoice            scored 5/5  1.83s
FATURA-T04-I084    type=invoice            scored 5/5  1.77s
FATURA-T04-I085    type=invoice            scored 5/5  2.00s
FATURA-T04-I086    type=invoice            scored 4/5  1.88s
FATURA-T04-I087    type=invoice            scored 5/5  2.17s
FATURA-T04-I088    type=invoice            scored 5/5  1.93s
FATURA-T04-I089    type=invoice            scored 5/5  1.98s
FATURA-T04-I090    type=invoice            scored 5/5  1.83s
FATURA-T04-I091    type=invoice            scored 5/5  1.71s
FATURA-T04-I092    type=invoice            scored 5/5  2.02s
FATURA-T04-I093    type=invoice            scored 5/5  1.88s
FATURA-T04-I094    type=invoice            scored 5/5  2.04s
FATURA-T04-I095    type=invoice            scored 5/5  1.89s
FATURA-T04-I096    type=invoice            scored 5/5  1.92s
FATURA-T04-I097    type=invoice            scored 5/5  1.64s
FATURA-T04-I098    type=invoice            scored 5/5  1.68s
FATURA-T04-I099    type=invoice            scored 5/5  1.62s
FATURA-T04-I100    type=invoice            scored 5/5  1.96s
FATURA-T04-I101    type=invoice            scored 5/5  1.97s
FATURA-T04-I102    type=invoice            scored 5/5  1.69s
FATURA-T04-I103    type=invoice            scored 5/5  1.75s
FATURA-T04-I104    type=invoice            scored 5/5  1.86s
FATURA-T04-I105    type=invoice            scored 5/5  1.80s
FATURA-T04-I106    type=invoice            scored 5/5  1.63s
FATURA-T04-I107    type=invoice            scored 5/5  1.99s
FATURA-T04-I108    type=invoice            scored 5/5  1.76s
FATURA-T04-I109    type=invoice            scored 5/5  1.83s
FATURA-T04-I110    type=invoice            scored 5/5  1.78s
FATURA-T04-I111    type=invoice            scored 5/5  2.01s
FATURA-T04-I112    type=invoice            scored 5/5  2.02s
FATURA-T04-I113    type=invoice            scored 5/5  1.87s
FATURA-T04-I114    type=invoice            scored 5/5  1.82s
FATURA-T04-I115    type=invoice            scored 5/5  1.72s
FATURA-T04-I116    type=invoice            scored 5/5  1.78s
FATURA-T04-I117    type=invoice            scored 5/5  1.69s
FATURA-T04-I118    type=invoice            scored 5/5  1.62s
FATURA-T04-I119    type=invoice            scored 5/5  1.94s
FATURA-T04-I120    type=invoice            scored 5/5  1.83s
FATURA-T04-I121    type=invoice            scored 5/5  1.67s
FATURA-T04-I122    type=invoice            scored 5/5  1.71s
FATURA-T04-I123    type=invoice            scored 5/5  1.79s
FATURA-T04-I124    type=invoice            scored 5/5  1.79s
FATURA-T04-I125    type=invoice            scored 5/5  1.97s
FATURA-T04-I126    type=invoice            scored 5/5  1.70s
FATURA-T04-I127    type=invoice            scored 5/5  1.98s
FATURA-T04-I128    type=invoice            scored 5/5  1.73s
FATURA-T04-I129    type=invoice            scored 5/5  1.95s
FATURA-T04-I130    type=invoice            scored 5/5  1.79s
FATURA-T04-I131    type=invoice            scored 5/5  1.83s
FATURA-T04-I132    type=invoice            scored 5/5  1.86s
FATURA-T04-I133    type=invoice            scored 4/5  1.81s
FATURA-T04-I134    type=invoice            scored 5/5  1.74s
FATURA-T04-I135    type=invoice            scored 5/5  1.92s
FATURA-T04-I136    type=invoice            scored 5/5  2.04s
FATURA-T04-I137    type=invoice            scored 5/5  1.84s
FATURA-T04-I138    type=invoice            scored 5/5  1.84s
FATURA-T04-I139    type=invoice            scored 5/5  1.73s
FATURA-T04-I140    type=invoice            scored 5/5  1.72s
FATURA-T04-I141    type=invoice            scored 5/5  1.90s
FATURA-T04-I142    type=invoice            scored 5/5  1.65s
FATURA-T04-I143    type=invoice            scored 5/5  1.91s
FATURA-T04-I144    type=invoice            scored 5/5  1.84s
FATURA-T04-I145    type=invoice            scored 5/5  1.87s
FATURA-T04-I146    type=invoice            scored 5/5  1.95s
FATURA-T04-I147    type=invoice            scored 5/5  1.73s
FATURA-T04-I148    type=invoice            scored 5/5  2.02s
FATURA-T04-I149    type=invoice            scored 5/5  1.56s
FATURA-T05-I000    type=invoice            scored 7/8  1.99s
FATURA-T05-I001    type=invoice            scored 5/7  2.04s
FATURA-T05-I002    type=invoice            scored 7/8  2.04s
FATURA-T05-I003    type=invoice            scored 5/7  1.97s
FATURA-T05-I004    type=invoice            scored 7/8  2.39s
FATURA-T05-I005    type=invoice            scored 7/8  2.35s
FATURA-T05-I006    type=invoice            scored 4/7  1.97s
FATURA-T05-I007    type=invoice            scored 7/8  2.02s
FATURA-T05-I008    type=invoice            scored 7/8  2.00s
FATURA-T05-I009    type=invoice            scored 7/8  1.87s
FATURA-T05-I010    type=invoice            scored 7/8  2.04s
FATURA-T05-I011    type=invoice            scored 7/8  2.05s
FATURA-T05-I012    type=invoice            scored 7/8  2.12s
FATURA-T05-I013    type=invoice            scored 7/8  2.26s
FATURA-T05-I014    type=invoice            scored 5/7  2.07s
FATURA-T05-I015    type=invoice            scored 7/8  1.99s
FATURA-T05-I016    type=invoice            scored 7/8  2.19s
FATURA-T05-I017    type=invoice            scored 5/7  2.02s
FATURA-T05-I018    type=invoice            scored 7/8  2.02s
FATURA-T05-I019    type=invoice            scored 7/8  1.92s
FATURA-T05-I020    type=invoice            scored 7/8  2.14s
FATURA-T05-I021    type=invoice            scored 7/8  1.88s
FATURA-T05-I022    type=invoice            scored 5/7  2.18s
FATURA-T05-I023    type=invoice            scored 5/7  1.88s
FATURA-T05-I024    type=invoice            scored 7/8  1.93s
FATURA-T05-I025    type=invoice            scored 7/8  2.00s
FATURA-T05-I026    type=invoice            scored 5/7  2.42s
FATURA-T05-I027    type=invoice            scored 6/7  2.30s
FATURA-T05-I028    type=invoice            scored 7/8  2.07s
FATURA-T05-I029    type=invoice            scored 7/8  2.08s
FATURA-T05-I030    type=invoice            scored 5/7  2.07s
FATURA-T05-I031    type=invoice            scored 6/7  2.08s
FATURA-T05-I032    type=invoice            scored 6/7  1.97s
FATURA-T05-I033    type=invoice            scored 7/8  2.09s
FATURA-T05-I034    type=invoice            scored 7/8  1.98s
FATURA-T05-I035    type=invoice            scored 7/8  1.96s
FATURA-T05-I036    type=invoice            scored 7/8  2.03s
FATURA-T05-I037    type=invoice            scored 7/8  1.91s
FATURA-T05-I038    type=invoice            scored 7/8  2.25s
FATURA-T05-I039    type=invoice            scored 7/8  2.24s
FATURA-T05-I040    type=invoice            scored 5/7  1.84s
FATURA-T05-I041    type=invoice            scored 7/8  2.10s
FATURA-T05-I042    type=invoice            scored 7/8  2.33s
FATURA-T05-I043    type=invoice            scored 7/8  2.12s
FATURA-T05-I044    type=invoice            scored 7/8  2.14s
FATURA-T05-I045    type=invoice            scored 5/7  1.98s
FATURA-T05-I046    type=invoice            scored 6/7  2.23s
FATURA-T05-I047    type=invoice            scored 7/8  2.37s
FATURA-T05-I048    type=invoice            scored 7/8  2.26s
FATURA-T05-I049    type=invoice            scored 7/8  2.15s
FATURA-T05-I050    type=invoice            scored 7/8  2.15s
FATURA-T05-I051    type=invoice            scored 7/8  2.10s
FATURA-T05-I052    type=invoice            scored 7/8  2.32s
FATURA-T05-I053    type=invoice            scored 7/8  2.12s
FATURA-T05-I054    type=invoice            scored 5/7  2.21s
FATURA-T05-I055    type=invoice            scored 7/8  2.40s
FATURA-T05-I056    type=invoice            scored 7/8  2.53s
FATURA-T05-I057    type=invoice            scored 7/8  2.30s
FATURA-T05-I058    type=invoice            scored 7/8  2.13s
FATURA-T05-I059    type=invoice            scored 7/8  2.14s
FATURA-T05-I060    type=invoice            scored 7/8  2.22s
FATURA-T05-I061    type=invoice            scored 5/7  1.97s
FATURA-T05-I062    type=invoice            scored 7/8  2.10s
FATURA-T05-I063    type=invoice            scored 7/8  1.96s
FATURA-T05-I064    type=invoice            scored 7/8  2.47s
FATURA-T05-I065    type=invoice            scored 5/7  2.14s
FATURA-T05-I066    type=invoice            scored 7/8  2.37s
FATURA-T05-I067    type=invoice            scored 7/8  2.50s
FATURA-T05-I068    type=invoice            scored 6/7  2.43s
FATURA-T05-I069    type=invoice            scored 5/7  2.10s
FATURA-T05-I070    type=invoice            scored 6/7  2.28s
FATURA-T05-I071    type=invoice            scored 7/8  2.17s
FATURA-T05-I072    type=invoice            scored 7/8  2.21s
FATURA-T05-I073    type=invoice            scored 7/8  2.42s
FATURA-T05-I074    type=invoice            scored 5/7  2.39s
FATURA-T05-I075    type=invoice            scored 7/8  2.08s
FATURA-T05-I076    type=invoice            scored 7/8  2.11s
FATURA-T05-I077    type=invoice            scored 7/8  2.20s
FATURA-T05-I078    type=invoice            scored 7/8  2.51s
FATURA-T05-I079    type=invoice            scored 7/8  2.38s
FATURA-T05-I080    type=unknown            scored 0/8  2.46s
FATURA-T05-I081    type=invoice            scored 7/8  2.49s
FATURA-T05-I082    type=invoice            scored 7/8  2.15s
FATURA-T05-I083    type=invoice            scored 5/7  2.45s
FATURA-T05-I084    type=invoice            scored 5/7  2.31s
FATURA-T05-I085    type=invoice            scored 7/8  2.25s
FATURA-T05-I086    type=invoice            scored 7/8  2.51s
FATURA-T05-I087    type=invoice            scored 5/7  2.06s
FATURA-T05-I088    type=invoice            scored 7/8  2.42s
FATURA-T05-I089    type=invoice            scored 5/7  2.25s
FATURA-T05-I090    type=invoice            scored 5/7  2.00s
FATURA-T05-I091    type=invoice            scored 7/8  2.06s
FATURA-T05-I092    type=invoice            scored 7/8  2.33s
FATURA-T05-I093    type=invoice            scored 7/8  2.01s
FATURA-T05-I094    type=invoice            scored 7/8  2.15s
FATURA-T05-I095    type=invoice            scored 5/7  2.08s
FATURA-T05-I096    type=invoice            scored 7/8  2.13s
FATURA-T05-I097    type=invoice            scored 7/8  2.14s
FATURA-T05-I098    type=invoice            scored 7/8  2.20s
FATURA-T05-I099    type=invoice            scored 7/8  2.11s
FATURA-T05-I100    type=invoice            scored 6/7  2.10s
FATURA-T05-I101    type=invoice            scored 7/8  2.10s
FATURA-T05-I102    type=invoice            scored 7/8  2.18s
FATURA-T05-I103    type=invoice            scored 7/8  2.25s
FATURA-T05-I104    type=invoice            scored 5/7  2.31s
FATURA-T05-I105    type=invoice            scored 7/8  2.27s
FATURA-T05-I106    type=invoice            scored 7/8  2.23s
FATURA-T05-I107    type=invoice            scored 7/8  2.19s
FATURA-T05-I108    type=invoice            scored 7/8  2.35s
FATURA-T05-I109    type=invoice            scored 7/8  2.13s
FATURA-T05-I110    type=invoice            scored 7/8  2.05s
FATURA-T05-I111    type=invoice            scored 7/8  1.96s
FATURA-T05-I112    type=invoice            scored 5/7  1.97s
FATURA-T05-I113    type=invoice            scored 7/8  2.07s
FATURA-T05-I114    type=invoice            scored 7/8  2.12s
FATURA-T05-I115    type=invoice            scored 7/8  2.28s
FATURA-T05-I116    type=invoice            scored 7/8  2.16s
FATURA-T05-I117    type=invoice            scored 7/8  2.34s
FATURA-T05-I118    type=invoice            scored 6/7  2.40s
FATURA-T05-I119    type=invoice            scored 7/8  2.23s
FATURA-T05-I120    type=invoice            scored 5/7  2.05s
FATURA-T05-I121    type=invoice            scored 7/8  2.09s
FATURA-T05-I122    type=invoice            scored 6/7  2.22s
FATURA-T05-I123    type=invoice            scored 5/7  2.03s
FATURA-T05-I124    type=invoice            scored 5/7  2.19s
FATURA-T05-I125    type=invoice            scored 7/8  1.98s
FATURA-T05-I126    type=invoice            scored 7/8  2.11s
FATURA-T05-I127    type=invoice            scored 7/8  2.12s
FATURA-T05-I128    type=invoice            scored 7/8  2.19s
FATURA-T05-I129    type=invoice            scored 5/7  2.19s
FATURA-T05-I130    type=invoice            scored 7/8  2.09s
FATURA-T05-I131    type=invoice            scored 7/8  2.31s
FATURA-T05-I132    type=invoice            scored 7/8  2.14s
FATURA-T05-I133    type=invoice            scored 7/8  2.14s
FATURA-T05-I134    type=invoice            scored 5/7  2.22s
FATURA-T05-I135    type=invoice            scored 7/8  2.29s
FATURA-T05-I136    type=invoice            scored 5/7  2.24s
FATURA-T05-I137    type=invoice            scored 5/7  1.56s
FATURA-T05-I138    type=invoice            scored 7/8  1.76s
FATURA-T05-I139    type=invoice            scored 5/7  1.68s
FATURA-T05-I140    type=invoice            scored 7/8  1.41s
FATURA-T05-I141    type=invoice            scored 6/7  1.56s
FATURA-T05-I142    type=invoice            scored 5/7  1.42s
FATURA-T05-I143    type=invoice            scored 6/7  1.50s
FATURA-T05-I144    type=invoice            scored 7/8  1.31s
FATURA-T05-I145    type=invoice            scored 7/8  1.38s
FATURA-T05-I146    type=invoice            scored 7/8  1.41s
FATURA-T05-I147    type=invoice            scored 5/7  1.30s
FATURA-T05-I148    type=invoice            scored 5/7  1.41s
FATURA-T05-I149    type=invoice            scored 7/8  1.20s
FATURA-T06-I000    type=invoice            scored 9/9  1.40s
FATURA-T06-I001    type=invoice            scored 8/8  1.34s
FATURA-T06-I002    type=invoice            scored 9/9  1.16s
FATURA-T06-I003    type=invoice            scored 9/9  1.36s
FATURA-T06-I004    type=invoice            scored 9/9  1.21s
FATURA-T06-I005    type=invoice            scored 8/8  1.25s
FATURA-T06-I006    type=invoice            scored 8/8  1.31s
FATURA-T06-I007    type=invoice            scored 9/9  1.11s
FATURA-T06-I008    type=invoice            scored 9/9  1.27s
FATURA-T06-I009    type=invoice            scored 9/9  1.15s
FATURA-T06-I010    type=invoice            scored 9/9  1.19s
FATURA-T06-I011    type=invoice            scored 9/9  1.29s
FATURA-T06-I012    type=invoice            scored 9/9  1.31s
FATURA-T06-I013    type=invoice            scored 9/9  1.26s
FATURA-T06-I014    type=invoice            scored 8/8  1.17s
FATURA-T06-I015    type=invoice            scored 9/9  1.22s
FATURA-T06-I016    type=invoice            scored 9/9  1.58s
FATURA-T06-I017    type=invoice            scored 9/9  1.41s
FATURA-T06-I018    type=invoice            scored 9/9  1.36s
FATURA-T06-I019    type=invoice            scored 8/8  1.15s
FATURA-T06-I020    type=invoice            scored 9/9  1.30s
FATURA-T06-I021    type=invoice            scored 9/9  1.26s
FATURA-T06-I022    type=invoice            scored 8/8  1.17s
FATURA-T06-I023    type=invoice            scored 8/8  1.22s
FATURA-T06-I024    type=invoice            scored 9/9  1.26s
FATURA-T06-I025    type=invoice            scored 9/9  1.27s
FATURA-T06-I026    type=invoice            scored 8/8  1.26s
FATURA-T06-I027    type=invoice            scored 9/9  1.23s
FATURA-T06-I028    type=invoice            scored 9/9  1.12s
FATURA-T06-I029    type=invoice            scored 9/9  1.18s
FATURA-T06-I030    type=invoice            scored 8/8  1.22s
FATURA-T06-I031    type=invoice            scored 9/9  1.24s
FATURA-T06-I032    type=invoice            scored 9/9  1.28s
FATURA-T06-I033    type=invoice            scored 8/8  1.27s
FATURA-T06-I034    type=invoice            scored 8/8  1.11s
FATURA-T06-I035    type=invoice            scored 9/9  1.27s
FATURA-T06-I036    type=invoice            scored 9/9  1.11s
FATURA-T06-I037    type=invoice            scored 8/8  1.15s
FATURA-T06-I038    type=invoice            scored 9/9  1.14s
FATURA-T06-I039    type=invoice            scored 9/9  1.31s
FATURA-T06-I040    type=invoice            scored 8/8  1.31s
FATURA-T06-I041    type=invoice            scored 9/9  1.16s
FATURA-T06-I042    type=invoice            scored 8/8  1.32s
FATURA-T06-I043    type=invoice            scored 9/9  1.22s
FATURA-T06-I044    type=invoice            scored 9/9  1.14s
FATURA-T06-I045    type=invoice            scored 9/9  1.30s
FATURA-T06-I046    type=invoice            scored 8/8  1.26s
FATURA-T06-I047    type=invoice            scored 9/9  1.12s
FATURA-T06-I048    type=invoice            scored 8/8  1.29s
FATURA-T06-I049    type=invoice            scored 9/9  1.08s
FATURA-T06-I050    type=invoice            scored 9/9  1.18s
FATURA-T06-I051    type=invoice            scored 8/8  1.05s
FATURA-T06-I052    type=invoice            scored 8/8  1.21s
FATURA-T06-I053    type=invoice            scored 8/8  1.23s
FATURA-T06-I054    type=invoice            scored 9/9  1.15s
FATURA-T06-I055    type=invoice            scored 9/9  1.15s
FATURA-T06-I056    type=invoice            scored 8/8  1.04s
FATURA-T06-I057    type=invoice            scored 9/9  1.23s
FATURA-T06-I058    type=invoice            scored 9/9  1.10s
FATURA-T06-I059    type=invoice            scored 9/9  1.10s
FATURA-T06-I060    type=invoice            scored 8/9  1.20s
FATURA-T06-I061    type=invoice            scored 9/9  1.06s
FATURA-T06-I062    type=invoice            scored 8/8  1.07s
FATURA-T06-I063    type=invoice            scored 8/8  1.18s
FATURA-T06-I064    type=invoice            scored 9/9  1.08s
FATURA-T06-I065    type=invoice            scored 8/8  1.16s
FATURA-T06-I066    type=invoice            scored 8/9  1.21s
FATURA-T06-I067    type=invoice            scored 9/9  1.17s
FATURA-T06-I068    type=invoice            scored 8/8  1.16s
FATURA-T06-I069    type=invoice            scored 8/8  1.12s
FATURA-T06-I070    type=invoice            scored 9/9  1.20s
FATURA-T06-I071    type=invoice            scored 9/9  1.10s
FATURA-T06-I072    type=invoice            scored 8/8  1.04s
FATURA-T06-I073    type=invoice            scored 9/9  1.16s
FATURA-T06-I074    type=invoice            scored 8/8  1.17s
FATURA-T06-I075    type=invoice            scored 8/8  1.24s
FATURA-T06-I076    type=invoice            scored 9/9  1.27s
FATURA-T06-I077    type=invoice            scored 8/8  1.22s
FATURA-T06-I078    type=invoice            scored 8/8  1.08s
FATURA-T06-I079    type=invoice            scored 9/9  1.22s
FATURA-T06-I080    type=invoice            scored 9/9  1.20s
FATURA-T06-I081    type=invoice            scored 8/8  1.07s
FATURA-T06-I082    type=invoice            scored 9/9  1.17s
FATURA-T06-I083    type=invoice            scored 9/9  1.25s
FATURA-T06-I084    type=invoice            scored 9/9  1.29s
FATURA-T06-I085    type=invoice            scored 9/9  1.08s
FATURA-T06-I086    type=invoice            scored 9/9  1.24s
FATURA-T06-I087    type=invoice            scored 9/9  1.09s
FATURA-T06-I088    type=invoice            scored 8/8  1.05s
FATURA-T06-I089    type=invoice            scored 8/8  1.10s
FATURA-T06-I090    type=invoice            scored 9/9  1.07s
FATURA-T06-I091    type=invoice            scored 9/9  1.23s
FATURA-T06-I092    type=invoice            scored 9/9  1.06s
FATURA-T06-I093    type=invoice            scored 9/9  1.12s
FATURA-T06-I094    type=invoice            scored 9/9  1.24s
FATURA-T06-I095    type=invoice            scored 9/9  1.27s
FATURA-T06-I096    type=invoice            scored 9/9  1.04s
FATURA-T06-I097    type=invoice            scored 8/8  1.15s
FATURA-T06-I098    type=invoice            scored 9/9  1.04s
FATURA-T06-I099    type=invoice            scored 8/8  1.28s
FATURA-T06-I100    type=invoice            scored 9/9  1.13s
FATURA-T06-I101    type=invoice            scored 9/9  1.17s
FATURA-T06-I102    type=invoice            scored 9/9  1.29s
FATURA-T06-I103    type=invoice            scored 8/8  1.07s
FATURA-T06-I104    type=invoice            scored 9/9  1.10s
FATURA-T06-I105    type=invoice            scored 9/9  1.04s
FATURA-T06-I106    type=invoice            scored 9/9  1.24s
FATURA-T06-I107    type=invoice            scored 9/9  1.03s
FATURA-T06-I108    type=invoice            scored 9/9  1.09s
FATURA-T06-I109    type=invoice            scored 9/9  1.21s
FATURA-T06-I110    type=invoice            scored 9/9  1.22s
FATURA-T06-I111    type=invoice            scored 9/9  1.02s
FATURA-T06-I112    type=invoice            scored 8/8  1.25s
FATURA-T06-I113    type=invoice            scored 9/9  1.11s
FATURA-T06-I114    type=invoice            scored 8/8  1.33s
FATURA-T06-I115    type=invoice            scored 8/8  1.16s
FATURA-T06-I116    type=invoice            scored 9/9  1.05s
FATURA-T06-I117    type=invoice            scored 9/9  1.07s
FATURA-T06-I118    type=invoice            scored 9/9  1.28s
FATURA-T06-I119    type=invoice            scored 9/9  1.09s
FATURA-T06-I120    type=invoice            scored 9/9  1.06s
FATURA-T06-I121    type=invoice            scored 9/9  1.09s
FATURA-T06-I122    type=invoice            scored 9/9  1.14s
FATURA-T06-I123    type=invoice            scored 8/8  1.22s
FATURA-T06-I124    type=invoice            scored 8/9  1.26s
FATURA-T06-I125    type=invoice            scored 9/9  1.18s
FATURA-T06-I126    type=invoice            scored 9/9  1.28s
FATURA-T06-I127    type=invoice            scored 9/9  1.06s
FATURA-T06-I128    type=invoice            scored 8/8  1.04s
FATURA-T06-I129    type=invoice            scored 8/8  1.25s
FATURA-T06-I130    type=invoice            scored 9/9  1.18s
FATURA-T06-I131    type=invoice            scored 8/8  1.25s
FATURA-T06-I132    type=invoice            scored 9/9  1.11s
FATURA-T06-I133    type=invoice            scored 9/9  1.24s
FATURA-T06-I134    type=invoice            scored 8/8  1.22s
FATURA-T06-I135    type=invoice            scored 9/9  1.25s
FATURA-T06-I136    type=invoice            scored 9/9  1.08s
FATURA-T06-I137    type=invoice            scored 9/9  1.10s
FATURA-T06-I138    type=invoice            scored 9/9  1.07s
FATURA-T06-I139    type=invoice            scored 9/9  1.36s
FATURA-T06-I140    type=invoice            scored 8/8  1.10s
FATURA-T06-I141    type=invoice            scored 8/8  1.30s
FATURA-T06-I142    type=invoice            scored 9/9  1.19s
FATURA-T06-I143    type=invoice            scored 8/8  1.02s
FATURA-T06-I144    type=invoice            scored 9/9  1.19s
FATURA-T06-I145    type=invoice            scored 8/8  1.16s
FATURA-T06-I146    type=invoice            scored 9/9  1.21s
FATURA-T06-I147    type=invoice            scored 9/9  1.20s
FATURA-T06-I148    type=invoice            scored 8/8  1.04s
FATURA-T06-I149    type=invoice            scored 9/9  1.14s
FATURA-T07-I000    type=invoice            scored 7/7  1.14s
FATURA-T07-I001    type=invoice            scored 7/7  1.06s
FATURA-T07-I002    type=invoice            scored 6/7  1.02s
FATURA-T07-I003    type=invoice            scored 7/7  1.02s
FATURA-T07-I004    type=invoice            scored 7/7  1.02s
FATURA-T07-I005    type=invoice            scored 7/7  1.04s
FATURA-T07-I006    type=invoice            scored 8/8  1.02s
FATURA-T07-I007    type=invoice            scored 7/7  1.05s
FATURA-T07-I008    type=invoice            scored 7/7  1.04s
FATURA-T07-I009    type=invoice            scored 7/7  1.07s
FATURA-T07-I010    type=invoice            scored 7/7  1.04s
FATURA-T07-I011    type=invoice            scored 8/8  1.05s
FATURA-T07-I012    type=invoice            scored 7/7  1.06s
FATURA-T07-I013    type=invoice            scored 7/7  1.06s
FATURA-T07-I014    type=invoice            scored 7/7  0.99s
FATURA-T07-I015    type=invoice            scored 8/8  1.09s
FATURA-T07-I016    type=invoice            scored 7/7  1.08s
FATURA-T07-I017    type=invoice            scored 8/8  1.02s
FATURA-T07-I018    type=invoice            scored 7/7  1.09s
FATURA-T07-I019    type=invoice            scored 7/7  1.08s
FATURA-T07-I020    type=invoice            scored 7/7  1.01s
FATURA-T07-I021    type=invoice            scored 7/7  1.06s
FATURA-T07-I022    type=invoice            scored 7/7  1.01s
FATURA-T07-I023    type=invoice            scored 7/7  1.12s
FATURA-T07-I024    type=invoice            scored 7/7  1.04s
FATURA-T07-I025    type=invoice            scored 7/7  1.05s
FATURA-T07-I026    type=invoice            scored 7/7  1.06s
FATURA-T07-I027    type=invoice            scored 7/7  1.16s
FATURA-T07-I028    type=invoice            scored 8/8  1.28s
FATURA-T07-I029    type=invoice            scored 7/7  1.32s
FATURA-T07-I030    type=invoice            scored 7/7  1.46s
FATURA-T07-I031    type=invoice            scored 8/8  1.45s
FATURA-T07-I032    type=invoice            scored 7/7  1.20s
FATURA-T07-I033    type=invoice            scored 7/7  1.20s
FATURA-T07-I034    type=invoice            scored 7/7  1.18s
FATURA-T07-I035    type=invoice            scored 7/7  1.19s
FATURA-T07-I036    type=invoice            scored 7/7  1.14s
FATURA-T07-I037    type=invoice            scored 7/7  1.20s
FATURA-T07-I038    type=invoice            scored 7/7  1.22s
FATURA-T07-I039    type=invoice            scored 7/7  1.16s
FATURA-T07-I040    type=invoice            scored 7/7  1.03s
FATURA-T07-I041    type=invoice            scored 7/7  1.04s
FATURA-T07-I042    type=invoice            scored 7/7  1.12s
FATURA-T07-I043    type=invoice            scored 7/7  1.02s
FATURA-T07-I044    type=invoice            scored 7/7  0.98s
FATURA-T07-I045    type=invoice            scored 7/7  0.95s
FATURA-T07-I046    type=invoice            scored 7/7  1.14s
FATURA-T07-I047    type=invoice            scored 7/7  1.09s
FATURA-T07-I048    type=invoice            scored 7/7  1.10s
FATURA-T07-I049    type=invoice            scored 8/8  1.14s
FATURA-T07-I050    type=invoice            scored 7/7  1.39s
FATURA-T07-I051    type=invoice            scored 7/7  1.36s
FATURA-T07-I052    type=invoice            scored 8/8  1.25s
FATURA-T07-I053    type=invoice            scored 7/7  1.30s
FATURA-T07-I054    type=invoice            scored 7/7  1.19s
FATURA-T07-I055    type=invoice            scored 7/7  1.18s
FATURA-T07-I056    type=invoice            scored 7/7  1.22s
FATURA-T07-I057    type=invoice            scored 7/7  1.17s
FATURA-T07-I058    type=invoice            scored 7/7  1.10s
FATURA-T07-I059    type=invoice            scored 7/7  1.16s
FATURA-T07-I060    type=invoice            scored 7/7  1.32s
FATURA-T07-I061    type=invoice            scored 7/7  1.16s
FATURA-T07-I062    type=invoice            scored 7/7  1.09s
FATURA-T07-I063    type=invoice            scored 7/7  1.13s
FATURA-T07-I064    type=invoice            scored 8/8  1.12s
FATURA-T07-I065    type=invoice            scored 7/7  1.09s
FATURA-T07-I066    type=invoice            scored 7/7  1.10s
FATURA-T07-I067    type=invoice            scored 7/7  1.08s
FATURA-T07-I068    type=invoice            scored 7/7  1.28s
FATURA-T07-I069    type=invoice            scored 7/7  1.19s
FATURA-T07-I070    type=invoice            scored 7/7  1.17s
FATURA-T07-I071    type=invoice            scored 7/7  1.15s
FATURA-T07-I072    type=invoice            scored 7/7  1.06s
FATURA-T07-I073    type=invoice            scored 7/7  1.18s
FATURA-T07-I074    type=invoice            scored 7/7  1.14s
FATURA-T07-I075    type=invoice            scored 7/7  1.13s
FATURA-T07-I076    type=invoice            scored 7/7  1.17s
FATURA-T07-I077    type=invoice            scored 7/7  1.16s
FATURA-T07-I078    type=invoice            scored 7/7  1.16s
FATURA-T07-I079    type=invoice            scored 7/7  1.03s
FATURA-T07-I080    type=invoice            scored 7/7  1.11s
FATURA-T07-I081    type=invoice            scored 7/7  1.18s
FATURA-T07-I082    type=invoice            scored 8/8  1.11s
FATURA-T07-I083    type=invoice            scored 7/7  1.14s
FATURA-T07-I084    type=invoice            scored 7/7  1.15s
FATURA-T07-I085    type=invoice            scored 7/7  1.05s
FATURA-T07-I086    type=invoice            scored 7/7  1.05s
FATURA-T07-I087    type=invoice            scored 7/7  1.03s
FATURA-T07-I088    type=invoice            scored 7/7  1.19s
FATURA-T07-I089    type=invoice            scored 7/7  1.28s
FATURA-T07-I090    type=invoice            scored 7/7  1.28s
FATURA-T07-I091    type=invoice            scored 8/8  1.53s
FATURA-T07-I092    type=invoice            scored 7/7  1.32s
FATURA-T07-I093    type=invoice            scored 8/8  1.26s
FATURA-T07-I094    type=invoice            scored 7/7  1.17s
FATURA-T07-I095    type=invoice            scored 7/7  1.15s
FATURA-T07-I096    type=invoice            scored 7/7  1.17s
FATURA-T07-I097    type=invoice            scored 7/7  1.16s
FATURA-T07-I098    type=invoice            scored 8/8  1.16s
FATURA-T07-I099    type=invoice            scored 7/7  1.00s
FATURA-T07-I100    type=invoice            scored 8/8  0.96s
FATURA-T07-I101    type=invoice            scored 7/7  1.07s
FATURA-T07-I102    type=invoice            scored 7/7  1.02s
FATURA-T07-I103    type=invoice            scored 7/7  1.21s
FATURA-T07-I104    type=invoice            scored 7/7  1.45s
FATURA-T07-I105    type=invoice            scored 8/8  1.18s
FATURA-T07-I106    type=invoice            scored 7/7  1.14s
FATURA-T07-I107    type=invoice            scored 7/7  1.18s
FATURA-T07-I108    type=invoice            scored 7/7  1.03s
FATURA-T07-I109    type=invoice            scored 7/7  1.08s
FATURA-T07-I110    type=invoice            scored 7/7  1.04s
FATURA-T07-I111    type=invoice            scored 7/7  1.04s
FATURA-T07-I112    type=invoice            scored 7/7  1.04s
FATURA-T07-I113    type=invoice            scored 7/7  1.37s
FATURA-T07-I114    type=invoice            scored 7/7  1.18s
FATURA-T07-I115    type=invoice            scored 7/7  1.17s
FATURA-T07-I116    type=invoice            scored 7/7  1.09s
FATURA-T07-I117    type=invoice            scored 7/7  1.07s
FATURA-T07-I118    type=invoice            scored 7/7  1.07s
FATURA-T07-I119    type=invoice            scored 7/7  1.04s
FATURA-T07-I120    type=invoice            scored 7/7  1.09s
FATURA-T07-I121    type=invoice            scored 7/7  1.08s
FATURA-T07-I122    type=invoice            scored 7/8  1.02s
FATURA-T07-I123    type=invoice            scored 8/8  1.14s
FATURA-T07-I124    type=invoice            scored 7/7  1.11s
FATURA-T07-I125    type=invoice            scored 7/7  1.13s
FATURA-T07-I126    type=invoice            scored 7/7  1.15s
FATURA-T07-I127    type=invoice            scored 7/7  1.00s
FATURA-T07-I128    type=invoice            scored 7/7  1.10s
FATURA-T07-I129    type=invoice            scored 7/7  1.09s
FATURA-T07-I130    type=invoice            scored 8/8  1.11s
FATURA-T07-I131    type=invoice            scored 7/7  1.14s
FATURA-T07-I132    type=invoice            scored 7/7  1.07s
FATURA-T07-I133    type=invoice            scored 7/7  1.14s
FATURA-T07-I134    type=invoice            scored 7/7  1.17s
FATURA-T07-I135    type=invoice            scored 8/8  1.12s
FATURA-T07-I136    type=invoice            scored 7/7  0.98s
FATURA-T07-I137    type=invoice            scored 7/7  1.10s
FATURA-T07-I138    type=invoice            scored 7/7  1.08s
FATURA-T07-I139    type=invoice            scored 8/8  1.03s
FATURA-T07-I140    type=invoice            scored 7/7  1.07s
FATURA-T07-I141    type=invoice            scored 7/7  1.06s
FATURA-T07-I142    type=invoice            scored 7/7  1.12s
FATURA-T07-I143    type=invoice            scored 7/8  1.07s
FATURA-T07-I144    type=invoice            scored 7/7  1.09s
FATURA-T07-I145    type=invoice            scored 7/7  1.11s
FATURA-T07-I146    type=invoice            scored 7/7  1.03s
FATURA-T07-I147    type=invoice            scored 7/7  0.99s
FATURA-T07-I148    type=invoice            scored 7/7  1.03s
FATURA-T07-I149    type=invoice            scored 7/7  1.06s
FATURA-T08-I000    type=invoice            scored 7/7  1.68s
FATURA-T08-I001    type=invoice            scored 8/8  1.57s
FATURA-T08-I002    type=invoice            scored 7/7  1.52s
FATURA-T08-I003    type=invoice            scored 7/7  1.55s
FATURA-T08-I004    type=invoice            scored 7/7  1.45s
FATURA-T08-I005    type=invoice            scored 7/7  1.40s
FATURA-T08-I006    type=invoice            scored 7/7  1.48s
FATURA-T08-I007    type=invoice            scored 7/7  1.62s
FATURA-T08-I008    type=invoice            scored 8/8  1.52s
FATURA-T08-I009    type=invoice            scored 6/7  1.49s
FATURA-T08-I010    type=invoice            scored 8/8  1.49s
FATURA-T08-I011    type=invoice            scored 7/8  1.44s
FATURA-T08-I012    type=invoice            scored 7/7  1.57s
FATURA-T08-I013    type=invoice            scored 7/7  1.42s
FATURA-T08-I014    type=invoice            scored 7/7  1.54s
FATURA-T08-I015    type=invoice            scored 7/7  1.50s
FATURA-T08-I016    type=invoice            scored 7/7  1.47s
FATURA-T08-I017    type=invoice            scored 7/7  1.36s
FATURA-T08-I018    type=invoice            scored 7/7  1.58s
FATURA-T08-I019    type=invoice            scored 7/7  1.37s
FATURA-T08-I020    type=invoice            scored 7/7  1.40s
FATURA-T08-I021    type=invoice            scored 7/7  1.48s
FATURA-T08-I022    type=invoice            scored 8/8  1.38s
FATURA-T08-I023    type=invoice            scored 7/7  1.45s
FATURA-T08-I024    type=invoice            scored 7/7  1.38s
FATURA-T08-I025    type=invoice            scored 7/7  1.44s
FATURA-T08-I026    type=invoice            scored 7/7  1.50s
FATURA-T08-I027    type=invoice            scored 8/8  1.44s
FATURA-T08-I028    type=invoice            scored 7/7  1.46s
FATURA-T08-I029    type=invoice            scored 7/7  1.47s
FATURA-T08-I030    type=invoice            scored 7/7  1.42s
FATURA-T08-I031    type=invoice            scored 7/7  1.50s
FATURA-T08-I032    type=invoice            scored 7/7  1.50s
FATURA-T08-I033    type=invoice            scored 6/7  1.50s
FATURA-T08-I034    type=invoice            scored 7/7  1.39s
FATURA-T08-I035    type=invoice            scored 7/7  1.51s
FATURA-T08-I036    type=invoice            scored 7/7  1.49s
FATURA-T08-I037    type=invoice            scored 7/7  1.42s
FATURA-T08-I038    type=invoice            scored 7/7  1.52s
FATURA-T08-I039    type=invoice            scored 7/7  1.38s
FATURA-T08-I040    type=invoice            scored 7/7  1.46s
FATURA-T08-I041    type=invoice            scored 7/7  1.38s
FATURA-T08-I042    type=invoice            scored 7/7  1.42s
FATURA-T08-I043    type=invoice            scored 7/7  1.43s
FATURA-T08-I044    type=invoice            scored 8/8  1.42s
FATURA-T08-I045    type=invoice            scored 7/7  1.44s
FATURA-T08-I046    type=invoice            scored 8/8  1.51s
FATURA-T08-I047    type=invoice            scored 7/7  1.44s
FATURA-T08-I048    type=invoice            scored 7/7  1.52s
FATURA-T08-I049    type=invoice            scored 7/7  1.41s
FATURA-T08-I050    type=invoice            scored 7/7  1.45s
FATURA-T08-I051    type=invoice            scored 6/7  1.44s
FATURA-T08-I052    type=invoice            scored 7/7  1.46s
FATURA-T08-I053    type=invoice            scored 8/8  1.43s
FATURA-T08-I054    type=invoice            scored 7/7  1.48s
FATURA-T08-I055    type=invoice            scored 7/7  1.42s
FATURA-T08-I056    type=invoice            scored 7/7  1.50s
FATURA-T08-I057    type=invoice            scored 8/8  1.42s
FATURA-T08-I058    type=invoice            scored 6/7  1.43s
FATURA-T08-I059    type=invoice            scored 7/7  1.44s
FATURA-T08-I060    type=invoice            scored 8/8  1.36s
FATURA-T08-I061    type=invoice            scored 7/7  1.32s
FATURA-T08-I062    type=invoice            scored 8/8  1.49s
FATURA-T08-I063    type=invoice            scored 7/7  1.43s
FATURA-T08-I064    type=invoice            scored 7/7  1.56s
FATURA-T08-I065    type=invoice            scored 7/7  1.36s
FATURA-T08-I066    type=invoice            scored 7/7  1.38s
FATURA-T08-I067    type=invoice            scored 8/8  1.43s
FATURA-T08-I068    type=invoice            scored 7/7  1.39s
FATURA-T08-I069    type=invoice            scored 7/7  1.41s
FATURA-T08-I070    type=invoice            scored 7/7  1.32s
FATURA-T08-I071    type=invoice            scored 8/8  1.47s
FATURA-T08-I072    type=invoice            scored 7/7  1.48s
FATURA-T08-I073    type=invoice            scored 8/8  1.39s
FATURA-T08-I074    type=invoice            scored 7/7  1.56s
FATURA-T08-I075    type=invoice            scored 7/7  1.48s
FATURA-T08-I076    type=invoice            scored 7/7  1.45s
FATURA-T08-I077    type=invoice            scored 7/7  1.47s
FATURA-T08-I078    type=invoice            scored 7/7  1.33s
FATURA-T08-I079    type=invoice            scored 7/7  1.48s
FATURA-T08-I080    type=invoice            scored 7/7  1.39s
FATURA-T08-I081    type=invoice            scored 7/7  1.52s
FATURA-T08-I082    type=invoice            scored 8/8  1.39s
FATURA-T08-I083    type=invoice            scored 7/7  1.45s
FATURA-T08-I084    type=invoice            scored 7/7  1.44s
FATURA-T08-I085    type=invoice            scored 7/7  1.44s
FATURA-T08-I086    type=invoice            scored 7/7  1.46s
FATURA-T08-I087    type=invoice            scored 7/7  1.40s
FATURA-T08-I088    type=invoice            scored 7/7  1.41s
FATURA-T08-I089    type=invoice            scored 7/7  1.37s
FATURA-T08-I090    type=invoice            scored 7/7  1.39s
FATURA-T08-I091    type=invoice            scored 8/8  1.37s
FATURA-T08-I092    type=invoice            scored 7/7  1.44s
FATURA-T08-I093    type=invoice            scored 7/7  1.50s
FATURA-T08-I094    type=invoice            scored 7/7  1.55s
FATURA-T08-I095    type=invoice            scored 7/7  1.37s
FATURA-T08-I096    type=invoice            scored 7/7  1.45s
FATURA-T08-I097    type=invoice            scored 7/7  1.43s
FATURA-T08-I098    type=invoice            scored 7/7  1.53s
FATURA-T08-I099    type=invoice            scored 7/7  1.45s
FATURA-T08-I100    type=invoice            scored 7/7  1.37s
FATURA-T08-I101    type=invoice            scored 7/7  1.46s
FATURA-T08-I102    type=invoice            scored 8/8  1.38s
FATURA-T08-I103    type=invoice            scored 7/7  1.44s
FATURA-T08-I104    type=invoice            scored 7/7  1.47s
FATURA-T08-I105    type=invoice            scored 7/7  1.57s
FATURA-T08-I106    type=invoice            scored 7/7  1.39s
FATURA-T08-I107    type=invoice            scored 7/7  1.39s
FATURA-T08-I108    type=invoice            scored 7/7  1.39s
FATURA-T08-I109    type=invoice            scored 7/7  1.45s
FATURA-T08-I110    type=invoice            scored 8/8  1.42s
FATURA-T08-I111    type=invoice            scored 8/8  1.40s
FATURA-T08-I112    type=invoice            scored 7/7  1.41s
FATURA-T08-I113    type=invoice            scored 7/7  1.38s
FATURA-T08-I114    type=invoice            scored 7/7  1.37s
FATURA-T08-I115    type=invoice            scored 7/7  1.42s
FATURA-T08-I116    type=invoice            scored 7/7  1.48s
FATURA-T08-I117    type=invoice            scored 7/7  1.45s
FATURA-T08-I118    type=invoice            scored 7/7  1.48s
FATURA-T08-I119    type=invoice            scored 7/7  1.48s
FATURA-T08-I120    type=invoice            scored 8/8  1.45s
FATURA-T08-I121    type=invoice            scored 8/8  1.48s
FATURA-T08-I122    type=invoice            scored 7/7  1.60s
FATURA-T08-I123    type=invoice            scored 8/8  1.40s
FATURA-T08-I124    type=invoice            scored 7/7  1.40s
FATURA-T08-I125    type=invoice            scored 7/7  1.47s
FATURA-T08-I126    type=invoice            scored 7/7  1.41s
FATURA-T08-I127    type=invoice            scored 7/7  1.47s
FATURA-T08-I128    type=invoice            scored 7/7  1.33s
FATURA-T08-I129    type=invoice            scored 8/8  1.48s
FATURA-T08-I130    type=invoice            scored 7/7  1.45s
FATURA-T08-I131    type=invoice            scored 7/7  1.45s
FATURA-T08-I132    type=invoice            scored 7/7  1.49s
FATURA-T08-I133    type=invoice            scored 7/7  1.33s
FATURA-T08-I134    type=invoice            scored 7/7  1.39s
FATURA-T08-I135    type=invoice            scored 7/7  1.38s
FATURA-T08-I136    type=invoice            scored 7/7  1.34s
FATURA-T08-I137    type=invoice            scored 7/7  1.43s
FATURA-T08-I138    type=invoice            scored 7/7  1.36s
FATURA-T08-I139    type=invoice            scored 7/7  1.47s
FATURA-T08-I140    type=invoice            scored 7/7  1.44s
FATURA-T08-I141    type=invoice            scored 7/7  1.38s
FATURA-T08-I142    type=invoice            scored 7/7  1.46s
FATURA-T08-I143    type=invoice            scored 8/8  1.44s
FATURA-T08-I144    type=invoice            scored 7/7  1.37s
FATURA-T08-I145    type=invoice            scored 7/7  1.31s
FATURA-T08-I146    type=invoice            scored 7/7  1.36s
FATURA-T08-I147    type=invoice            scored 7/7  1.43s
FATURA-T08-I148    type=invoice            scored 7/7  1.37s
FATURA-T08-I149    type=invoice            scored 7/7  1.44s
FATURA-T09-I000    type=invoice            scored 5/6  1.08s
FATURA-T09-I001    type=invoice            scored 5/6  1.15s
FATURA-T09-I002    type=invoice            scored 5/6  1.11s
FATURA-T09-I003    type=invoice            scored 5/6  1.12s
FATURA-T09-I004    type=invoice            scored 5/6  1.14s
FATURA-T09-I005    type=invoice            scored 5/6  1.05s
FATURA-T09-I006    type=invoice            scored 5/6  1.16s
FATURA-T09-I007    type=invoice            scored 4/5  1.09s
FATURA-T09-I008    type=invoice            scored 5/6  1.13s
FATURA-T09-I009    type=invoice            scored 5/6  1.23s
FATURA-T09-I010    type=invoice            scored 5/6  1.11s
FATURA-T09-I011    type=invoice            scored 5/6  1.08s
FATURA-T09-I012    type=invoice            scored 4/5  1.09s
FATURA-T09-I013    type=invoice            scored 4/5  1.16s
FATURA-T09-I014    type=invoice            scored 5/6  1.10s
FATURA-T09-I015    type=invoice            scored 5/6  1.23s
FATURA-T09-I016    type=invoice            scored 5/6  1.04s
FATURA-T09-I017    type=invoice            scored 5/6  1.06s
FATURA-T09-I018    type=invoice            scored 5/6  1.25s
FATURA-T09-I019    type=invoice            scored 5/6  1.13s
FATURA-T09-I020    type=invoice            scored 5/6  1.05s
FATURA-T09-I021    type=invoice            scored 5/6  1.04s
FATURA-T09-I022    type=invoice            scored 5/6  1.23s
FATURA-T09-I023    type=invoice            scored 5/6  1.19s
FATURA-T09-I024    type=invoice            scored 4/5  1.06s
FATURA-T09-I025    type=invoice            scored 5/6  1.14s
FATURA-T09-I026    type=invoice            scored 4/5  1.15s
FATURA-T09-I027    type=invoice            scored 5/6  1.11s
FATURA-T09-I028    type=invoice            scored 4/5  1.11s
FATURA-T09-I029    type=invoice            scored 4/5  1.23s
FATURA-T09-I030    type=invoice            scored 5/6  1.13s
FATURA-T09-I031    type=invoice            scored 4/5  1.16s
FATURA-T09-I032    type=invoice            scored 4/5  1.15s
FATURA-T09-I033    type=invoice            scored 5/6  1.14s
FATURA-T09-I034    type=invoice            scored 4/5  1.24s
FATURA-T09-I035    type=invoice            scored 5/6  1.15s
FATURA-T09-I036    type=invoice            scored 4/5  1.16s
FATURA-T09-I037    type=invoice            scored 4/5  1.09s
FATURA-T09-I038    type=invoice            scored 5/6  1.07s
FATURA-T09-I039    type=invoice            scored 5/6  1.14s
FATURA-T09-I040    type=invoice            scored 5/6  1.14s
FATURA-T09-I041    type=invoice            scored 5/6  1.03s
FATURA-T09-I042    type=invoice            scored 4/5  1.20s
FATURA-T09-I043    type=invoice            scored 4/5  1.05s
FATURA-T09-I044    type=invoice            scored 5/6  1.03s
FATURA-T09-I045    type=invoice            scored 4/5  1.14s
FATURA-T09-I046    type=invoice            scored 4/5  1.06s
FATURA-T09-I047    type=invoice            scored 5/6  1.09s
FATURA-T09-I048    type=invoice            scored 5/6  1.05s
FATURA-T09-I049    type=invoice            scored 4/5  1.03s
FATURA-T09-I050    type=invoice            scored 4/5  1.13s
FATURA-T09-I051    type=invoice            scored 4/5  1.09s
FATURA-T09-I052    type=invoice            scored 5/6  1.14s
FATURA-T09-I053    type=invoice            scored 4/5  1.13s
FATURA-T09-I054    type=invoice            scored 4/5  1.15s
FATURA-T09-I055    type=invoice            scored 5/6  1.17s
FATURA-T09-I056    type=invoice            scored 4/5  1.09s
FATURA-T09-I057    type=invoice            scored 4/5  1.17s
FATURA-T09-I058    type=invoice            scored 5/6  1.06s
FATURA-T09-I059    type=invoice            scored 5/6  1.11s
FATURA-T09-I060    type=invoice            scored 5/6  1.13s
FATURA-T09-I061    type=invoice            scored 5/6  1.03s
FATURA-T09-I062    type=invoice            scored 5/6  1.16s
FATURA-T09-I063    type=invoice            scored 5/6  1.11s
FATURA-T09-I064    type=invoice            scored 4/5  1.06s
FATURA-T09-I065    type=invoice            scored 5/6  1.16s
FATURA-T09-I066    type=invoice            scored 4/5  1.04s
FATURA-T09-I067    type=invoice            scored 4/5  1.15s
FATURA-T09-I068    type=invoice            scored 5/6  1.13s
FATURA-T09-I069    type=invoice            scored 5/6  1.03s
FATURA-T09-I070    type=invoice            scored 5/6  1.15s
FATURA-T09-I071    type=invoice            scored 5/6  1.10s
FATURA-T09-I072    type=invoice            scored 4/5  1.04s
FATURA-T09-I073    type=invoice            scored 5/6  1.14s
FATURA-T09-I074    type=invoice            scored 4/5  1.04s
FATURA-T09-I075    type=invoice            scored 5/6  1.23s
FATURA-T09-I076    type=invoice            scored 5/6  0.99s
FATURA-T09-I077    type=invoice            scored 5/6  1.12s
FATURA-T09-I078    type=invoice            scored 4/5  1.15s
FATURA-T09-I079    type=invoice            scored 4/5  1.14s
FATURA-T09-I080    type=invoice            scored 5/6  1.08s
FATURA-T09-I081    type=invoice            scored 5/6  1.19s
FATURA-T09-I082    type=invoice            scored 5/6  1.18s
FATURA-T09-I083    type=invoice            scored 5/6  1.19s
FATURA-T09-I084    type=invoice            scored 5/6  1.14s
FATURA-T09-I085    type=invoice            scored 4/5  1.13s
FATURA-T09-I086    type=invoice            scored 4/5  1.13s
FATURA-T09-I087    type=invoice            scored 5/6  1.09s
FATURA-T09-I088    type=invoice            scored 4/5  1.16s
FATURA-T09-I089    type=invoice            scored 5/6  1.11s
FATURA-T09-I090    type=invoice            scored 5/6  1.13s
FATURA-T09-I091    type=invoice            scored 5/6  1.10s
FATURA-T09-I092    type=invoice            scored 4/5  1.02s
FATURA-T09-I093    type=invoice            scored 4/5  1.08s
FATURA-T09-I094    type=invoice            scored 5/6  1.06s
FATURA-T09-I095    type=invoice            scored 5/6  1.14s
FATURA-T09-I096    type=invoice            scored 5/6  1.09s
FATURA-T09-I097    type=invoice            scored 4/5  1.17s
FATURA-T09-I098    type=invoice            scored 4/5  1.11s
FATURA-T09-I099    type=invoice            scored 4/5  1.11s
FATURA-T09-I100    type=invoice            scored 5/6  1.19s
FATURA-T09-I101    type=invoice            scored 5/6  1.19s
FATURA-T09-I102    type=invoice            scored 5/6  1.03s
FATURA-T09-I103    type=invoice            scored 5/6  1.17s
FATURA-T09-I104    type=invoice            scored 5/6  1.13s
FATURA-T09-I105    type=invoice            scored 5/6  1.14s
FATURA-T09-I106    type=invoice            scored 5/6  1.12s
FATURA-T09-I107    type=invoice            scored 5/6  1.04s
FATURA-T09-I108    type=invoice            scored 5/6  1.17s
FATURA-T09-I109    type=invoice            scored 4/5  1.11s
FATURA-T09-I110    type=invoice            scored 5/6  1.08s
FATURA-T09-I111    type=invoice            scored 5/6  1.14s
FATURA-T09-I112    type=invoice            scored 5/6  1.16s
FATURA-T09-I113    type=invoice            scored 5/6  1.16s
FATURA-T09-I114    type=invoice            scored 5/6  1.19s
FATURA-T09-I115    type=invoice            scored 5/6  1.05s
FATURA-T09-I116    type=invoice            scored 4/5  1.13s
FATURA-T09-I117    type=invoice            scored 4/5  1.07s
FATURA-T09-I118    type=invoice            scored 4/5  1.06s
FATURA-T09-I119    type=invoice            scored 4/5  1.06s
FATURA-T09-I120    type=invoice            scored 4/6  1.19s
FATURA-T09-I121    type=invoice            scored 4/5  1.09s
FATURA-T09-I122    type=invoice            scored 5/6  1.22s
FATURA-T09-I123    type=invoice            scored 4/5  1.19s
FATURA-T09-I124    type=invoice            scored 5/6  1.13s
FATURA-T09-I125    type=invoice            scored 5/6  1.05s
FATURA-T09-I126    type=invoice            scored 4/5  1.02s
FATURA-T09-I127    type=invoice            scored 4/5  1.05s
FATURA-T09-I128    type=invoice            scored 5/6  0.99s
FATURA-T09-I129    type=invoice            scored 5/6  1.14s
FATURA-T09-I130    type=invoice            scored 5/6  1.09s
FATURA-T09-I131    type=invoice            scored 5/6  1.11s
FATURA-T09-I132    type=invoice            scored 4/5  1.15s
FATURA-T09-I133    type=invoice            scored 5/6  1.11s
FATURA-T09-I134    type=invoice            scored 5/6  1.06s
FATURA-T09-I135    type=invoice            scored 5/6  1.14s
FATURA-T09-I136    type=invoice            scored 4/5  1.25s
FATURA-T09-I137    type=invoice            scored 5/6  1.15s
FATURA-T09-I138    type=invoice            scored 5/6  1.04s
FATURA-T09-I139    type=invoice            scored 4/5  1.20s
FATURA-T09-I140    type=invoice            scored 5/6  1.15s
FATURA-T09-I141    type=invoice            scored 4/5  1.17s
FATURA-T09-I142    type=invoice            scored 4/5  1.19s
FATURA-T09-I143    type=invoice            scored 5/6  1.13s
FATURA-T09-I144    type=invoice            scored 4/5  1.11s
FATURA-T09-I145    type=invoice            scored 5/6  1.10s
FATURA-T09-I146    type=invoice            scored 5/6  1.20s
FATURA-T09-I147    type=invoice            scored 4/5  1.10s
FATURA-T09-I148    type=invoice            scored 5/6  1.14s
FATURA-T09-I149    type=invoice            scored 5/6  1.27s
FATURA-T10-I000    type=invoice            scored 5/6  1.20s
FATURA-T10-I001    type=invoice            scored 5/6  1.26s
FATURA-T10-I002    type=invoice            scored 5/6  1.16s
FATURA-T10-I003    type=invoice            scored 5/6  1.33s
FATURA-T10-I004    type=invoice            scored 5/6  1.42s
FATURA-T10-I005    type=invoice            scored 5/6  1.36s
FATURA-T10-I006    type=invoice            scored 5/6  1.32s
FATURA-T10-I007    type=invoice            scored 5/6  1.36s
FATURA-T10-I008    type=invoice            scored 5/6  1.20s
FATURA-T10-I009    type=invoice            scored 5/6  1.17s
FATURA-T10-I010    type=invoice            scored 5/6  1.16s
FATURA-T10-I011    type=invoice            scored 5/6  1.41s
FATURA-T10-I012    type=invoice            scored 5/6  1.33s
FATURA-T10-I013    type=invoice            scored 5/6  1.18s
FATURA-T10-I014    type=invoice            scored 5/6  1.44s
FATURA-T10-I015    type=invoice            scored 5/6  1.12s
FATURA-T10-I016    type=invoice            scored 5/6  1.44s
FATURA-T10-I017    type=invoice            scored 5/6  1.42s
FATURA-T10-I018    type=invoice            scored 5/6  1.49s
FATURA-T10-I019    type=invoice            scored 5/6  1.31s
FATURA-T10-I020    type=invoice            scored 5/6  1.25s
FATURA-T10-I021    type=invoice            scored 5/6  1.26s
FATURA-T10-I022    type=invoice            scored 5/6  1.39s
FATURA-T10-I023    type=invoice            scored 5/6  1.44s
FATURA-T10-I024    type=invoice            scored 5/6  1.26s
FATURA-T10-I025    type=invoice            scored 5/6  1.32s
FATURA-T10-I026    type=invoice            scored 5/6  1.31s
FATURA-T10-I027    type=invoice            scored 5/6  1.20s
FATURA-T10-I028    type=invoice            scored 5/6  1.26s
FATURA-T10-I029    type=invoice            scored 5/6  1.29s
FATURA-T10-I030    type=invoice            scored 5/6  1.33s
FATURA-T10-I031    type=invoice            scored 5/6  1.38s
FATURA-T10-I032    type=invoice            scored 5/6  1.14s
FATURA-T10-I033    type=invoice            scored 5/6  1.37s
FATURA-T10-I034    type=invoice            scored 5/6  1.39s
FATURA-T10-I035    type=invoice            scored 5/6  1.40s
FATURA-T10-I036    type=invoice            scored 5/6  1.33s
FATURA-T10-I037    type=invoice            scored 5/6  1.31s
FATURA-T10-I038    type=invoice            scored 4/6  1.35s
FATURA-T10-I039    type=invoice            scored 5/6  1.43s
FATURA-T10-I040    type=invoice            scored 5/6  1.18s
FATURA-T10-I041    type=invoice            scored 5/6  1.19s
FATURA-T10-I042    type=invoice            scored 4/6  1.31s
FATURA-T10-I043    type=invoice            scored 5/6  1.24s
FATURA-T10-I044    type=invoice            scored 5/6  1.23s
FATURA-T10-I045    type=invoice            scored 5/6  1.15s
FATURA-T10-I046    type=invoice            scored 5/6  1.53s
FATURA-T10-I047    type=invoice            scored 5/6  1.35s
FATURA-T10-I048    type=invoice            scored 5/6  1.41s
FATURA-T10-I049    type=invoice            scored 5/6  1.41s
FATURA-T10-I050    type=invoice            scored 5/6  1.32s
FATURA-T10-I051    type=invoice            scored 5/6  1.23s
FATURA-T10-I052    type=invoice            scored 5/6  1.41s
FATURA-T10-I053    type=invoice            scored 5/6  1.24s
FATURA-T10-I054    type=invoice            scored 5/6  1.28s
FATURA-T10-I055    type=invoice            scored 5/6  1.32s
FATURA-T10-I056    type=invoice            scored 5/6  1.26s
FATURA-T10-I057    type=invoice            scored 5/6  1.33s
FATURA-T10-I058    type=invoice            scored 5/6  1.52s
FATURA-T10-I059    type=invoice            scored 5/6  1.37s
FATURA-T10-I060    type=invoice            scored 5/6  1.43s
FATURA-T10-I061    type=invoice            scored 5/6  1.40s
FATURA-T10-I062    type=invoice            scored 5/6  1.27s
FATURA-T10-I063    type=invoice            scored 5/6  1.42s
FATURA-T10-I064    type=invoice            scored 5/6  1.19s
FATURA-T10-I065    type=invoice            scored 5/6  1.16s
FATURA-T10-I066    type=invoice            scored 5/6  1.32s
FATURA-T10-I067    type=invoice            scored 5/6  1.25s
FATURA-T10-I068    type=unknown            scored 0/6  1.38s
FATURA-T10-I069    type=invoice            scored 5/6  1.15s
FATURA-T10-I070    type=invoice            scored 5/6  1.28s
FATURA-T10-I071    type=invoice            scored 5/6  1.15s
FATURA-T10-I072    type=invoice            scored 5/6  1.36s
FATURA-T10-I073    type=invoice            scored 5/6  1.25s
FATURA-T10-I074    type=invoice            scored 5/6  1.25s
FATURA-T10-I075    type=invoice            scored 5/6  1.26s
FATURA-T10-I076    type=invoice            scored 5/6  1.13s
FATURA-T10-I077    type=invoice            scored 5/6  1.34s
FATURA-T10-I078    type=invoice            scored 5/6  1.25s
FATURA-T10-I079    type=invoice            scored 5/6  1.28s
FATURA-T10-I080    type=invoice            scored 5/6  1.50s
FATURA-T10-I081    type=invoice            scored 5/6  1.25s
FATURA-T10-I082    type=invoice            scored 5/6  1.24s
FATURA-T10-I083    type=invoice            scored 5/6  1.30s
FATURA-T10-I084    type=invoice            scored 5/6  1.38s
FATURA-T10-I085    type=invoice            scored 5/6  1.21s
FATURA-T10-I086    type=invoice            scored 5/6  1.29s
FATURA-T10-I087    type=invoice            scored 5/6  1.36s
FATURA-T10-I088    type=invoice            scored 5/6  1.38s
FATURA-T10-I089    type=invoice            scored 5/6  1.31s
FATURA-T10-I090    type=invoice            scored 5/6  1.24s
FATURA-T10-I091    type=invoice            scored 5/6  1.38s
FATURA-T10-I092    type=invoice            scored 5/6  1.33s
FATURA-T10-I093    type=invoice            scored 5/6  1.35s
FATURA-T10-I094    type=invoice            scored 5/6  1.28s
FATURA-T10-I095    type=invoice            scored 5/6  1.30s
FATURA-T10-I096    type=invoice            scored 5/6  1.23s
FATURA-T10-I097    type=invoice            scored 5/6  1.36s
FATURA-T10-I098    type=invoice            scored 5/6  1.22s
FATURA-T10-I099    type=invoice            scored 5/6  1.39s
FATURA-T10-I100    type=invoice            scored 5/6  1.25s
FATURA-T10-I101    type=invoice            scored 5/6  1.22s
FATURA-T10-I102    type=unknown            scored 0/6  1.38s
FATURA-T10-I103    type=invoice            scored 5/6  1.38s
FATURA-T10-I104    type=invoice            scored 5/6  1.39s
FATURA-T10-I105    type=invoice            scored 4/6  1.36s
FATURA-T10-I106    type=invoice            scored 5/6  1.15s
FATURA-T10-I107    type=invoice            scored 5/6  1.35s
FATURA-T10-I108    type=invoice            scored 5/6  1.26s
FATURA-T10-I109    type=invoice            scored 5/6  1.43s
FATURA-T10-I110    type=invoice            scored 5/6  1.35s
FATURA-T10-I111    type=invoice            scored 5/6  1.33s
FATURA-T10-I112    type=invoice            scored 5/6  1.36s
FATURA-T10-I113    type=invoice            scored 5/6  1.38s
FATURA-T10-I114    type=invoice            scored 5/6  1.42s
FATURA-T10-I115    type=invoice            scored 5/6  1.47s
FATURA-T10-I116    type=invoice            scored 5/6  1.29s
FATURA-T10-I117    type=invoice            scored 5/6  1.32s
FATURA-T10-I118    type=invoice            scored 5/6  1.25s
FATURA-T10-I119    type=invoice            scored 5/6  1.31s
FATURA-T10-I120    type=invoice            scored 5/6  1.36s
FATURA-T10-I121    type=invoice            scored 5/6  1.16s
FATURA-T10-I122    type=invoice            scored 5/6  1.24s
FATURA-T10-I123    type=invoice            scored 5/6  1.16s
FATURA-T10-I124    type=invoice            scored 5/6  1.32s
FATURA-T10-I125    type=invoice            scored 5/6  1.30s
FATURA-T10-I126    type=invoice            scored 5/6  1.31s
FATURA-T10-I127    type=invoice            scored 5/6  1.35s
FATURA-T10-I128    type=invoice            scored 5/6  1.23s
FATURA-T10-I129    type=invoice            scored 5/6  1.19s
FATURA-T10-I130    type=invoice            scored 5/6  1.41s
FATURA-T10-I131    type=invoice            scored 5/6  1.36s
FATURA-T10-I132    type=invoice            scored 5/6  1.29s
FATURA-T10-I133    type=invoice            scored 5/6  1.31s
FATURA-T10-I134    type=invoice            scored 5/6  1.15s
FATURA-T10-I135    type=invoice            scored 5/6  1.20s
FATURA-T10-I136    type=invoice            scored 5/6  1.40s
FATURA-T10-I137    type=invoice            scored 5/6  1.40s
FATURA-T10-I138    type=invoice            scored 5/6  1.26s
FATURA-T10-I139    type=invoice            scored 5/6  1.36s
FATURA-T10-I140    type=invoice            scored 5/6  1.42s
FATURA-T10-I141    type=invoice            scored 5/6  1.26s
FATURA-T10-I142    type=invoice            scored 5/6  1.30s
FATURA-T10-I143    type=invoice            scored 5/6  1.35s
FATURA-T10-I144    type=invoice            scored 5/6  1.28s
FATURA-T10-I145    type=invoice            scored 5/6  1.34s
FATURA-T10-I146    type=invoice            scored 5/6  1.33s
FATURA-T10-I147    type=invoice            scored 5/6  1.27s
FATURA-T10-I148    type=invoice            scored 5/6  1.38s
FATURA-T10-I149    type=invoice            scored 5/6  1.18s
FATURA-T11-I000    type=invoice            scored 3/5  1.18s
FATURA-T11-I001    type=invoice            scored 3/5  1.14s
FATURA-T11-I002    type=invoice            scored 3/5  1.26s
FATURA-T11-I003    type=invoice            scored 3/5  1.20s
FATURA-T11-I004    type=invoice            scored 3/5  1.04s
FATURA-T11-I005    type=invoice            scored 3/5  1.24s
FATURA-T11-I006    type=invoice            scored 3/5  1.21s
FATURA-T11-I007    type=invoice            scored 3/5  1.12s
FATURA-T11-I008    type=invoice            scored 3/5  1.09s
FATURA-T11-I009    type=invoice            scored 3/5  1.02s
FATURA-T11-I010    type=invoice            scored 3/5  1.15s
FATURA-T11-I011    type=invoice            scored 4/5  1.21s
FATURA-T11-I012    type=invoice            scored 3/5  1.26s
FATURA-T11-I013    type=invoice            scored 3/5  1.19s
FATURA-T11-I014    type=invoice            scored 3/5  1.06s
FATURA-T11-I015    type=invoice            scored 3/5  1.18s
FATURA-T11-I016    type=invoice            scored 3/5  1.24s
FATURA-T11-I017    type=invoice            scored 3/5  1.10s
FATURA-T11-I018    type=invoice            scored 3/5  1.06s
FATURA-T11-I019    type=invoice            scored 3/5  1.15s
FATURA-T11-I020    type=invoice            scored 3/5  1.28s
FATURA-T11-I021    type=invoice            scored 3/5  1.09s
FATURA-T11-I022    type=invoice            scored 3/5  1.14s
FATURA-T11-I023    type=invoice            scored 3/5  1.27s
FATURA-T11-I024    type=invoice            scored 3/5  1.05s
FATURA-T11-I025    type=invoice            scored 4/5  1.24s
FATURA-T11-I026    type=invoice            scored 3/5  1.24s
FATURA-T11-I027    type=invoice            scored 3/5  1.18s
FATURA-T11-I028    type=invoice            scored 3/5  1.16s
FATURA-T11-I029    type=invoice            scored 3/5  1.07s
FATURA-T11-I030    type=invoice            scored 3/5  1.15s
FATURA-T11-I031    type=invoice            scored 3/5  1.26s
FATURA-T11-I032    type=invoice            scored 3/5  1.22s
FATURA-T11-I033    type=invoice            scored 3/5  1.07s
FATURA-T11-I034    type=invoice            scored 3/5  1.20s
FATURA-T11-I035    type=invoice            scored 3/5  1.05s
FATURA-T11-I036    type=invoice            scored 3/5  1.21s
FATURA-T11-I037    type=invoice            scored 3/5  1.10s
FATURA-T11-I038    type=invoice            scored 3/5  1.12s
FATURA-T11-I039    type=invoice            scored 3/5  1.18s
FATURA-T11-I040    type=invoice            scored 3/5  1.06s
FATURA-T11-I041    type=invoice            scored 3/5  1.22s
FATURA-T11-I042    type=invoice            scored 3/5  1.21s
FATURA-T11-I043    type=invoice            scored 3/5  1.14s
FATURA-T11-I044    type=invoice            scored 3/5  1.24s
FATURA-T11-I045    type=invoice            scored 3/5  1.13s
FATURA-T11-I046    type=invoice            scored 3/5  1.16s
FATURA-T11-I047    type=invoice            scored 3/5  1.13s
FATURA-T11-I048    type=invoice            scored 3/5  1.21s
FATURA-T11-I049    type=invoice            scored 3/5  1.13s
FATURA-T11-I050    type=invoice            scored 3/5  1.20s
FATURA-T11-I051    type=invoice            scored 3/5  1.19s
FATURA-T11-I052    type=invoice            scored 3/5  1.11s
FATURA-T11-I053    type=invoice            scored 3/5  1.13s
FATURA-T11-I054    type=invoice            scored 3/5  1.24s
FATURA-T11-I055    type=invoice            scored 3/5  1.21s
FATURA-T11-I056    type=invoice            scored 3/5  1.10s
FATURA-T11-I057    type=invoice            scored 3/5  1.25s
FATURA-T11-I058    type=invoice            scored 2/5  1.16s
FATURA-T11-I059    type=invoice            scored 3/5  1.13s
FATURA-T11-I060    type=invoice            scored 3/5  1.07s
FATURA-T11-I061    type=invoice            scored 3/5  1.23s
FATURA-T11-I062    type=invoice            scored 3/5  1.11s
FATURA-T11-I063    type=invoice            scored 3/5  1.21s
FATURA-T11-I064    type=invoice            scored 3/5  1.22s
FATURA-T11-I065    type=invoice            scored 3/5  1.23s
FATURA-T11-I066    type=invoice            scored 3/5  1.22s
FATURA-T11-I067    type=invoice            scored 3/5  1.06s
FATURA-T11-I068    type=invoice            scored 3/5  1.21s
FATURA-T11-I069    type=invoice            scored 3/5  1.28s
FATURA-T11-I070    type=invoice            scored 3/5  1.12s
FATURA-T11-I071    type=invoice            scored 3/5  1.10s
FATURA-T11-I072    type=invoice            scored 3/5  1.09s
FATURA-T11-I073    type=invoice            scored 3/5  1.14s
FATURA-T11-I074    type=invoice            scored 3/5  1.13s
FATURA-T11-I075    type=invoice            scored 3/5  1.05s
FATURA-T11-I076    type=invoice            scored 3/5  1.14s
FATURA-T11-I077    type=invoice            scored 3/5  1.22s
FATURA-T11-I078    type=invoice            scored 3/5  1.09s
FATURA-T11-I079    type=invoice            scored 3/5  1.10s
FATURA-T11-I080    type=invoice            scored 3/5  1.24s
FATURA-T11-I081    type=invoice            scored 4/5  1.11s
FATURA-T11-I082    type=invoice            scored 3/5  1.09s
FATURA-T11-I083    type=invoice            scored 5/5  1.18s
FATURA-T11-I084    type=invoice            scored 3/5  1.11s
FATURA-T11-I085    type=invoice            scored 3/5  1.15s
FATURA-T11-I086    type=invoice            scored 3/5  1.14s
FATURA-T11-I087    type=invoice            scored 3/5  1.20s
FATURA-T11-I088    type=invoice            scored 3/5  1.10s
FATURA-T11-I089    type=invoice            scored 3/5  1.14s
FATURA-T11-I090    type=invoice            scored 3/5  1.13s
FATURA-T11-I091    type=invoice            scored 3/5  1.05s
FATURA-T11-I092    type=invoice            scored 3/5  1.16s
FATURA-T11-I093    type=invoice            scored 3/5  1.20s
FATURA-T11-I094    type=invoice            scored 3/5  1.07s
FATURA-T11-I095    type=invoice            scored 3/5  1.24s
FATURA-T11-I096    type=invoice            scored 3/5  1.27s
FATURA-T11-I097    type=invoice            scored 3/5  1.13s
FATURA-T11-I098    type=invoice            scored 3/5  1.15s
FATURA-T11-I099    type=invoice            scored 3/5  1.14s
FATURA-T11-I100    type=invoice            scored 3/5  1.13s
FATURA-T11-I101    type=invoice            scored 3/5  1.20s
FATURA-T11-I102    type=invoice            scored 2/5  1.14s
FATURA-T11-I103    type=invoice            scored 3/5  1.09s
FATURA-T11-I104    type=invoice            scored 3/5  1.17s
FATURA-T11-I105    type=invoice            scored 3/5  1.13s
FATURA-T11-I106    type=invoice            scored 3/5  1.25s
FATURA-T11-I107    type=invoice            scored 3/5  1.12s
FATURA-T11-I108    type=invoice            scored 3/5  1.12s
FATURA-T11-I109    type=invoice            scored 3/5  1.13s
FATURA-T11-I110    type=invoice            scored 3/5  1.20s
FATURA-T11-I111    type=invoice            scored 3/5  1.28s
FATURA-T11-I112    type=invoice            scored 3/5  1.17s
FATURA-T11-I113    type=invoice            scored 3/5  1.11s
FATURA-T11-I114    type=invoice            scored 2/5  1.25s
FATURA-T11-I115    type=invoice            scored 3/5  1.25s
FATURA-T11-I116    type=invoice            scored 3/5  1.11s
FATURA-T11-I117    type=invoice            scored 3/5  1.26s
FATURA-T11-I118    type=invoice            scored 3/5  1.09s
FATURA-T11-I119    type=invoice            scored 3/5  1.12s
FATURA-T11-I120    type=invoice            scored 3/5  1.12s
FATURA-T11-I121    type=invoice            scored 3/5  1.23s
FATURA-T11-I122    type=invoice            scored 3/5  1.11s
FATURA-T11-I123    type=invoice            scored 3/5  1.10s
FATURA-T11-I124    type=invoice            scored 3/5  1.11s
FATURA-T11-I125    type=invoice            scored 3/5  1.08s
FATURA-T11-I126    type=invoice            scored 3/5  1.24s
FATURA-T11-I127    type=invoice            scored 3/5  1.19s
FATURA-T11-I128    type=invoice            scored 3/5  1.16s
FATURA-T11-I129    type=invoice            scored 3/5  1.18s
FATURA-T11-I130    type=invoice            scored 3/5  1.11s
FATURA-T11-I131    type=invoice            scored 3/5  1.05s
FATURA-T11-I132    type=invoice            scored 3/5  1.10s
FATURA-T11-I133    type=invoice            scored 3/5  1.17s
FATURA-T11-I134    type=invoice            scored 2/5  1.13s
FATURA-T11-I135    type=invoice            scored 3/5  1.20s
FATURA-T11-I136    type=invoice            scored 3/5  1.06s
FATURA-T11-I137    type=invoice            scored 3/5  1.19s
FATURA-T11-I138    type=invoice            scored 3/5  1.24s
FATURA-T11-I139    type=invoice            scored 3/5  1.26s
FATURA-T11-I140    type=invoice            scored 3/5  1.06s
FATURA-T11-I141    type=invoice            scored 3/5  1.14s
FATURA-T11-I142    type=invoice            scored 3/5  1.04s
FATURA-T11-I143    type=invoice            scored 3/5  1.12s
FATURA-T11-I144    type=invoice            scored 3/5  1.13s
FATURA-T11-I145    type=invoice            scored 3/5  1.05s
FATURA-T11-I146    type=invoice            scored 3/5  1.12s
FATURA-T11-I147    type=invoice            scored 3/5  1.22s
FATURA-T11-I148    type=invoice            scored 3/5  1.23s
FATURA-T11-I149    type=invoice            scored 3/5  1.08s
FATURA-T12-I000    type=invoice            scored 7/8  1.46s
FATURA-T12-I001    type=invoice            scored 7/8  1.67s
FATURA-T12-I002    type=invoice            scored 7/8  1.45s
FATURA-T12-I003    type=invoice            scored 6/7  1.61s
FATURA-T12-I004    type=invoice            scored 7/8  1.50s
FATURA-T12-I005    type=invoice            scored 7/8  1.59s
FATURA-T12-I006    type=invoice            scored 7/8  1.81s
FATURA-T12-I007    type=invoice            scored 6/7  1.82s
FATURA-T12-I008    type=invoice            scored 7/8  1.75s
FATURA-T12-I009    type=invoice            scored 5/7  1.81s
FATURA-T12-I010    type=invoice            scored 7/8  1.52s
FATURA-T12-I011    type=invoice            scored 6/7  1.81s
FATURA-T12-I012    type=invoice            scored 7/8  1.82s
FATURA-T12-I013    type=invoice            scored 7/8  1.45s
FATURA-T12-I014    type=invoice            scored 7/8  1.54s
FATURA-T12-I015    type=invoice            scored 7/8  1.59s
FATURA-T12-I016    type=invoice            scored 7/8  1.65s
FATURA-T12-I017    type=invoice            scored 7/8  1.64s
FATURA-T12-I018    type=invoice            scored 7/8  1.64s
FATURA-T12-I019    type=invoice            scored 7/8  1.73s
FATURA-T12-I020    type=invoice            scored 5/7  1.77s
FATURA-T12-I021    type=invoice            scored 6/7  1.85s
FATURA-T12-I022    type=invoice            scored 7/8  1.69s
FATURA-T12-I023    type=invoice            scored 7/8  1.67s
FATURA-T12-I024    type=invoice            scored 6/7  1.50s
FATURA-T12-I025    type=invoice            scored 7/8  1.58s
FATURA-T12-I026    type=invoice            scored 6/7  1.62s
FATURA-T12-I027    type=invoice            scored 7/8  1.65s
FATURA-T12-I028    type=invoice            scored 6/7  1.70s
FATURA-T12-I029    type=invoice            scored 7/8  1.58s
FATURA-T12-I030    type=invoice            scored 7/8  1.46s
FATURA-T12-I031    type=invoice            scored 7/8  1.63s
FATURA-T12-I032    type=invoice            scored 7/8  1.47s
FATURA-T12-I033    type=invoice            scored 6/7  1.36s
FATURA-T12-I034    type=invoice            scored 6/7  1.42s
FATURA-T12-I035    type=invoice            scored 7/8  1.72s
FATURA-T12-I036    type=invoice            scored 7/8  1.55s
FATURA-T12-I037    type=invoice            scored 7/8  1.54s
FATURA-T12-I038    type=invoice            scored 7/8  1.47s
FATURA-T12-I039    type=invoice            scored 7/8  1.47s
FATURA-T12-I040    type=invoice            scored 7/8  1.64s
FATURA-T12-I041    type=invoice            scored 7/8  1.59s
FATURA-T12-I042    type=invoice            scored 7/8  1.47s
FATURA-T12-I043    type=invoice            scored 6/7  1.73s
FATURA-T12-I044    type=invoice            scored 6/7  1.57s
FATURA-T12-I045    type=invoice            scored 6/7  1.56s
FATURA-T12-I046    type=invoice            scored 6/7  1.53s
FATURA-T12-I047    type=invoice            scored 7/8  1.47s
FATURA-T12-I048    type=invoice            scored 7/8  1.47s
FATURA-T12-I049    type=invoice            scored 7/8  1.44s
FATURA-T12-I050    type=invoice            scored 7/8  1.51s
FATURA-T12-I051    type=invoice            scored 7/8  1.47s
FATURA-T12-I052    type=invoice            scored 6/7  1.51s
FATURA-T12-I053    type=invoice            scored 7/8  1.31s
FATURA-T12-I054    type=invoice            scored 6/7  1.55s
FATURA-T12-I055    type=invoice            scored 7/8  1.35s
FATURA-T12-I056    type=invoice            scored 6/7  1.52s
FATURA-T12-I057    type=invoice            scored 6/7  1.34s
FATURA-T12-I058    type=invoice            scored 6/7  1.56s
FATURA-T12-I059    type=invoice            scored 6/7  1.53s
FATURA-T12-I060    type=invoice            scored 6/7  1.35s
FATURA-T12-I061    type=invoice            scored 7/8  1.54s
FATURA-T12-I062    type=invoice            scored 7/8  1.56s
FATURA-T12-I063    type=invoice            scored 7/8  1.47s
FATURA-T12-I064    type=invoice            scored 6/7  1.60s
FATURA-T12-I065    type=invoice            scored 7/8  1.48s
FATURA-T12-I066    type=invoice            scored 6/7  1.46s
FATURA-T12-I067    type=invoice            scored 6/7  1.40s
FATURA-T12-I068    type=invoice            scored 6/7  1.40s
FATURA-T12-I069    type=invoice            scored 7/8  1.56s
FATURA-T12-I070    type=invoice            scored 7/8  1.52s
FATURA-T12-I071    type=invoice            scored 7/8  1.47s
FATURA-T12-I072    type=invoice            scored 6/7  1.43s
FATURA-T12-I073    type=invoice            scored 6/7  1.61s
FATURA-T12-I074    type=invoice            scored 7/8  1.41s
FATURA-T12-I075    type=invoice            scored 6/7  1.51s
FATURA-T12-I076    type=invoice            scored 7/8  1.53s
FATURA-T12-I077    type=invoice            scored 7/8  1.56s
FATURA-T12-I078    type=invoice            scored 7/8  1.38s
FATURA-T12-I079    type=invoice            scored 6/7  2.40s
FATURA-T12-I080    type=invoice            scored 7/8  1.84s
FATURA-T12-I081    type=invoice            scored 6/7  2.11s
FATURA-T12-I082    type=invoice            scored 6/7  1.46s
FATURA-T12-I083    type=invoice            scored 6/7  1.62s
FATURA-T12-I084    type=invoice            scored 6/7  1.42s
FATURA-T12-I085    type=invoice            scored 7/8  1.54s
FATURA-T12-I086    type=invoice            scored 7/8  1.52s
FATURA-T12-I087    type=invoice            scored 7/8  1.79s
FATURA-T12-I088    type=invoice            scored 6/7  1.57s
FATURA-T12-I089    type=invoice            scored 7/8  1.97s
FATURA-T12-I090    type=invoice            scored 7/8  2.29s
FATURA-T12-I091    type=invoice            scored 7/8  2.18s
FATURA-T12-I092    type=invoice            scored 6/7  1.81s
FATURA-T12-I093    type=invoice            scored 7/8  1.61s
FATURA-T12-I094    type=invoice            scored 6/7  1.47s
FATURA-T12-I095    type=invoice            scored 7/8  1.63s
FATURA-T12-I096    type=invoice            scored 7/8  1.66s
FATURA-T12-I097    type=invoice            scored 7/8  1.80s
FATURA-T12-I098    type=invoice            scored 7/8  1.60s
FATURA-T12-I099    type=invoice            scored 6/7  1.56s
FATURA-T12-I100    type=invoice            scored 7/8  1.47s
FATURA-T12-I101    type=invoice            scored 7/8  1.52s
FATURA-T12-I102    type=invoice            scored 7/8  1.59s
FATURA-T12-I103    type=invoice            scored 7/8  1.60s
FATURA-T12-I104    type=invoice            scored 7/8  1.60s
FATURA-T12-I105    type=invoice            scored 6/7  1.82s
FATURA-T12-I106    type=invoice            scored 6/8  1.62s
FATURA-T12-I107    type=invoice            scored 7/8  1.65s
FATURA-T12-I108    type=invoice            scored 6/7  1.58s
FATURA-T12-I109    type=invoice            scored 6/7  1.74s
FATURA-T12-I110    type=invoice            scored 7/8  1.71s
FATURA-T12-I111    type=invoice            scored 7/8  1.52s
FATURA-T12-I112    type=invoice            scored 6/7  1.58s
FATURA-T12-I113    type=invoice            scored 6/7  1.63s
FATURA-T12-I114    type=invoice            scored 6/7  1.69s
FATURA-T12-I115    type=invoice            scored 7/8  1.65s
FATURA-T12-I116    type=invoice            scored 7/8  1.48s
FATURA-T12-I117    type=invoice            scored 7/8  1.44s
FATURA-T12-I118    type=invoice            scored 6/7  1.56s
FATURA-T12-I119    type=invoice            scored 7/8  1.56s
FATURA-T12-I120    type=invoice            scored 7/8  1.70s
FATURA-T12-I121    type=invoice            scored 7/8  1.50s
FATURA-T12-I122    type=invoice            scored 7/8  1.55s
FATURA-T12-I123    type=invoice            scored 7/8  1.55s
FATURA-T12-I124    type=invoice            scored 5/7  1.51s
FATURA-T12-I125    type=invoice            scored 6/7  1.77s
FATURA-T12-I126    type=invoice            scored 7/8  1.68s
FATURA-T12-I127    type=invoice            scored 6/7  1.81s
FATURA-T12-I128    type=invoice            scored 7/8  1.85s
FATURA-T12-I129    type=invoice            scored 6/7  1.71s
FATURA-T12-I130    type=invoice            scored 7/8  1.51s
FATURA-T12-I131    type=invoice            scored 6/7  1.79s
FATURA-T12-I132    type=invoice            scored 7/8  1.82s
FATURA-T12-I133    type=invoice            scored 6/7  1.70s
FATURA-T12-I134    type=invoice            scored 7/8  1.84s
FATURA-T12-I135    type=invoice            scored 7/8  1.78s
FATURA-T12-I136    type=invoice            scored 6/7  1.64s
FATURA-T12-I137    type=invoice            scored 6/7  1.57s
FATURA-T12-I138    type=invoice            scored 6/7  1.96s
FATURA-T12-I139    type=invoice            scored 7/8  1.83s
FATURA-T12-I140    type=invoice            scored 7/8  2.00s
FATURA-T12-I141    type=invoice            scored 7/8  1.99s
FATURA-T12-I142    type=invoice            scored 7/8  1.93s
FATURA-T12-I143    type=invoice            scored 7/8  1.77s
FATURA-T12-I144    type=invoice            scored 6/7  1.59s
FATURA-T12-I145    type=invoice            scored 7/8  1.88s
FATURA-T12-I146    type=invoice            scored 6/7  1.65s
FATURA-T12-I147    type=invoice            scored 7/8  1.91s
FATURA-T12-I148    type=invoice            scored 7/8  1.53s
FATURA-T12-I149    type=invoice            scored 7/8  1.70s
FATURA-T13-I000    type=invoice            scored 3/4  1.48s
FATURA-T13-I001    type=invoice            scored 3/4  1.32s
FATURA-T13-I002    type=invoice            scored 3/4  1.54s
FATURA-T13-I003    type=invoice            scored 3/4  1.61s
FATURA-T13-I004    type=invoice            scored 3/4  1.52s
FATURA-T13-I005    type=invoice            scored 3/4  1.48s
FATURA-T13-I006    type=invoice            scored 3/4  1.46s
FATURA-T13-I007    type=invoice            scored 3/4  1.41s
FATURA-T13-I008    type=invoice            scored 3/4  1.48s
FATURA-T13-I009    type=invoice            scored 3/4  1.54s
FATURA-T13-I010    type=invoice            scored 3/4  1.36s
FATURA-T13-I011    type=invoice            scored 3/4  1.45s
FATURA-T13-I012    type=invoice            scored 3/4  1.32s
FATURA-T13-I013    type=invoice            scored 3/4  1.50s
FATURA-T13-I014    type=invoice            scored 3/4  1.29s
FATURA-T13-I015    type=invoice            scored 3/4  1.35s
FATURA-T13-I016    type=invoice            scored 3/4  1.19s
FATURA-T13-I017    type=invoice            scored 3/4  1.54s
FATURA-T13-I018    type=invoice            scored 3/4  1.29s
FATURA-T13-I019    type=invoice            scored 3/4  1.68s
FATURA-T13-I020    type=invoice            scored 3/4  1.45s
FATURA-T13-I021    type=invoice            scored 3/4  1.35s
FATURA-T13-I022    type=invoice            scored 3/4  1.28s
FATURA-T13-I023    type=invoice            scored 3/4  1.24s
FATURA-T13-I024    type=invoice            scored 3/4  1.46s
FATURA-T13-I025    type=invoice            scored 3/4  1.47s
FATURA-T13-I026    type=invoice            scored 3/4  1.47s
FATURA-T13-I027    type=invoice            scored 3/4  1.34s
FATURA-T13-I028    type=invoice            scored 3/4  1.30s
FATURA-T13-I029    type=invoice            scored 3/4  1.50s
FATURA-T13-I030    type=invoice            scored 3/4  1.55s
FATURA-T13-I031    type=invoice            scored 3/4  1.34s
FATURA-T13-I032    type=invoice            scored 3/4  1.40s
FATURA-T13-I033    type=invoice            scored 3/4  1.41s
FATURA-T13-I034    type=invoice            scored 3/4  1.51s
FATURA-T13-I035    type=invoice            scored 3/4  1.53s
FATURA-T13-I036    type=invoice            scored 3/4  1.31s
FATURA-T13-I037    type=invoice            scored 3/4  1.30s
FATURA-T13-I038    type=invoice            scored 3/4  1.40s
FATURA-T13-I039    type=invoice            scored 3/4  1.21s
FATURA-T13-I040    type=invoice            scored 3/4  1.26s
FATURA-T13-I041    type=invoice            scored 3/4  1.33s
FATURA-T13-I042    type=invoice            scored 3/4  1.26s
FATURA-T13-I043    type=invoice            scored 3/4  1.30s
FATURA-T13-I044    type=invoice            scored 3/4  1.19s
FATURA-T13-I045    type=invoice            scored 3/4  1.41s
FATURA-T13-I046    type=invoice            scored 3/4  1.47s
FATURA-T13-I047    type=invoice            scored 3/4  1.44s
FATURA-T13-I048    type=invoice            scored 3/4  1.29s
FATURA-T13-I049    type=invoice            scored 3/4  1.45s
FATURA-T13-I050    type=invoice            scored 3/4  1.38s
FATURA-T13-I051    type=invoice            scored 3/4  1.32s
FATURA-T13-I052    type=invoice            scored 3/4  1.40s
FATURA-T13-I053    type=invoice            scored 3/4  1.24s
FATURA-T13-I054    type=invoice            scored 3/4  1.42s
FATURA-T13-I055    type=invoice            scored 3/4  1.40s
FATURA-T13-I056    type=invoice            scored 3/4  1.47s
FATURA-T13-I057    type=invoice            scored 2/4  1.35s
FATURA-T13-I058    type=invoice            scored 3/4  1.50s
FATURA-T13-I059    type=invoice            scored 3/4  1.29s
FATURA-T13-I060    type=invoice            scored 3/4  1.44s
FATURA-T13-I061    type=invoice            scored 3/4  1.26s
FATURA-T13-I062    type=invoice            scored 3/4  1.51s
FATURA-T13-I063    type=invoice            scored 3/4  1.47s
FATURA-T13-I064    type=invoice            scored 3/4  1.38s
FATURA-T13-I065    type=invoice            scored 2/4  1.45s
FATURA-T13-I066    type=invoice            scored 3/4  1.46s
FATURA-T13-I067    type=invoice            scored 3/4  1.60s
FATURA-T13-I068    type=invoice            scored 3/4  1.36s
FATURA-T13-I069    type=invoice            scored 3/4  1.40s
FATURA-T13-I070    type=invoice            scored 3/4  1.41s
FATURA-T13-I071    type=invoice            scored 3/4  1.56s
FATURA-T13-I072    type=invoice            scored 3/4  1.23s
FATURA-T13-I073    type=invoice            scored 3/4  1.23s
FATURA-T13-I074    type=invoice            scored 3/4  1.55s
FATURA-T13-I075    type=invoice            scored 3/4  1.42s
FATURA-T13-I076    type=invoice            scored 3/4  1.61s
FATURA-T13-I077    type=invoice            scored 3/4  1.51s
FATURA-T13-I078    type=invoice            scored 3/4  1.48s
FATURA-T13-I079    type=invoice            scored 3/4  1.49s
FATURA-T13-I080    type=invoice            scored 3/4  1.55s
FATURA-T13-I081    type=invoice            scored 3/4  1.34s
FATURA-T13-I082    type=invoice            scored 3/4  1.23s
FATURA-T13-I083    type=invoice            scored 3/4  1.54s
FATURA-T13-I084    type=invoice            scored 3/4  1.44s
FATURA-T13-I085    type=invoice            scored 3/4  1.46s
FATURA-T13-I086    type=invoice            scored 3/4  1.19s
FATURA-T13-I087    type=invoice            scored 3/4  1.44s
FATURA-T13-I088    type=invoice            scored 3/4  1.44s
FATURA-T13-I089    type=invoice            scored 3/4  1.44s
FATURA-T13-I090    type=invoice            scored 3/4  1.42s
FATURA-T13-I091    type=invoice            scored 3/4  1.39s
FATURA-T13-I092    type=invoice            scored 3/4  1.55s
FATURA-T13-I093    type=invoice            scored 3/4  1.47s
FATURA-T13-I094    type=invoice            scored 3/4  1.37s
FATURA-T13-I095    type=invoice            scored 3/4  1.41s
FATURA-T13-I096    type=invoice            scored 3/4  1.40s
FATURA-T13-I097    type=invoice            scored 3/4  1.39s
FATURA-T13-I098    type=invoice            scored 3/4  1.57s
FATURA-T13-I099    type=invoice            scored 3/4  1.63s
FATURA-T13-I100    type=invoice            scored 3/4  1.68s
FATURA-T13-I101    type=invoice            scored 3/4  1.60s
FATURA-T13-I102    type=invoice            scored 3/4  1.51s
FATURA-T13-I103    type=invoice            scored 3/4  1.63s
FATURA-T13-I104    type=invoice            scored 3/4  1.31s
FATURA-T13-I105    type=invoice            scored 3/4  1.46s
FATURA-T13-I106    type=invoice            scored 3/4  1.67s
FATURA-T13-I107    type=invoice            scored 3/4  1.27s
FATURA-T13-I108    type=invoice            scored 3/4  1.46s
FATURA-T13-I109    type=invoice            scored 3/4  1.39s
FATURA-T13-I110    type=invoice            scored 3/4  1.26s
FATURA-T13-I111    type=invoice            scored 3/4  1.32s
FATURA-T13-I112    type=invoice            scored 3/4  1.34s
FATURA-T13-I113    type=invoice            scored 3/4  1.36s
FATURA-T13-I114    type=invoice            scored 3/4  1.31s
FATURA-T13-I115    type=invoice            scored 3/4  1.45s
FATURA-T13-I116    type=invoice            scored 3/4  1.26s
FATURA-T13-I117    type=invoice            scored 3/4  1.34s
FATURA-T13-I118    type=invoice            scored 3/4  1.40s
FATURA-T13-I119    type=invoice            scored 3/4  1.33s
FATURA-T13-I120    type=invoice            scored 3/4  1.37s
FATURA-T13-I121    type=invoice            scored 3/4  1.32s
FATURA-T13-I122    type=invoice            scored 3/4  1.42s
FATURA-T13-I123    type=invoice            scored 3/4  1.33s
FATURA-T13-I124    type=invoice            scored 3/4  1.50s
FATURA-T13-I125    type=invoice            scored 3/4  1.34s
FATURA-T13-I126    type=invoice            scored 3/4  1.60s
FATURA-T13-I127    type=invoice            scored 3/4  1.37s
FATURA-T13-I128    type=invoice            scored 3/4  1.44s
FATURA-T13-I129    type=invoice            scored 3/4  1.46s
FATURA-T13-I130    type=invoice            scored 3/4  1.55s
FATURA-T13-I131    type=invoice            scored 3/4  1.50s
FATURA-T13-I132    type=invoice            scored 3/4  1.75s
FATURA-T13-I133    type=invoice            scored 3/4  1.68s
FATURA-T13-I134    type=invoice            scored 3/4  1.37s
FATURA-T13-I135    type=invoice            scored 3/4  1.29s
FATURA-T13-I136    type=invoice            scored 3/4  1.41s
FATURA-T13-I137    type=invoice            scored 3/4  1.39s
FATURA-T13-I138    type=invoice            scored 3/4  1.35s
FATURA-T13-I139    type=invoice            scored 3/4  1.40s
FATURA-T13-I140    type=invoice            scored 3/4  1.38s
FATURA-T13-I141    type=invoice            scored 3/4  1.36s
FATURA-T13-I142    type=invoice            scored 3/4  1.36s
FATURA-T13-I143    type=invoice            scored 3/4  1.34s
FATURA-T13-I144    type=invoice            scored 3/4  1.40s
FATURA-T13-I145    type=invoice            scored 3/4  1.39s
FATURA-T13-I146    type=invoice            scored 3/4  1.38s
FATURA-T13-I147    type=invoice            scored 3/4  1.40s
FATURA-T13-I148    type=invoice            scored 3/4  1.56s
FATURA-T13-I149    type=invoice            scored 3/4  1.37s
FATURA-T14-I000    type=invoice            scored 6/6  1.31s
FATURA-T14-I001    type=invoice            scored 6/6  1.28s
FATURA-T14-I002    type=invoice            scored 6/6  1.27s
FATURA-T14-I003    type=invoice            scored 6/6  1.22s
FATURA-T14-I004    type=invoice            scored 6/6  1.18s
FATURA-T14-I005    type=invoice            scored 6/6  1.16s
FATURA-T14-I006    type=invoice            scored 6/6  1.16s
FATURA-T14-I007    type=invoice            scored 6/6  1.17s
FATURA-T14-I008    type=invoice            scored 6/6  1.16s
FATURA-T14-I009    type=invoice            scored 6/6  1.18s
FATURA-T14-I010    type=invoice            scored 6/6  1.21s
FATURA-T14-I011    type=invoice            scored 6/6  1.32s
FATURA-T14-I012    type=invoice            scored 6/6  1.29s
FATURA-T14-I013    type=invoice            scored 6/6  1.10s
FATURA-T14-I014    type=invoice            scored 6/6  1.23s
FATURA-T14-I015    type=invoice            scored 6/6  1.20s
FATURA-T14-I016    type=invoice            scored 6/6  1.33s
FATURA-T14-I017    type=invoice            scored 6/6  1.21s
FATURA-T14-I018    type=invoice            scored 6/6  1.28s
FATURA-T14-I019    type=invoice            scored 6/6  1.18s
FATURA-T14-I020    type=invoice            scored 6/6  1.31s
FATURA-T14-I021    type=invoice            scored 6/6  1.17s
FATURA-T14-I022    type=invoice            scored 6/6  1.20s
FATURA-T14-I023    type=invoice            scored 6/6  1.28s
FATURA-T14-I024    type=invoice            scored 6/6  1.19s
FATURA-T14-I025    type=invoice            scored 6/6  1.16s
FATURA-T14-I026    type=invoice            scored 6/6  1.16s
FATURA-T14-I027    type=invoice            scored 6/6  1.18s
FATURA-T14-I028    type=invoice            scored 6/6  1.18s
FATURA-T14-I029    type=invoice            scored 6/6  1.28s
FATURA-T14-I030    type=invoice            scored 6/6  1.31s
FATURA-T14-I031    type=invoice            scored 6/6  1.15s
FATURA-T14-I032    type=invoice            scored 6/6  1.15s
FATURA-T14-I033    type=invoice            scored 6/6  1.18s
FATURA-T14-I034    type=invoice            scored 6/6  1.20s
FATURA-T14-I035    type=invoice            scored 6/6  1.23s
FATURA-T14-I036    type=invoice            scored 6/6  1.53s
FATURA-T14-I037    type=invoice            scored 6/6  1.37s
FATURA-T14-I038    type=invoice            scored 6/6  1.37s
FATURA-T14-I039    type=invoice            scored 6/6  1.41s
FATURA-T14-I040    type=invoice            scored 6/6  1.39s
FATURA-T14-I041    type=invoice            scored 6/6  1.36s
FATURA-T14-I042    type=invoice            scored 5/6  1.20s
FATURA-T14-I043    type=invoice            scored 6/6  1.16s
FATURA-T14-I044    type=invoice            scored 6/6  1.17s
FATURA-T14-I045    type=invoice            scored 6/6  1.16s
FATURA-T14-I046    type=invoice            scored 6/6  1.20s
FATURA-T14-I047    type=invoice            scored 6/6  1.26s
FATURA-T14-I048    type=invoice            scored 6/6  1.16s
FATURA-T14-I049    type=invoice            scored 6/6  1.34s
FATURA-T14-I050    type=invoice            scored 6/6  1.15s
FATURA-T14-I051    type=invoice            scored 6/6  1.26s
FATURA-T14-I052    type=invoice            scored 6/6  1.12s
FATURA-T14-I053    type=invoice            scored 6/6  1.12s
FATURA-T14-I054    type=invoice            scored 6/6  1.30s
FATURA-T14-I055    type=invoice            scored 6/6  1.32s
FATURA-T14-I056    type=invoice            scored 6/6  1.20s
FATURA-T14-I057    type=invoice            scored 6/6  1.20s
FATURA-T14-I058    type=invoice            scored 6/6  1.23s
FATURA-T14-I059    type=invoice            scored 6/6  1.32s
FATURA-T14-I060    type=invoice            scored 6/6  1.33s
FATURA-T14-I061    type=invoice            scored 6/6  1.17s
FATURA-T14-I062    type=invoice            scored 6/6  1.23s
FATURA-T14-I063    type=invoice            scored 6/6  1.24s
FATURA-T14-I064    type=invoice            scored 6/6  1.26s
FATURA-T14-I065    type=invoice            scored 6/6  1.26s
FATURA-T14-I066    type=invoice            scored 6/6  1.14s
FATURA-T14-I067    type=invoice            scored 6/6  1.16s
FATURA-T14-I068    type=invoice            scored 6/6  1.19s
FATURA-T14-I069    type=invoice            scored 6/6  1.17s
FATURA-T14-I070    type=invoice            scored 6/6  1.19s
FATURA-T14-I071    type=invoice            scored 6/6  1.33s
FATURA-T14-I072    type=invoice            scored 6/6  1.32s
FATURA-T14-I073    type=invoice            scored 6/6  1.24s
FATURA-T14-I074    type=invoice            scored 6/6  1.20s
FATURA-T14-I075    type=invoice            scored 6/6  1.27s
FATURA-T14-I076    type=invoice            scored 6/6  1.35s
FATURA-T14-I077    type=invoice            scored 6/6  1.23s
FATURA-T14-I078    type=invoice            scored 6/6  1.27s
FATURA-T14-I079    type=invoice            scored 6/6  1.15s
FATURA-T14-I080    type=invoice            scored 6/6  1.21s
FATURA-T14-I081    type=invoice            scored 6/6  1.24s
FATURA-T14-I082    type=invoice            scored 6/6  1.27s
FATURA-T14-I083    type=invoice            scored 6/6  1.15s
FATURA-T14-I084    type=invoice            scored 6/6  1.34s
FATURA-T14-I085    type=invoice            scored 6/6  1.18s
FATURA-T14-I086    type=invoice            scored 6/6  1.15s
FATURA-T14-I087    type=invoice            scored 6/6  1.23s
FATURA-T14-I088    type=invoice            scored 6/6  1.23s
FATURA-T14-I089    type=invoice            scored 6/6  1.15s
FATURA-T14-I090    type=invoice            scored 6/6  1.23s
FATURA-T14-I091    type=invoice            scored 6/6  1.26s
FATURA-T14-I092    type=invoice            scored 6/6  1.15s
FATURA-T14-I093    type=invoice            scored 6/6  1.28s
FATURA-T14-I094    type=invoice            scored 6/6  1.16s
FATURA-T14-I095    type=invoice            scored 6/6  1.23s
FATURA-T14-I096    type=invoice            scored 6/6  1.32s
FATURA-T14-I097    type=invoice            scored 6/6  1.28s
FATURA-T14-I098    type=invoice            scored 6/6  1.30s
FATURA-T14-I099    type=invoice            scored 6/6  1.37s
FATURA-T14-I100    type=invoice            scored 6/6  1.29s
FATURA-T14-I101    type=invoice            scored 6/6  1.36s
FATURA-T14-I102    type=invoice            scored 6/6  1.16s
FATURA-T14-I103    type=invoice            scored 6/6  1.20s
FATURA-T14-I104    type=invoice            scored 6/6  1.21s
FATURA-T14-I105    type=invoice            scored 6/6  1.21s
FATURA-T14-I106    type=invoice            scored 6/6  1.21s
FATURA-T14-I107    type=invoice            scored 6/6  1.22s
FATURA-T14-I108    type=invoice            scored 6/6  1.20s
FATURA-T14-I109    type=invoice            scored 6/6  1.21s
FATURA-T14-I110    type=invoice            scored 6/6  1.15s
FATURA-T14-I111    type=invoice            scored 6/6  1.24s
FATURA-T14-I112    type=invoice            scored 6/6  1.33s
FATURA-T14-I113    type=invoice            scored 6/6  1.28s
FATURA-T14-I114    type=invoice            scored 6/6  1.25s
FATURA-T14-I115    type=invoice            scored 6/6  1.31s
FATURA-T14-I116    type=invoice            scored 6/6  1.20s
FATURA-T14-I117    type=invoice            scored 6/6  1.16s
FATURA-T14-I118    type=invoice            scored 6/6  1.25s
FATURA-T14-I119    type=invoice            scored 6/6  1.33s
FATURA-T14-I120    type=invoice            scored 6/6  1.24s
FATURA-T14-I121    type=invoice            scored 6/6  1.34s
FATURA-T14-I122    type=invoice            scored 6/6  1.26s
FATURA-T14-I123    type=invoice            scored 6/6  1.21s
FATURA-T14-I124    type=invoice            scored 6/6  1.19s
FATURA-T14-I125    type=invoice            scored 6/6  1.27s
FATURA-T14-I126    type=invoice            scored 6/6  1.11s
FATURA-T14-I127    type=invoice            scored 6/6  1.21s
FATURA-T14-I128    type=invoice            scored 6/6  1.28s
FATURA-T14-I129    type=invoice            scored 6/6  1.32s
FATURA-T14-I130    type=invoice            scored 6/6  1.22s
FATURA-T14-I131    type=invoice            scored 6/6  1.13s
FATURA-T14-I132    type=invoice            scored 6/6  1.29s
FATURA-T14-I133    type=invoice            scored 6/6  1.29s
FATURA-T14-I134    type=invoice            scored 6/6  1.17s
FATURA-T14-I135    type=invoice            scored 6/6  1.20s
FATURA-T14-I136    type=invoice            scored 6/6  1.35s
FATURA-T14-I137    type=invoice            scored 6/6  1.34s
FATURA-T14-I138    type=invoice            scored 6/6  1.17s
FATURA-T14-I139    type=invoice            scored 5/6  1.24s
FATURA-T14-I140    type=invoice            scored 6/6  1.15s
FATURA-T14-I141    type=invoice            scored 6/6  1.22s
FATURA-T14-I142    type=invoice            scored 6/6  1.16s
FATURA-T14-I143    type=invoice            scored 6/6  1.31s
FATURA-T14-I144    type=invoice            scored 6/6  1.46s
FATURA-T14-I145    type=invoice            scored 6/6  1.23s
FATURA-T14-I146    type=invoice            scored 6/6  1.18s
FATURA-T14-I147    type=invoice            scored 6/6  1.14s
FATURA-T14-I148    type=invoice            scored 6/6  1.18s
FATURA-T14-I149    type=invoice            scored 6/6  1.24s
FATURA-T15-I000    type=invoice            scored 5/5  1.17s
FATURA-T15-I001    type=invoice            scored 4/4  1.16s
FATURA-T15-I002    type=invoice            scored 5/5  1.20s
FATURA-T15-I003    type=invoice            scored 5/5  1.20s
FATURA-T15-I004    type=invoice            scored 4/4  1.16s
FATURA-T15-I005    type=invoice            scored 4/4  1.08s
FATURA-T15-I006    type=invoice            scored 4/4  1.09s
FATURA-T15-I007    type=invoice            scored 5/5  1.20s
FATURA-T15-I008    type=invoice            scored 5/5  1.14s
FATURA-T15-I009    type=invoice            scored 4/4  1.10s
FATURA-T15-I010    type=invoice            scored 4/4  1.23s
FATURA-T15-I011    type=invoice            scored 5/5  1.19s
FATURA-T15-I012    type=invoice            scored 5/5  1.12s
FATURA-T15-I013    type=invoice            scored 4/4  1.11s
FATURA-T15-I014    type=invoice            scored 5/5  1.18s
FATURA-T15-I015    type=invoice            scored 5/5  1.15s
FATURA-T15-I016    type=invoice            scored 5/5  1.08s
FATURA-T15-I017    type=invoice            scored 5/5  1.18s
FATURA-T15-I018    type=invoice            scored 5/5  1.18s
FATURA-T15-I019    type=invoice            scored 5/5  1.09s
FATURA-T15-I020    type=invoice            scored 5/5  1.10s
FATURA-T15-I021    type=invoice            scored 4/4  1.06s
FATURA-T15-I022    type=invoice            scored 4/4  1.17s
FATURA-T15-I023    type=invoice            scored 5/5  1.09s
FATURA-T15-I024    type=invoice            scored 5/5  1.18s
FATURA-T15-I025    type=invoice            scored 5/5  1.07s
FATURA-T15-I026    type=invoice            scored 4/4  1.18s
FATURA-T15-I027    type=invoice            scored 5/5  1.10s
FATURA-T15-I028    type=invoice            scored 5/5  1.18s
FATURA-T15-I029    type=invoice            scored 5/5  1.18s
FATURA-T15-I030    type=invoice            scored 4/4  1.04s
FATURA-T15-I031    type=invoice            scored 4/4  1.18s
FATURA-T15-I032    type=invoice            scored 4/4  1.17s
FATURA-T15-I033    type=invoice            scored 4/4  1.19s
FATURA-T15-I034    type=invoice            scored 5/5  1.17s
FATURA-T15-I035    type=invoice            scored 5/5  1.23s
FATURA-T15-I036    type=invoice            scored 4/4  1.21s
FATURA-T15-I037    type=invoice            scored 4/4  1.10s
FATURA-T15-I038    type=invoice            scored 5/5  1.19s
FATURA-T15-I039    type=invoice            scored 5/5  1.19s
FATURA-T15-I040    type=invoice            scored 5/5  1.10s
FATURA-T15-I041    type=invoice            scored 4/4  1.18s
FATURA-T15-I042    type=invoice            scored 4/4  1.10s
FATURA-T15-I043    type=invoice            scored 4/4  1.10s
FATURA-T15-I044    type=invoice            scored 5/5  1.10s
FATURA-T15-I045    type=invoice            scored 5/5  1.29s
FATURA-T15-I046    type=invoice            scored 5/5  1.24s
FATURA-T15-I047    type=invoice            scored 4/4  1.30s
FATURA-T15-I048    type=invoice            scored 5/5  1.21s
FATURA-T15-I049    type=invoice            scored 5/5  1.20s
FATURA-T15-I050    type=invoice            scored 4/4  1.16s
FATURA-T15-I051    type=invoice            scored 5/5  1.08s
FATURA-T15-I052    type=invoice            scored 4/4  1.06s
FATURA-T15-I053    type=invoice            scored 4/4  1.16s
FATURA-T15-I054    type=invoice            scored 4/4  1.18s
FATURA-T15-I055    type=invoice            scored 5/5  1.09s
FATURA-T15-I056    type=invoice            scored 5/5  1.19s
FATURA-T15-I057    type=invoice            scored 5/5  1.21s
FATURA-T15-I058    type=invoice            scored 5/5  1.08s
FATURA-T15-I059    type=invoice            scored 5/5  1.27s
FATURA-T15-I060    type=invoice            scored 5/5  1.08s
FATURA-T15-I061    type=invoice            scored 5/5  1.19s
FATURA-T15-I062    type=invoice            scored 5/5  1.19s
FATURA-T15-I063    type=invoice            scored 4/4  1.07s
FATURA-T15-I064    type=invoice            scored 5/5  1.10s
FATURA-T15-I065    type=invoice            scored 5/5  1.18s
FATURA-T15-I066    type=invoice            scored 4/4  1.20s
FATURA-T15-I067    type=invoice            scored 5/5  1.15s
FATURA-T15-I068    type=invoice            scored 4/4  1.25s
FATURA-T15-I069    type=invoice            scored 4/5  1.19s
FATURA-T15-I070    type=invoice            scored 4/4  1.10s
FATURA-T15-I071    type=invoice            scored 5/5  1.22s
FATURA-T15-I072    type=invoice            scored 5/5  1.21s
FATURA-T15-I073    type=invoice            scored 4/4  1.20s
FATURA-T15-I074    type=invoice            scored 5/5  1.22s
FATURA-T15-I075    type=invoice            scored 5/5  1.18s
FATURA-T15-I076    type=invoice            scored 5/5  1.13s
FATURA-T15-I077    type=invoice            scored 5/5  1.18s
FATURA-T15-I078    type=invoice            scored 5/5  1.19s
FATURA-T15-I079    type=invoice            scored 5/5  1.16s
FATURA-T15-I080    type=invoice            scored 4/4  1.14s
FATURA-T15-I081    type=invoice            scored 5/5  1.06s
FATURA-T15-I082    type=invoice            scored 4/4  1.18s
FATURA-T15-I083    type=invoice            scored 4/4  1.10s
FATURA-T15-I084    type=invoice            scored 5/5  1.20s
FATURA-T15-I085    type=invoice            scored 5/5  1.19s
FATURA-T15-I086    type=invoice            scored 5/5  1.10s
FATURA-T15-I087    type=invoice            scored 5/5  1.07s
FATURA-T15-I088    type=invoice            scored 4/4  1.21s
FATURA-T15-I089    type=invoice            scored 4/4  1.19s
FATURA-T15-I090    type=invoice            scored 5/5  1.17s
FATURA-T15-I091    type=invoice            scored 5/5  1.19s
FATURA-T15-I092    type=invoice            scored 5/5  1.18s
FATURA-T15-I093    type=invoice            scored 4/4  1.08s
FATURA-T15-I094    type=invoice            scored 5/5  1.20s
FATURA-T15-I095    type=invoice            scored 5/5  1.09s
FATURA-T15-I096    type=invoice            scored 4/4  1.07s
FATURA-T15-I097    type=invoice            scored 5/5  1.19s
FATURA-T15-I098    type=invoice            scored 5/5  1.18s
FATURA-T15-I099    type=invoice            scored 5/5  1.08s
FATURA-T15-I100    type=invoice            scored 5/5  1.07s
FATURA-T15-I101    type=invoice            scored 5/5  1.21s
FATURA-T15-I102    type=invoice            scored 5/5  1.15s
FATURA-T15-I103    type=invoice            scored 5/5  1.18s
FATURA-T15-I104    type=invoice            scored 5/5  1.20s
FATURA-T15-I105    type=invoice            scored 4/4  1.18s
FATURA-T15-I106    type=invoice            scored 5/5  1.19s
FATURA-T15-I107    type=invoice            scored 5/5  1.14s
FATURA-T15-I108    type=invoice            scored 5/5  1.17s
FATURA-T15-I109    type=invoice            scored 4/4  1.11s
FATURA-T15-I110    type=invoice            scored 4/4  1.18s
FATURA-T15-I111    type=invoice            scored 5/5  1.14s
FATURA-T15-I112    type=invoice            scored 4/4  1.19s
FATURA-T15-I113    type=invoice            scored 4/4  1.21s
FATURA-T15-I114    type=invoice            scored 4/4  1.07s
FATURA-T15-I115    type=invoice            scored 5/5  1.10s
FATURA-T15-I116    type=invoice            scored 4/4  1.09s
FATURA-T15-I117    type=invoice            scored 4/4  1.07s
FATURA-T15-I118    type=invoice            scored 5/5  1.17s
FATURA-T15-I119    type=invoice            scored 5/5  1.09s
FATURA-T15-I120    type=invoice            scored 5/5  1.17s
FATURA-T15-I121    type=invoice            scored 5/5  1.06s
FATURA-T15-I122    type=invoice            scored 5/5  1.18s
FATURA-T15-I123    type=invoice            scored 4/4  1.09s
FATURA-T15-I124    type=invoice            scored 5/5  1.19s
FATURA-T15-I125    type=invoice            scored 5/5  1.22s
FATURA-T15-I126    type=invoice            scored 5/5  1.17s
FATURA-T15-I127    type=invoice            scored 4/4  1.16s
FATURA-T15-I128    type=invoice            scored 5/5  1.08s
FATURA-T15-I129    type=invoice            scored 4/4  1.16s
FATURA-T15-I130    type=invoice            scored 5/5  1.19s
FATURA-T15-I131    type=invoice            scored 5/5  1.17s
FATURA-T15-I132    type=invoice            scored 5/5  1.20s
FATURA-T15-I133    type=invoice            scored 5/5  1.16s
FATURA-T15-I134    type=invoice            scored 5/5  1.09s
FATURA-T15-I135    type=invoice            scored 5/5  1.09s
FATURA-T15-I136    type=invoice            scored 5/5  1.17s
FATURA-T15-I137    type=invoice            scored 4/5  1.20s
FATURA-T15-I138    type=invoice            scored 4/4  1.08s
FATURA-T15-I139    type=invoice            scored 5/5  1.04s
FATURA-T15-I140    type=invoice            scored 5/5  1.20s
FATURA-T15-I141    type=invoice            scored 4/4  1.19s
FATURA-T15-I142    type=invoice            scored 5/5  1.07s
FATURA-T15-I143    type=invoice            scored 5/5  1.16s
FATURA-T15-I144    type=invoice            scored 5/5  1.19s
FATURA-T15-I145    type=invoice            scored 5/5  1.05s
FATURA-T15-I146    type=invoice            scored 5/5  1.08s
FATURA-T15-I147    type=invoice            scored 4/4  1.19s
FATURA-T15-I148    type=invoice            scored 5/5  1.08s
FATURA-T15-I149    type=invoice            scored 5/5  1.22s
FATURA-T16-I000    type=invoice            scored 6/6  1.09s
FATURA-T16-I001    type=invoice            scored 6/6  1.13s
FATURA-T16-I002    type=invoice            scored 6/6  1.12s
FATURA-T16-I003    type=invoice            scored 6/6  1.17s
FATURA-T16-I004    type=invoice            scored 6/6  1.21s
FATURA-T16-I005    type=invoice            scored 6/6  1.01s
FATURA-T16-I006    type=invoice            scored 6/6  1.06s
FATURA-T16-I007    type=invoice            scored 6/6  1.14s
FATURA-T16-I008    type=invoice            scored 6/6  1.06s
FATURA-T16-I009    type=invoice            scored 6/6  1.02s
FATURA-T16-I010    type=invoice            scored 6/6  1.15s
FATURA-T16-I011    type=invoice            scored 6/6  1.02s
FATURA-T16-I012    type=invoice            scored 6/6  1.12s
FATURA-T16-I013    type=invoice            scored 6/6  1.08s
FATURA-T16-I014    type=invoice            scored 6/6  1.17s
FATURA-T16-I015    type=invoice            scored 6/6  1.06s
FATURA-T16-I016    type=invoice            scored 6/6  1.12s
FATURA-T16-I017    type=invoice            scored 6/6  1.14s
FATURA-T16-I018    type=invoice            scored 6/6  1.06s
FATURA-T16-I019    type=invoice            scored 6/6  1.21s
FATURA-T16-I020    type=invoice            scored 6/6  1.11s
FATURA-T16-I021    type=invoice            scored 6/6  1.07s
FATURA-T16-I022    type=invoice            scored 6/6  1.23s
FATURA-T16-I023    type=invoice            scored 6/6  1.12s
FATURA-T16-I024    type=invoice            scored 6/6  1.14s
FATURA-T16-I025    type=invoice            scored 6/6  1.16s
FATURA-T16-I026    type=invoice            scored 6/6  1.12s
FATURA-T16-I027    type=invoice            scored 6/6  1.14s
FATURA-T16-I028    type=invoice            scored 6/6  1.17s
FATURA-T16-I029    type=invoice            scored 6/6  1.14s
FATURA-T16-I030    type=invoice            scored 5/6  1.10s
FATURA-T16-I031    type=invoice            scored 6/6  1.14s
FATURA-T16-I032    type=invoice            scored 6/6  1.13s
FATURA-T16-I033    type=invoice            scored 6/6  1.15s
FATURA-T16-I034    type=invoice            scored 6/6  1.17s
FATURA-T16-I035    type=invoice            scored 6/6  1.20s
FATURA-T16-I036    type=invoice            scored 6/6  1.11s
FATURA-T16-I037    type=invoice            scored 6/6  1.13s
FATURA-T16-I038    type=invoice            scored 6/6  1.16s
FATURA-T16-I039    type=invoice            scored 6/6  1.11s
FATURA-T16-I040    type=invoice            scored 6/6  1.15s
FATURA-T16-I041    type=invoice            scored 6/6  1.13s
FATURA-T16-I042    type=invoice            scored 6/6  1.16s
FATURA-T16-I043    type=invoice            scored 6/6  1.04s
FATURA-T16-I044    type=invoice            scored 5/6  1.13s
FATURA-T16-I045    type=invoice            scored 6/6  1.06s
FATURA-T16-I046    type=invoice            scored 6/6  1.04s
FATURA-T16-I047    type=invoice            scored 6/6  1.12s
FATURA-T16-I048    type=invoice            scored 6/6  1.16s
FATURA-T16-I049    type=invoice            scored 6/6  1.16s
FATURA-T16-I050    type=invoice            scored 6/6  0.97s
FATURA-T16-I051    type=invoice            scored 6/6  1.13s
FATURA-T16-I052    type=invoice            scored 6/6  1.15s
FATURA-T16-I053    type=invoice            scored 6/6  1.14s
FATURA-T16-I054    type=invoice            scored 6/6  1.12s
FATURA-T16-I055    type=invoice            scored 6/6  1.17s
FATURA-T16-I056    type=invoice            scored 6/6  1.08s
FATURA-T16-I057    type=invoice            scored 6/6  1.18s
FATURA-T16-I058    type=invoice            scored 6/6  1.07s
FATURA-T16-I059    type=invoice            scored 6/6  1.14s
FATURA-T16-I060    type=invoice            scored 6/6  1.20s
FATURA-T16-I061    type=invoice            scored 6/6  1.19s
FATURA-T16-I062    type=invoice            scored 6/6  1.24s
FATURA-T16-I063    type=invoice            scored 6/6  1.13s
FATURA-T16-I064    type=invoice            scored 6/6  1.20s
FATURA-T16-I065    type=invoice            scored 6/6  1.16s
FATURA-T16-I066    type=invoice            scored 6/6  1.14s
FATURA-T16-I067    type=invoice            scored 6/6  1.11s
FATURA-T16-I068    type=invoice            scored 6/6  1.13s
FATURA-T16-I069    type=invoice            scored 6/6  1.16s
FATURA-T16-I070    type=invoice            scored 6/6  1.03s
FATURA-T16-I071    type=invoice            scored 6/6  1.10s
FATURA-T16-I072    type=invoice            scored 6/6  1.08s
FATURA-T16-I073    type=invoice            scored 6/6  1.16s
FATURA-T16-I074    type=invoice            scored 6/6  1.13s
FATURA-T16-I075    type=invoice            scored 6/6  1.12s
FATURA-T16-I076    type=invoice            scored 6/6  1.10s
FATURA-T16-I077    type=invoice            scored 6/6  1.17s
FATURA-T16-I078    type=invoice            scored 6/6  1.07s
FATURA-T16-I079    type=invoice            scored 6/6  1.16s
FATURA-T16-I080    type=invoice            scored 6/6  1.12s
FATURA-T16-I081    type=invoice            scored 6/6  1.15s
FATURA-T16-I082    type=invoice            scored 6/6  1.02s
FATURA-T16-I083    type=invoice            scored 6/6  1.11s
FATURA-T16-I084    type=invoice            scored 6/6  1.12s
FATURA-T16-I085    type=invoice            scored 6/6  1.11s
FATURA-T16-I086    type=invoice            scored 6/6  1.16s
FATURA-T16-I087    type=invoice            scored 6/6  1.15s
FATURA-T16-I088    type=invoice            scored 6/6  1.08s
FATURA-T16-I089    type=invoice            scored 6/6  1.10s
FATURA-T16-I090    type=invoice            scored 6/6  1.11s
FATURA-T16-I091    type=invoice            scored 6/6  1.12s
FATURA-T16-I092    type=invoice            scored 6/6  1.13s
FATURA-T16-I093    type=invoice            scored 6/6  1.17s
FATURA-T16-I094    type=invoice            scored 6/6  1.16s
FATURA-T16-I095    type=invoice            scored 6/6  1.09s
FATURA-T16-I096    type=invoice            scored 6/6  1.07s
FATURA-T16-I097    type=invoice            scored 6/6  1.06s
FATURA-T16-I098    type=invoice            scored 6/6  1.22s
FATURA-T16-I099    type=invoice            scored 6/6  1.14s
FATURA-T16-I100    type=invoice            scored 6/6  1.11s
FATURA-T16-I101    type=invoice            scored 6/6  1.09s
FATURA-T16-I102    type=invoice            scored 6/6  1.20s
FATURA-T16-I103    type=invoice            scored 6/6  1.09s
FATURA-T16-I104    type=invoice            scored 6/6  1.10s
FATURA-T16-I105    type=invoice            scored 6/6  1.10s
FATURA-T16-I106    type=invoice            scored 6/6  1.13s
FATURA-T16-I107    type=invoice            scored 6/6  1.03s
FATURA-T16-I108    type=invoice            scored 6/6  1.14s
FATURA-T16-I109    type=invoice            scored 6/6  1.04s
FATURA-T16-I110    type=invoice            scored 6/6  1.16s
FATURA-T16-I111    type=invoice            scored 6/6  1.15s
FATURA-T16-I112    type=invoice            scored 6/6  1.12s
FATURA-T16-I113    type=invoice            scored 6/6  1.10s
FATURA-T16-I114    type=invoice            scored 6/6  1.11s
FATURA-T16-I115    type=invoice            scored 6/6  1.09s
FATURA-T16-I116    type=invoice            scored 6/6  1.04s
FATURA-T16-I117    type=invoice            scored 6/6  1.14s
FATURA-T16-I118    type=invoice            scored 6/6  1.04s
FATURA-T16-I119    type=invoice            scored 6/6  1.09s
FATURA-T16-I120    type=invoice            scored 6/6  1.12s
FATURA-T16-I121    type=invoice            scored 6/6  1.13s
FATURA-T16-I122    type=invoice            scored 6/6  1.14s
FATURA-T16-I123    type=invoice            scored 6/6  1.21s
FATURA-T16-I124    type=invoice            scored 6/6  1.09s
FATURA-T16-I125    type=invoice            scored 6/6  1.04s
FATURA-T16-I126    type=invoice            scored 6/6  1.16s
FATURA-T16-I127    type=invoice            scored 6/6  1.16s
FATURA-T16-I128    type=invoice            scored 6/6  1.13s
FATURA-T16-I129    type=invoice            scored 6/6  1.14s
FATURA-T16-I130    type=invoice            scored 6/6  1.07s
FATURA-T16-I131    type=invoice            scored 6/6  1.13s
FATURA-T16-I132    type=invoice            scored 6/6  1.12s
FATURA-T16-I133    type=invoice            scored 6/6  1.15s
FATURA-T16-I134    type=invoice            scored 6/6  1.18s
FATURA-T16-I135    type=invoice            scored 6/6  1.06s
FATURA-T16-I136    type=invoice            scored 6/6  1.13s
FATURA-T16-I137    type=invoice            scored 6/6  1.11s
FATURA-T16-I138    type=invoice            scored 6/6  1.04s
FATURA-T16-I139    type=invoice            scored 6/6  1.15s
FATURA-T16-I140    type=invoice            scored 6/6  1.15s
FATURA-T16-I141    type=invoice            scored 6/6  1.03s
FATURA-T16-I142    type=invoice            scored 6/6  1.12s
FATURA-T16-I143    type=invoice            scored 6/6  1.07s
FATURA-T16-I144    type=invoice            scored 6/6  1.16s
FATURA-T16-I145    type=invoice            scored 6/6  1.13s
FATURA-T16-I146    type=invoice            scored 6/6  1.15s
FATURA-T16-I147    type=invoice            scored 6/6  1.09s
FATURA-T16-I148    type=invoice            scored 6/6  1.06s
FATURA-T16-I149    type=invoice            scored 6/6  1.14s
FATURA-T17-I000    type=invoice            scored 7/7  1.16s
FATURA-T17-I001    type=invoice            scored 7/7  1.22s
FATURA-T17-I002    type=invoice            scored 7/7  1.24s
FATURA-T17-I003    type=invoice            scored 7/7  1.17s
FATURA-T17-I004    type=invoice            scored 7/7  1.11s
FATURA-T17-I005    type=invoice            scored 7/7  1.15s
FATURA-T17-I006    type=invoice            scored 7/7  1.16s
FATURA-T17-I007    type=invoice            scored 7/7  1.21s
FATURA-T17-I008    type=invoice            scored 7/7  1.13s
FATURA-T17-I009    type=invoice            scored 7/7  1.12s
FATURA-T17-I010    type=invoice            scored 6/7  1.19s
FATURA-T17-I011    type=invoice            scored 7/7  1.08s
FATURA-T17-I012    type=invoice            scored 6/7  1.14s
FATURA-T17-I013    type=invoice            scored 7/7  1.12s
FATURA-T17-I014    type=invoice            scored 7/7  1.21s
FATURA-T17-I015    type=invoice            scored 7/7  1.22s
FATURA-T17-I016    type=invoice            scored 7/7  1.11s
FATURA-T17-I017    type=invoice            scored 7/7  1.16s
FATURA-T17-I018    type=invoice            scored 7/7  1.18s
FATURA-T17-I019    type=invoice            scored 7/7  1.16s
FATURA-T17-I020    type=invoice            scored 7/7  1.16s
FATURA-T17-I021    type=invoice            scored 7/7  1.17s
FATURA-T17-I022    type=invoice            scored 7/7  1.11s
FATURA-T17-I023    type=invoice            scored 7/7  1.21s
FATURA-T17-I024    type=invoice            scored 7/7  1.17s
FATURA-T17-I025    type=invoice            scored 6/7  1.12s
FATURA-T17-I026    type=invoice            scored 6/7  1.05s
FATURA-T17-I027    type=invoice            scored 7/7  1.24s
FATURA-T17-I028    type=invoice            scored 7/7  1.16s
FATURA-T17-I029    type=invoice            scored 7/7  1.16s
FATURA-T17-I030    type=invoice            scored 7/7  1.19s
FATURA-T17-I031    type=invoice            scored 7/7  1.17s
FATURA-T17-I032    type=invoice            scored 7/7  1.21s
FATURA-T17-I033    type=invoice            scored 7/7  1.17s
FATURA-T17-I034    type=invoice            scored 7/7  1.12s
FATURA-T17-I035    type=invoice            scored 7/7  1.20s
FATURA-T17-I036    type=invoice            scored 7/7  1.15s
FATURA-T17-I037    type=invoice            scored 7/7  1.25s
FATURA-T17-I038    type=invoice            scored 6/7  1.20s
FATURA-T17-I039    type=invoice            scored 7/7  1.16s
FATURA-T17-I040    type=invoice            scored 7/7  1.18s
FATURA-T17-I041    type=invoice            scored 7/7  1.15s
FATURA-T17-I042    type=invoice            scored 7/7  1.17s
FATURA-T17-I043    type=invoice            scored 7/7  1.20s
FATURA-T17-I044    type=invoice            scored 7/7  1.11s
FATURA-T17-I045    type=invoice            scored 7/7  1.20s
FATURA-T17-I046    type=invoice            scored 7/7  1.15s
FATURA-T17-I047    type=invoice            scored 7/7  1.16s
FATURA-T17-I048    type=invoice            scored 7/7  1.19s
FATURA-T17-I049    type=invoice            scored 7/7  1.15s
FATURA-T17-I050    type=invoice            scored 7/7  1.12s
FATURA-T17-I051    type=invoice            scored 7/7  1.11s
FATURA-T17-I052    type=invoice            scored 7/7  1.14s
FATURA-T17-I053    type=invoice            scored 7/7  1.15s
FATURA-T17-I054    type=invoice            scored 7/7  1.13s
FATURA-T17-I055    type=invoice            scored 7/7  1.19s
FATURA-T17-I056    type=invoice            scored 7/7  1.19s
FATURA-T17-I057    type=invoice            scored 7/7  1.18s
FATURA-T17-I058    type=invoice            scored 7/7  1.12s
FATURA-T17-I059    type=invoice            scored 7/7  1.11s
FATURA-T17-I060    type=invoice            scored 7/7  1.21s
FATURA-T17-I061    type=invoice            scored 7/7  1.14s
FATURA-T17-I062    type=invoice            scored 7/7  1.20s
FATURA-T17-I063    type=invoice            scored 7/7  1.10s
FATURA-T17-I064    type=invoice            scored 7/7  1.10s
FATURA-T17-I065    type=invoice            scored 6/7  1.25s
FATURA-T17-I066    type=invoice            scored 7/7  1.19s
FATURA-T17-I067    type=invoice            scored 7/7  1.14s
FATURA-T17-I068    type=invoice            scored 7/7  1.12s
FATURA-T17-I069    type=invoice            scored 7/7  1.21s
FATURA-T17-I070    type=invoice            scored 7/7  1.12s
FATURA-T17-I071    type=invoice            scored 7/7  1.11s
FATURA-T17-I072    type=invoice            scored 7/7  1.22s
FATURA-T17-I073    type=invoice            scored 7/7  1.22s
FATURA-T17-I074    type=invoice            scored 7/7  1.19s
FATURA-T17-I075    type=invoice            scored 7/7  1.22s
FATURA-T17-I076    type=invoice            scored 7/7  1.14s
FATURA-T17-I077    type=invoice            scored 7/7  1.15s
FATURA-T17-I078    type=invoice            scored 7/7  1.15s
FATURA-T17-I079    type=invoice            scored 7/7  1.17s
FATURA-T17-I080    type=invoice            scored 7/7  1.23s
FATURA-T17-I081    type=invoice            scored 7/7  1.10s
FATURA-T17-I082    type=invoice            scored 7/7  1.15s
FATURA-T17-I083    type=invoice            scored 7/7  1.20s
FATURA-T17-I084    type=invoice            scored 7/7  1.18s
FATURA-T17-I085    type=invoice            scored 7/7  1.20s
FATURA-T17-I086    type=invoice            scored 7/7  1.22s
FATURA-T17-I087    type=invoice            scored 7/7  1.13s
FATURA-T17-I088    type=invoice            scored 5/7  1.13s
FATURA-T17-I089    type=invoice            scored 7/7  1.13s
FATURA-T17-I090    type=invoice            scored 7/7  1.21s
FATURA-T17-I091    type=invoice            scored 7/7  1.15s
FATURA-T17-I092    type=invoice            scored 7/7  1.15s
FATURA-T17-I093    type=invoice            scored 7/7  1.16s
FATURA-T17-I094    type=invoice            scored 7/7  1.18s
FATURA-T17-I095    type=invoice            scored 7/7  1.21s
FATURA-T17-I096    type=invoice            scored 7/7  1.18s
FATURA-T17-I097    type=invoice            scored 7/7  1.14s
FATURA-T17-I098    type=invoice            scored 7/7  1.05s
FATURA-T17-I099    type=invoice            scored 7/7  1.13s
FATURA-T17-I100    type=invoice            scored 7/7  1.25s
FATURA-T17-I101    type=invoice            scored 7/7  1.08s
FATURA-T17-I102    type=invoice            scored 7/7  1.12s
FATURA-T17-I103    type=invoice            scored 7/7  1.22s
FATURA-T17-I104    type=invoice            scored 7/7  1.11s
FATURA-T17-I105    type=invoice            scored 7/7  1.21s
FATURA-T17-I106    type=invoice            scored 7/7  1.19s
FATURA-T17-I107    type=invoice            scored 7/7  1.12s
FATURA-T17-I108    type=invoice            scored 7/7  1.19s
FATURA-T17-I109    type=invoice            scored 7/7  1.20s
FATURA-T17-I110    type=invoice            scored 7/7  1.20s
FATURA-T17-I111    type=invoice            scored 7/7  1.09s
FATURA-T17-I112    type=invoice            scored 7/7  1.16s
FATURA-T17-I113    type=invoice            scored 7/7  1.15s
FATURA-T17-I114    type=invoice            scored 7/7  1.09s
FATURA-T17-I115    type=invoice            scored 7/7  1.22s
FATURA-T17-I116    type=invoice            scored 7/7  1.18s
FATURA-T17-I117    type=invoice            scored 7/7  1.22s
FATURA-T17-I118    type=invoice            scored 7/7  1.21s
FATURA-T17-I119    type=invoice            scored 7/7  1.12s
FATURA-T17-I120    type=invoice            scored 7/7  1.23s
FATURA-T17-I121    type=invoice            scored 7/7  1.16s
FATURA-T17-I122    type=invoice            scored 7/7  1.12s
FATURA-T17-I123    type=invoice            scored 7/7  1.16s
FATURA-T17-I124    type=invoice            scored 7/7  1.22s
FATURA-T17-I125    type=invoice            scored 7/7  1.15s
FATURA-T17-I126    type=invoice            scored 7/7  1.24s
FATURA-T17-I127    type=invoice            scored 7/7  1.11s
FATURA-T17-I128    type=invoice            scored 7/7  1.20s
FATURA-T17-I129    type=invoice            scored 7/7  1.09s
FATURA-T17-I130    type=invoice            scored 7/7  1.08s
FATURA-T17-I131    type=invoice            scored 7/7  1.11s
FATURA-T17-I132    type=invoice            scored 7/7  1.13s
FATURA-T17-I133    type=invoice            scored 7/7  1.08s
FATURA-T17-I134    type=invoice            scored 7/7  1.18s
FATURA-T17-I135    type=invoice            scored 7/7  1.14s
FATURA-T17-I136    type=invoice            scored 7/7  1.14s
FATURA-T17-I137    type=invoice            scored 7/7  1.15s
FATURA-T17-I138    type=invoice            scored 7/7  1.15s
FATURA-T17-I139    type=invoice            scored 7/7  1.17s
FATURA-T17-I140    type=invoice            scored 7/7  1.09s
FATURA-T17-I141    type=invoice            scored 7/7  1.12s
FATURA-T17-I142    type=invoice            scored 7/7  1.17s
FATURA-T17-I143    type=invoice            scored 7/7  1.10s
FATURA-T17-I144    type=invoice            scored 7/7  1.15s
FATURA-T17-I145    type=invoice            scored 7/7  1.13s
FATURA-T17-I146    type=invoice            scored 7/7  1.19s
FATURA-T17-I147    type=invoice            scored 7/7  1.11s
FATURA-T17-I148    type=invoice            scored 7/7  1.16s
FATURA-T17-I149    type=invoice            scored 7/7  1.20s
FATURA-T18-I000    type=invoice            scored 5/6  1.09s
FATURA-T18-I001    type=invoice            scored 6/7  1.13s
FATURA-T18-I002    type=invoice            scored 5/6  1.13s
FATURA-T18-I003    type=invoice            scored 6/7  1.10s
FATURA-T18-I004    type=invoice            scored 4/5  1.19s
FATURA-T18-I005    type=invoice            scored 6/7  1.17s
FATURA-T18-I006    type=invoice            scored 6/7  1.18s
FATURA-T18-I007    type=invoice            scored 5/6  1.11s
FATURA-T18-I008    type=invoice            scored 6/7  1.10s
FATURA-T18-I009    type=invoice            scored 5/6  1.10s
FATURA-T18-I010    type=invoice            scored 6/7  1.18s
FATURA-T18-I011    type=invoice            scored 5/6  1.07s
FATURA-T18-I012    type=invoice            scored 5/6  1.12s
FATURA-T18-I013    type=invoice            scored 6/7  1.19s
FATURA-T18-I014    type=invoice            scored 6/7  1.13s
FATURA-T18-I015    type=invoice            scored 6/7  1.12s
FATURA-T18-I016    type=invoice            scored 5/6  1.09s
FATURA-T18-I017    type=invoice            scored 5/6  1.09s
FATURA-T18-I018    type=invoice            scored 5/6  1.14s
FATURA-T18-I019    type=invoice            scored 6/7  1.11s
FATURA-T18-I020    type=invoice            scored 6/7  1.16s
FATURA-T18-I021    type=invoice            scored 6/7  1.16s
FATURA-T18-I022    type=invoice            scored 6/7  1.16s
FATURA-T18-I023    type=invoice            scored 6/7  1.09s
FATURA-T18-I024    type=invoice            scored 5/6  1.09s
FATURA-T18-I025    type=invoice            scored 6/7  1.14s
FATURA-T18-I026    type=invoice            scored 5/6  1.17s
FATURA-T18-I027    type=invoice            scored 6/7  1.14s
FATURA-T18-I028    type=invoice            scored 5/6  1.25s
FATURA-T18-I029    type=invoice            scored 5/6  1.08s
FATURA-T18-I030    type=invoice            scored 5/6  1.11s
FATURA-T18-I031    type=invoice            scored 6/7  1.10s
FATURA-T18-I032    type=invoice            scored 5/6  1.13s
FATURA-T18-I033    type=invoice            scored 5/6  1.17s
FATURA-T18-I034    type=invoice            scored 6/7  1.15s
FATURA-T18-I035    type=invoice            scored 6/7  1.03s
FATURA-T18-I036    type=invoice            scored 6/7  1.18s
FATURA-T18-I037    type=invoice            scored 5/6  1.11s
FATURA-T18-I038    type=invoice            scored 6/7  1.12s
FATURA-T18-I039    type=invoice            scored 6/7  1.18s
FATURA-T18-I040    type=invoice            scored 6/7  1.19s
FATURA-T18-I041    type=invoice            scored 5/6  1.15s
FATURA-T18-I042    type=invoice            scored 6/7  1.14s
FATURA-T18-I043    type=invoice            scored 6/7  1.18s
FATURA-T18-I044    type=invoice            scored 6/7  1.09s
FATURA-T18-I045    type=invoice            scored 6/7  1.19s
FATURA-T18-I046    type=invoice            scored 6/7  1.18s
FATURA-T18-I047    type=invoice            scored 6/7  1.16s
FATURA-T18-I048    type=invoice            scored 6/7  1.14s
FATURA-T18-I049    type=invoice            scored 6/7  1.18s
FATURA-T18-I050    type=invoice            scored 5/6  1.16s
FATURA-T18-I051    type=invoice            scored 6/7  1.06s
FATURA-T18-I052    type=invoice            scored 6/7  1.11s
FATURA-T18-I053    type=invoice            scored 6/7  1.16s
FATURA-T18-I054    type=invoice            scored 5/6  1.11s
FATURA-T18-I055    type=invoice            scored 6/7  1.12s
FATURA-T18-I056    type=invoice            scored 6/7  1.19s
FATURA-T18-I057    type=invoice            scored 6/7  1.08s
FATURA-T18-I058    type=invoice            scored 6/7  1.14s
FATURA-T18-I059    type=invoice            scored 6/7  1.09s
FATURA-T18-I060    type=invoice            scored 6/7  1.19s
FATURA-T18-I061    type=invoice            scored 5/6  1.17s
FATURA-T18-I062    type=invoice            scored 6/7  1.12s
FATURA-T18-I063    type=invoice            scored 6/7  1.10s
FATURA-T18-I064    type=invoice            scored 5/6  1.20s
FATURA-T18-I065    type=invoice            scored 6/7  1.19s
FATURA-T18-I066    type=invoice            scored 6/7  1.12s
FATURA-T18-I067    type=invoice            scored 6/7  1.18s
FATURA-T18-I068    type=invoice            scored 5/6  1.21s
FATURA-T18-I069    type=invoice            scored 6/7  1.16s
FATURA-T18-I070    type=invoice            scored 5/6  1.16s
FATURA-T18-I071    type=invoice            scored 5/6  1.07s
FATURA-T18-I072    type=invoice            scored 5/6  1.13s
FATURA-T18-I073    type=invoice            scored 6/7  1.12s
FATURA-T18-I074    type=invoice            scored 5/6  1.18s
FATURA-T18-I075    type=invoice            scored 5/6  1.18s
FATURA-T18-I076    type=invoice            scored 6/7  1.20s
FATURA-T18-I077    type=invoice            scored 6/7  1.10s
FATURA-T18-I078    type=invoice            scored 6/7  1.15s
FATURA-T18-I079    type=invoice            scored 6/7  1.18s
FATURA-T18-I080    type=invoice            scored 6/7  1.15s
FATURA-T18-I081    type=invoice            scored 6/7  1.09s
FATURA-T18-I082    type=invoice            scored 6/7  1.20s
FATURA-T18-I083    type=invoice            scored 5/6  1.09s
FATURA-T18-I084    type=invoice            scored 6/7  1.08s
FATURA-T18-I085    type=invoice            scored 6/7  1.14s
FATURA-T18-I086    type=invoice            scored 5/6  1.12s
FATURA-T18-I087    type=invoice            scored 5/6  1.20s
FATURA-T18-I088    type=invoice            scored 6/7  1.18s
FATURA-T18-I089    type=invoice            scored 5/6  1.12s
FATURA-T18-I090    type=invoice            scored 6/7  1.19s
FATURA-T18-I091    type=invoice            scored 5/6  1.17s
FATURA-T18-I092    type=invoice            scored 5/6  1.15s
FATURA-T18-I093    type=invoice            scored 6/7  1.14s
FATURA-T18-I094    type=invoice            scored 5/6  1.17s
FATURA-T18-I095    type=invoice            scored 5/6  1.10s
FATURA-T18-I096    type=invoice            scored 5/6  1.18s
FATURA-T18-I097    type=invoice            scored 5/6  1.12s
FATURA-T18-I098    type=invoice            scored 5/6  1.11s
FATURA-T18-I099    type=invoice            scored 6/7  1.10s
FATURA-T18-I100    type=invoice            scored 6/7  1.11s
FATURA-T18-I101    type=invoice            scored 5/6  1.18s
FATURA-T18-I102    type=invoice            scored 5/6  1.19s
FATURA-T18-I103    type=invoice            scored 6/7  1.18s
FATURA-T18-I104    type=invoice            scored 5/6  1.13s
FATURA-T18-I105    type=invoice            scored 6/7  1.19s
FATURA-T18-I106    type=invoice            scored 6/7  1.14s
FATURA-T18-I107    type=invoice            scored 5/6  1.14s
FATURA-T18-I108    type=invoice            scored 6/7  1.17s
FATURA-T18-I109    type=invoice            scored 6/7  1.17s
FATURA-T18-I110    type=invoice            scored 6/7  1.15s
FATURA-T18-I111    type=invoice            scored 6/7  1.15s
FATURA-T18-I112    type=invoice            scored 6/7  1.13s
FATURA-T18-I113    type=invoice            scored 6/7  1.08s
FATURA-T18-I114    type=invoice            scored 6/7  1.10s
FATURA-T18-I115    type=invoice            scored 6/7  1.15s
FATURA-T18-I116    type=invoice            scored 5/6  1.10s
FATURA-T18-I117    type=invoice            scored 6/7  1.15s
FATURA-T18-I118    type=invoice            scored 6/7  1.18s
FATURA-T18-I119    type=invoice            scored 5/6  1.19s
FATURA-T18-I120    type=invoice            scored 6/7  1.10s
FATURA-T18-I121    type=invoice            scored 6/7  1.10s
FATURA-T18-I122    type=invoice            scored 5/6  1.17s
FATURA-T18-I123    type=invoice            scored 6/7  1.17s
FATURA-T18-I124    type=invoice            scored 6/7  1.20s
FATURA-T18-I125    type=invoice            scored 6/7  1.24s
FATURA-T18-I126    type=invoice            scored 6/7  1.13s
FATURA-T18-I127    type=invoice            scored 5/6  1.17s
FATURA-T18-I128    type=invoice            scored 6/7  1.13s
FATURA-T18-I129    type=invoice            scored 6/7  1.17s
FATURA-T18-I130    type=invoice            scored 6/7  1.12s
FATURA-T18-I131    type=invoice            scored 5/6  1.18s
FATURA-T18-I132    type=invoice            scored 6/7  1.07s
FATURA-T18-I133    type=invoice            scored 6/7  1.09s
FATURA-T18-I134    type=invoice            scored 6/7  1.13s
FATURA-T18-I135    type=invoice            scored 6/7  1.16s
FATURA-T18-I136    type=invoice            scored 5/6  1.06s
FATURA-T18-I137    type=invoice            scored 6/7  1.19s
FATURA-T18-I138    type=invoice            scored 5/6  1.10s
FATURA-T18-I139    type=invoice            scored 6/7  1.11s
FATURA-T18-I140    type=invoice            scored 6/7  1.20s
FATURA-T18-I141    type=invoice            scored 6/7  1.20s
FATURA-T18-I142    type=invoice            scored 5/6  1.10s
FATURA-T18-I143    type=invoice            scored 5/6  1.17s
FATURA-T18-I144    type=invoice            scored 6/7  1.14s
FATURA-T18-I145    type=invoice            scored 6/7  1.20s
FATURA-T18-I146    type=invoice            scored 5/6  1.16s
FATURA-T18-I147    type=invoice            scored 6/7  1.09s
FATURA-T18-I148    type=invoice            scored 5/6  1.18s
FATURA-T18-I149    type=invoice            scored 6/7  1.10s
FATURA-T19-I000    type=invoice            scored 5/5  1.18s
FATURA-T19-I001    type=invoice            scored 5/5  1.08s
FATURA-T19-I002    type=invoice            scored 5/5  1.06s
FATURA-T19-I003    type=invoice            scored 5/5  1.01s
FATURA-T19-I004    type=invoice            scored 5/5  1.16s
FATURA-T19-I005    type=invoice            scored 5/5  1.14s
FATURA-T19-I006    type=invoice            scored 5/5  1.18s
FATURA-T19-I007    type=unknown            scored 0/5  1.11s
FATURA-T19-I008    type=invoice            scored 5/5  1.17s
FATURA-T19-I009    type=invoice            scored 4/5  1.00s
FATURA-T19-I010    type=invoice            scored 5/5  1.04s
FATURA-T19-I011    type=invoice            scored 5/5  1.00s
FATURA-T19-I012    type=invoice            scored 5/5  1.07s
FATURA-T19-I013    type=invoice            scored 5/5  1.05s
FATURA-T19-I014    type=invoice            scored 5/5  1.10s
FATURA-T19-I015    type=invoice            scored 5/5  1.07s
FATURA-T19-I016    type=invoice            scored 5/5  1.07s
FATURA-T19-I017    type=invoice            scored 5/5  1.14s
FATURA-T19-I018    type=invoice            scored 5/5  1.16s
FATURA-T19-I019    type=invoice            scored 5/5  1.11s
FATURA-T19-I020    type=invoice            scored 5/5  1.21s
FATURA-T19-I021    type=invoice            scored 5/5  1.05s
FATURA-T19-I022    type=invoice            scored 5/5  1.03s
FATURA-T19-I023    type=invoice            scored 5/5  1.05s
FATURA-T19-I024    type=invoice            scored 5/5  1.03s
FATURA-T19-I025    type=invoice            scored 5/5  1.08s
FATURA-T19-I026    type=invoice            scored 5/5  1.06s
FATURA-T19-I027    type=invoice            scored 5/5  1.12s
FATURA-T19-I028    type=invoice            scored 5/5  1.03s
FATURA-T19-I029    type=invoice            scored 5/5  1.06s
FATURA-T19-I030    type=invoice            scored 5/5  1.04s
FATURA-T19-I031    type=invoice            scored 5/5  1.07s
FATURA-T19-I032    type=invoice            scored 5/5  1.14s
FATURA-T19-I033    type=invoice            scored 5/5  1.02s
FATURA-T19-I034    type=invoice            scored 5/5  1.19s
FATURA-T19-I035    type=invoice            scored 5/5  1.08s
FATURA-T19-I036    type=invoice            scored 5/5  0.99s
FATURA-T19-I037    type=invoice            scored 5/5  1.11s
FATURA-T19-I038    type=invoice            scored 5/5  1.13s
FATURA-T19-I039    type=invoice            scored 5/5  1.12s
FATURA-T19-I040    type=invoice            scored 5/5  1.17s
FATURA-T19-I041    type=invoice            scored 5/5  1.11s
FATURA-T19-I042    type=invoice            scored 5/5  1.16s
FATURA-T19-I043    type=invoice            scored 5/5  1.09s
FATURA-T19-I044    type=invoice            scored 5/5  1.24s
FATURA-T19-I045    type=invoice            scored 5/5  1.05s
FATURA-T19-I046    type=invoice            scored 5/5  1.03s
FATURA-T19-I047    type=invoice            scored 5/5  1.16s
FATURA-T19-I048    type=invoice            scored 5/5  1.13s
FATURA-T19-I049    type=invoice            scored 5/5  1.10s
FATURA-T19-I050    type=invoice            scored 5/5  1.02s
FATURA-T19-I051    type=invoice            scored 5/5  1.03s
FATURA-T19-I052    type=invoice            scored 5/5  1.11s
FATURA-T19-I053    type=invoice            scored 5/5  0.98s
FATURA-T19-I054    type=invoice            scored 5/5  0.99s
FATURA-T19-I055    type=invoice            scored 5/5  1.16s
FATURA-T19-I056    type=invoice            scored 5/5  1.05s
FATURA-T19-I057    type=invoice            scored 5/5  1.08s
FATURA-T19-I058    type=invoice            scored 5/5  1.10s
FATURA-T19-I059    type=invoice            scored 5/5  1.01s
FATURA-T19-I060    type=invoice            scored 5/5  1.04s
FATURA-T19-I061    type=invoice            scored 5/5  1.14s
FATURA-T19-I062    type=invoice            scored 5/5  1.20s
FATURA-T19-I063    type=invoice            scored 5/5  1.00s
FATURA-T19-I064    type=invoice            scored 5/5  1.16s
FATURA-T19-I065    type=invoice            scored 5/5  1.10s
FATURA-T19-I066    type=invoice            scored 5/5  1.11s
FATURA-T19-I067    type=invoice            scored 5/5  1.09s
FATURA-T19-I068    type=invoice            scored 5/5  1.07s
FATURA-T19-I069    type=invoice            scored 5/5  1.11s
FATURA-T19-I070    type=invoice            scored 5/5  1.12s
FATURA-T19-I071    type=invoice            scored 5/5  1.14s
FATURA-T19-I072    type=invoice            scored 5/5  1.10s
FATURA-T19-I073    type=invoice            scored 5/5  1.07s
FATURA-T19-I074    type=invoice            scored 5/5  1.11s
FATURA-T19-I075    type=invoice            scored 5/5  1.10s
FATURA-T19-I076    type=invoice            scored 5/5  1.06s
FATURA-T19-I077    type=invoice            scored 5/5  1.16s
FATURA-T19-I078    type=invoice            scored 5/5  1.16s
FATURA-T19-I079    type=invoice            scored 5/5  1.00s
FATURA-T19-I080    type=invoice            scored 5/5  1.16s
FATURA-T19-I081    type=invoice            scored 5/5  1.10s
FATURA-T19-I082    type=invoice            scored 5/5  1.13s
FATURA-T19-I083    type=invoice            scored 5/5  1.09s
FATURA-T19-I084    type=invoice            scored 5/5  1.16s
FATURA-T19-I085    type=invoice            scored 5/5  1.06s
FATURA-T19-I086    type=invoice            scored 5/5  1.17s
FATURA-T19-I087    type=invoice            scored 5/5  1.09s
FATURA-T19-I088    type=invoice            scored 5/5  1.05s
FATURA-T19-I089    type=invoice            scored 5/5  1.11s
FATURA-T19-I090    type=invoice            scored 5/5  1.18s
FATURA-T19-I091    type=invoice            scored 5/5  1.19s
FATURA-T19-I092    type=invoice            scored 5/5  1.07s
FATURA-T19-I093    type=invoice            scored 5/5  1.22s
FATURA-T19-I094    type=invoice            scored 5/5  1.18s
FATURA-T19-I095    type=invoice            scored 5/5  1.05s
FATURA-T19-I096    type=invoice            scored 5/5  1.18s
FATURA-T19-I097    type=invoice            scored 5/5  1.15s
FATURA-T19-I098    type=invoice            scored 5/5  1.05s
FATURA-T19-I099    type=invoice            scored 5/5  1.17s
FATURA-T19-I100    type=invoice            scored 5/5  1.18s
FATURA-T19-I101    type=invoice            scored 5/5  1.06s
FATURA-T19-I102    type=invoice            scored 5/5  1.04s
FATURA-T19-I103    type=invoice            scored 5/5  1.00s
FATURA-T19-I104    type=invoice            scored 5/5  1.06s
FATURA-T19-I105    type=invoice            scored 5/5  1.17s
FATURA-T19-I106    type=invoice            scored 5/5  1.02s
FATURA-T19-I107    type=invoice            scored 5/5  1.04s
FATURA-T19-I108    type=invoice            scored 5/5  1.14s
FATURA-T19-I109    type=invoice            scored 5/5  1.01s
FATURA-T19-I110    type=invoice            scored 5/5  1.03s
FATURA-T19-I111    type=invoice            scored 5/5  1.11s
FATURA-T19-I112    type=invoice            scored 5/5  1.15s
FATURA-T19-I113    type=invoice            scored 5/5  1.11s
FATURA-T19-I114    type=invoice            scored 5/5  1.07s
FATURA-T19-I115    type=invoice            scored 5/5  0.99s
FATURA-T19-I116    type=invoice            scored 5/5  1.07s
FATURA-T19-I117    type=invoice            scored 5/5  1.11s
FATURA-T19-I118    type=invoice            scored 5/5  1.11s
FATURA-T19-I119    type=invoice            scored 5/5  1.17s
FATURA-T19-I120    type=invoice            scored 5/5  1.02s
FATURA-T19-I121    type=invoice            scored 5/5  1.12s
FATURA-T19-I122    type=invoice            scored 5/5  1.06s
FATURA-T19-I123    type=invoice            scored 5/5  1.05s
FATURA-T19-I124    type=invoice            scored 5/5  1.11s
FATURA-T19-I125    type=invoice            scored 5/5  1.11s
FATURA-T19-I126    type=invoice            scored 5/5  1.01s
FATURA-T19-I127    type=invoice            scored 5/5  1.03s
FATURA-T19-I128    type=invoice            scored 5/5  1.04s
FATURA-T19-I129    type=invoice            scored 5/5  1.03s
FATURA-T19-I130    type=invoice            scored 5/5  1.03s
FATURA-T19-I131    type=invoice            scored 5/5  1.10s
FATURA-T19-I132    type=invoice            scored 5/5  1.09s
FATURA-T19-I133    type=invoice            scored 5/5  1.16s
FATURA-T19-I134    type=invoice            scored 5/5  1.09s
FATURA-T19-I135    type=invoice            scored 5/5  1.04s
FATURA-T19-I136    type=invoice            scored 5/5  1.11s
FATURA-T19-I137    type=invoice            scored 5/5  1.10s
FATURA-T19-I138    type=invoice            scored 5/5  1.14s
FATURA-T19-I139    type=invoice            scored 5/5  1.16s
FATURA-T19-I140    type=invoice            scored 5/5  1.08s
FATURA-T19-I141    type=invoice            scored 5/5  1.17s
FATURA-T19-I142    type=invoice            scored 5/5  1.08s
FATURA-T19-I143    type=invoice            scored 5/5  1.04s
FATURA-T19-I144    type=invoice            scored 5/5  1.06s
FATURA-T19-I145    type=invoice            scored 5/5  1.06s
FATURA-T19-I146    type=invoice            scored 5/5  1.18s
FATURA-T19-I147    type=invoice            scored 5/5  1.15s
FATURA-T19-I148    type=invoice            scored 5/5  1.08s
FATURA-T19-I149    type=invoice            scored 5/5  1.07s
FATURA-T20-I000    type=invoice            scored 4/4  1.05s
FATURA-T20-I001    type=invoice            scored 5/5  1.09s
FATURA-T20-I002    type=invoice            scored 5/5  1.05s
FATURA-T20-I003    type=invoice            scored 4/4  1.09s
FATURA-T20-I004    type=invoice            scored 5/5  1.04s
FATURA-T20-I005    type=invoice            scored 5/5  1.07s
FATURA-T20-I006    type=invoice            scored 4/4  1.05s
FATURA-T20-I007    type=invoice            scored 4/4  1.06s
FATURA-T20-I008    type=invoice            scored 5/5  0.99s
FATURA-T20-I009    type=invoice            scored 5/5  1.08s
FATURA-T20-I010    type=invoice            scored 5/5  1.00s
FATURA-T20-I011    type=invoice            scored 4/4  0.99s
FATURA-T20-I012    type=invoice            scored 4/4  1.00s
FATURA-T20-I013    type=invoice            scored 4/4  1.05s
FATURA-T20-I014    type=invoice            scored 5/5  1.03s
FATURA-T20-I015    type=invoice            scored 4/4  1.05s
FATURA-T20-I016    type=invoice            scored 5/5  0.99s
FATURA-T20-I017    type=invoice            scored 5/5  1.03s
FATURA-T20-I018    type=invoice            scored 5/5  1.08s
FATURA-T20-I019    type=invoice            scored 4/4  1.05s
FATURA-T20-I020    type=invoice            scored 5/5  1.02s
FATURA-T20-I021    type=invoice            scored 4/4  1.01s
FATURA-T20-I022    type=invoice            scored 5/5  1.05s
FATURA-T20-I023    type=invoice            scored 4/4  1.00s
FATURA-T20-I024    type=invoice            scored 4/4  1.01s
FATURA-T20-I025    type=invoice            scored 5/5  1.01s
FATURA-T20-I026    type=invoice            scored 5/5  1.03s
FATURA-T20-I027    type=invoice            scored 5/5  0.99s
FATURA-T20-I028    type=invoice            scored 5/5  1.00s
FATURA-T20-I029    type=invoice            scored 5/5  1.06s
FATURA-T20-I030    type=invoice            scored 4/4  1.07s
FATURA-T20-I031    type=invoice            scored 5/5  1.05s
FATURA-T20-I032    type=invoice            scored 4/4  0.99s
FATURA-T20-I033    type=invoice            scored 4/4  0.98s
FATURA-T20-I034    type=invoice            scored 5/5  1.02s
FATURA-T20-I035    type=invoice            scored 5/5  1.01s
FATURA-T20-I036    type=invoice            scored 5/5  1.04s
FATURA-T20-I037    type=invoice            scored 4/4  1.02s
FATURA-T20-I038    type=invoice            scored 5/5  1.03s
FATURA-T20-I039    type=invoice            scored 5/5  1.10s
FATURA-T20-I040    type=invoice            scored 5/5  1.06s
FATURA-T20-I041    type=invoice            scored 5/5  1.07s
FATURA-T20-I042    type=invoice            scored 4/4  1.02s
FATURA-T20-I043    type=invoice            scored 5/5  1.08s
FATURA-T20-I044    type=invoice            scored 4/4  1.02s
FATURA-T20-I045    type=invoice            scored 4/4  1.02s
FATURA-T20-I046    type=invoice            scored 4/4  0.98s
FATURA-T20-I047    type=invoice            scored 5/5  0.99s
FATURA-T20-I048    type=invoice            scored 5/5  1.09s
FATURA-T20-I049    type=invoice            scored 4/4  1.07s
FATURA-T20-I050    type=invoice            scored 5/5  1.09s
FATURA-T20-I051    type=invoice            scored 5/5  0.99s
FATURA-T20-I052    type=invoice            scored 4/4  1.04s
FATURA-T20-I053    type=invoice            scored 5/5  1.07s
FATURA-T20-I054    type=invoice            scored 4/4  1.03s
FATURA-T20-I055    type=invoice            scored 5/5  0.99s
FATURA-T20-I056    type=invoice            scored 5/5  1.01s
FATURA-T20-I057    type=invoice            scored 5/5  1.03s
FATURA-T20-I058    type=invoice            scored 5/5  1.02s
FATURA-T20-I059    type=invoice            scored 4/4  1.01s
FATURA-T20-I060    type=invoice            scored 5/5  1.01s
FATURA-T20-I061    type=invoice            scored 4/4  1.03s
FATURA-T20-I062    type=invoice            scored 5/5  1.06s
FATURA-T20-I063    type=invoice            scored 5/5  1.08s
FATURA-T20-I064    type=invoice            scored 4/4  1.04s
FATURA-T20-I065    type=invoice            scored 5/5  1.05s
FATURA-T20-I066    type=invoice            scored 4/4  1.07s
FATURA-T20-I067    type=invoice            scored 5/5  1.06s
FATURA-T20-I068    type=invoice            scored 5/5  1.07s
FATURA-T20-I069    type=invoice            scored 5/5  1.04s
FATURA-T20-I070    type=invoice            scored 5/5  1.05s
FATURA-T20-I071    type=invoice            scored 5/5  0.99s
FATURA-T20-I072    type=invoice            scored 5/5  1.04s
FATURA-T20-I073    type=invoice            scored 5/5  1.12s
FATURA-T20-I074    type=invoice            scored 4/4  1.08s
FATURA-T20-I075    type=invoice            scored 4/4  1.02s
FATURA-T20-I076    type=invoice            scored 5/5  1.04s
FATURA-T20-I077    type=invoice            scored 5/5  1.07s
FATURA-T20-I078    type=invoice            scored 5/5  1.05s
FATURA-T20-I079    type=invoice            scored 4/4  1.03s
FATURA-T20-I080    type=invoice            scored 5/5  1.03s
FATURA-T20-I081    type=invoice            scored 5/5  0.99s
FATURA-T20-I082    type=invoice            scored 4/4  1.05s
FATURA-T20-I083    type=invoice            scored 5/5  1.00s
FATURA-T20-I084    type=invoice            scored 4/4  0.99s
FATURA-T20-I085    type=invoice            scored 5/5  1.09s
FATURA-T20-I086    type=invoice            scored 4/4  0.98s
FATURA-T20-I087    type=invoice            scored 5/5  1.00s
FATURA-T20-I088    type=invoice            scored 4/4  1.02s
FATURA-T20-I089    type=invoice            scored 4/4  1.07s
FATURA-T20-I090    type=invoice            scored 5/5  1.10s
FATURA-T20-I091    type=invoice            scored 4/4  1.02s
FATURA-T20-I092    type=invoice            scored 5/5  1.04s
FATURA-T20-I093    type=invoice            scored 4/4  1.10s
FATURA-T20-I094    type=invoice            scored 5/5  1.15s
FATURA-T20-I095    type=invoice            scored 4/4  1.07s
FATURA-T20-I096    type=invoice            scored 5/5  1.04s
FATURA-T20-I097    type=invoice            scored 5/5  1.04s
FATURA-T20-I098    type=invoice            scored 5/5  1.10s
FATURA-T20-I099    type=invoice            scored 5/5  1.10s
FATURA-T20-I100    type=invoice            scored 4/4  0.98s
FATURA-T20-I101    type=invoice            scored 5/5  1.01s
FATURA-T20-I102    type=invoice            scored 5/5  1.03s
FATURA-T20-I103    type=invoice            scored 4/4  1.03s
FATURA-T20-I104    type=invoice            scored 5/5  1.07s
FATURA-T20-I105    type=invoice            scored 4/4  1.02s
FATURA-T20-I106    type=invoice            scored 5/5  1.03s
FATURA-T20-I107    type=invoice            scored 5/5  1.11s
FATURA-T20-I108    type=invoice            scored 5/5  1.10s
FATURA-T20-I109    type=invoice            scored 4/4  0.97s
FATURA-T20-I110    type=invoice            scored 5/5  1.08s
FATURA-T20-I111    type=invoice            scored 5/5  1.09s
FATURA-T20-I112    type=invoice            scored 5/5  1.09s
FATURA-T20-I113    type=invoice            scored 5/5  1.00s
FATURA-T20-I114    type=invoice            scored 5/5  1.01s
FATURA-T20-I115    type=invoice            scored 5/5  1.05s
FATURA-T20-I116    type=invoice            scored 5/5  1.05s
FATURA-T20-I117    type=invoice            scored 5/5  1.05s
FATURA-T20-I118    type=invoice            scored 4/4  0.98s
FATURA-T20-I119    type=invoice            scored 5/5  1.08s
FATURA-T20-I120    type=invoice            scored 5/5  1.08s
FATURA-T20-I121    type=invoice            scored 4/4  1.01s
FATURA-T20-I122    type=invoice            scored 5/5  1.01s
FATURA-T20-I123    type=invoice            scored 4/4  1.01s
FATURA-T20-I124    type=invoice            scored 4/4  0.99s
FATURA-T20-I125    type=invoice            scored 5/5  0.99s
FATURA-T20-I126    type=invoice            scored 5/5  0.98s
FATURA-T20-I127    type=invoice            scored 5/5  1.09s
FATURA-T20-I128    type=invoice            scored 5/5  1.00s
FATURA-T20-I129    type=invoice            scored 5/5  1.03s
FATURA-T20-I130    type=invoice            scored 5/5  1.05s
FATURA-T20-I131    type=invoice            scored 5/5  1.03s
FATURA-T20-I132    type=invoice            scored 4/4  1.03s
FATURA-T20-I133    type=invoice            scored 4/4  1.05s
FATURA-T20-I134    type=invoice            scored 5/5  1.03s
FATURA-T20-I135    type=invoice            scored 5/5  1.01s
FATURA-T20-I136    type=invoice            scored 5/5  1.03s
FATURA-T20-I137    type=invoice            scored 4/4  1.11s
FATURA-T20-I138    type=invoice            scored 4/4  1.03s
FATURA-T20-I139    type=invoice            scored 5/5  1.07s
FATURA-T20-I140    type=invoice            scored 5/5  1.09s
FATURA-T20-I141    type=invoice            scored 4/4  1.03s
FATURA-T20-I142    type=invoice            scored 5/5  0.98s
FATURA-T20-I143    type=invoice            scored 5/5  1.03s
FATURA-T20-I144    type=invoice            scored 4/4  1.03s
FATURA-T20-I145    type=invoice            scored 4/4  0.99s
FATURA-T20-I146    type=invoice            scored 5/5  1.03s
FATURA-T20-I147    type=invoice            scored 5/5  1.04s
FATURA-T20-I148    type=invoice            scored 5/5  1.04s
FATURA-T20-I149    type=invoice            scored 5/5  1.10s
FATURA-T21-I000    type=invoice            scored 5/6  1.17s
FATURA-T21-I001    type=invoice            scored 5/6  1.08s
FATURA-T21-I002    type=invoice            scored 5/6  1.13s
FATURA-T21-I003    type=invoice            scored 5/6  1.09s
FATURA-T21-I004    type=invoice            scored 5/6  1.21s
FATURA-T21-I005    type=invoice            scored 6/7  1.19s
FATURA-T21-I006    type=invoice            scored 5/6  1.16s
FATURA-T21-I007    type=invoice            scored 5/6  1.29s
FATURA-T21-I008    type=invoice            scored 5/6  1.22s
FATURA-T21-I009    type=invoice            scored 5/6  1.13s
FATURA-T21-I010    type=invoice            scored 5/6  1.20s
FATURA-T21-I011    type=invoice            scored 6/7  1.17s
FATURA-T21-I012    type=invoice            scored 5/6  1.28s
FATURA-T21-I013    type=invoice            scored 5/6  1.21s
FATURA-T21-I014    type=invoice            scored 5/6  1.17s
FATURA-T21-I015    type=invoice            scored 5/6  1.14s
FATURA-T21-I016    type=invoice            scored 5/6  1.30s
FATURA-T21-I017    type=invoice            scored 6/7  1.12s
FATURA-T21-I018    type=invoice            scored 5/6  1.18s
FATURA-T21-I019    type=invoice            scored 5/6  1.15s
FATURA-T21-I020    type=invoice            scored 5/6  1.13s
FATURA-T21-I021    type=invoice            scored 5/6  1.21s
FATURA-T21-I022    type=invoice            scored 5/6  1.13s
FATURA-T21-I023    type=invoice            scored 5/6  1.12s
FATURA-T21-I024    type=invoice            scored 6/7  1.24s
FATURA-T21-I025    type=invoice            scored 6/7  1.25s
FATURA-T21-I026    type=invoice            scored 5/6  1.15s
FATURA-T21-I027    type=invoice            scored 5/6  1.20s
FATURA-T21-I028    type=invoice            scored 5/6  1.19s
FATURA-T21-I029    type=invoice            scored 5/6  1.16s
FATURA-T21-I030    type=invoice            scored 5/6  1.26s
FATURA-T21-I031    type=invoice            scored 5/6  1.14s
FATURA-T21-I032    type=invoice            scored 6/7  1.20s
FATURA-T21-I033    type=invoice            scored 5/6  1.16s
FATURA-T21-I034    type=invoice            scored 5/6  1.21s
FATURA-T21-I035    type=invoice            scored 5/6  1.15s
FATURA-T21-I036    type=invoice            scored 6/7  1.22s
FATURA-T21-I037    type=invoice            scored 5/6  1.24s
FATURA-T21-I038    type=invoice            scored 5/6  1.17s
FATURA-T21-I039    type=invoice            scored 6/7  1.16s
FATURA-T21-I040    type=invoice            scored 6/7  1.18s
FATURA-T21-I041    type=invoice            scored 5/6  1.25s
FATURA-T21-I042    type=invoice            scored 5/6  1.30s
FATURA-T21-I043    type=invoice            scored 5/6  1.15s
FATURA-T21-I044    type=invoice            scored 5/6  1.21s
FATURA-T21-I045    type=invoice            scored 5/6  1.13s
FATURA-T21-I046    type=invoice            scored 5/6  1.16s
FATURA-T21-I047    type=invoice            scored 5/6  1.12s
FATURA-T21-I048    type=invoice            scored 5/6  1.20s
FATURA-T21-I049    type=invoice            scored 5/6  1.12s
FATURA-T21-I050    type=invoice            scored 5/6  1.22s
FATURA-T21-I051    type=invoice            scored 5/6  1.09s
FATURA-T21-I052    type=invoice            scored 5/6  1.21s
FATURA-T21-I053    type=invoice            scored 5/6  1.16s
FATURA-T21-I054    type=invoice            scored 5/6  1.13s
FATURA-T21-I055    type=invoice            scored 5/6  1.23s
FATURA-T21-I056    type=invoice            scored 5/6  1.12s
FATURA-T21-I057    type=invoice            scored 5/6  1.20s
FATURA-T21-I058    type=invoice            scored 5/6  1.20s
FATURA-T21-I059    type=invoice            scored 5/6  1.27s
FATURA-T21-I060    type=invoice            scored 6/7  1.09s
FATURA-T21-I061    type=invoice            scored 6/7  1.20s
FATURA-T21-I062    type=invoice            scored 5/6  1.07s
FATURA-T21-I063    type=invoice            scored 5/6  1.24s
FATURA-T21-I064    type=invoice            scored 5/6  1.22s
FATURA-T21-I065    type=invoice            scored 6/7  1.09s
FATURA-T21-I066    type=invoice            scored 5/6  1.12s
FATURA-T21-I067    type=invoice            scored 5/6  1.14s
FATURA-T21-I068    type=invoice            scored 5/6  1.22s
FATURA-T21-I069    type=invoice            scored 5/6  1.14s
FATURA-T21-I070    type=invoice            scored 6/7  1.19s
FATURA-T21-I071    type=invoice            scored 5/6  1.19s
FATURA-T21-I072    type=invoice            scored 5/6  1.17s
FATURA-T21-I073    type=invoice            scored 5/6  1.18s
FATURA-T21-I074    type=invoice            scored 5/6  1.15s
FATURA-T21-I075    type=invoice            scored 5/6  1.27s
FATURA-T21-I076    type=invoice            scored 5/6  1.16s
FATURA-T21-I077    type=invoice            scored 5/6  1.12s
FATURA-T21-I078    type=invoice            scored 5/6  1.19s
FATURA-T21-I079    type=invoice            scored 5/6  1.14s
FATURA-T21-I080    type=invoice            scored 5/6  1.16s
FATURA-T21-I081    type=invoice            scored 5/6  1.10s
FATURA-T21-I082    type=invoice            scored 5/6  1.18s
FATURA-T21-I083    type=invoice            scored 5/6  1.16s
FATURA-T21-I084    type=invoice            scored 5/6  1.14s
FATURA-T21-I085    type=invoice            scored 6/7  1.21s
FATURA-T21-I086    type=invoice            scored 6/7  1.15s
FATURA-T21-I087    type=invoice            scored 6/7  1.10s
FATURA-T21-I088    type=invoice            scored 6/7  1.23s
FATURA-T21-I089    type=invoice            scored 5/6  1.12s
FATURA-T21-I090    type=invoice            scored 5/6  1.22s
FATURA-T21-I091    type=invoice            scored 5/6  1.12s
FATURA-T21-I092    type=invoice            scored 6/7  1.18s
FATURA-T21-I093    type=invoice            scored 6/7  1.15s
FATURA-T21-I094    type=invoice            scored 6/7  1.18s
FATURA-T21-I095    type=invoice            scored 5/6  1.12s
FATURA-T21-I096    type=invoice            scored 5/6  1.15s
FATURA-T21-I097    type=invoice            scored 6/7  1.20s
FATURA-T21-I098    type=invoice            scored 5/6  1.16s
FATURA-T21-I099    type=invoice            scored 5/6  1.10s
FATURA-T21-I100    type=invoice            scored 5/6  1.21s
FATURA-T21-I101    type=invoice            scored 5/6  1.22s
FATURA-T21-I102    type=invoice            scored 5/6  1.20s
FATURA-T21-I103    type=invoice            scored 5/6  1.19s
FATURA-T21-I104    type=invoice            scored 5/6  1.22s
FATURA-T21-I105    type=invoice            scored 5/6  1.17s
FATURA-T21-I106    type=invoice            scored 5/6  1.13s
FATURA-T21-I107    type=invoice            scored 5/6  1.20s
FATURA-T21-I108    type=invoice            scored 5/6  1.13s
FATURA-T21-I109    type=invoice            scored 5/6  1.14s
FATURA-T21-I110    type=invoice            scored 6/7  1.08s
FATURA-T21-I111    type=invoice            scored 5/6  1.17s
FATURA-T21-I112    type=invoice            scored 5/6  1.25s
FATURA-T21-I113    type=invoice            scored 5/6  1.18s
FATURA-T21-I114    type=invoice            scored 5/6  1.17s
FATURA-T21-I115    type=invoice            scored 5/6  1.15s
FATURA-T21-I116    type=invoice            scored 5/6  1.23s
FATURA-T21-I117    type=invoice            scored 5/6  1.19s
FATURA-T21-I118    type=invoice            scored 5/6  1.15s
FATURA-T21-I119    type=invoice            scored 5/6  1.11s
FATURA-T21-I120    type=invoice            scored 5/6  1.12s
FATURA-T21-I121    type=invoice            scored 5/6  1.18s
FATURA-T21-I122    type=invoice            scored 5/6  1.23s
FATURA-T21-I123    type=invoice            scored 5/6  1.21s
FATURA-T21-I124    type=invoice            scored 5/6  1.11s
FATURA-T21-I125    type=invoice            scored 5/6  1.21s
FATURA-T21-I126    type=invoice            scored 5/6  1.20s
FATURA-T21-I127    type=invoice            scored 5/6  1.24s
FATURA-T21-I128    type=invoice            scored 5/6  1.21s
FATURA-T21-I129    type=invoice            scored 5/6  1.13s
FATURA-T21-I130    type=invoice            scored 5/6  1.13s
FATURA-T21-I131    type=invoice            scored 6/7  1.13s
FATURA-T21-I132    type=invoice            scored 5/6  1.27s
FATURA-T21-I133    type=invoice            scored 5/6  1.23s
FATURA-T21-I134    type=invoice            scored 5/6  1.20s
FATURA-T21-I135    type=invoice            scored 5/6  1.18s
FATURA-T21-I136    type=invoice            scored 5/6  1.18s
FATURA-T21-I137    type=invoice            scored 6/7  1.10s
FATURA-T21-I138    type=invoice            scored 5/6  1.24s
FATURA-T21-I139    type=invoice            scored 5/6  1.16s
FATURA-T21-I140    type=invoice            scored 5/6  1.25s
FATURA-T21-I141    type=invoice            scored 6/7  1.17s
FATURA-T21-I142    type=invoice            scored 5/6  1.17s
FATURA-T21-I143    type=invoice            scored 5/6  1.15s
FATURA-T21-I144    type=invoice            scored 5/6  1.28s
FATURA-T21-I145    type=invoice            scored 6/7  1.19s
FATURA-T21-I146    type=invoice            scored 5/6  1.25s
FATURA-T21-I147    type=invoice            scored 5/6  1.12s
FATURA-T21-I148    type=invoice            scored 5/6  1.28s
FATURA-T21-I149    type=invoice            scored 5/6  1.20s
FATURA-T22-I000    type=invoice            scored 5/5  0.99s
FATURA-T22-I001    type=invoice            scored 5/5  1.04s
FATURA-T22-I002    type=invoice            scored 5/5  1.12s
FATURA-T22-I003    type=invoice            scored 5/5  0.99s
FATURA-T22-I004    type=invoice            scored 5/5  1.14s
FATURA-T22-I005    type=invoice            scored 5/5  1.01s
FATURA-T22-I006    type=invoice            scored 5/5  1.08s
FATURA-T22-I007    type=invoice            scored 5/5  0.98s
FATURA-T22-I008    type=invoice            scored 5/5  0.98s
FATURA-T22-I009    type=invoice            scored 5/5  1.06s
FATURA-T22-I010    type=invoice            scored 5/5  1.03s
FATURA-T22-I011    type=invoice            scored 5/5  1.08s
FATURA-T22-I012    type=invoice            scored 5/5  1.06s
FATURA-T22-I013    type=invoice            scored 5/5  1.10s
FATURA-T22-I014    type=invoice            scored 5/5  1.02s
FATURA-T22-I015    type=invoice            scored 5/5  1.15s
FATURA-T22-I016    type=invoice            scored 5/5  1.06s
FATURA-T22-I017    type=invoice            scored 5/5  1.13s
FATURA-T22-I018    type=invoice            scored 5/5  1.01s
FATURA-T22-I019    type=invoice            scored 5/5  1.02s
FATURA-T22-I020    type=invoice            scored 5/5  1.02s
FATURA-T22-I021    type=invoice            scored 5/5  1.13s
FATURA-T22-I022    type=invoice            scored 5/5  1.12s
FATURA-T22-I023    type=invoice            scored 5/5  0.96s
FATURA-T22-I024    type=invoice            scored 5/5  1.07s
FATURA-T22-I025    type=invoice            scored 5/5  1.11s
FATURA-T22-I026    type=invoice            scored 5/5  1.00s
FATURA-T22-I027    type=invoice            scored 5/5  1.07s
FATURA-T22-I028    type=invoice            scored 5/5  1.08s
FATURA-T22-I029    type=invoice            scored 5/5  0.99s
FATURA-T22-I030    type=invoice            scored 5/5  1.10s
FATURA-T22-I031    type=invoice            scored 5/5  1.12s
FATURA-T22-I032    type=invoice            scored 5/5  1.08s
FATURA-T22-I033    type=invoice            scored 5/5  0.99s
FATURA-T22-I034    type=invoice            scored 5/5  1.05s
FATURA-T22-I035    type=invoice            scored 5/5  1.09s
FATURA-T22-I036    type=invoice            scored 5/5  1.01s
FATURA-T22-I037    type=invoice            scored 5/5  0.97s
FATURA-T22-I038    type=invoice            scored 5/5  1.07s
FATURA-T22-I039    type=invoice            scored 5/5  1.12s
FATURA-T22-I040    type=invoice            scored 5/5  1.06s
FATURA-T22-I041    type=invoice            scored 5/5  0.95s
FATURA-T22-I042    type=invoice            scored 5/5  1.08s
FATURA-T22-I043    type=invoice            scored 5/5  1.08s
FATURA-T22-I044    type=invoice            scored 5/5  1.09s
FATURA-T22-I045    type=invoice            scored 5/5  1.03s
FATURA-T22-I046    type=invoice            scored 5/5  1.10s
FATURA-T22-I047    type=invoice            scored 5/5  1.06s
FATURA-T22-I048    type=invoice            scored 5/5  0.98s
FATURA-T22-I049    type=invoice            scored 5/5  1.12s
FATURA-T22-I050    type=invoice            scored 5/5  1.14s
FATURA-T22-I051    type=invoice            scored 5/5  1.04s
FATURA-T22-I052    type=invoice            scored 5/5  1.02s
FATURA-T22-I053    type=invoice            scored 5/5  1.10s
FATURA-T22-I054    type=invoice            scored 5/5  1.16s
FATURA-T22-I055    type=invoice            scored 5/5  1.17s
FATURA-T22-I056    type=invoice            scored 5/5  1.07s
FATURA-T22-I057    type=invoice            scored 5/5  1.01s
FATURA-T22-I058    type=invoice            scored 5/5  1.02s
FATURA-T22-I059    type=invoice            scored 5/5  1.09s
FATURA-T22-I060    type=invoice            scored 5/5  1.04s
FATURA-T22-I061    type=invoice            scored 5/5  1.09s
FATURA-T22-I062    type=invoice            scored 5/5  1.04s
FATURA-T22-I063    type=invoice            scored 5/5  1.01s
FATURA-T22-I064    type=invoice            scored 5/5  1.08s
FATURA-T22-I065    type=invoice            scored 5/5  0.96s
FATURA-T22-I066    type=invoice            scored 5/5  1.07s
FATURA-T22-I067    type=invoice            scored 5/5  1.12s
FATURA-T22-I068    type=invoice            scored 5/5  1.14s
FATURA-T22-I069    type=invoice            scored 5/5  1.14s
FATURA-T22-I070    type=invoice            scored 5/5  1.11s
FATURA-T22-I071    type=invoice            scored 5/5  1.07s
FATURA-T22-I072    type=invoice            scored 5/5  1.13s
FATURA-T22-I073    type=invoice            scored 5/5  1.01s
FATURA-T22-I074    type=invoice            scored 5/5  1.02s
FATURA-T22-I075    type=invoice            scored 5/5  1.09s
FATURA-T22-I076    type=invoice            scored 5/5  1.09s
FATURA-T22-I077    type=invoice            scored 5/5  0.97s
FATURA-T22-I078    type=invoice            scored 5/5  1.12s
FATURA-T22-I079    type=invoice            scored 5/5  1.07s
FATURA-T22-I080    type=invoice            scored 5/5  1.05s
FATURA-T22-I081    type=invoice            scored 5/5  1.17s
FATURA-T22-I082    type=invoice            scored 5/5  1.08s
FATURA-T22-I083    type=invoice            scored 5/5  1.07s
FATURA-T22-I084    type=invoice            scored 5/5  1.15s
FATURA-T22-I085    type=invoice            scored 5/5  1.01s
FATURA-T22-I086    type=invoice            scored 5/5  1.00s
FATURA-T22-I087    type=invoice            scored 5/5  1.06s
FATURA-T22-I088    type=invoice            scored 5/5  1.14s
FATURA-T22-I089    type=invoice            scored 5/5  0.96s
FATURA-T22-I090    type=invoice            scored 5/5  1.16s
FATURA-T22-I091    type=invoice            scored 5/5  1.11s
FATURA-T22-I092    type=invoice            scored 5/5  1.03s
FATURA-T22-I093    type=invoice            scored 5/5  0.98s
FATURA-T22-I094    type=invoice            scored 5/5  1.14s
FATURA-T22-I095    type=invoice            scored 5/5  1.06s
FATURA-T22-I096    type=invoice            scored 5/5  1.09s
FATURA-T22-I097    type=invoice            scored 5/5  1.04s
FATURA-T22-I098    type=invoice            scored 5/5  1.03s
FATURA-T22-I099    type=invoice            scored 5/5  1.14s
FATURA-T22-I100    type=invoice            scored 5/5  1.06s
FATURA-T22-I101    type=invoice            scored 5/5  1.05s
FATURA-T22-I102    type=invoice            scored 5/5  1.06s
FATURA-T22-I103    type=invoice            scored 5/5  1.16s
FATURA-T22-I104    type=invoice            scored 5/5  1.10s
FATURA-T22-I105    type=invoice            scored 5/5  1.08s
FATURA-T22-I106    type=invoice            scored 5/5  1.13s
FATURA-T22-I107    type=invoice            scored 5/5  0.97s
FATURA-T22-I108    type=invoice            scored 5/5  1.12s
FATURA-T22-I109    type=invoice            scored 5/5  1.08s
FATURA-T22-I110    type=invoice            scored 5/5  1.08s
FATURA-T22-I111    type=invoice            scored 5/5  1.07s
FATURA-T22-I112    type=invoice            scored 5/5  1.13s
FATURA-T22-I113    type=invoice            scored 5/5  1.07s
FATURA-T22-I114    type=invoice            scored 5/5  1.15s
FATURA-T22-I115    type=invoice            scored 5/5  1.06s
FATURA-T22-I116    type=invoice            scored 5/5  1.06s
FATURA-T22-I117    type=invoice            scored 5/5  1.07s
FATURA-T22-I118    type=invoice            scored 5/5  1.07s
FATURA-T22-I119    type=invoice            scored 5/5  0.97s
FATURA-T22-I120    type=invoice            scored 5/5  1.08s
FATURA-T22-I121    type=invoice            scored 5/5  0.98s
FATURA-T22-I122    type=invoice            scored 5/5  1.04s
FATURA-T22-I123    type=invoice            scored 5/5  1.11s
FATURA-T22-I124    type=invoice            scored 5/5  1.05s
FATURA-T22-I125    type=invoice            scored 5/5  1.02s
FATURA-T22-I126    type=invoice            scored 5/5  1.08s
FATURA-T22-I127    type=invoice            scored 5/5  1.09s
FATURA-T22-I128    type=invoice            scored 5/5  1.02s
FATURA-T22-I129    type=invoice            scored 5/5  1.12s
FATURA-T22-I130    type=invoice            scored 5/5  1.09s
FATURA-T22-I131    type=invoice            scored 5/5  1.12s
FATURA-T22-I132    type=invoice            scored 5/5  0.98s
FATURA-T22-I133    type=invoice            scored 5/5  1.15s
FATURA-T22-I134    type=invoice            scored 5/5  1.02s
FATURA-T22-I135    type=invoice            scored 5/5  1.08s
FATURA-T22-I136    type=invoice            scored 5/5  1.11s
FATURA-T22-I137    type=invoice            scored 5/5  1.13s
FATURA-T22-I138    type=invoice            scored 5/5  1.04s
FATURA-T22-I139    type=invoice            scored 5/5  1.10s
FATURA-T22-I140    type=invoice            scored 5/5  0.97s
FATURA-T22-I141    type=invoice            scored 5/5  1.00s
FATURA-T22-I142    type=invoice            scored 5/5  1.13s
FATURA-T22-I143    type=invoice            scored 5/5  1.03s
FATURA-T22-I144    type=invoice            scored 5/5  1.08s
FATURA-T22-I145    type=invoice            scored 5/5  1.16s
FATURA-T22-I146    type=invoice            scored 5/5  0.96s
FATURA-T22-I147    type=invoice            scored 5/5  1.08s
FATURA-T22-I148    type=invoice            scored 5/5  0.98s
FATURA-T22-I149    type=invoice            scored 5/5  1.01s
FATURA-T23-I000    type=invoice            scored 5/6  1.09s
FATURA-T23-I001    type=invoice            scored 5/6  1.20s
FATURA-T23-I002    type=invoice            scored 5/6  1.05s
FATURA-T23-I003    type=invoice            scored 5/6  1.24s
FATURA-T23-I004    type=invoice            scored 4/5  1.18s
FATURA-T23-I005    type=invoice            scored 5/6  1.03s
FATURA-T23-I006    type=invoice            scored 5/6  1.20s
FATURA-T23-I007    type=invoice            scored 4/5  1.18s
FATURA-T23-I008    type=invoice            scored 5/6  1.04s
FATURA-T23-I009    type=invoice            scored 4/5  1.11s
FATURA-T23-I010    type=invoice            scored 5/6  1.09s
FATURA-T23-I011    type=invoice            scored 5/6  1.27s
FATURA-T23-I012    type=invoice            scored 4/5  1.04s
FATURA-T23-I013    type=invoice            scored 4/5  1.20s
FATURA-T23-I014    type=invoice            scored 5/6  1.16s
FATURA-T23-I015    type=invoice            scored 5/6  1.05s
FATURA-T23-I016    type=invoice            scored 5/6  1.03s
FATURA-T23-I017    type=invoice            scored 5/6  1.11s
FATURA-T23-I018    type=invoice            scored 4/5  1.06s
FATURA-T23-I019    type=invoice            scored 5/6  1.05s
FATURA-T23-I020    type=invoice            scored 4/5  1.12s
FATURA-T23-I021    type=invoice            scored 5/6  1.14s
FATURA-T23-I022    type=invoice            scored 5/6  1.17s
FATURA-T23-I023    type=invoice            scored 5/6  1.10s
FATURA-T23-I024    type=invoice            scored 4/5  1.03s
FATURA-T23-I025    type=invoice            scored 4/5  1.20s
FATURA-T23-I026    type=invoice            scored 5/6  1.19s
FATURA-T23-I027    type=invoice            scored 5/6  1.05s
FATURA-T23-I028    type=invoice            scored 4/5  1.17s
FATURA-T23-I029    type=invoice            scored 5/6  1.20s
FATURA-T23-I030    type=invoice            scored 5/6  1.08s
FATURA-T23-I031    type=invoice            scored 4/5  1.22s
FATURA-T23-I032    type=invoice            scored 5/6  1.18s
FATURA-T23-I033    type=invoice            scored 5/6  1.16s
FATURA-T23-I034    type=invoice            scored 4/5  1.19s
FATURA-T23-I035    type=invoice            scored 5/6  1.20s
FATURA-T23-I036    type=invoice            scored 5/6  1.19s
FATURA-T23-I037    type=invoice            scored 5/6  1.11s
FATURA-T23-I038    type=invoice            scored 5/6  1.12s
FATURA-T23-I039    type=invoice            scored 5/6  1.19s
FATURA-T23-I040    type=invoice            scored 4/5  1.18s
FATURA-T23-I041    type=invoice            scored 5/6  1.17s
FATURA-T23-I042    type=invoice            scored 5/6  1.00s
FATURA-T23-I043    type=invoice            scored 4/5  1.18s
FATURA-T23-I044    type=invoice            scored 5/6  1.11s
FATURA-T23-I045    type=invoice            scored 5/6  1.16s
FATURA-T23-I046    type=invoice            scored 5/6  1.20s
FATURA-T23-I047    type=invoice            scored 4/5  1.05s
FATURA-T23-I048    type=invoice            scored 5/6  1.01s
FATURA-T23-I049    type=invoice            scored 5/6  1.16s
FATURA-T23-I050    type=invoice            scored 5/6  1.03s
FATURA-T23-I051    type=invoice            scored 4/5  1.04s
FATURA-T23-I052    type=invoice            scored 5/6  1.18s
FATURA-T23-I053    type=invoice            scored 5/6  1.16s
FATURA-T23-I054    type=invoice            scored 5/6  1.23s
FATURA-T23-I055    type=invoice            scored 5/6  1.22s
FATURA-T23-I056    type=invoice            scored 4/5  1.06s
FATURA-T23-I057    type=invoice            scored 5/6  1.06s
FATURA-T23-I058    type=invoice            scored 4/5  1.03s
FATURA-T23-I059    type=invoice            scored 5/6  1.08s
FATURA-T23-I060    type=invoice            scored 5/6  1.13s
FATURA-T23-I061    type=invoice            scored 5/6  1.18s
FATURA-T23-I062    type=invoice            scored 5/6  1.16s
FATURA-T23-I063    type=invoice            scored 5/6  1.14s
FATURA-T23-I064    type=invoice            scored 4/5  1.16s
FATURA-T23-I065    type=invoice            scored 5/6  1.06s
FATURA-T23-I066    type=invoice            scored 4/5  1.09s
FATURA-T23-I067    type=invoice            scored 5/6  1.13s
FATURA-T23-I068    type=invoice            scored 4/5  1.15s
FATURA-T23-I069    type=invoice            scored 5/6  1.08s
FATURA-T23-I070    type=invoice            scored 5/6  1.16s
FATURA-T23-I071    type=invoice            scored 4/5  1.06s
FATURA-T23-I072    type=invoice            scored 4/5  1.07s
FATURA-T23-I073    type=invoice            scored 5/6  1.04s
FATURA-T23-I074    type=invoice            scored 5/6  1.21s
FATURA-T23-I075    type=invoice            scored 4/5  1.12s
FATURA-T23-I076    type=invoice            scored 5/6  1.20s
FATURA-T23-I077    type=invoice            scored 4/5  1.06s
FATURA-T23-I078    type=invoice            scored 5/6  1.08s
FATURA-T23-I079    type=invoice            scored 4/5  1.16s
FATURA-T23-I080    type=invoice            scored 5/6  1.04s
FATURA-T23-I081    type=invoice            scored 5/6  1.10s
FATURA-T23-I082    type=invoice            scored 5/6  1.16s
FATURA-T23-I083    type=invoice            scored 4/5  1.21s
FATURA-T23-I084    type=invoice            scored 5/6  1.11s
FATURA-T23-I085    type=invoice            scored 4/5  1.02s
FATURA-T23-I086    type=invoice            scored 4/5  1.27s
FATURA-T23-I087    type=invoice            scored 5/6  1.17s
FATURA-T23-I088    type=invoice            scored 4/5  1.13s
FATURA-T23-I089    type=invoice            scored 5/6  1.03s
FATURA-T23-I090    type=invoice            scored 4/5  1.09s
FATURA-T23-I091    type=invoice            scored 4/5  1.20s
FATURA-T23-I092    type=invoice            scored 5/6  1.23s
FATURA-T23-I093    type=invoice            scored 4/5  1.16s
FATURA-T23-I094    type=invoice            scored 5/6  1.18s
FATURA-T23-I095    type=invoice            scored 5/6  1.19s
FATURA-T23-I096    type=invoice            scored 5/6  1.19s
FATURA-T23-I097    type=invoice            scored 5/6  1.22s
FATURA-T23-I098    type=invoice            scored 4/5  1.22s
FATURA-T23-I099    type=invoice            scored 4/5  1.12s
FATURA-T23-I100    type=invoice            scored 4/5  1.02s
FATURA-T23-I101    type=invoice            scored 5/6  1.08s
FATURA-T23-I102    type=invoice            scored 5/6  1.07s
FATURA-T23-I103    type=invoice            scored 4/5  1.20s
FATURA-T23-I104    type=invoice            scored 5/6  1.15s
FATURA-T23-I105    type=invoice            scored 5/6  1.05s
FATURA-T23-I106    type=invoice            scored 4/5  1.02s
FATURA-T23-I107    type=invoice            scored 5/6  1.20s
FATURA-T23-I108    type=invoice            scored 5/6  1.18s
FATURA-T23-I109    type=invoice            scored 5/6  1.16s
FATURA-T23-I110    type=invoice            scored 5/6  1.22s
FATURA-T23-I111    type=invoice            scored 5/6  1.16s
FATURA-T23-I112    type=invoice            scored 5/6  1.20s
FATURA-T23-I113    type=invoice            scored 5/6  1.09s
FATURA-T23-I114    type=invoice            scored 5/6  1.19s
FATURA-T23-I115    type=invoice            scored 5/6  1.05s
FATURA-T23-I116    type=invoice            scored 5/6  1.21s
FATURA-T23-I117    type=invoice            scored 5/6  1.05s
FATURA-T23-I118    type=invoice            scored 5/6  1.05s
FATURA-T23-I119    type=invoice            scored 4/5  1.13s
FATURA-T23-I120    type=invoice            scored 5/6  1.07s
FATURA-T23-I121    type=invoice            scored 5/6  1.17s
FATURA-T23-I122    type=invoice            scored 4/5  1.16s
FATURA-T23-I123    type=invoice            scored 4/5  1.06s
FATURA-T23-I124    type=invoice            scored 4/5  1.16s
FATURA-T23-I125    type=invoice            scored 5/6  1.17s
FATURA-T23-I126    type=invoice            scored 5/6  1.07s
FATURA-T23-I127    type=invoice            scored 5/6  1.11s
FATURA-T23-I128    type=invoice            scored 5/6  1.22s
FATURA-T23-I129    type=invoice            scored 4/5  1.13s
FATURA-T23-I130    type=invoice            scored 5/6  1.09s
FATURA-T23-I131    type=invoice            scored 5/6  1.15s
FATURA-T23-I132    type=invoice            scored 5/6  1.20s
FATURA-T23-I133    type=invoice            scored 5/6  1.10s
FATURA-T23-I134    type=invoice            scored 4/5  1.08s
FATURA-T23-I135    type=invoice            scored 4/5  1.13s
FATURA-T23-I136    type=invoice            scored 5/6  1.11s
FATURA-T23-I137    type=invoice            scored 4/5  1.10s
FATURA-T23-I138    type=invoice            scored 5/6  1.21s
FATURA-T23-I139    type=invoice            scored 4/5  1.17s
FATURA-T23-I140    type=invoice            scored 4/5  1.01s
FATURA-T23-I141    type=invoice            scored 4/5  1.17s
FATURA-T23-I142    type=invoice            scored 4/5  1.15s
FATURA-T23-I143    type=invoice            scored 4/5  1.08s
FATURA-T23-I144    type=invoice            scored 5/6  1.17s
FATURA-T23-I145    type=invoice            scored 5/6  1.11s
FATURA-T23-I146    type=invoice            scored 5/6  1.18s
FATURA-T23-I147    type=invoice            scored 5/6  1.06s
FATURA-T23-I148    type=invoice            scored 5/6  1.08s
FATURA-T23-I149    type=invoice            scored 5/6  1.13s
FATURA-T24-I000    type=invoice            scored 4/5  1.09s
FATURA-T24-I001    type=invoice            scored 4/5  1.21s
FATURA-T24-I002    type=invoice            scored 4/5  1.16s
FATURA-T24-I003    type=invoice            scored 4/5  1.11s
FATURA-T24-I004    type=invoice            scored 4/5  1.21s
FATURA-T24-I005    type=invoice            scored 4/5  1.34s
FATURA-T24-I006    type=invoice            scored 4/5  1.35s
FATURA-T24-I007    type=invoice            scored 4/5  1.23s
FATURA-T24-I008    type=invoice            scored 4/5  1.76s
FATURA-T24-I009    type=invoice            scored 4/5  1.49s
FATURA-T24-I010    type=invoice            scored 4/5  1.41s
FATURA-T24-I011    type=invoice            scored 4/5  1.52s
FATURA-T24-I012    type=invoice            scored 4/5  1.30s
FATURA-T24-I013    type=invoice            scored 4/5  1.25s
FATURA-T24-I014    type=invoice            scored 4/5  1.30s
FATURA-T24-I015    type=invoice            scored 4/5  1.38s
FATURA-T24-I016    type=invoice            scored 4/5  1.11s
FATURA-T24-I017    type=invoice            scored 4/5  1.21s
FATURA-T24-I018    type=invoice            scored 4/5  1.02s
FATURA-T24-I019    type=invoice            scored 3/5  1.20s
FATURA-T24-I020    type=invoice            scored 3/5  1.11s
FATURA-T24-I021    type=invoice            scored 4/5  1.23s
FATURA-T24-I022    type=invoice            scored 4/5  1.14s
FATURA-T24-I023    type=invoice            scored 4/5  1.17s
FATURA-T24-I024    type=invoice            scored 4/5  1.18s
FATURA-T24-I025    type=invoice            scored 4/5  1.18s
FATURA-T24-I026    type=invoice            scored 4/5  1.15s
FATURA-T24-I027    type=invoice            scored 4/5  1.09s
FATURA-T24-I028    type=invoice            scored 4/5  1.02s
FATURA-T24-I029    type=invoice            scored 4/5  1.05s
FATURA-T24-I030    type=invoice            scored 4/5  1.07s
FATURA-T24-I031    type=invoice            scored 4/5  1.06s
FATURA-T24-I032    type=invoice            scored 4/5  1.14s
FATURA-T24-I033    type=invoice            scored 4/5  1.23s
FATURA-T24-I034    type=invoice            scored 4/5  1.19s
FATURA-T24-I035    type=invoice            scored 4/5  1.06s
FATURA-T24-I036    type=invoice            scored 4/5  1.19s
FATURA-T24-I037    type=invoice            scored 4/5  1.06s
FATURA-T24-I038    type=invoice            scored 4/5  1.18s
FATURA-T24-I039    type=invoice            scored 4/5  1.00s
FATURA-T24-I040    type=invoice            scored 4/5  1.09s
FATURA-T24-I041    type=invoice            scored 4/5  1.17s
FATURA-T24-I042    type=invoice            scored 4/5  1.01s
FATURA-T24-I043    type=invoice            scored 4/5  1.09s
FATURA-T24-I044    type=invoice            scored 4/5  1.11s
FATURA-T24-I045    type=invoice            scored 4/5  1.06s
FATURA-T24-I046    type=invoice            scored 4/5  1.13s
FATURA-T24-I047    type=invoice            scored 4/5  1.05s
FATURA-T24-I048    type=invoice            scored 4/5  1.14s
FATURA-T24-I049    type=invoice            scored 4/5  1.03s
FATURA-T24-I050    type=invoice            scored 4/5  1.12s
FATURA-T24-I051    type=invoice            scored 4/5  1.16s
FATURA-T24-I052    type=invoice            scored 4/5  1.20s
FATURA-T24-I053    type=invoice            scored 4/5  1.00s
FATURA-T24-I054    type=invoice            scored 4/5  1.10s
FATURA-T24-I055    type=invoice            scored 4/5  1.13s
FATURA-T24-I056    type=invoice            scored 4/5  1.07s
FATURA-T24-I057    type=invoice            scored 3/5  1.18s
FATURA-T24-I058    type=invoice            scored 4/5  1.11s
FATURA-T24-I059    type=invoice            scored 4/5  1.02s
FATURA-T24-I060    type=invoice            scored 4/5  1.08s
FATURA-T24-I061    type=invoice            scored 4/5  1.11s
FATURA-T24-I062    type=invoice            scored 4/5  1.12s
FATURA-T24-I063    type=invoice            scored 4/5  1.14s
FATURA-T24-I064    type=invoice            scored 4/5  1.02s
FATURA-T24-I065    type=invoice            scored 4/5  1.09s
FATURA-T24-I066    type=invoice            scored 4/5  1.16s
FATURA-T24-I067    type=invoice            scored 4/5  1.12s
FATURA-T24-I068    type=invoice            scored 4/5  1.12s
FATURA-T24-I069    type=invoice            scored 4/5  1.06s
FATURA-T24-I070    type=invoice            scored 4/5  1.03s
FATURA-T24-I071    type=invoice            scored 4/5  1.13s
FATURA-T24-I072    type=invoice            scored 4/5  1.07s
FATURA-T24-I073    type=invoice            scored 4/5  1.09s
FATURA-T24-I074    type=invoice            scored 4/5  1.14s
FATURA-T24-I075    type=invoice            scored 4/5  1.04s
FATURA-T24-I076    type=invoice            scored 4/5  1.11s
FATURA-T24-I077    type=invoice            scored 4/5  1.05s
FATURA-T24-I078    type=invoice            scored 4/5  1.14s
FATURA-T24-I079    type=invoice            scored 4/5  1.17s
FATURA-T24-I080    type=invoice            scored 4/5  1.19s
FATURA-T24-I081    type=invoice            scored 4/5  1.10s
FATURA-T24-I082    type=invoice            scored 4/5  1.15s
FATURA-T24-I083    type=invoice            scored 4/5  0.99s
FATURA-T24-I084    type=invoice            scored 4/5  1.01s
FATURA-T24-I085    type=invoice            scored 4/5  1.10s
FATURA-T24-I086    type=invoice            scored 4/5  1.16s
FATURA-T24-I087    type=invoice            scored 4/5  1.10s
FATURA-T24-I088    type=invoice            scored 4/5  1.11s
FATURA-T24-I089    type=invoice            scored 4/5  1.07s
FATURA-T24-I090    type=invoice            scored 4/5  1.11s
FATURA-T24-I091    type=invoice            scored 4/5  1.05s
FATURA-T24-I092    type=invoice            scored 4/5  1.11s
FATURA-T24-I093    type=invoice            scored 4/5  1.20s
FATURA-T24-I094    type=invoice            scored 4/5  1.18s
FATURA-T24-I095    type=invoice            scored 4/5  1.20s
FATURA-T24-I096    type=invoice            scored 4/5  1.07s
FATURA-T24-I097    type=invoice            scored 4/5  1.11s
FATURA-T24-I098    type=invoice            scored 4/5  1.09s
FATURA-T24-I099    type=invoice            scored 4/5  1.13s
FATURA-T24-I100    type=invoice            scored 4/5  1.08s
FATURA-T24-I101    type=invoice            scored 4/5  1.09s
FATURA-T24-I102    type=invoice            scored 4/5  1.14s
FATURA-T24-I103    type=invoice            scored 4/5  1.17s
FATURA-T24-I104    type=invoice            scored 4/5  1.04s
FATURA-T24-I105    type=invoice            scored 4/5  1.13s
FATURA-T24-I106    type=invoice            scored 4/5  1.10s
FATURA-T24-I107    type=invoice            scored 4/5  1.09s
FATURA-T24-I108    type=invoice            scored 4/5  1.09s
FATURA-T24-I109    type=invoice            scored 4/5  1.02s
FATURA-T24-I110    type=invoice            scored 4/5  1.10s
FATURA-T24-I111    type=invoice            scored 4/5  1.07s
FATURA-T24-I112    type=invoice            scored 4/5  1.01s
FATURA-T24-I113    type=invoice            scored 4/5  1.11s
FATURA-T24-I114    type=invoice            scored 4/5  1.10s
FATURA-T24-I115    type=invoice            scored 4/5  1.00s
FATURA-T24-I116    type=invoice            scored 4/5  1.18s
FATURA-T24-I117    type=invoice            scored 4/5  1.17s
FATURA-T24-I118    type=invoice            scored 4/5  1.10s
FATURA-T24-I119    type=invoice            scored 4/5  1.17s
FATURA-T24-I120    type=invoice            scored 4/5  1.24s
FATURA-T24-I121    type=invoice            scored 4/5  1.06s
FATURA-T24-I122    type=invoice            scored 4/5  1.09s
FATURA-T24-I123    type=invoice            scored 4/5  1.09s
FATURA-T24-I124    type=invoice            scored 4/5  1.11s
FATURA-T24-I125    type=invoice            scored 4/5  1.08s
FATURA-T24-I126    type=invoice            scored 4/5  1.16s
FATURA-T24-I127    type=invoice            scored 4/5  1.09s
FATURA-T24-I128    type=invoice            scored 4/5  1.05s
FATURA-T24-I129    type=invoice            scored 4/5  1.00s
FATURA-T24-I130    type=invoice            scored 3/5  1.18s
FATURA-T24-I131    type=invoice            scored 4/5  1.09s
FATURA-T24-I132    type=invoice            scored 4/5  1.10s
FATURA-T24-I133    type=invoice            scored 4/5  1.04s
FATURA-T24-I134    type=invoice            scored 4/5  1.16s
FATURA-T24-I135    type=invoice            scored 4/5  1.21s
FATURA-T24-I136    type=invoice            scored 4/5  1.08s
FATURA-T24-I137    type=invoice            scored 4/5  1.16s
FATURA-T24-I138    type=invoice            scored 4/5  1.08s
FATURA-T24-I139    type=invoice            scored 4/5  1.20s
FATURA-T24-I140    type=invoice            scored 4/5  1.15s
FATURA-T24-I141    type=invoice            scored 4/5  1.17s
FATURA-T24-I142    type=invoice            scored 4/5  1.07s
FATURA-T24-I143    type=invoice            scored 4/5  1.10s
FATURA-T24-I144    type=invoice            scored 4/5  1.20s
FATURA-T24-I145    type=invoice            scored 4/5  1.16s
FATURA-T24-I146    type=invoice            scored 4/5  1.10s
FATURA-T24-I147    type=invoice            scored 4/5  1.10s
FATURA-T24-I148    type=invoice            scored 4/5  1.15s
FATURA-T24-I149    type=invoice            scored 4/5  1.16s
FATURA-T25-I000    type=invoice            scored 5/7  1.06s
FATURA-T25-I001    type=invoice            scored 6/7  1.11s
FATURA-T25-I002    type=unknown            scored 0/7  1.14s
FATURA-T25-I003    type=invoice            scored 6/7  1.12s
FATURA-T25-I004    type=invoice            scored 6/7  1.06s
FATURA-T25-I005    type=invoice            scored 6/7  1.12s
FATURA-T25-I006    type=invoice            scored 6/7  1.07s
FATURA-T25-I007    type=invoice            scored 6/7  1.09s
FATURA-T25-I008    type=invoice            scored 6/7  1.05s
FATURA-T25-I009    type=invoice            scored 6/7  1.06s
FATURA-T25-I010    type=invoice            scored 6/7  0.96s
FATURA-T25-I011    type=invoice            scored 6/7  1.13s
FATURA-T25-I012    type=invoice            scored 6/7  1.07s
FATURA-T25-I013    type=unknown            scored 0/7  1.11s
FATURA-T25-I014    type=invoice            scored 6/7  1.05s
FATURA-T25-I015    type=invoice            scored 6/7  1.14s
FATURA-T25-I016    type=invoice            scored 6/7  1.13s
FATURA-T25-I017    type=invoice            scored 6/7  1.08s
FATURA-T25-I018    type=unknown            scored 0/7  1.06s
FATURA-T25-I019    type=invoice            scored 6/7  1.14s
FATURA-T25-I020    type=invoice            scored 6/7  1.10s
FATURA-T25-I021    type=invoice            scored 6/7  1.12s
FATURA-T25-I022    type=invoice            scored 6/7  1.10s
FATURA-T25-I023    type=unknown            scored 0/7  1.07s
FATURA-T25-I024    type=invoice            scored 6/7  1.12s
FATURA-T25-I025    type=invoice            scored 6/7  1.11s
FATURA-T25-I026    type=invoice            scored 6/7  1.12s
FATURA-T25-I027    type=invoice            scored 5/7  1.09s
FATURA-T25-I028    type=invoice            scored 6/7  0.99s
FATURA-T25-I029    type=invoice            scored 6/7  1.13s
FATURA-T25-I030    type=invoice            scored 6/7  1.10s
FATURA-T25-I031    type=invoice            scored 6/7  1.08s
FATURA-T25-I032    type=invoice            scored 6/7  1.08s
FATURA-T25-I033    type=invoice            scored 6/7  1.04s
FATURA-T25-I034    type=invoice            scored 6/7  1.09s
FATURA-T25-I035    type=invoice            scored 6/7  1.12s
FATURA-T25-I036    type=invoice            scored 6/7  1.08s
FATURA-T25-I037    type=invoice            scored 6/7  1.09s
FATURA-T25-I038    type=invoice            scored 6/7  1.12s
FATURA-T25-I039    type=invoice            scored 6/7  1.02s
FATURA-T25-I040    type=unknown            scored 0/7  1.08s
FATURA-T25-I041    type=invoice            scored 6/7  1.09s
FATURA-T25-I042    type=invoice            scored 6/7  1.09s
FATURA-T25-I043    type=invoice            scored 6/7  1.18s
FATURA-T25-I044    type=invoice            scored 6/7  1.07s
FATURA-T25-I045    type=invoice            scored 6/7  1.03s
FATURA-T25-I046    type=invoice            scored 6/7  1.10s
FATURA-T25-I047    type=invoice            scored 6/7  1.12s
FATURA-T25-I048    type=invoice            scored 6/7  1.10s
FATURA-T25-I049    type=invoice            scored 6/7  1.08s
FATURA-T25-I050    type=invoice            scored 6/7  1.09s
FATURA-T25-I051    type=invoice            scored 6/7  1.03s
FATURA-T25-I052    type=invoice            scored 6/7  1.01s
FATURA-T25-I053    type=invoice            scored 6/7  1.14s
FATURA-T25-I054    type=invoice            scored 6/7  0.95s
FATURA-T25-I055    type=invoice            scored 6/7  1.09s
FATURA-T25-I056    type=invoice            scored 6/7  0.97s
FATURA-T25-I057    type=invoice            scored 6/7  1.02s
FATURA-T25-I058    type=invoice            scored 6/7  1.08s
FATURA-T25-I059    type=invoice            scored 6/7  1.12s
FATURA-T25-I060    type=invoice            scored 6/7  1.12s
FATURA-T25-I061    type=invoice            scored 6/7  1.07s
FATURA-T25-I062    type=invoice            scored 6/7  1.05s
FATURA-T25-I063    type=invoice            scored 6/7  1.10s
FATURA-T25-I064    type=invoice            scored 6/7  1.01s
FATURA-T25-I065    type=unknown            scored 0/7  1.09s
FATURA-T25-I066    type=invoice            scored 6/7  1.09s
FATURA-T25-I067    type=invoice            scored 6/7  1.15s
FATURA-T25-I068    type=invoice            scored 6/7  1.09s
FATURA-T25-I069    type=invoice            scored 6/7  1.09s
FATURA-T25-I070    type=invoice            scored 6/7  1.05s
FATURA-T25-I071    type=invoice            scored 6/7  1.02s
FATURA-T25-I072    type=invoice            scored 6/7  0.99s
FATURA-T25-I073    type=invoice            scored 6/7  1.08s
FATURA-T25-I074    type=invoice            scored 6/7  1.08s
FATURA-T25-I075    type=invoice            scored 6/7  1.11s
FATURA-T25-I076    type=invoice            scored 6/7  1.12s
FATURA-T25-I077    type=invoice            scored 6/7  1.07s
FATURA-T25-I078    type=invoice            scored 6/7  1.09s
FATURA-T25-I079    type=invoice            scored 6/7  1.16s
FATURA-T25-I080    type=invoice            scored 6/7  1.06s
FATURA-T25-I081    type=invoice            scored 6/7  1.02s
FATURA-T25-I082    type=invoice            scored 6/7  1.09s
FATURA-T25-I083    type=invoice            scored 6/7  1.11s
FATURA-T25-I084    type=invoice            scored 6/7  1.08s
FATURA-T25-I085    type=invoice            scored 6/7  1.12s
FATURA-T25-I086    type=invoice            scored 6/7  1.03s
FATURA-T25-I087    type=invoice            scored 6/7  1.06s
FATURA-T25-I088    type=unknown            scored 0/7  1.10s
FATURA-T25-I089    type=invoice            scored 6/7  1.09s
FATURA-T25-I090    type=invoice            scored 6/7  1.07s
FATURA-T25-I091    type=invoice            scored 6/7  1.21s
FATURA-T25-I092    type=invoice            scored 6/7  1.08s
FATURA-T25-I093    type=invoice            scored 6/7  1.00s
FATURA-T25-I094    type=invoice            scored 6/7  1.08s
FATURA-T25-I095    type=invoice            scored 6/7  1.07s
FATURA-T25-I096    type=unknown            scored 0/7  0.95s
FATURA-T25-I097    type=invoice            scored 6/7  1.09s
FATURA-T25-I098    type=invoice            scored 6/7  1.10s
FATURA-T25-I099    type=invoice            scored 6/7  1.12s
FATURA-T25-I100    type=invoice            scored 6/7  1.02s
FATURA-T25-I101    type=invoice            scored 6/7  1.15s
FATURA-T25-I102    type=invoice            scored 6/7  1.10s
FATURA-T25-I103    type=invoice            scored 6/7  1.09s
FATURA-T25-I104    type=invoice            scored 6/7  1.15s
FATURA-T25-I105    type=invoice            scored 6/7  1.14s
FATURA-T25-I106    type=invoice            scored 6/7  1.08s
FATURA-T25-I107    type=invoice            scored 6/7  1.12s
FATURA-T25-I108    type=invoice            scored 6/7  1.08s
FATURA-T25-I109    type=invoice            scored 6/7  1.09s
FATURA-T25-I110    type=invoice            scored 6/7  1.04s
FATURA-T25-I111    type=invoice            scored 6/7  1.08s
FATURA-T25-I112    type=invoice            scored 6/7  1.09s
FATURA-T25-I113    type=invoice            scored 6/7  1.07s
FATURA-T25-I114    type=invoice            scored 6/7  0.97s
FATURA-T25-I115    type=invoice            scored 6/7  1.15s
FATURA-T25-I116    type=invoice            scored 6/7  1.07s
FATURA-T25-I117    type=invoice            scored 6/7  1.08s
FATURA-T25-I118    type=invoice            scored 6/7  1.10s
FATURA-T25-I119    type=invoice            scored 6/7  1.02s
FATURA-T25-I120    type=invoice            scored 6/7  1.06s
FATURA-T25-I121    type=invoice            scored 6/7  1.11s
FATURA-T25-I122    type=invoice            scored 6/7  0.99s
FATURA-T25-I123    type=invoice            scored 6/7  1.11s
FATURA-T25-I124    type=invoice            scored 6/7  1.07s
FATURA-T25-I125    type=invoice            scored 6/7  1.08s
FATURA-T25-I126    type=invoice            scored 6/7  1.12s
FATURA-T25-I127    type=invoice            scored 6/7  1.07s
FATURA-T25-I128    type=invoice            scored 6/7  1.04s
FATURA-T25-I129    type=invoice            scored 6/7  1.01s
FATURA-T25-I130    type=invoice            scored 6/7  1.05s
FATURA-T25-I131    type=invoice            scored 6/7  1.01s
FATURA-T25-I132    type=invoice            scored 6/7  1.08s
FATURA-T25-I133    type=invoice            scored 6/7  1.08s
FATURA-T25-I134    type=invoice            scored 6/7  1.05s
FATURA-T25-I135    type=invoice            scored 6/7  1.10s
FATURA-T25-I136    type=invoice            scored 6/7  1.06s
FATURA-T25-I137    type=invoice            scored 6/7  1.07s
FATURA-T25-I138    type=invoice            scored 6/7  1.06s
FATURA-T25-I139    type=invoice            scored 6/7  1.09s
FATURA-T25-I140    type=invoice            scored 6/7  0.97s
FATURA-T25-I141    type=invoice            scored 6/7  1.09s
FATURA-T25-I142    type=invoice            scored 6/7  1.04s
FATURA-T25-I143    type=invoice            scored 6/7  0.97s
FATURA-T25-I144    type=invoice            scored 6/7  1.15s
FATURA-T25-I145    type=invoice            scored 6/7  1.06s
FATURA-T25-I146    type=invoice            scored 6/7  1.06s
FATURA-T25-I147    type=invoice            scored 6/7  1.17s
FATURA-T25-I148    type=invoice            scored 6/7  1.18s
FATURA-T25-I149    type=invoice            scored 6/7  1.10s
FATURA-T26-I000    type=invoice            scored 4/4  1.06s
FATURA-T26-I001    type=invoice            scored 4/4  1.21s
FATURA-T26-I002    type=invoice            scored 4/4  1.00s
FATURA-T26-I003    type=invoice            scored 4/4  1.21s
FATURA-T26-I004    type=invoice            scored 4/4  1.07s
FATURA-T26-I005    type=invoice            scored 4/4  1.19s
FATURA-T26-I006    type=invoice            scored 4/4  1.06s
FATURA-T26-I007    type=invoice            scored 4/4  1.05s
FATURA-T26-I008    type=invoice            scored 4/4  1.15s
FATURA-T26-I009    type=invoice            scored 4/4  1.05s
FATURA-T26-I010    type=invoice            scored 4/4  1.18s
FATURA-T26-I011    type=invoice            scored 4/4  1.07s
FATURA-T26-I012    type=invoice            scored 4/4  1.25s
FATURA-T26-I013    type=invoice            scored 4/4  1.20s
FATURA-T26-I014    type=invoice            scored 4/4  1.26s
FATURA-T26-I015    type=invoice            scored 4/4  0.96s
FATURA-T26-I016    type=invoice            scored 4/4  1.13s
FATURA-T26-I017    type=invoice            scored 4/4  1.20s
FATURA-T26-I018    type=invoice            scored 4/4  1.09s
FATURA-T26-I019    type=invoice            scored 4/4  1.07s
FATURA-T26-I020    type=invoice            scored 4/4  1.04s
FATURA-T26-I021    type=invoice            scored 4/4  1.06s
FATURA-T26-I022    type=invoice            scored 4/4  0.97s
FATURA-T26-I023    type=invoice            scored 4/4  1.19s
FATURA-T26-I024    type=invoice            scored 4/4  1.00s
FATURA-T26-I025    type=invoice            scored 4/4  1.16s
FATURA-T26-I026    type=invoice            scored 4/4  1.02s
FATURA-T26-I027    type=invoice            scored 4/4  1.16s
FATURA-T26-I028    type=invoice            scored 4/4  1.02s
FATURA-T26-I029    type=invoice            scored 4/4  1.21s
FATURA-T26-I030    type=invoice            scored 4/4  1.09s
FATURA-T26-I031    type=invoice            scored 4/4  1.07s
FATURA-T26-I032    type=invoice            scored 4/4  1.19s
FATURA-T26-I033    type=invoice            scored 4/4  1.21s
FATURA-T26-I034    type=invoice            scored 4/4  1.00s
FATURA-T26-I035    type=invoice            scored 4/4  1.06s
FATURA-T26-I036    type=invoice            scored 4/4  1.17s
FATURA-T26-I037    type=invoice            scored 4/4  1.15s
FATURA-T26-I038    type=invoice            scored 4/4  1.02s
FATURA-T26-I039    type=invoice            scored 4/4  1.19s
FATURA-T26-I040    type=invoice            scored 4/4  1.02s
FATURA-T26-I041    type=invoice            scored 4/4  1.15s
FATURA-T26-I042    type=invoice            scored 4/4  1.04s
FATURA-T26-I043    type=invoice            scored 4/4  1.09s
FATURA-T26-I044    type=invoice            scored 4/4  1.21s
FATURA-T26-I045    type=invoice            scored 4/4  1.00s
FATURA-T26-I046    type=invoice            scored 4/4  0.95s
FATURA-T26-I047    type=invoice            scored 4/4  1.08s
FATURA-T26-I048    type=invoice            scored 4/4  1.05s
FATURA-T26-I049    type=invoice            scored 4/4  1.04s
FATURA-T26-I050    type=invoice            scored 4/4  1.05s
FATURA-T26-I051    type=invoice            scored 4/4  1.14s
FATURA-T26-I052    type=invoice            scored 4/4  1.05s
FATURA-T26-I053    type=invoice            scored 4/4  1.06s
FATURA-T26-I054    type=invoice            scored 4/4  1.08s
FATURA-T26-I055    type=invoice            scored 4/4  1.08s
FATURA-T26-I056    type=invoice            scored 4/4  0.96s
FATURA-T26-I057    type=invoice            scored 4/4  1.16s
FATURA-T26-I058    type=invoice            scored 4/4  1.03s
FATURA-T26-I059    type=invoice            scored 4/4  1.08s
FATURA-T26-I060    type=invoice            scored 4/4  1.03s
FATURA-T26-I061    type=invoice            scored 4/4  1.16s
FATURA-T26-I062    type=invoice            scored 4/4  1.04s
FATURA-T26-I063    type=invoice            scored 4/4  1.17s
FATURA-T26-I064    type=invoice            scored 4/4  1.00s
FATURA-T26-I065    type=invoice            scored 4/4  1.04s
FATURA-T26-I066    type=invoice            scored 4/4  1.02s
FATURA-T26-I067    type=invoice            scored 4/4  1.18s
FATURA-T26-I068    type=invoice            scored 4/4  1.07s
FATURA-T26-I069    type=invoice            scored 4/4  1.04s
FATURA-T26-I070    type=invoice            scored 4/4  1.12s
FATURA-T26-I071    type=invoice            scored 4/4  1.04s
FATURA-T26-I072    type=invoice            scored 4/4  1.09s
FATURA-T26-I073    type=invoice            scored 4/4  1.18s
FATURA-T26-I074    type=invoice            scored 4/4  1.13s
FATURA-T26-I075    type=invoice            scored 4/4  1.18s
FATURA-T26-I076    type=invoice            scored 4/4  1.19s
FATURA-T26-I077    type=invoice            scored 4/4  0.93s
FATURA-T26-I078    type=invoice            scored 4/4  1.07s
FATURA-T26-I079    type=invoice            scored 4/4  1.01s
FATURA-T26-I080    type=invoice            scored 4/4  1.20s
FATURA-T26-I081    type=invoice            scored 4/4  1.08s
FATURA-T26-I082    type=invoice            scored 4/4  1.21s
FATURA-T26-I083    type=invoice            scored 4/4  1.03s
FATURA-T26-I084    type=invoice            scored 4/4  1.21s
FATURA-T26-I085    type=invoice            scored 4/4  1.02s
FATURA-T26-I086    type=invoice            scored 4/4  1.12s
FATURA-T26-I087    type=invoice            scored 4/4  1.12s
FATURA-T26-I088    type=invoice            scored 4/4  1.19s
FATURA-T26-I089    type=invoice            scored 4/4  1.11s
FATURA-T26-I090    type=invoice            scored 4/4  1.13s
FATURA-T26-I091    type=invoice            scored 3/4  1.01s
FATURA-T26-I092    type=invoice            scored 4/4  1.24s
FATURA-T26-I093    type=invoice            scored 4/4  1.17s
FATURA-T26-I094    type=invoice            scored 4/4  1.19s
FATURA-T26-I095    type=invoice            scored 4/4  1.04s
FATURA-T26-I096    type=invoice            scored 3/4  0.96s
FATURA-T26-I097    type=invoice            scored 4/4  1.05s
FATURA-T26-I098    type=invoice            scored 4/4  1.06s
FATURA-T26-I099    type=invoice            scored 4/4  1.21s
FATURA-T26-I100    type=invoice            scored 4/4  1.04s
FATURA-T26-I101    type=invoice            scored 4/4  1.14s
FATURA-T26-I102    type=invoice            scored 4/4  1.17s
FATURA-T26-I103    type=invoice            scored 4/4  0.96s
FATURA-T26-I104    type=invoice            scored 4/4  1.01s
FATURA-T26-I105    type=invoice            scored 4/4  1.03s
FATURA-T26-I106    type=invoice            scored 4/4  1.06s
FATURA-T26-I107    type=invoice            scored 4/4  1.16s
FATURA-T26-I108    type=invoice            scored 4/4  1.00s
FATURA-T26-I109    type=invoice            scored 4/4  1.15s
FATURA-T26-I110    type=invoice            scored 4/4  1.00s
FATURA-T26-I111    type=invoice            scored 4/4  1.04s
FATURA-T26-I112    type=invoice            scored 4/4  1.15s
FATURA-T26-I113    type=invoice            scored 4/4  1.01s
FATURA-T26-I114    type=invoice            scored 4/4  1.15s
FATURA-T26-I115    type=invoice            scored 4/4  1.13s
FATURA-T26-I116    type=invoice            scored 4/4  1.03s
FATURA-T26-I117    type=invoice            scored 4/4  1.21s
FATURA-T26-I118    type=invoice            scored 4/4  1.05s
FATURA-T26-I119    type=invoice            scored 4/4  1.04s
FATURA-T26-I120    type=invoice            scored 4/4  1.01s
FATURA-T26-I121    type=invoice            scored 4/4  1.01s
FATURA-T26-I122    type=invoice            scored 4/4  1.17s
FATURA-T26-I123    type=invoice            scored 4/4  1.07s
FATURA-T26-I124    type=invoice            scored 4/4  1.03s
FATURA-T26-I125    type=invoice            scored 4/4  1.26s
FATURA-T26-I126    type=invoice            scored 4/4  1.12s
FATURA-T26-I127    type=invoice            scored 4/4  0.97s
FATURA-T26-I128    type=invoice            scored 4/4  1.20s
FATURA-T26-I129    type=invoice            scored 4/4  1.04s
FATURA-T26-I130    type=invoice            scored 3/4  1.18s
FATURA-T26-I131    type=invoice            scored 4/4  1.01s
FATURA-T26-I132    type=invoice            scored 4/4  1.00s
FATURA-T26-I133    type=invoice            scored 4/4  1.07s
FATURA-T26-I134    type=invoice            scored 4/4  1.05s
FATURA-T26-I135    type=invoice            scored 4/4  1.26s
FATURA-T26-I136    type=invoice            scored 4/4  1.02s
FATURA-T26-I137    type=invoice            scored 4/4  1.24s
FATURA-T26-I138    type=invoice            scored 4/4  1.17s
FATURA-T26-I139    type=invoice            scored 4/4  1.17s
FATURA-T26-I140    type=invoice            scored 4/4  0.99s
FATURA-T26-I141    type=invoice            scored 4/4  0.97s
FATURA-T26-I142    type=invoice            scored 4/4  1.02s
FATURA-T26-I143    type=invoice            scored 4/4  1.09s
FATURA-T26-I144    type=invoice            scored 4/4  1.09s
FATURA-T26-I145    type=invoice            scored 4/4  1.08s
FATURA-T26-I146    type=invoice            scored 4/4  1.12s
FATURA-T26-I147    type=invoice            scored 4/4  1.16s
FATURA-T26-I148    type=invoice            scored 4/4  1.23s
FATURA-T26-I149    type=invoice            scored 4/4  1.03s
FATURA-T27-I000    type=invoice            scored 3/3  1.07s
FATURA-T27-I001    type=invoice            scored 3/3  1.09s
FATURA-T27-I002    type=invoice            scored 3/3  1.06s
FATURA-T27-I003    type=invoice            scored 3/3  1.13s
FATURA-T27-I004    type=invoice            scored 3/3  1.13s
FATURA-T27-I005    type=invoice            scored 3/3  1.10s
FATURA-T27-I006    type=invoice            scored 3/3  1.08s
FATURA-T27-I007    type=invoice            scored 3/3  1.11s
FATURA-T27-I008    type=invoice            scored 3/3  1.10s
FATURA-T27-I009    type=invoice            scored 3/3  1.08s
FATURA-T27-I010    type=invoice            scored 3/3  1.04s
FATURA-T27-I011    type=invoice            scored 3/3  1.02s
FATURA-T27-I012    type=invoice            scored 3/3  1.05s
FATURA-T27-I013    type=invoice            scored 3/3  1.08s
FATURA-T27-I014    type=invoice            scored 3/3  1.11s
FATURA-T27-I015    type=invoice            scored 3/3  1.14s
FATURA-T27-I016    type=invoice            scored 3/3  1.21s
FATURA-T27-I017    type=invoice            scored 3/3  1.20s
FATURA-T27-I018    type=invoice            scored 3/3  1.14s
FATURA-T27-I019    type=invoice            scored 3/3  1.24s
FATURA-T27-I020    type=invoice            scored 3/3  1.28s
FATURA-T27-I021    type=invoice            scored 3/3  1.10s
FATURA-T27-I022    type=invoice            scored 3/3  1.19s
FATURA-T27-I023    type=invoice            scored 3/3  1.06s
FATURA-T27-I024    type=invoice            scored 3/3  1.04s
FATURA-T27-I025    type=invoice            scored 3/3  1.11s
FATURA-T27-I026    type=invoice            scored 3/3  1.02s
FATURA-T27-I027    type=invoice            scored 3/3  1.10s
FATURA-T27-I028    type=invoice            scored 3/3  1.05s
FATURA-T27-I029    type=invoice            scored 3/3  1.08s
FATURA-T27-I030    type=invoice            scored 3/3  1.05s
FATURA-T27-I031    type=invoice            scored 3/3  1.22s
FATURA-T27-I032    type=invoice            scored 3/3  1.07s
FATURA-T27-I033    type=invoice            scored 3/3  1.10s
FATURA-T27-I034    type=invoice            scored 3/3  1.10s
FATURA-T27-I035    type=invoice            scored 3/3  1.01s
FATURA-T27-I036    type=invoice            scored 3/3  1.04s
FATURA-T27-I037    type=invoice            scored 3/3  1.02s
FATURA-T27-I038    type=invoice            scored 3/3  1.03s
FATURA-T27-I039    type=invoice            scored 3/3  1.05s
FATURA-T27-I040    type=invoice            scored 3/3  1.04s
FATURA-T27-I041    type=invoice            scored 3/3  1.06s
FATURA-T27-I042    type=invoice            scored 3/3  1.21s
FATURA-T27-I043    type=invoice            scored 3/3  1.02s
FATURA-T27-I044    type=invoice            scored 3/3  1.03s
FATURA-T27-I045    type=invoice            scored 3/3  1.27s
FATURA-T27-I046    type=invoice            scored 3/3  1.01s
FATURA-T27-I047    type=invoice            scored 3/3  1.05s
FATURA-T27-I048    type=invoice            scored 3/3  1.01s
FATURA-T27-I049    type=invoice            scored 3/3  1.06s
FATURA-T27-I050    type=invoice            scored 3/3  1.08s
FATURA-T27-I051    type=invoice            scored 3/3  1.07s
FATURA-T27-I052    type=invoice            scored 3/3  1.03s
FATURA-T27-I053    type=invoice            scored 3/3  1.07s
FATURA-T27-I054    type=invoice            scored 3/3  1.05s
FATURA-T27-I055    type=invoice            scored 3/3  1.08s
FATURA-T27-I056    type=invoice            scored 3/3  1.08s
FATURA-T27-I057    type=invoice            scored 3/3  1.13s
FATURA-T27-I058    type=invoice            scored 3/3  1.01s
FATURA-T27-I059    type=invoice            scored 3/3  1.01s
FATURA-T27-I060    type=invoice            scored 3/3  1.09s
FATURA-T27-I061    type=invoice            scored 3/3  1.14s
FATURA-T27-I062    type=invoice            scored 3/3  1.04s
FATURA-T27-I063    type=invoice            scored 3/3  1.02s
FATURA-T27-I064    type=invoice            scored 3/3  0.99s
FATURA-T27-I065    type=invoice            scored 3/3  1.02s
FATURA-T27-I066    type=invoice            scored 3/3  1.09s
FATURA-T27-I067    type=invoice            scored 3/3  1.19s
FATURA-T27-I068    type=invoice            scored 3/3  1.01s
FATURA-T27-I069    type=invoice            scored 3/3  1.10s
FATURA-T27-I070    type=invoice            scored 3/3  1.07s
FATURA-T27-I071    type=invoice            scored 3/3  1.02s
FATURA-T27-I072    type=invoice            scored 3/3  0.99s
FATURA-T27-I073    type=invoice            scored 3/3  1.11s
FATURA-T27-I074    type=invoice            scored 3/3  1.14s
FATURA-T27-I075    type=invoice            scored 3/3  1.13s
FATURA-T27-I076    type=invoice            scored 3/3  1.07s
FATURA-T27-I077    type=invoice            scored 3/3  1.06s
FATURA-T27-I078    type=invoice            scored 3/3  1.17s
FATURA-T27-I079    type=invoice            scored 3/3  1.06s
FATURA-T27-I080    type=invoice            scored 3/3  1.20s
FATURA-T27-I081    type=invoice            scored 3/3  1.10s
FATURA-T27-I082    type=invoice            scored 3/3  1.01s
FATURA-T27-I083    type=invoice            scored 3/3  1.07s
FATURA-T27-I084    type=invoice            scored 3/3  1.01s
FATURA-T27-I085    type=invoice            scored 3/3  1.08s
FATURA-T27-I086    type=invoice            scored 3/3  1.06s
FATURA-T27-I087    type=invoice            scored 3/3  1.03s
FATURA-T27-I088    type=invoice            scored 3/3  1.07s
FATURA-T27-I089    type=invoice            scored 3/3  1.06s
FATURA-T27-I090    type=invoice            scored 3/3  1.10s
FATURA-T27-I091    type=invoice            scored 3/3  1.11s
FATURA-T27-I092    type=invoice            scored 3/3  1.01s
FATURA-T27-I093    type=invoice            scored 3/3  1.08s
FATURA-T27-I094    type=invoice            scored 3/3  1.07s
FATURA-T27-I095    type=invoice            scored 3/3  1.13s
FATURA-T27-I096    type=invoice            scored 3/3  0.99s
FATURA-T27-I097    type=invoice            scored 3/3  1.02s
FATURA-T27-I098    type=invoice            scored 3/3  1.01s
FATURA-T27-I099    type=invoice            scored 3/3  1.11s
FATURA-T27-I100    type=invoice            scored 3/3  1.04s
FATURA-T27-I101    type=invoice            scored 3/3  1.02s
FATURA-T27-I102    type=invoice            scored 3/3  1.06s
FATURA-T27-I103    type=invoice            scored 3/3  1.10s
FATURA-T27-I104    type=invoice            scored 3/3  1.21s
FATURA-T27-I105    type=invoice            scored 3/3  1.05s
FATURA-T27-I106    type=invoice            scored 3/3  1.01s
FATURA-T27-I107    type=invoice            scored 3/3  1.12s
FATURA-T27-I108    type=invoice            scored 3/3  1.02s
FATURA-T27-I109    type=invoice            scored 3/3  1.03s
FATURA-T27-I110    type=invoice            scored 3/3  1.09s
FATURA-T27-I111    type=invoice            scored 3/3  1.07s
FATURA-T27-I112    type=invoice            scored 3/3  1.10s
FATURA-T27-I113    type=invoice            scored 3/3  1.25s
FATURA-T27-I114    type=invoice            scored 3/3  0.99s
FATURA-T27-I115    type=invoice            scored 3/3  1.14s
FATURA-T27-I116    type=invoice            scored 3/3  1.06s
FATURA-T27-I117    type=invoice            scored 3/3  1.05s
FATURA-T27-I118    type=invoice            scored 3/3  1.07s
FATURA-T27-I119    type=invoice            scored 3/3  1.05s
FATURA-T27-I120    type=invoice            scored 3/3  1.00s
FATURA-T27-I121    type=invoice            scored 3/3  1.13s
FATURA-T27-I122    type=invoice            scored 3/3  1.17s
FATURA-T27-I123    type=invoice            scored 3/3  1.07s
FATURA-T27-I124    type=invoice            scored 3/3  1.05s
FATURA-T27-I125    type=invoice            scored 3/3  1.05s
FATURA-T27-I126    type=invoice            scored 3/3  1.10s
FATURA-T27-I127    type=invoice            scored 3/3  1.09s
FATURA-T27-I128    type=invoice            scored 3/3  1.05s
FATURA-T27-I129    type=invoice            scored 3/3  1.03s
FATURA-T27-I130    type=invoice            scored 3/3  1.15s
FATURA-T27-I131    type=invoice            scored 3/3  1.17s
FATURA-T27-I132    type=invoice            scored 3/3  1.08s
FATURA-T27-I133    type=invoice            scored 3/3  1.10s
FATURA-T27-I134    type=invoice            scored 3/3  1.16s
FATURA-T27-I135    type=invoice            scored 3/3  1.07s
FATURA-T27-I136    type=invoice            scored 3/3  1.07s
FATURA-T27-I137    type=invoice            scored 3/3  1.13s
FATURA-T27-I138    type=invoice            scored 3/3  1.04s
FATURA-T27-I139    type=invoice            scored 3/3  1.08s
FATURA-T27-I140    type=invoice            scored 3/3  1.03s
FATURA-T27-I141    type=invoice            scored 3/3  1.06s
FATURA-T27-I142    type=invoice            scored 3/3  1.03s
FATURA-T27-I143    type=invoice            scored 3/3  1.19s
FATURA-T27-I144    type=invoice            scored 3/3  1.08s
FATURA-T27-I145    type=invoice            scored 3/3  1.08s
FATURA-T27-I146    type=invoice            scored 3/3  1.07s
FATURA-T27-I147    type=invoice            scored 3/3  1.10s
FATURA-T27-I148    type=invoice            scored 3/3  1.04s
FATURA-T27-I149    type=invoice            scored 3/3  1.02s
FATURA-T28-I000    type=invoice            scored 5/5  1.06s
FATURA-T28-I001    type=invoice            scored 5/5  1.02s
FATURA-T28-I002    type=invoice            scored 5/5  0.98s
FATURA-T28-I003    type=invoice            scored 5/5  1.02s
FATURA-T28-I004    type=invoice            scored 5/5  1.07s
FATURA-T28-I005    type=invoice            scored 5/5  1.09s
FATURA-T28-I006    type=invoice            scored 5/5  1.06s
FATURA-T28-I007    type=invoice            scored 5/5  1.06s
FATURA-T28-I008    type=invoice            scored 5/5  1.05s
FATURA-T28-I009    type=invoice            scored 5/5  1.02s
FATURA-T28-I010    type=invoice            scored 5/5  1.10s
FATURA-T28-I011    type=invoice            scored 5/5  0.97s
FATURA-T28-I012    type=invoice            scored 5/5  1.07s
FATURA-T28-I013    type=invoice            scored 5/5  0.95s
FATURA-T28-I014    type=invoice            scored 5/5  1.06s
FATURA-T28-I015    type=invoice            scored 5/5  1.05s
FATURA-T28-I016    type=invoice            scored 5/5  0.95s
FATURA-T28-I017    type=invoice            scored 5/5  1.15s
FATURA-T28-I018    type=invoice            scored 5/5  1.06s
FATURA-T28-I019    type=invoice            scored 5/5  1.08s
FATURA-T28-I020    type=invoice            scored 5/5  1.05s
FATURA-T28-I021    type=invoice            scored 5/5  0.98s
FATURA-T28-I022    type=invoice            scored 5/5  1.04s
FATURA-T28-I023    type=invoice            scored 5/5  1.11s
FATURA-T28-I024    type=invoice            scored 5/5  1.02s
FATURA-T28-I025    type=invoice            scored 5/5  1.03s
FATURA-T28-I026    type=invoice            scored 5/5  1.05s
FATURA-T28-I027    type=invoice            scored 5/5  1.08s
FATURA-T28-I028    type=invoice            scored 5/5  1.00s
FATURA-T28-I029    type=invoice            scored 5/5  0.99s
FATURA-T28-I030    type=invoice            scored 5/5  1.06s
FATURA-T28-I031    type=invoice            scored 5/5  1.01s
FATURA-T28-I032    type=invoice            scored 5/5  0.98s
FATURA-T28-I033    type=invoice            scored 5/5  1.06s
FATURA-T28-I034    type=invoice            scored 5/5  1.08s
FATURA-T28-I035    type=invoice            scored 5/5  1.04s
FATURA-T28-I036    type=invoice            scored 5/5  1.01s
FATURA-T28-I037    type=invoice            scored 5/5  1.05s
FATURA-T28-I038    type=invoice            scored 5/5  1.02s
FATURA-T28-I039    type=invoice            scored 5/5  1.11s
FATURA-T28-I040    type=invoice            scored 5/5  1.06s
FATURA-T28-I041    type=invoice            scored 5/5  1.06s
FATURA-T28-I042    type=invoice            scored 5/5  1.02s
FATURA-T28-I043    type=invoice            scored 5/5  1.07s
FATURA-T28-I044    type=invoice            scored 5/5  1.04s
FATURA-T28-I045    type=invoice            scored 5/5  0.98s
FATURA-T28-I046    type=invoice            scored 5/5  1.00s
FATURA-T28-I047    type=invoice            scored 5/5  1.01s
FATURA-T28-I048    type=invoice            scored 5/5  1.05s
FATURA-T28-I049    type=invoice            scored 5/5  1.12s
FATURA-T28-I050    type=invoice            scored 5/5  1.02s
FATURA-T28-I051    type=invoice            scored 5/5  1.06s
FATURA-T28-I052    type=invoice            scored 5/5  1.00s
FATURA-T28-I053    type=invoice            scored 5/5  1.10s
FATURA-T28-I054    type=invoice            scored 5/5  1.04s
FATURA-T28-I055    type=invoice            scored 5/5  1.07s
FATURA-T28-I056    type=invoice            scored 5/5  1.09s
FATURA-T28-I057    type=invoice            scored 5/5  1.01s
FATURA-T28-I058    type=invoice            scored 5/5  0.97s
FATURA-T28-I059    type=invoice            scored 5/5  1.00s
FATURA-T28-I060    type=invoice            scored 5/5  1.01s
FATURA-T28-I061    type=invoice            scored 5/5  1.07s
FATURA-T28-I062    type=invoice            scored 5/5  1.01s
FATURA-T28-I063    type=invoice            scored 5/5  1.04s
FATURA-T28-I064    type=invoice            scored 5/5  1.03s
FATURA-T28-I065    type=invoice            scored 5/5  1.10s
FATURA-T28-I066    type=invoice            scored 5/5  1.03s
FATURA-T28-I067    type=invoice            scored 5/5  1.04s
FATURA-T28-I068    type=invoice            scored 5/5  1.00s
FATURA-T28-I069    type=invoice            scored 5/5  1.02s
FATURA-T28-I070    type=invoice            scored 5/5  1.05s
FATURA-T28-I071    type=invoice            scored 5/5  1.04s
FATURA-T28-I072    type=invoice            scored 5/5  1.03s
FATURA-T28-I073    type=invoice            scored 5/5  0.99s
FATURA-T28-I074    type=invoice            scored 5/5  1.00s
FATURA-T28-I075    type=invoice            scored 5/5  1.00s
FATURA-T28-I076    type=invoice            scored 5/5  1.09s
FATURA-T28-I077    type=invoice            scored 5/5  1.01s
FATURA-T28-I078    type=invoice            scored 5/5  1.04s
FATURA-T28-I079    type=invoice            scored 5/5  1.01s
FATURA-T28-I080    type=invoice            scored 5/5  1.05s
FATURA-T28-I081    type=invoice            scored 5/5  1.04s
FATURA-T28-I082    type=invoice            scored 5/5  1.01s
FATURA-T28-I083    type=invoice            scored 5/5  1.10s
FATURA-T28-I084    type=invoice            scored 5/5  1.13s
FATURA-T28-I085    type=invoice            scored 5/5  1.05s
FATURA-T28-I086    type=invoice            scored 5/5  0.98s
FATURA-T28-I087    type=invoice            scored 5/5  1.03s
FATURA-T28-I088    type=invoice            scored 5/5  1.02s
FATURA-T28-I089    type=invoice            scored 5/5  1.08s
FATURA-T28-I090    type=invoice            scored 5/5  1.03s
FATURA-T28-I091    type=invoice            scored 5/5  0.99s
FATURA-T28-I092    type=invoice            scored 5/5  0.98s
FATURA-T28-I093    type=invoice            scored 5/5  1.10s
FATURA-T28-I094    type=invoice            scored 5/5  1.03s
FATURA-T28-I095    type=invoice            scored 5/5  1.04s
FATURA-T28-I096    type=invoice            scored 5/5  1.03s
FATURA-T28-I097    type=invoice            scored 5/5  1.02s
FATURA-T28-I098    type=invoice            scored 5/5  1.06s
FATURA-T28-I099    type=invoice            scored 5/5  1.08s
FATURA-T28-I100    type=invoice            scored 5/5  1.04s
FATURA-T28-I101    type=invoice            scored 5/5  1.00s
FATURA-T28-I102    type=invoice            scored 5/5  1.07s
FATURA-T28-I103    type=invoice            scored 5/5  1.02s
FATURA-T28-I104    type=invoice            scored 5/5  1.07s
FATURA-T28-I105    type=invoice            scored 5/5  0.98s
FATURA-T28-I106    type=invoice            scored 5/5  1.02s
FATURA-T28-I107    type=invoice            scored 5/5  1.11s
FATURA-T28-I108    type=invoice            scored 5/5  0.99s
FATURA-T28-I109    type=invoice            scored 5/5  1.00s
FATURA-T28-I110    type=invoice            scored 5/5  1.05s
FATURA-T28-I111    type=invoice            scored 5/5  1.00s
FATURA-T28-I112    type=invoice            scored 5/5  0.97s
FATURA-T28-I113    type=invoice            scored 5/5  1.00s
FATURA-T28-I114    type=invoice            scored 5/5  0.98s
FATURA-T28-I115    type=invoice            scored 5/5  1.06s
FATURA-T28-I116    type=invoice            scored 5/5  1.03s
FATURA-T28-I117    type=invoice            scored 5/5  1.07s
FATURA-T28-I118    type=invoice            scored 5/5  1.06s
FATURA-T28-I119    type=invoice            scored 5/5  1.09s
FATURA-T28-I120    type=invoice            scored 5/5  1.03s
FATURA-T28-I121    type=invoice            scored 5/5  1.11s
FATURA-T28-I122    type=invoice            scored 5/5  0.99s
FATURA-T28-I123    type=invoice            scored 5/5  1.01s
FATURA-T28-I124    type=invoice            scored 5/5  1.06s
FATURA-T28-I125    type=invoice            scored 5/5  0.98s
FATURA-T28-I126    type=invoice            scored 4/5  1.07s
FATURA-T28-I127    type=invoice            scored 5/5  1.04s
FATURA-T28-I128    type=invoice            scored 5/5  1.02s
FATURA-T28-I129    type=invoice            scored 5/5  1.03s
FATURA-T28-I130    type=invoice            scored 5/5  1.01s
FATURA-T28-I131    type=invoice            scored 5/5  1.04s
FATURA-T28-I132    type=invoice            scored 5/5  1.05s
FATURA-T28-I133    type=invoice            scored 5/5  1.07s
FATURA-T28-I134    type=invoice            scored 5/5  0.97s
FATURA-T28-I135    type=invoice            scored 5/5  1.00s
FATURA-T28-I136    type=invoice            scored 5/5  1.12s
FATURA-T28-I137    type=invoice            scored 5/5  0.99s
FATURA-T28-I138    type=invoice            scored 5/5  1.01s
FATURA-T28-I139    type=invoice            scored 5/5  1.01s
FATURA-T28-I140    type=invoice            scored 5/5  1.02s
FATURA-T28-I141    type=invoice            scored 5/5  1.05s
FATURA-T28-I142    type=invoice            scored 5/5  1.06s
FATURA-T28-I143    type=invoice            scored 5/5  1.04s
FATURA-T28-I144    type=invoice            scored 5/5  1.01s
FATURA-T28-I145    type=invoice            scored 5/5  0.96s
FATURA-T28-I146    type=invoice            scored 5/5  1.07s
FATURA-T28-I147    type=invoice            scored 5/5  1.00s
FATURA-T28-I148    type=invoice            scored 5/5  1.01s
FATURA-T28-I149    type=invoice            scored 5/5  1.03s
FATURA-T29-I000    type=invoice            scored 5/5  1.27s
FATURA-T29-I001    type=invoice            scored 6/6  1.19s
FATURA-T29-I002    type=invoice            scored 5/5  1.24s
FATURA-T29-I003    type=invoice            scored 6/6  1.17s
FATURA-T29-I004    type=invoice            scored 6/6  1.27s
FATURA-T29-I005    type=invoice            scored 6/6  1.28s
FATURA-T29-I006    type=invoice            scored 6/6  1.25s
FATURA-T29-I007    type=invoice            scored 5/5  1.28s
FATURA-T29-I008    type=invoice            scored 6/6  1.17s
FATURA-T29-I009    type=invoice            scored 6/6  1.36s
FATURA-T29-I010    type=invoice            scored 6/6  1.22s
FATURA-T29-I011    type=invoice            scored 6/6  1.20s
FATURA-T29-I012    type=invoice            scored 6/6  1.13s
FATURA-T29-I013    type=invoice            scored 5/5  1.21s
FATURA-T29-I014    type=invoice            scored 6/6  1.17s
FATURA-T29-I015    type=invoice            scored 6/6  1.30s
FATURA-T29-I016    type=invoice            scored 6/6  1.26s
FATURA-T29-I017    type=invoice            scored 5/5  1.25s
FATURA-T29-I018    type=invoice            scored 5/5  1.20s
FATURA-T29-I019    type=invoice            scored 5/5  1.16s
FATURA-T29-I020    type=invoice            scored 6/6  1.12s
FATURA-T29-I021    type=invoice            scored 5/5  1.27s
FATURA-T29-I022    type=invoice            scored 6/6  1.29s
FATURA-T29-I023    type=invoice            scored 6/6  1.15s
FATURA-T29-I024    type=invoice            scored 5/5  1.24s
FATURA-T29-I025    type=invoice            scored 6/6  1.33s
FATURA-T29-I026    type=invoice            scored 5/5  1.21s
FATURA-T29-I027    type=invoice            scored 6/6  1.24s
FATURA-T29-I028    type=invoice            scored 6/6  1.28s
FATURA-T29-I029    type=invoice            scored 6/6  1.29s
FATURA-T29-I030    type=invoice            scored 5/5  1.23s
FATURA-T29-I031    type=invoice            scored 6/6  1.28s
FATURA-T29-I032    type=invoice            scored 6/6  1.24s
FATURA-T29-I033    type=invoice            scored 6/6  1.26s
FATURA-T29-I034    type=invoice            scored 6/6  1.21s
FATURA-T29-I035    type=invoice            scored 6/6  1.24s
FATURA-T29-I036    type=invoice            scored 6/6  1.31s
FATURA-T29-I037    type=invoice            scored 5/5  1.29s
FATURA-T29-I038    type=invoice            scored 6/6  1.11s
FATURA-T29-I039    type=invoice            scored 5/5  1.20s
FATURA-T29-I040    type=invoice            scored 6/6  1.34s
FATURA-T29-I041    type=invoice            scored 6/6  1.24s
FATURA-T29-I042    type=invoice            scored 5/5  1.17s
FATURA-T29-I043    type=invoice            scored 6/6  1.25s
FATURA-T29-I044    type=invoice            scored 5/5  1.15s
FATURA-T29-I045    type=invoice            scored 6/6  1.27s
FATURA-T29-I046    type=invoice            scored 5/5  1.27s
FATURA-T29-I047    type=invoice            scored 6/6  1.09s
FATURA-T29-I048    type=invoice            scored 5/5  1.24s
FATURA-T29-I049    type=invoice            scored 4/5  1.22s
FATURA-T29-I050    type=invoice            scored 6/6  1.32s
FATURA-T29-I051    type=invoice            scored 6/6  1.12s
FATURA-T29-I052    type=invoice            scored 6/6  1.27s
FATURA-T29-I053    type=invoice            scored 6/6  1.16s
FATURA-T29-I054    type=invoice            scored 6/6  1.32s
FATURA-T29-I055    type=invoice            scored 6/6  1.23s
FATURA-T29-I056    type=invoice            scored 6/6  1.21s
FATURA-T29-I057    type=invoice            scored 6/6  1.31s
FATURA-T29-I058    type=invoice            scored 6/6  1.25s
FATURA-T29-I059    type=invoice            scored 6/6  1.17s
FATURA-T29-I060    type=invoice            scored 6/6  1.30s
FATURA-T29-I061    type=invoice            scored 6/6  1.12s
FATURA-T29-I062    type=invoice            scored 6/6  1.26s
FATURA-T29-I063    type=invoice            scored 6/6  1.25s
FATURA-T29-I064    type=invoice            scored 5/5  1.18s
FATURA-T29-I065    type=invoice            scored 6/6  1.13s
FATURA-T29-I066    type=invoice            scored 5/5  1.21s
FATURA-T29-I067    type=invoice            scored 6/6  1.32s
FATURA-T29-I068    type=invoice            scored 5/5  1.22s
FATURA-T29-I069    type=invoice            scored 6/6  1.21s
FATURA-T29-I070    type=invoice            scored 6/6  1.27s
FATURA-T29-I071    type=invoice            scored 5/5  1.35s
FATURA-T29-I072    type=invoice            scored 5/5  1.22s
FATURA-T29-I073    type=invoice            scored 5/5  1.25s
FATURA-T29-I074    type=invoice            scored 5/5  1.36s
FATURA-T29-I075    type=invoice            scored 6/6  1.45s
FATURA-T29-I076    type=invoice            scored 6/6  1.11s
FATURA-T29-I077    type=invoice            scored 6/6  1.26s
FATURA-T29-I078    type=invoice            scored 6/6  1.14s
FATURA-T29-I079    type=invoice            scored 6/6  1.25s
FATURA-T29-I080    type=invoice            scored 6/6  1.17s
FATURA-T29-I081    type=invoice            scored 5/5  1.26s
FATURA-T29-I082    type=invoice            scored 6/6  1.21s
FATURA-T29-I083    type=invoice            scored 6/6  1.16s
FATURA-T29-I084    type=invoice            scored 5/5  1.25s
FATURA-T29-I085    type=invoice            scored 5/5  1.17s
FATURA-T29-I086    type=invoice            scored 5/5  1.12s
FATURA-T29-I087    type=invoice            scored 6/6  1.20s
FATURA-T29-I088    type=invoice            scored 6/6  1.26s
FATURA-T29-I089    type=invoice            scored 6/6  1.17s
FATURA-T29-I090    type=invoice            scored 6/6  1.17s
FATURA-T29-I091    type=invoice            scored 6/6  1.22s
FATURA-T29-I092    type=invoice            scored 6/6  1.16s
FATURA-T29-I093    type=invoice            scored 5/5  1.34s
FATURA-T29-I094    type=invoice            scored 6/6  1.13s
FATURA-T29-I095    type=invoice            scored 5/5  1.18s
FATURA-T29-I096    type=invoice            scored 6/6  1.23s
FATURA-T29-I097    type=invoice            scored 5/5  1.18s
FATURA-T29-I098    type=invoice            scored 6/6  1.12s
FATURA-T29-I099    type=invoice            scored 5/5  1.22s
FATURA-T29-I100    type=invoice            scored 5/5  1.25s
FATURA-T29-I101    type=invoice            scored 6/6  1.10s
FATURA-T29-I102    type=invoice            scored 6/6  1.20s
FATURA-T29-I103    type=invoice            scored 5/5  1.26s
FATURA-T29-I104    type=invoice            scored 5/5  1.28s
FATURA-T29-I105    type=invoice            scored 6/6  1.21s
FATURA-T29-I106    type=invoice            scored 5/5  1.21s
FATURA-T29-I107    type=invoice            scored 6/6  1.26s
FATURA-T29-I108    type=invoice            scored 6/6  1.21s
FATURA-T29-I109    type=invoice            scored 6/6  1.19s
FATURA-T29-I110    type=invoice            scored 6/6  1.21s
FATURA-T29-I111    type=invoice            scored 5/5  1.30s
FATURA-T29-I112    type=invoice            scored 6/6  1.28s
FATURA-T29-I113    type=invoice            scored 5/5  1.23s
FATURA-T29-I114    type=invoice            scored 6/6  1.23s
FATURA-T29-I115    type=invoice            scored 5/5  1.19s
FATURA-T29-I116    type=invoice            scored 6/6  1.21s
FATURA-T29-I117    type=invoice            scored 5/5  1.19s
FATURA-T29-I118    type=invoice            scored 5/5  1.18s
FATURA-T29-I119    type=invoice            scored 6/6  1.20s
FATURA-T29-I120    type=invoice            scored 5/5  1.15s
FATURA-T29-I121    type=invoice            scored 6/6  1.24s
FATURA-T29-I122    type=invoice            scored 6/6  1.22s
FATURA-T29-I123    type=invoice            scored 6/6  1.12s
FATURA-T29-I124    type=invoice            scored 6/6  1.21s
FATURA-T29-I125    type=invoice            scored 6/6  1.17s
FATURA-T29-I126    type=invoice            scored 6/6  1.11s
FATURA-T29-I127    type=invoice            scored 6/6  1.30s
FATURA-T29-I128    type=invoice            scored 6/6  1.30s
FATURA-T29-I129    type=invoice            scored 6/6  1.10s
FATURA-T29-I130    type=invoice            scored 6/6  1.07s
FATURA-T29-I131    type=invoice            scored 5/5  1.29s
FATURA-T29-I132    type=invoice            scored 6/6  1.29s
FATURA-T29-I133    type=invoice            scored 5/5  1.17s
FATURA-T29-I134    type=invoice            scored 5/5  1.18s
FATURA-T29-I135    type=invoice            scored 5/5  1.24s
FATURA-T29-I136    type=invoice            scored 5/5  1.15s
FATURA-T29-I137    type=invoice            scored 6/6  1.18s
FATURA-T29-I138    type=invoice            scored 5/5  1.27s
FATURA-T29-I139    type=invoice            scored 6/6  1.14s
FATURA-T29-I140    type=invoice            scored 6/6  1.35s
FATURA-T29-I141    type=invoice            scored 5/5  1.19s
FATURA-T29-I142    type=invoice            scored 5/5  1.21s
FATURA-T29-I143    type=invoice            scored 5/6  1.17s
FATURA-T29-I144    type=invoice            scored 6/6  1.11s
FATURA-T29-I145    type=invoice            scored 5/5  1.30s
FATURA-T29-I146    type=invoice            scored 6/6  1.33s
FATURA-T29-I147    type=invoice            scored 6/6  1.23s
FATURA-T29-I148    type=invoice            scored 6/6  1.18s
FATURA-T29-I149    type=invoice            scored 5/5  1.23s
FATURA-T30-I000    type=invoice            scored 4/4  1.05s
FATURA-T30-I001    type=invoice            scored 4/4  1.03s
FATURA-T30-I002    type=invoice            scored 4/4  1.09s
FATURA-T30-I003    type=invoice            scored 3/3  1.15s
FATURA-T30-I004    type=invoice            scored 3/3  1.09s
FATURA-T30-I005    type=invoice            scored 4/4  1.12s
FATURA-T30-I006    type=invoice            scored 4/4  1.08s
FATURA-T30-I007    type=invoice            scored 4/4  1.10s
FATURA-T30-I008    type=invoice            scored 4/4  1.18s
FATURA-T30-I009    type=invoice            scored 4/4  1.07s
FATURA-T30-I010    type=invoice            scored 4/4  0.91s
FATURA-T30-I011    type=invoice            scored 4/4  1.03s
FATURA-T30-I012    type=invoice            scored 4/4  1.17s
FATURA-T30-I013    type=invoice            scored 4/4  1.06s
FATURA-T30-I014    type=invoice            scored 3/3  0.99s
FATURA-T30-I015    type=invoice            scored 3/3  1.13s
FATURA-T30-I016    type=invoice            scored 4/4  1.12s
FATURA-T30-I017    type=invoice            scored 4/4  1.00s
FATURA-T30-I018    type=invoice            scored 4/4  1.10s
FATURA-T30-I019    type=invoice            scored 4/4  1.17s
FATURA-T30-I020    type=invoice            scored 4/4  1.14s
FATURA-T30-I021    type=invoice            scored 4/4  0.96s
FATURA-T30-I022    type=invoice            scored 3/3  1.23s
FATURA-T30-I023    type=invoice            scored 3/3  0.98s
FATURA-T30-I024    type=invoice            scored 3/3  1.12s
FATURA-T30-I025    type=invoice            scored 4/4  1.07s
FATURA-T30-I026    type=invoice            scored 3/3  1.14s
FATURA-T30-I027    type=invoice            scored 4/4  1.20s
FATURA-T30-I028    type=invoice            scored 4/4  1.14s
FATURA-T30-I029    type=invoice            scored 4/4  1.09s
FATURA-T30-I030    type=invoice            scored 4/4  1.07s
FATURA-T30-I031    type=invoice            scored 4/4  1.13s
FATURA-T30-I032    type=invoice            scored 3/3  1.03s
FATURA-T30-I033    type=invoice            scored 3/3  1.08s
FATURA-T30-I034    type=invoice            scored 3/3  1.06s
FATURA-T30-I035    type=invoice            scored 4/4  1.15s
FATURA-T30-I036    type=invoice            scored 3/3  0.92s
FATURA-T30-I037    type=invoice            scored 4/4  1.19s
FATURA-T30-I038    type=invoice            scored 3/3  1.10s
FATURA-T30-I039    type=invoice            scored 4/4  1.22s
FATURA-T30-I040    type=invoice            scored 3/3  1.10s
FATURA-T30-I041    type=invoice            scored 4/4  1.10s
FATURA-T30-I042    type=invoice            scored 3/3  1.09s
FATURA-T30-I043    type=invoice            scored 4/4  1.15s
FATURA-T30-I044    type=invoice            scored 4/4  0.97s
FATURA-T30-I045    type=invoice            scored 4/4  1.00s
FATURA-T30-I046    type=invoice            scored 3/3  1.11s
FATURA-T30-I047    type=invoice            scored 3/3  1.10s
FATURA-T30-I048    type=invoice            scored 4/4  1.07s
FATURA-T30-I049    type=invoice            scored 3/3  1.04s
FATURA-T30-I050    type=invoice            scored 4/4  1.11s
FATURA-T30-I051    type=invoice            scored 3/3  1.12s
FATURA-T30-I052    type=invoice            scored 4/4  1.02s
FATURA-T30-I053    type=invoice            scored 4/4  0.96s
FATURA-T30-I054    type=invoice            scored 3/3  1.04s
FATURA-T30-I055    type=invoice            scored 4/4  0.98s
FATURA-T30-I056    type=invoice            scored 4/4  1.21s
FATURA-T30-I057    type=invoice            scored 4/4  1.16s
FATURA-T30-I058    type=invoice            scored 4/4  1.06s
FATURA-T30-I059    type=invoice            scored 3/3  1.01s
FATURA-T30-I060    type=invoice            scored 3/3  1.17s
FATURA-T30-I061    type=invoice            scored 4/4  1.14s
FATURA-T30-I062    type=invoice            scored 4/4  1.09s
FATURA-T30-I063    type=invoice            scored 3/3  0.98s
FATURA-T30-I064    type=invoice            scored 3/3  1.10s
FATURA-T30-I065    type=invoice            scored 4/4  1.03s
FATURA-T30-I066    type=invoice            scored 3/3  1.18s
FATURA-T30-I067    type=invoice            scored 4/4  1.19s
FATURA-T30-I068    type=invoice            scored 3/3  1.13s
FATURA-T30-I069    type=invoice            scored 4/4  1.19s
FATURA-T30-I070    type=invoice            scored 4/4  1.02s
FATURA-T30-I071    type=invoice            scored 4/4  1.14s
FATURA-T30-I072    type=invoice            scored 3/3  1.11s
FATURA-T30-I073    type=invoice            scored 4/4  1.13s
FATURA-T30-I074    type=invoice            scored 3/3  1.09s
FATURA-T30-I075    type=invoice            scored 3/3  1.07s
FATURA-T30-I076    type=invoice            scored 4/4  1.11s
FATURA-T30-I077    type=invoice            scored 3/3  1.03s
FATURA-T30-I078    type=invoice            scored 4/4  1.26s
FATURA-T30-I079    type=invoice            scored 3/3  1.08s
FATURA-T30-I080    type=invoice            scored 4/4  1.16s
FATURA-T30-I081    type=invoice            scored 3/3  1.10s
FATURA-T30-I082    type=invoice            scored 4/4  1.11s
FATURA-T30-I083    type=invoice            scored 3/3  1.08s
FATURA-T30-I084    type=invoice            scored 4/4  1.24s
FATURA-T30-I085    type=invoice            scored 4/4  1.08s
FATURA-T30-I086    type=invoice            scored 4/4  1.10s
FATURA-T30-I087    type=invoice            scored 4/4  1.07s
FATURA-T30-I088    type=invoice            scored 4/4  1.12s
FATURA-T30-I089    type=invoice            scored 4/4  1.03s
FATURA-T30-I090    type=invoice            scored 4/4  1.07s
FATURA-T30-I091    type=invoice            scored 4/4  1.11s
FATURA-T30-I092    type=invoice            scored 4/4  1.03s
FATURA-T30-I093    type=invoice            scored 3/3  1.08s
FATURA-T30-I094    type=invoice            scored 3/3  1.18s
FATURA-T30-I095    type=invoice            scored 4/4  1.07s
FATURA-T30-I096    type=invoice            scored 4/4  1.09s
FATURA-T30-I097    type=invoice            scored 4/4  1.07s
FATURA-T30-I098    type=invoice            scored 4/4  1.16s
FATURA-T30-I099    type=invoice            scored 4/4  1.08s
FATURA-T30-I100    type=invoice            scored 3/3  1.19s
FATURA-T30-I101    type=invoice            scored 4/4  1.09s
FATURA-T30-I102    type=invoice            scored 3/3  1.13s
FATURA-T30-I103    type=invoice            scored 4/4  1.04s
FATURA-T30-I104    type=invoice            scored 3/3  1.14s
FATURA-T30-I105    type=invoice            scored 4/4  1.11s
FATURA-T30-I106    type=invoice            scored 3/3  1.16s
FATURA-T30-I107    type=invoice            scored 4/4  1.24s
FATURA-T30-I108    type=invoice            scored 4/4  0.96s
FATURA-T30-I109    type=invoice            scored 3/3  1.11s
FATURA-T30-I110    type=invoice            scored 4/4  1.12s
FATURA-T30-I111    type=invoice            scored 4/4  1.12s
FATURA-T30-I112    type=invoice            scored 4/4  1.04s
FATURA-T30-I113    type=invoice            scored 3/3  1.11s
FATURA-T30-I114    type=invoice            scored 4/4  1.14s
FATURA-T30-I115    type=invoice            scored 4/4  1.06s
FATURA-T30-I116    type=invoice            scored 4/4  0.98s
FATURA-T30-I117    type=invoice            scored 4/4  1.11s
FATURA-T30-I118    type=invoice            scored 3/3  1.03s
FATURA-T30-I119    type=invoice            scored 4/4  1.07s
FATURA-T30-I120    type=invoice            scored 4/4  1.10s
FATURA-T30-I121    type=invoice            scored 3/3  1.06s
FATURA-T30-I122    type=invoice            scored 4/4  1.23s
FATURA-T30-I123    type=invoice            scored 4/4  1.02s
FATURA-T30-I124    type=invoice            scored 4/4  1.07s
FATURA-T30-I125    type=invoice            scored 4/4  1.17s
FATURA-T30-I126    type=invoice            scored 3/3  1.01s
FATURA-T30-I127    type=invoice            scored 3/3  1.03s
FATURA-T30-I128    type=invoice            scored 4/4  0.97s
FATURA-T30-I129    type=invoice            scored 4/4  1.11s
FATURA-T30-I130    type=invoice            scored 3/3  1.06s
FATURA-T30-I131    type=invoice            scored 4/4  1.11s
FATURA-T30-I132    type=invoice            scored 4/4  0.94s
FATURA-T30-I133    type=invoice            scored 4/4  1.18s
FATURA-T30-I134    type=invoice            scored 3/3  1.18s
FATURA-T30-I135    type=invoice            scored 4/4  0.96s
FATURA-T30-I136    type=invoice            scored 3/3  1.19s
FATURA-T30-I137    type=invoice            scored 4/4  1.09s
FATURA-T30-I138    type=invoice            scored 3/3  1.04s
FATURA-T30-I139    type=invoice            scored 3/3  1.13s
FATURA-T30-I140    type=invoice            scored 3/3  1.04s
FATURA-T30-I141    type=invoice            scored 3/3  1.05s
FATURA-T30-I142    type=invoice            scored 4/4  0.94s
FATURA-T30-I143    type=invoice            scored 4/4  1.14s
FATURA-T30-I144    type=invoice            scored 3/3  1.14s
FATURA-T30-I145    type=invoice            scored 4/4  1.12s
FATURA-T30-I146    type=invoice            scored 3/3  0.94s
FATURA-T30-I147    type=invoice            scored 4/4  1.17s
FATURA-T30-I148    type=invoice            scored 3/3  1.15s
FATURA-T30-I149    type=invoice            scored 4/4  1.11s
FATURA-T31-I000    type=invoice            scored 7/7  1.01s
FATURA-T31-I001    type=invoice            scored 7/7  1.05s
FATURA-T31-I002    type=invoice            scored 6/6  1.03s
FATURA-T31-I003    type=invoice            scored 7/7  1.02s
FATURA-T31-I004    type=invoice            scored 7/7  1.06s
FATURA-T31-I005    type=invoice            scored 7/7  1.12s
FATURA-T31-I006    type=invoice            scored 6/6  0.99s
FATURA-T31-I007    type=invoice            scored 6/6  1.07s
FATURA-T31-I008    type=invoice            scored 7/7  1.01s
FATURA-T31-I009    type=invoice            scored 6/6  1.21s
FATURA-T31-I010    type=invoice            scored 7/7  1.10s
FATURA-T31-I011    type=invoice            scored 6/6  1.08s
FATURA-T31-I012    type=invoice            scored 7/7  1.15s
FATURA-T31-I013    type=invoice            scored 6/6  1.09s
FATURA-T31-I014    type=invoice            scored 7/7  1.04s
FATURA-T31-I015    type=invoice            scored 7/7  1.16s
FATURA-T31-I016    type=invoice            scored 7/7  1.07s
FATURA-T31-I017    type=invoice            scored 7/7  1.08s
FATURA-T31-I018    type=invoice            scored 7/7  1.00s
FATURA-T31-I019    type=invoice            scored 7/7  1.09s
FATURA-T31-I020    type=invoice            scored 7/7  0.98s
FATURA-T31-I021    type=invoice            scored 7/7  1.04s
FATURA-T31-I022    type=invoice            scored 6/6  1.12s
FATURA-T31-I023    type=invoice            scored 6/6  1.03s
FATURA-T31-I024    type=invoice            scored 7/7  1.09s
FATURA-T31-I025    type=invoice            scored 6/6  1.05s
FATURA-T31-I026    type=invoice            scored 7/7  1.00s
FATURA-T31-I027    type=invoice            scored 7/7  1.04s
FATURA-T31-I028    type=invoice            scored 7/7  1.07s
FATURA-T31-I029    type=invoice            scored 7/7  1.12s
FATURA-T31-I030    type=invoice            scored 7/7  1.01s
FATURA-T31-I031    type=invoice            scored 7/7  1.14s
FATURA-T31-I032    type=invoice            scored 7/7  1.00s
FATURA-T31-I033    type=invoice            scored 7/7  1.03s
FATURA-T31-I034    type=invoice            scored 7/7  1.01s
FATURA-T31-I035    type=invoice            scored 7/7  1.03s
FATURA-T31-I036    type=invoice            scored 7/7  1.02s
FATURA-T31-I037    type=invoice            scored 7/7  1.08s
FATURA-T31-I038    type=invoice            scored 7/7  1.05s
FATURA-T31-I039    type=invoice            scored 7/7  1.02s
FATURA-T31-I040    type=invoice            scored 6/6  1.03s
FATURA-T31-I041    type=invoice            scored 7/7  1.10s
FATURA-T31-I042    type=invoice            scored 7/7  1.03s
FATURA-T31-I043    type=invoice            scored 6/6  1.04s
FATURA-T31-I044    type=invoice            scored 6/6  1.00s
FATURA-T31-I045    type=invoice            scored 7/7  1.04s
FATURA-T31-I046    type=invoice            scored 6/6  1.00s
FATURA-T31-I047    type=invoice            scored 6/6  1.06s
FATURA-T31-I048    type=invoice            scored 7/7  1.01s
FATURA-T31-I049    type=invoice            scored 7/7  1.05s
FATURA-T31-I050    type=invoice            scored 6/6  1.03s
FATURA-T31-I051    type=invoice            scored 6/6  1.10s
FATURA-T31-I052    type=invoice            scored 7/7  1.05s
FATURA-T31-I053    type=invoice            scored 7/7  1.05s
FATURA-T31-I054    type=invoice            scored 7/7  0.98s
FATURA-T31-I055    type=invoice            scored 7/7  1.08s
FATURA-T31-I056    type=invoice            scored 7/7  1.01s
FATURA-T31-I057    type=invoice            scored 6/6  1.02s
FATURA-T31-I058    type=invoice            scored 7/7  1.16s
FATURA-T31-I059    type=invoice            scored 7/7  1.11s
FATURA-T31-I060    type=invoice            scored 6/6  1.01s
FATURA-T31-I061    type=invoice            scored 6/6  1.03s
FATURA-T31-I062    type=invoice            scored 7/7  1.08s
FATURA-T31-I063    type=invoice            scored 7/7  1.02s
FATURA-T31-I064    type=invoice            scored 7/7  1.02s
FATURA-T31-I065    type=invoice            scored 6/6  1.10s
FATURA-T31-I066    type=invoice            scored 7/7  1.01s
FATURA-T31-I067    type=invoice            scored 6/6  1.02s
FATURA-T31-I068    type=invoice            scored 7/7  1.06s
FATURA-T31-I069    type=invoice            scored 7/7  1.03s
FATURA-T31-I070    type=invoice            scored 7/7  1.07s
FATURA-T31-I071    type=invoice            scored 7/7  1.10s
FATURA-T31-I072    type=invoice            scored 7/7  1.00s
FATURA-T31-I073    type=invoice            scored 7/7  1.06s
FATURA-T31-I074    type=invoice            scored 7/7  0.99s
FATURA-T31-I075    type=invoice            scored 7/7  1.02s
FATURA-T31-I076    type=invoice            scored 6/6  1.03s
FATURA-T31-I077    type=invoice            scored 7/7  1.09s
FATURA-T31-I078    type=invoice            scored 7/7  1.02s
FATURA-T31-I079    type=invoice            scored 6/6  0.98s
FATURA-T31-I080    type=invoice            scored 6/6  1.01s
FATURA-T31-I081    type=invoice            scored 7/7  0.99s
FATURA-T31-I082    type=invoice            scored 7/7  1.02s
FATURA-T31-I083    type=invoice            scored 6/6  1.05s
FATURA-T31-I084    type=invoice            scored 7/7  0.97s
FATURA-T31-I085    type=invoice            scored 6/6  1.11s
FATURA-T31-I086    type=invoice            scored 6/6  1.05s
FATURA-T31-I087    type=invoice            scored 6/6  1.10s
FATURA-T31-I088    type=invoice            scored 7/7  1.00s
FATURA-T31-I089    type=invoice            scored 7/7  1.14s
FATURA-T31-I090    type=invoice            scored 6/6  1.04s
FATURA-T31-I091    type=invoice            scored 7/7  1.03s
FATURA-T31-I092    type=invoice            scored 6/6  1.00s
FATURA-T31-I093    type=invoice            scored 6/6  1.09s
FATURA-T31-I094    type=invoice            scored 7/7  1.00s
FATURA-T31-I095    type=invoice            scored 7/7  1.05s
FATURA-T31-I096    type=invoice            scored 6/6  1.02s
FATURA-T31-I097    type=invoice            scored 7/7  1.04s
FATURA-T31-I098    type=invoice            scored 6/6  1.03s
FATURA-T31-I099    type=invoice            scored 6/6  1.15s
FATURA-T31-I100    type=invoice            scored 7/7  1.10s
FATURA-T31-I101    type=invoice            scored 7/7  1.07s
FATURA-T31-I102    type=invoice            scored 7/7  1.06s
FATURA-T31-I103    type=invoice            scored 7/7  1.04s
FATURA-T31-I104    type=invoice            scored 7/7  1.05s
FATURA-T31-I105    type=invoice            scored 6/7  1.10s
FATURA-T31-I106    type=invoice            scored 7/7  1.01s
FATURA-T31-I107    type=invoice            scored 7/7  1.17s
FATURA-T31-I108    type=invoice            scored 6/6  1.05s
FATURA-T31-I109    type=invoice            scored 7/7  1.05s
FATURA-T31-I110    type=invoice            scored 7/7  1.02s
FATURA-T31-I111    type=invoice            scored 7/7  1.04s
FATURA-T31-I112    type=invoice            scored 6/6  1.03s
FATURA-T31-I113    type=invoice            scored 6/6  1.01s
FATURA-T31-I114    type=invoice            scored 6/6  1.01s
FATURA-T31-I115    type=invoice            scored 7/7  1.08s
FATURA-T31-I116    type=invoice            scored 7/7  1.09s
FATURA-T31-I117    type=invoice            scored 7/7  1.03s
FATURA-T31-I118    type=invoice            scored 7/7  1.02s
FATURA-T31-I119    type=invoice            scored 7/7  1.03s
FATURA-T31-I120    type=invoice            scored 7/7  0.99s
FATURA-T31-I121    type=invoice            scored 7/7  1.01s
FATURA-T31-I122    type=invoice            scored 6/6  1.08s
FATURA-T31-I123    type=invoice            scored 6/6  1.07s
FATURA-T31-I124    type=invoice            scored 7/7  1.03s
FATURA-T31-I125    type=invoice            scored 6/6  1.08s
FATURA-T31-I126    type=invoice            scored 6/6  1.02s
FATURA-T31-I127    type=invoice            scored 6/6  1.04s
FATURA-T31-I128    type=invoice            scored 6/6  1.07s
FATURA-T31-I129    type=invoice            scored 7/7  1.12s
FATURA-T31-I130    type=invoice            scored 7/7  0.98s
FATURA-T31-I131    type=invoice            scored 7/7  1.01s
FATURA-T31-I132    type=invoice            scored 7/7  1.06s
FATURA-T31-I133    type=invoice            scored 7/7  1.06s
FATURA-T31-I134    type=invoice            scored 6/6  1.06s
FATURA-T31-I135    type=invoice            scored 7/7  1.05s
FATURA-T31-I136    type=invoice            scored 7/7  1.04s
FATURA-T31-I137    type=invoice            scored 7/7  1.08s
FATURA-T31-I138    type=invoice            scored 6/6  1.04s
FATURA-T31-I139    type=invoice            scored 6/6  1.00s
FATURA-T31-I140    type=invoice            scored 6/6  0.99s
FATURA-T31-I141    type=invoice            scored 7/7  1.05s
FATURA-T31-I142    type=invoice            scored 7/7  1.08s
FATURA-T31-I143    type=invoice            scored 6/6  1.00s
FATURA-T31-I144    type=invoice            scored 7/7  1.06s
FATURA-T31-I145    type=invoice            scored 7/7  1.03s
FATURA-T31-I146    type=invoice            scored 7/7  1.05s
FATURA-T31-I147    type=invoice            scored 7/7  1.08s
FATURA-T31-I148    type=invoice            scored 6/7  1.03s
FATURA-T31-I149    type=invoice            scored 7/7  1.12s
FATURA-T32-I000    type=invoice            scored 5/6  1.12s
FATURA-T32-I001    type=invoice            scored 5/6  1.02s
FATURA-T32-I002    type=invoice            scored 5/6  1.17s
FATURA-T32-I003    type=invoice            scored 5/6  1.09s
FATURA-T32-I004    type=invoice            scored 5/6  1.06s
FATURA-T32-I005    type=invoice            scored 5/6  1.00s
FATURA-T32-I006    type=invoice            scored 5/6  1.16s
FATURA-T32-I007    type=invoice            scored 5/6  1.15s
FATURA-T32-I008    type=invoice            scored 5/6  1.04s
FATURA-T32-I009    type=invoice            scored 5/6  0.99s
FATURA-T32-I010    type=invoice            scored 5/6  1.13s
FATURA-T32-I011    type=invoice            scored 5/6  1.22s
FATURA-T32-I012    type=invoice            scored 5/6  1.06s
FATURA-T32-I013    type=invoice            scored 5/6  1.08s
FATURA-T32-I014    type=invoice            scored 5/6  1.11s
FATURA-T32-I015    type=invoice            scored 5/6  1.05s
FATURA-T32-I016    type=invoice            scored 5/6  1.10s
FATURA-T32-I017    type=invoice            scored 5/6  1.10s
FATURA-T32-I018    type=invoice            scored 5/6  1.08s
FATURA-T32-I019    type=invoice            scored 5/6  1.07s
FATURA-T32-I020    type=invoice            scored 5/6  0.95s
FATURA-T32-I021    type=invoice            scored 5/6  1.05s
FATURA-T32-I022    type=invoice            scored 5/6  1.11s
FATURA-T32-I023    type=invoice            scored 5/6  1.01s
FATURA-T32-I024    type=invoice            scored 5/6  1.08s
FATURA-T32-I025    type=invoice            scored 5/6  1.13s
FATURA-T32-I026    type=invoice            scored 5/6  1.00s
FATURA-T32-I027    type=invoice            scored 5/6  1.03s
FATURA-T32-I028    type=invoice            scored 5/6  1.16s
FATURA-T32-I029    type=invoice            scored 5/6  1.12s
FATURA-T32-I030    type=invoice            scored 5/6  1.10s
FATURA-T32-I031    type=invoice            scored 5/6  1.14s
FATURA-T32-I032    type=invoice            scored 5/6  1.04s
FATURA-T32-I033    type=invoice            scored 5/6  1.17s
FATURA-T32-I034    type=invoice            scored 5/6  1.05s
FATURA-T32-I035    type=invoice            scored 5/6  1.11s
FATURA-T32-I036    type=invoice            scored 5/6  1.09s
FATURA-T32-I037    type=invoice            scored 5/6  0.99s
FATURA-T32-I038    type=invoice            scored 5/6  1.08s
FATURA-T32-I039    type=invoice            scored 5/6  1.11s
FATURA-T32-I040    type=invoice            scored 5/6  1.01s
FATURA-T32-I041    type=invoice            scored 5/6  1.09s
FATURA-T32-I042    type=invoice            scored 5/6  1.05s
FATURA-T32-I043    type=invoice            scored 5/6  0.99s
FATURA-T32-I044    type=invoice            scored 5/6  0.96s
FATURA-T32-I045    type=invoice            scored 5/6  1.12s
FATURA-T32-I046    type=invoice            scored 5/6  1.12s
FATURA-T32-I047    type=invoice            scored 5/6  1.00s
FATURA-T32-I048    type=invoice            scored 5/6  1.12s
FATURA-T32-I049    type=invoice            scored 5/6  1.11s
FATURA-T32-I050    type=invoice            scored 5/6  1.09s
FATURA-T32-I051    type=invoice            scored 5/6  1.12s
FATURA-T32-I052    type=invoice            scored 5/6  1.13s
FATURA-T32-I053    type=invoice            scored 5/6  1.08s
FATURA-T32-I054    type=invoice            scored 5/6  1.06s
FATURA-T32-I055    type=invoice            scored 5/6  1.06s
FATURA-T32-I056    type=invoice            scored 5/6  1.10s
FATURA-T32-I057    type=invoice            scored 5/6  1.09s
FATURA-T32-I058    type=invoice            scored 5/6  1.02s
FATURA-T32-I059    type=invoice            scored 5/6  1.11s
FATURA-T32-I060    type=invoice            scored 5/6  1.14s
FATURA-T32-I061    type=invoice            scored 5/6  1.10s
FATURA-T32-I062    type=invoice            scored 5/6  1.13s
FATURA-T32-I063    type=invoice            scored 5/6  1.16s
FATURA-T32-I064    type=invoice            scored 5/6  0.96s
FATURA-T32-I065    type=invoice            scored 5/6  1.05s
FATURA-T32-I066    type=invoice            scored 5/6  1.15s
FATURA-T32-I067    type=invoice            scored 5/6  1.15s
FATURA-T32-I068    type=invoice            scored 5/6  1.12s
FATURA-T32-I069    type=invoice            scored 5/6  1.12s
FATURA-T32-I070    type=invoice            scored 5/6  1.02s
FATURA-T32-I071    type=invoice            scored 5/6  1.04s
FATURA-T32-I072    type=invoice            scored 5/6  1.11s
FATURA-T32-I073    type=invoice            scored 5/6  0.98s
FATURA-T32-I074    type=invoice            scored 5/6  0.98s
FATURA-T32-I075    type=invoice            scored 5/6  1.08s
FATURA-T32-I076    type=invoice            scored 5/6  1.09s
FATURA-T32-I077    type=invoice            scored 5/6  1.01s
FATURA-T32-I078    type=invoice            scored 5/6  1.05s
FATURA-T32-I079    type=invoice            scored 5/6  1.10s
FATURA-T32-I080    type=invoice            scored 5/6  1.13s
FATURA-T32-I081    type=invoice            scored 5/6  1.01s
FATURA-T32-I082    type=invoice            scored 5/6  1.06s
FATURA-T32-I083    type=invoice            scored 5/6  1.12s
FATURA-T32-I084    type=invoice            scored 5/6  1.10s
FATURA-T32-I085    type=invoice            scored 5/6  1.14s
FATURA-T32-I086    type=invoice            scored 5/6  1.00s
FATURA-T32-I087    type=invoice            scored 5/6  1.10s
FATURA-T32-I088    type=invoice            scored 5/6  1.12s
FATURA-T32-I089    type=invoice            scored 5/6  1.09s
FATURA-T32-I090    type=invoice            scored 5/6  0.95s
FATURA-T32-I091    type=invoice            scored 5/6  1.08s
FATURA-T32-I092    type=invoice            scored 5/6  1.13s
FATURA-T32-I093    type=invoice            scored 5/6  1.13s
FATURA-T32-I094    type=invoice            scored 5/6  1.12s
FATURA-T32-I095    type=invoice            scored 5/6  1.09s
FATURA-T32-I096    type=invoice            scored 5/6  1.08s
FATURA-T32-I097    type=invoice            scored 5/6  1.19s
FATURA-T32-I098    type=invoice            scored 5/6  0.99s
FATURA-T32-I099    type=invoice            scored 5/6  1.10s
FATURA-T32-I100    type=invoice            scored 5/6  0.96s
FATURA-T32-I101    type=invoice            scored 5/6  1.02s
FATURA-T32-I102    type=invoice            scored 5/6  1.13s
FATURA-T32-I103    type=invoice            scored 5/6  1.04s
FATURA-T32-I104    type=invoice            scored 5/6  0.99s
FATURA-T32-I105    type=invoice            scored 5/6  0.97s
FATURA-T32-I106    type=invoice            scored 5/6  1.00s
FATURA-T32-I107    type=invoice            scored 5/6  1.04s
FATURA-T32-I108    type=invoice            scored 5/6  1.10s
FATURA-T32-I109    type=invoice            scored 5/6  1.17s
FATURA-T32-I110    type=invoice            scored 5/6  1.03s
FATURA-T32-I111    type=invoice            scored 5/6  1.04s
FATURA-T32-I112    type=invoice            scored 5/6  1.10s
FATURA-T32-I113    type=invoice            scored 5/6  1.01s
FATURA-T32-I114    type=invoice            scored 5/6  1.10s
FATURA-T32-I115    type=invoice            scored 5/6  1.13s
FATURA-T32-I116    type=invoice            scored 5/6  1.05s
FATURA-T32-I117    type=invoice            scored 5/6  1.10s
FATURA-T32-I118    type=invoice            scored 5/6  1.09s
FATURA-T32-I119    type=invoice            scored 5/6  1.07s
FATURA-T32-I120    type=invoice            scored 5/6  1.10s
FATURA-T32-I121    type=unknown            scored 0/6  1.14s
FATURA-T32-I122    type=invoice            scored 5/6  1.19s
FATURA-T32-I123    type=invoice            scored 5/6  1.11s
FATURA-T32-I124    type=invoice            scored 5/6  1.10s
FATURA-T32-I125    type=invoice            scored 5/6  1.06s
FATURA-T32-I126    type=invoice            scored 5/6  1.12s
FATURA-T32-I127    type=invoice            scored 5/6  0.96s
FATURA-T32-I128    type=invoice            scored 5/6  1.03s
FATURA-T32-I129    type=invoice            scored 5/6  1.03s
FATURA-T32-I130    type=invoice            scored 5/6  1.04s
FATURA-T32-I131    type=invoice            scored 5/6  1.03s
FATURA-T32-I132    type=invoice            scored 5/6  1.03s
FATURA-T32-I133    type=invoice            scored 5/6  1.06s
FATURA-T32-I134    type=invoice            scored 5/6  1.01s
FATURA-T32-I135    type=invoice            scored 5/6  1.07s
FATURA-T32-I136    type=invoice            scored 5/6  1.11s
FATURA-T32-I137    type=invoice            scored 5/6  1.03s
FATURA-T32-I138    type=invoice            scored 5/6  1.14s
FATURA-T32-I139    type=invoice            scored 5/6  0.95s
FATURA-T32-I140    type=invoice            scored 5/6  1.08s
FATURA-T32-I141    type=invoice            scored 5/6  0.99s
FATURA-T32-I142    type=invoice            scored 5/6  1.07s
FATURA-T32-I143    type=invoice            scored 5/6  1.06s
FATURA-T32-I144    type=invoice            scored 5/6  1.16s
FATURA-T32-I145    type=invoice            scored 5/6  1.01s
FATURA-T32-I146    type=invoice            scored 5/6  1.11s
FATURA-T32-I147    type=invoice            scored 5/6  1.15s
FATURA-T32-I148    type=invoice            scored 5/6  1.03s
FATURA-T32-I149    type=invoice            scored 5/6  1.08s
FATURA-T33-I000    type=invoice            scored 5/6  0.98s
FATURA-T33-I001    type=invoice            scored 5/6  0.97s
FATURA-T33-I002    type=invoice            scored 6/7  1.00s
FATURA-T33-I003    type=invoice            scored 5/6  1.03s
FATURA-T33-I004    type=invoice            scored 5/6  1.10s
FATURA-T33-I005    type=invoice            scored 6/7  0.96s
FATURA-T33-I006    type=invoice            scored 6/7  0.98s
FATURA-T33-I007    type=invoice            scored 5/6  1.02s
FATURA-T33-I008    type=invoice            scored 5/6  1.04s
FATURA-T33-I009    type=invoice            scored 5/6  1.10s
FATURA-T33-I010    type=invoice            scored 5/6  0.98s
FATURA-T33-I011    type=invoice            scored 6/7  1.01s
FATURA-T33-I012    type=invoice            scored 5/6  0.95s
FATURA-T33-I013    type=invoice            scored 5/6  1.02s
FATURA-T33-I014    type=invoice            scored 5/6  1.06s
FATURA-T33-I015    type=invoice            scored 5/6  0.95s
FATURA-T33-I016    type=invoice            scored 5/6  1.03s
FATURA-T33-I017    type=invoice            scored 5/6  1.03s
FATURA-T33-I018    type=invoice            scored 5/6  1.07s
FATURA-T33-I019    type=invoice            scored 5/6  0.99s
FATURA-T33-I020    type=invoice            scored 5/6  0.96s
FATURA-T33-I021    type=invoice            scored 6/7  1.04s
FATURA-T33-I022    type=invoice            scored 5/6  1.01s
FATURA-T33-I023    type=invoice            scored 5/6  1.03s
FATURA-T33-I024    type=invoice            scored 5/6  1.02s
FATURA-T33-I025    type=invoice            scored 6/7  0.98s
FATURA-T33-I026    type=invoice            scored 5/6  0.99s
FATURA-T33-I027    type=invoice            scored 5/6  1.04s
FATURA-T33-I028    type=invoice            scored 5/6  1.02s
FATURA-T33-I029    type=invoice            scored 5/6  1.00s
FATURA-T33-I030    type=invoice            scored 5/6  1.08s
FATURA-T33-I031    type=invoice            scored 5/6  1.00s
FATURA-T33-I032    type=invoice            scored 5/6  1.01s
FATURA-T33-I033    type=invoice            scored 5/6  1.06s
FATURA-T33-I034    type=invoice            scored 5/6  0.95s
FATURA-T33-I035    type=invoice            scored 5/6  0.99s
FATURA-T33-I036    type=invoice            scored 5/6  0.95s
FATURA-T33-I037    type=invoice            scored 5/6  1.04s
FATURA-T33-I038    type=invoice            scored 5/6  1.05s
FATURA-T33-I039    type=invoice            scored 5/6  0.98s
FATURA-T33-I040    type=invoice            scored 5/6  0.97s
FATURA-T33-I041    type=invoice            scored 4/6  1.02s
FATURA-T33-I042    type=invoice            scored 5/6  1.02s
FATURA-T33-I043    type=invoice            scored 5/6  1.05s
FATURA-T33-I044    type=invoice            scored 5/6  1.03s
FATURA-T33-I045    type=invoice            scored 5/6  0.97s
FATURA-T33-I046    type=invoice            scored 5/6  1.06s
FATURA-T33-I047    type=invoice            scored 5/6  1.04s
FATURA-T33-I048    type=invoice            scored 5/6  1.07s
FATURA-T33-I049    type=invoice            scored 5/6  0.96s
FATURA-T33-I050    type=invoice            scored 5/6  1.05s
FATURA-T33-I051    type=invoice            scored 6/7  1.08s
FATURA-T33-I052    type=invoice            scored 5/6  1.07s
FATURA-T33-I053    type=invoice            scored 5/6  1.16s
FATURA-T33-I054    type=invoice            scored 5/6  0.98s
FATURA-T33-I055    type=invoice            scored 5/6  1.00s
FATURA-T33-I056    type=invoice            scored 5/6  1.01s
FATURA-T33-I057    type=invoice            scored 5/6  1.03s
FATURA-T33-I058    type=invoice            scored 5/6  1.12s
FATURA-T33-I059    type=invoice            scored 5/6  1.04s
FATURA-T33-I060    type=invoice            scored 5/6  1.05s
FATURA-T33-I061    type=invoice            scored 5/6  1.05s
FATURA-T33-I062    type=invoice            scored 6/7  0.98s
FATURA-T33-I063    type=invoice            scored 5/6  1.01s
FATURA-T33-I064    type=invoice            scored 5/6  1.02s
FATURA-T33-I065    type=invoice            scored 6/7  0.97s
FATURA-T33-I066    type=invoice            scored 6/7  1.07s
FATURA-T33-I067    type=invoice            scored 5/6  1.02s
FATURA-T33-I068    type=invoice            scored 5/6  1.06s
FATURA-T33-I069    type=invoice            scored 5/6  1.05s
FATURA-T33-I070    type=invoice            scored 5/6  0.98s
FATURA-T33-I071    type=invoice            scored 5/6  1.06s
FATURA-T33-I072    type=invoice            scored 5/6  0.99s
FATURA-T33-I073    type=invoice            scored 6/7  1.01s
FATURA-T33-I074    type=invoice            scored 5/6  1.09s
FATURA-T33-I075    type=invoice            scored 5/6  0.98s
FATURA-T33-I076    type=invoice            scored 5/6  1.00s
FATURA-T33-I077    type=invoice            scored 5/6  1.03s
FATURA-T33-I078    type=invoice            scored 5/6  1.06s
FATURA-T33-I079    type=invoice            scored 5/6  1.00s
FATURA-T33-I080    type=invoice            scored 5/6  1.03s
FATURA-T33-I081    type=invoice            scored 5/6  1.08s
FATURA-T33-I082    type=invoice            scored 6/7  1.00s
FATURA-T33-I083    type=invoice            scored 6/7  0.98s
FATURA-T33-I084    type=invoice            scored 5/6  0.95s
FATURA-T33-I085    type=invoice            scored 5/6  1.03s
FATURA-T33-I086    type=invoice            scored 5/6  1.12s
FATURA-T33-I087    type=invoice            scored 5/6  1.01s
FATURA-T33-I088    type=invoice            scored 5/6  0.98s
FATURA-T33-I089    type=invoice            scored 5/6  0.97s
FATURA-T33-I090    type=invoice            scored 6/7  1.01s
FATURA-T33-I091    type=invoice            scored 5/6  1.00s
FATURA-T33-I092    type=invoice            scored 5/6  1.07s
FATURA-T33-I093    type=invoice            scored 5/6  1.04s
FATURA-T33-I094    type=invoice            scored 5/6  1.10s
FATURA-T33-I095    type=invoice            scored 5/6  1.03s
FATURA-T33-I096    type=invoice            scored 5/6  1.05s
FATURA-T33-I097    type=invoice            scored 5/6  1.05s
FATURA-T33-I098    type=invoice            scored 5/6  1.00s
FATURA-T33-I099    type=invoice            scored 5/6  1.03s
FATURA-T33-I100    type=invoice            scored 6/7  1.03s
FATURA-T33-I101    type=invoice            scored 5/6  0.96s
FATURA-T33-I102    type=invoice            scored 5/6  1.05s
FATURA-T33-I103    type=invoice            scored 6/7  1.04s
FATURA-T33-I104    type=invoice            scored 6/7  1.06s
FATURA-T33-I105    type=invoice            scored 6/7  0.98s
FATURA-T33-I106    type=invoice            scored 5/6  1.03s
FATURA-T33-I107    type=invoice            scored 5/6  1.01s
FATURA-T33-I108    type=invoice            scored 5/6  1.01s
FATURA-T33-I109    type=invoice            scored 5/6  1.09s
FATURA-T33-I110    type=invoice            scored 5/6  1.01s
FATURA-T33-I111    type=invoice            scored 5/6  1.07s
FATURA-T33-I112    type=invoice            scored 5/6  1.04s
FATURA-T33-I113    type=invoice            scored 5/6  1.06s
FATURA-T33-I114    type=invoice            scored 5/6  1.00s
FATURA-T33-I115    type=invoice            scored 5/6  1.03s
FATURA-T33-I116    type=invoice            scored 5/6  1.07s
FATURA-T33-I117    type=invoice            scored 5/6  1.03s
FATURA-T33-I118    type=invoice            scored 5/6  1.04s
FATURA-T33-I119    type=invoice            scored 5/6  1.02s
FATURA-T33-I120    type=invoice            scored 5/6  1.04s
FATURA-T33-I121    type=invoice            scored 5/6  1.04s
FATURA-T33-I122    type=invoice            scored 5/6  0.98s
FATURA-T33-I123    type=invoice            scored 5/6  0.95s
FATURA-T33-I124    type=invoice            scored 5/6  1.05s
FATURA-T33-I125    type=invoice            scored 5/6  1.05s
FATURA-T33-I126    type=invoice            scored 5/6  1.13s
FATURA-T33-I127    type=invoice            scored 5/6  1.02s
FATURA-T33-I128    type=invoice            scored 5/6  1.03s
FATURA-T33-I129    type=invoice            scored 5/6  0.95s
FATURA-T33-I130    type=invoice            scored 6/7  1.05s
FATURA-T33-I131    type=invoice            scored 5/6  1.10s
FATURA-T33-I132    type=invoice            scored 5/6  0.98s
FATURA-T33-I133    type=invoice            scored 5/6  0.97s
FATURA-T33-I134    type=invoice            scored 5/6  1.04s
FATURA-T33-I135    type=invoice            scored 5/6  0.96s
FATURA-T33-I136    type=invoice            scored 6/7  1.03s
FATURA-T33-I137    type=invoice            scored 5/6  0.96s
FATURA-T33-I138    type=invoice            scored 5/6  1.00s
FATURA-T33-I139    type=invoice            scored 5/6  0.99s
FATURA-T33-I140    type=invoice            scored 5/6  1.07s
FATURA-T33-I141    type=invoice            scored 6/7  1.02s
FATURA-T33-I142    type=invoice            scored 6/7  1.04s
FATURA-T33-I143    type=invoice            scored 5/6  1.04s
FATURA-T33-I144    type=invoice            scored 6/7  1.07s
FATURA-T33-I145    type=invoice            scored 6/7  1.02s
FATURA-T33-I146    type=invoice            scored 5/6  0.97s
FATURA-T33-I147    type=invoice            scored 5/6  0.98s
FATURA-T33-I148    type=invoice            scored 5/6  1.04s
FATURA-T33-I149    type=invoice            scored 5/6  1.13s
FATURA-T34-I000    type=invoice            scored 3/3  0.98s
FATURA-T34-I001    type=invoice            scored 3/3  1.11s
FATURA-T34-I002    type=invoice            scored 3/3  1.07s
FATURA-T34-I003    type=invoice            scored 3/3  1.02s
FATURA-T34-I004    type=invoice            scored 3/3  1.06s
FATURA-T34-I005    type=invoice            scored 3/3  1.00s
FATURA-T34-I006    type=invoice            scored 3/3  1.02s
FATURA-T34-I007    type=invoice            scored 3/3  1.05s
FATURA-T34-I008    type=invoice            scored 3/3  1.03s
FATURA-T34-I009    type=invoice            scored 3/3  1.08s
FATURA-T34-I010    type=invoice            scored 3/3  1.15s
FATURA-T34-I011    type=invoice            scored 3/3  1.14s
FATURA-T34-I012    type=invoice            scored 3/3  1.01s
FATURA-T34-I013    type=invoice            scored 3/3  1.05s
FATURA-T34-I014    type=invoice            scored 3/3  0.97s
FATURA-T34-I015    type=invoice            scored 3/3  1.00s
FATURA-T34-I016    type=invoice            scored 3/3  1.15s
FATURA-T34-I017    type=invoice            scored 3/3  1.12s
FATURA-T34-I018    type=invoice            scored 3/3  1.10s
FATURA-T34-I019    type=invoice            scored 3/3  1.11s
FATURA-T34-I020    type=invoice            scored 3/3  0.99s
FATURA-T34-I021    type=invoice            scored 3/3  1.04s
FATURA-T34-I022    type=invoice            scored 3/3  1.06s
FATURA-T34-I023    type=invoice            scored 3/3  1.11s
FATURA-T34-I024    type=invoice            scored 3/3  1.02s
FATURA-T34-I025    type=invoice            scored 3/3  1.05s
FATURA-T34-I026    type=invoice            scored 3/3  1.05s
FATURA-T34-I027    type=invoice            scored 3/3  1.05s
FATURA-T34-I028    type=invoice            scored 3/3  1.05s
FATURA-T34-I029    type=invoice            scored 3/3  1.11s
FATURA-T34-I030    type=invoice            scored 3/3  1.11s
FATURA-T34-I031    type=invoice            scored 3/3  1.04s
FATURA-T34-I032    type=invoice            scored 3/3  1.07s
FATURA-T34-I033    type=invoice            scored 3/3  1.08s
FATURA-T34-I034    type=invoice            scored 3/3  1.01s
FATURA-T34-I035    type=invoice            scored 3/3  1.18s
FATURA-T34-I036    type=invoice            scored 3/3  0.99s
FATURA-T34-I037    type=invoice            scored 3/3  1.18s
FATURA-T34-I038    type=invoice            scored 3/3  0.99s
FATURA-T34-I039    type=invoice            scored 3/3  1.02s
FATURA-T34-I040    type=invoice            scored 3/3  0.99s
FATURA-T34-I041    type=invoice            scored 3/3  1.05s
FATURA-T34-I042    type=invoice            scored 3/3  1.12s
FATURA-T34-I043    type=invoice            scored 3/3  1.03s
FATURA-T34-I044    type=invoice            scored 3/3  1.03s
FATURA-T34-I045    type=invoice            scored 3/3  1.03s
FATURA-T34-I046    type=invoice            scored 3/3  1.04s
FATURA-T34-I047    type=invoice            scored 3/3  1.07s
FATURA-T34-I048    type=invoice            scored 3/3  1.09s
FATURA-T34-I049    type=invoice            scored 3/3  1.00s
FATURA-T34-I050    type=invoice            scored 3/3  1.03s
FATURA-T34-I051    type=invoice            scored 3/3  1.09s
FATURA-T34-I052    type=invoice            scored 3/3  1.00s
FATURA-T34-I053    type=invoice            scored 3/3  1.09s
FATURA-T34-I054    type=invoice            scored 3/3  1.02s
FATURA-T34-I055    type=invoice            scored 3/3  0.98s
FATURA-T34-I056    type=invoice            scored 3/3  1.05s
FATURA-T34-I057    type=invoice            scored 3/3  1.09s
FATURA-T34-I058    type=invoice            scored 3/3  1.01s
FATURA-T34-I059    type=invoice            scored 3/3  1.10s
FATURA-T34-I060    type=invoice            scored 3/3  1.18s
FATURA-T34-I061    type=invoice            scored 3/3  1.03s
FATURA-T34-I062    type=invoice            scored 3/3  1.05s
FATURA-T34-I063    type=invoice            scored 3/3  1.05s
FATURA-T34-I064    type=invoice            scored 3/3  1.02s
FATURA-T34-I065    type=invoice            scored 3/3  1.00s
FATURA-T34-I066    type=invoice            scored 3/3  1.07s
FATURA-T34-I067    type=invoice            scored 3/3  1.05s
FATURA-T34-I068    type=invoice            scored 3/3  1.01s
FATURA-T34-I069    type=invoice            scored 3/3  1.03s
FATURA-T34-I070    type=invoice            scored 3/3  1.05s
FATURA-T34-I071    type=invoice            scored 3/3  1.08s
FATURA-T34-I072    type=invoice            scored 3/3  0.97s
FATURA-T34-I073    type=invoice            scored 3/3  1.07s
FATURA-T34-I074    type=invoice            scored 3/3  1.11s
FATURA-T34-I075    type=invoice            scored 3/3  1.15s
FATURA-T34-I076    type=invoice            scored 3/3  0.99s
FATURA-T34-I077    type=invoice            scored 3/3  1.15s
FATURA-T34-I078    type=invoice            scored 3/3  1.03s
FATURA-T34-I079    type=invoice            scored 3/3  1.01s
FATURA-T34-I080    type=invoice            scored 3/3  1.01s
FATURA-T34-I081    type=invoice            scored 3/3  1.02s
FATURA-T34-I082    type=invoice            scored 3/3  1.07s
FATURA-T34-I083    type=invoice            scored 3/3  0.98s
FATURA-T34-I084    type=invoice            scored 3/3  0.97s
FATURA-T34-I085    type=invoice            scored 3/3  1.01s
FATURA-T34-I086    type=invoice            scored 3/3  1.01s
FATURA-T34-I087    type=invoice            scored 3/3  1.04s
FATURA-T34-I088    type=invoice            scored 3/3  1.18s
FATURA-T34-I089    type=invoice            scored 3/3  1.03s
FATURA-T34-I090    type=invoice            scored 3/3  0.99s
FATURA-T34-I091    type=invoice            scored 3/3  1.14s
FATURA-T34-I092    type=invoice            scored 3/3  1.06s
FATURA-T34-I093    type=invoice            scored 3/3  1.07s
FATURA-T34-I094    type=invoice            scored 3/3  1.12s
FATURA-T34-I095    type=invoice            scored 3/3  1.11s
FATURA-T34-I096    type=invoice            scored 3/3  1.02s
FATURA-T34-I097    type=invoice            scored 3/3  1.04s
FATURA-T34-I098    type=invoice            scored 3/3  1.05s
FATURA-T34-I099    type=invoice            scored 3/3  1.04s
FATURA-T34-I100    type=invoice            scored 3/3  1.13s
FATURA-T34-I101    type=invoice            scored 3/3  1.03s
FATURA-T34-I102    type=invoice            scored 3/3  1.05s
FATURA-T34-I103    type=invoice            scored 3/3  1.04s
FATURA-T34-I104    type=invoice            scored 3/3  0.97s
FATURA-T34-I105    type=invoice            scored 3/3  1.04s
FATURA-T34-I106    type=invoice            scored 3/3  1.07s
FATURA-T34-I107    type=invoice            scored 3/3  1.08s
FATURA-T34-I108    type=invoice            scored 3/3  1.04s
FATURA-T34-I109    type=invoice            scored 3/3  1.04s
FATURA-T34-I110    type=invoice            scored 3/3  1.07s
FATURA-T34-I111    type=invoice            scored 3/3  1.11s
FATURA-T34-I112    type=invoice            scored 3/3  0.98s
FATURA-T34-I113    type=invoice            scored 3/3  1.07s
FATURA-T34-I114    type=invoice            scored 3/3  1.03s
FATURA-T34-I115    type=invoice            scored 3/3  1.01s
FATURA-T34-I116    type=invoice            scored 3/3  1.05s
FATURA-T34-I117    type=invoice            scored 3/3  1.05s
FATURA-T34-I118    type=invoice            scored 3/3  1.03s
FATURA-T34-I119    type=invoice            scored 3/3  0.99s
FATURA-T34-I120    type=invoice            scored 3/3  1.12s
FATURA-T34-I121    type=invoice            scored 3/3  1.05s
FATURA-T34-I122    type=invoice            scored 3/3  1.05s
FATURA-T34-I123    type=invoice            scored 3/3  1.06s
FATURA-T34-I124    type=invoice            scored 3/3  1.03s
FATURA-T34-I125    type=invoice            scored 3/3  1.01s
FATURA-T34-I126    type=invoice            scored 3/3  1.10s
FATURA-T34-I127    type=invoice            scored 3/3  1.07s
FATURA-T34-I128    type=invoice            scored 3/3  1.08s
FATURA-T34-I129    type=invoice            scored 3/3  1.06s
FATURA-T34-I130    type=invoice            scored 3/3  1.11s
FATURA-T34-I131    type=invoice            scored 3/3  1.03s
FATURA-T34-I132    type=invoice            scored 3/3  1.06s
FATURA-T34-I133    type=invoice            scored 3/3  1.07s
FATURA-T34-I134    type=invoice            scored 3/3  1.00s
FATURA-T34-I135    type=invoice            scored 3/3  1.01s
FATURA-T34-I136    type=invoice            scored 3/3  1.03s
FATURA-T34-I137    type=invoice            scored 3/3  1.07s
FATURA-T34-I138    type=invoice            scored 3/3  1.08s
FATURA-T34-I139    type=invoice            scored 3/3  1.04s
FATURA-T34-I140    type=invoice            scored 3/3  1.13s
FATURA-T34-I141    type=invoice            scored 3/3  1.14s
FATURA-T34-I142    type=invoice            scored 3/3  1.04s
FATURA-T34-I143    type=invoice            scored 3/3  1.11s
FATURA-T34-I144    type=invoice            scored 3/3  1.05s
FATURA-T34-I145    type=invoice            scored 3/3  1.10s
FATURA-T34-I146    type=invoice            scored 3/3  1.12s
FATURA-T34-I147    type=invoice            scored 3/3  1.01s
FATURA-T34-I148    type=invoice            scored 3/3  1.03s
FATURA-T34-I149    type=invoice            scored 3/3  1.07s
FATURA-T35-I000    type=invoice            scored 3/5  1.22s
FATURA-T35-I001    type=invoice            scored 3/4  1.18s
FATURA-T35-I002    type=invoice            scored 3/5  1.21s
FATURA-T35-I003    type=invoice            scored 3/4  1.22s
FATURA-T35-I004    type=invoice            scored 3/5  1.17s
FATURA-T35-I005    type=invoice            scored 3/5  1.21s
FATURA-T35-I006    type=invoice            scored 3/5  1.13s
FATURA-T35-I007    type=invoice            scored 3/4  1.18s
FATURA-T35-I008    type=invoice            scored 3/4  1.26s
FATURA-T35-I009    type=invoice            scored 3/5  1.23s
FATURA-T35-I010    type=invoice            scored 3/5  1.18s
FATURA-T35-I011    type=invoice            scored 3/5  1.15s
FATURA-T35-I012    type=invoice            scored 3/4  1.15s
FATURA-T35-I013    type=invoice            scored 3/5  1.20s
FATURA-T35-I014    type=invoice            scored 3/4  1.10s
FATURA-T35-I015    type=invoice            scored 3/5  1.10s
FATURA-T35-I016    type=invoice            scored 3/5  1.09s
FATURA-T35-I017    type=invoice            scored 3/4  1.10s
FATURA-T35-I018    type=invoice            scored 3/4  1.22s
FATURA-T35-I019    type=invoice            scored 3/5  1.14s
FATURA-T35-I020    type=invoice            scored 3/5  1.08s
FATURA-T35-I021    type=invoice            scored 3/4  1.17s
FATURA-T35-I022    type=invoice            scored 3/5  1.25s
FATURA-T35-I023    type=invoice            scored 3/4  1.14s
FATURA-T35-I024    type=invoice            scored 3/4  1.10s
FATURA-T35-I025    type=invoice            scored 3/4  1.17s
FATURA-T35-I026    type=invoice            scored 3/5  1.15s
FATURA-T35-I027    type=invoice            scored 3/4  1.16s
FATURA-T35-I028    type=invoice            scored 3/4  1.16s
FATURA-T35-I029    type=invoice            scored 3/5  1.12s
FATURA-T35-I030    type=invoice            scored 3/4  1.15s
FATURA-T35-I031    type=invoice            scored 3/5  1.09s
FATURA-T35-I032    type=invoice            scored 3/5  1.17s
FATURA-T35-I033    type=invoice            scored 3/5  1.10s
FATURA-T35-I034    type=invoice            scored 3/5  1.17s
FATURA-T35-I035    type=invoice            scored 3/5  1.25s
FATURA-T35-I036    type=invoice            scored 3/5  1.24s
FATURA-T35-I037    type=invoice            scored 3/4  1.10s
FATURA-T35-I038    type=invoice            scored 3/5  1.24s
FATURA-T35-I039    type=invoice            scored 3/4  1.26s
FATURA-T35-I040    type=invoice            scored 3/4  1.11s
FATURA-T35-I041    type=invoice            scored 3/5  1.18s
FATURA-T35-I042    type=invoice            scored 3/5  1.09s
FATURA-T35-I043    type=invoice            scored 3/4  1.13s
FATURA-T35-I044    type=invoice            scored 3/5  1.14s
FATURA-T35-I045    type=invoice            scored 3/4  1.23s
FATURA-T35-I046    type=invoice            scored 3/5  1.24s
FATURA-T35-I047    type=invoice            scored 3/5  1.09s
FATURA-T35-I048    type=invoice            scored 3/5  1.17s
FATURA-T35-I049    type=invoice            scored 3/5  1.20s
FATURA-T35-I050    type=invoice            scored 3/5  1.15s
FATURA-T35-I051    type=invoice            scored 3/4  1.20s
FATURA-T35-I052    type=invoice            scored 3/4  1.17s
FATURA-T35-I053    type=invoice            scored 3/4  1.17s
FATURA-T35-I054    type=invoice            scored 3/5  1.27s
FATURA-T35-I055    type=invoice            scored 3/5  1.11s
FATURA-T35-I056    type=invoice            scored 3/5  1.10s
FATURA-T35-I057    type=invoice            scored 3/5  1.14s
FATURA-T35-I058    type=invoice            scored 3/5  1.18s
FATURA-T35-I059    type=invoice            scored 3/5  1.10s
FATURA-T35-I060    type=invoice            scored 3/5  1.21s
FATURA-T35-I061    type=invoice            scored 3/5  1.23s
FATURA-T35-I062    type=invoice            scored 3/4  1.21s
FATURA-T35-I063    type=invoice            scored 3/5  1.19s
FATURA-T35-I064    type=invoice            scored 3/5  1.15s
FATURA-T35-I065    type=invoice            scored 3/4  1.14s
FATURA-T35-I066    type=invoice            scored 3/5  1.08s
FATURA-T35-I067    type=invoice            scored 3/5  1.14s
FATURA-T35-I068    type=invoice            scored 3/4  1.17s
FATURA-T35-I069    type=invoice            scored 3/4  1.16s
FATURA-T35-I070    type=invoice            scored 3/4  1.23s
FATURA-T35-I071    type=invoice            scored 3/4  1.13s
FATURA-T35-I072    type=invoice            scored 3/5  1.14s
FATURA-T35-I073    type=invoice            scored 3/5  1.16s
FATURA-T35-I074    type=invoice            scored 3/4  1.03s
FATURA-T35-I075    type=invoice            scored 3/5  1.14s
FATURA-T35-I076    type=invoice            scored 3/4  1.15s
FATURA-T35-I077    type=invoice            scored 3/5  1.22s
FATURA-T35-I078    type=invoice            scored 3/5  1.24s
FATURA-T35-I079    type=invoice            scored 3/5  1.17s
FATURA-T35-I080    type=invoice            scored 3/4  1.22s
FATURA-T35-I081    type=invoice            scored 5/5  1.16s
FATURA-T35-I082    type=invoice            scored 3/4  1.23s
FATURA-T35-I083    type=invoice            scored 3/5  1.24s
FATURA-T35-I084    type=invoice            scored 3/5  1.28s
FATURA-T35-I085    type=invoice            scored 3/5  1.11s
FATURA-T35-I086    type=invoice            scored 3/5  1.11s
FATURA-T35-I087    type=invoice            scored 3/5  1.13s
FATURA-T35-I088    type=invoice            scored 3/5  1.11s
FATURA-T35-I089    type=invoice            scored 3/5  1.18s
FATURA-T35-I090    type=invoice            scored 3/4  1.14s
FATURA-T35-I091    type=invoice            scored 3/5  1.05s
FATURA-T35-I092    type=invoice            scored 3/5  1.11s
FATURA-T35-I093    type=invoice            scored 3/4  1.09s
FATURA-T35-I094    type=invoice            scored 3/5  1.22s
FATURA-T35-I095    type=invoice            scored 3/5  1.08s
FATURA-T35-I096    type=invoice            scored 3/5  1.28s
FATURA-T35-I097    type=invoice            scored 3/5  1.09s
FATURA-T35-I098    type=invoice            scored 3/5  1.21s
FATURA-T35-I099    type=invoice            scored 3/5  1.13s
FATURA-T35-I100    type=invoice            scored 3/5  1.06s
FATURA-T35-I101    type=invoice            scored 3/4  1.09s
FATURA-T35-I102    type=invoice            scored 3/5  1.14s
FATURA-T35-I103    type=invoice            scored 3/5  1.20s
FATURA-T35-I104    type=invoice            scored 3/5  1.17s
FATURA-T35-I105    type=invoice            scored 3/5  1.13s
FATURA-T35-I106    type=invoice            scored 3/5  1.14s
FATURA-T35-I107    type=invoice            scored 3/5  1.28s
FATURA-T35-I108    type=invoice            scored 3/4  1.21s
FATURA-T35-I109    type=invoice            scored 3/5  1.03s
FATURA-T35-I110    type=invoice            scored 3/5  1.19s
FATURA-T35-I111    type=invoice            scored 3/4  1.15s
FATURA-T35-I112    type=invoice            scored 3/4  1.21s
FATURA-T35-I113    type=invoice            scored 3/5  1.16s
FATURA-T35-I114    type=invoice            scored 3/4  1.22s
FATURA-T35-I115    type=invoice            scored 3/5  1.08s
FATURA-T35-I116    type=invoice            scored 3/5  1.17s
FATURA-T35-I117    type=invoice            scored 3/5  1.11s
FATURA-T35-I118    type=invoice            scored 3/4  1.15s
FATURA-T35-I119    type=invoice            scored 3/4  1.18s
FATURA-T35-I120    type=invoice            scored 3/5  1.16s
FATURA-T35-I121    type=invoice            scored 3/5  1.26s
FATURA-T35-I122    type=invoice            scored 3/5  1.05s
FATURA-T35-I123    type=invoice            scored 3/5  1.11s
FATURA-T35-I124    type=invoice            scored 3/4  1.22s
FATURA-T35-I125    type=invoice            scored 3/4  1.24s
FATURA-T35-I126    type=invoice            scored 3/4  1.06s
FATURA-T35-I127    type=invoice            scored 3/4  1.15s
FATURA-T35-I128    type=invoice            scored 3/5  1.14s
FATURA-T35-I129    type=invoice            scored 3/5  1.29s
FATURA-T35-I130    type=invoice            scored 3/5  1.20s
FATURA-T35-I131    type=invoice            scored 3/4  1.12s
FATURA-T35-I132    type=invoice            scored 3/4  1.11s
FATURA-T35-I133    type=invoice            scored 3/4  1.23s
FATURA-T35-I134    type=invoice            scored 3/5  1.07s
FATURA-T35-I135    type=invoice            scored 3/4  1.17s
FATURA-T35-I136    type=invoice            scored 3/4  1.26s
FATURA-T35-I137    type=invoice            scored 3/5  1.26s
FATURA-T35-I138    type=invoice            scored 3/5  1.16s
FATURA-T35-I139    type=invoice            scored 3/5  1.20s
FATURA-T35-I140    type=invoice            scored 3/5  1.26s
FATURA-T35-I141    type=invoice            scored 3/4  1.09s
FATURA-T35-I142    type=invoice            scored 3/5  1.18s
FATURA-T35-I143    type=invoice            scored 3/4  1.04s
FATURA-T35-I144    type=invoice            scored 3/5  1.21s
FATURA-T35-I145    type=invoice            scored 3/5  1.24s
FATURA-T35-I146    type=invoice            scored 3/5  1.19s
FATURA-T35-I147    type=invoice            scored 3/5  1.14s
FATURA-T35-I148    type=invoice            scored 3/5  1.27s
FATURA-T35-I149    type=invoice            scored 3/5  1.06s
FATURA-T36-I000    type=invoice            scored 5/5  1.26s
FATURA-T36-I001    type=invoice            scored 5/5  1.10s
FATURA-T36-I002    type=invoice            scored 5/5  1.09s
FATURA-T36-I003    type=invoice            scored 5/5  1.05s
FATURA-T36-I004    type=invoice            scored 4/4  0.98s
FATURA-T36-I005    type=invoice            scored 5/5  1.20s
FATURA-T36-I006    type=invoice            scored 5/5  1.04s
FATURA-T36-I007    type=invoice            scored 4/4  1.13s
FATURA-T36-I008    type=invoice            scored 5/5  1.11s
FATURA-T36-I009    type=invoice            scored 5/5  1.07s
FATURA-T36-I010    type=invoice            scored 5/5  1.07s
FATURA-T36-I011    type=invoice            scored 4/4  1.04s
FATURA-T36-I012    type=invoice            scored 5/5  1.14s
FATURA-T36-I013    type=invoice            scored 4/4  1.02s
FATURA-T36-I014    type=invoice            scored 5/5  1.07s
FATURA-T36-I015    type=invoice            scored 5/5  1.08s
FATURA-T36-I016    type=invoice            scored 5/5  1.19s
FATURA-T36-I017    type=invoice            scored 5/5  1.21s
FATURA-T36-I018    type=invoice            scored 5/5  1.14s
FATURA-T36-I019    type=invoice            scored 5/5  1.04s
FATURA-T36-I020    type=invoice            scored 5/5  1.08s
FATURA-T36-I021    type=invoice            scored 5/5  1.06s
FATURA-T36-I022    type=invoice            scored 5/5  1.09s
FATURA-T36-I023    type=invoice            scored 5/5  1.09s
FATURA-T36-I024    type=invoice            scored 5/5  1.10s
FATURA-T36-I025    type=invoice            scored 4/4  1.04s
FATURA-T36-I026    type=invoice            scored 5/5  1.14s
FATURA-T36-I027    type=invoice            scored 4/4  1.09s
FATURA-T36-I028    type=invoice            scored 4/4  1.06s
FATURA-T36-I029    type=invoice            scored 4/4  1.08s
FATURA-T36-I030    type=invoice            scored 5/5  1.07s
FATURA-T36-I031    type=invoice            scored 5/5  1.16s
FATURA-T36-I032    type=invoice            scored 5/5  1.20s
FATURA-T36-I033    type=invoice            scored 5/5  1.12s
FATURA-T36-I034    type=invoice            scored 4/4  1.12s
FATURA-T36-I035    type=invoice            scored 5/5  1.00s
FATURA-T36-I036    type=invoice            scored 5/5  1.07s
FATURA-T36-I037    type=invoice            scored 4/4  1.08s
FATURA-T36-I038    type=invoice            scored 4/4  1.12s
FATURA-T36-I039    type=invoice            scored 4/4  1.12s
FATURA-T36-I040    type=invoice            scored 5/5  1.09s
FATURA-T36-I041    type=invoice            scored 5/5  1.05s
FATURA-T36-I042    type=invoice            scored 4/4  1.10s
FATURA-T36-I043    type=invoice            scored 5/5  1.08s
FATURA-T36-I044    type=invoice            scored 5/5  1.11s
FATURA-T36-I045    type=invoice            scored 5/5  1.28s
FATURA-T36-I046    type=invoice            scored 5/5  1.12s
FATURA-T36-I047    type=invoice            scored 5/5  1.14s
FATURA-T36-I048    type=invoice            scored 4/4  1.10s
FATURA-T36-I049    type=invoice            scored 4/4  1.23s
FATURA-T36-I050    type=invoice            scored 5/5  1.04s
FATURA-T36-I051    type=invoice            scored 4/4  1.08s
FATURA-T36-I052    type=invoice            scored 5/5  1.16s
FATURA-T36-I053    type=invoice            scored 5/5  1.12s
FATURA-T36-I054    type=invoice            scored 5/5  0.98s
FATURA-T36-I055    type=invoice            scored 5/5  1.09s
FATURA-T36-I056    type=invoice            scored 5/5  1.19s
FATURA-T36-I057    type=invoice            scored 4/4  1.14s
FATURA-T36-I058    type=invoice            scored 4/4  1.09s
FATURA-T36-I059    type=invoice            scored 4/4  1.13s
FATURA-T36-I060    type=invoice            scored 5/5  1.08s
FATURA-T36-I061    type=invoice            scored 5/5  1.07s
FATURA-T36-I062    type=invoice            scored 5/5  1.08s
FATURA-T36-I063    type=invoice            scored 4/4  1.16s
FATURA-T36-I064    type=invoice            scored 4/4  1.06s
FATURA-T36-I065    type=invoice            scored 4/4  1.05s
FATURA-T36-I066    type=invoice            scored 5/5  1.00s
FATURA-T36-I067    type=invoice            scored 4/4  1.08s
FATURA-T36-I068    type=invoice            scored 5/5  1.16s
FATURA-T36-I069    type=invoice            scored 5/5  1.14s
FATURA-T36-I070    type=invoice            scored 5/5  1.20s
FATURA-T36-I071    type=invoice            scored 4/4  1.15s
FATURA-T36-I072    type=invoice            scored 5/5  1.03s
FATURA-T36-I073    type=invoice            scored 5/5  1.07s
FATURA-T36-I074    type=invoice            scored 4/4  1.12s
FATURA-T36-I075    type=invoice            scored 5/5  1.11s
FATURA-T36-I076    type=invoice            scored 5/5  1.14s
FATURA-T36-I077    type=invoice            scored 5/5  1.15s
FATURA-T36-I078    type=invoice            scored 4/4  1.09s
FATURA-T36-I079    type=invoice            scored 5/5  1.08s
FATURA-T36-I080    type=invoice            scored 5/5  1.04s
FATURA-T36-I081    type=invoice            scored 5/5  1.19s
FATURA-T36-I082    type=invoice            scored 5/5  1.09s
FATURA-T36-I083    type=invoice            scored 5/5  1.05s
FATURA-T36-I084    type=invoice            scored 4/4  1.09s
FATURA-T36-I085    type=invoice            scored 5/5  1.07s
FATURA-T36-I086    type=invoice            scored 5/5  1.19s
FATURA-T36-I087    type=invoice            scored 5/5  1.10s
FATURA-T36-I088    type=invoice            scored 5/5  1.14s
FATURA-T36-I089    type=invoice            scored 5/5  1.12s
FATURA-T36-I090    type=invoice            scored 4/4  1.02s
FATURA-T36-I091    type=invoice            scored 4/5  1.04s
FATURA-T36-I092    type=invoice            scored 5/5  1.13s
FATURA-T36-I093    type=invoice            scored 4/4  1.11s
FATURA-T36-I094    type=invoice            scored 4/4  1.05s
FATURA-T36-I095    type=invoice            scored 4/4  1.08s
FATURA-T36-I096    type=invoice            scored 5/5  1.05s
FATURA-T36-I097    type=invoice            scored 5/5  1.19s
FATURA-T36-I098    type=invoice            scored 4/4  0.98s
FATURA-T36-I099    type=invoice            scored 5/5  1.07s
FATURA-T36-I100    type=invoice            scored 4/4  1.15s
FATURA-T36-I101    type=invoice            scored 4/4  1.06s
FATURA-T36-I102    type=invoice            scored 5/5  1.07s
FATURA-T36-I103    type=invoice            scored 5/5  1.06s
FATURA-T36-I104    type=invoice            scored 4/4  1.15s
FATURA-T36-I105    type=invoice            scored 5/5  1.06s
FATURA-T36-I106    type=invoice            scored 4/5  1.07s
FATURA-T36-I107    type=invoice            scored 4/4  1.07s
FATURA-T36-I108    type=invoice            scored 5/5  1.03s
FATURA-T36-I109    type=invoice            scored 5/5  1.08s
FATURA-T36-I110    type=invoice            scored 4/4  1.14s
FATURA-T36-I111    type=invoice            scored 4/5  1.13s
FATURA-T36-I112    type=invoice            scored 5/5  1.04s
FATURA-T36-I113    type=invoice            scored 5/5  1.04s
FATURA-T36-I114    type=invoice            scored 4/4  1.07s
FATURA-T36-I115    type=invoice            scored 5/5  1.06s
FATURA-T36-I116    type=invoice            scored 5/5  1.16s
FATURA-T36-I117    type=invoice            scored 4/4  1.07s
FATURA-T36-I118    type=invoice            scored 5/5  1.07s
FATURA-T36-I119    type=invoice            scored 5/5  1.10s
FATURA-T36-I120    type=invoice            scored 5/5  1.07s
FATURA-T36-I121    type=invoice            scored 4/4  1.16s
FATURA-T36-I122    type=invoice            scored 5/5  1.10s
FATURA-T36-I123    type=invoice            scored 5/5  1.13s
FATURA-T36-I124    type=invoice            scored 5/5  1.06s
FATURA-T36-I125    type=invoice            scored 5/5  1.05s
FATURA-T36-I126    type=invoice            scored 5/5  1.14s
FATURA-T36-I127    type=invoice            scored 4/4  1.07s
FATURA-T36-I128    type=invoice            scored 5/5  1.10s
FATURA-T36-I129    type=invoice            scored 5/5  1.03s
FATURA-T36-I130    type=invoice            scored 5/5  1.04s
FATURA-T36-I131    type=invoice            scored 5/5  1.15s
FATURA-T36-I132    type=invoice            scored 5/5  1.08s
FATURA-T36-I133    type=invoice            scored 4/4  1.10s
FATURA-T36-I134    type=invoice            scored 5/5  1.08s
FATURA-T36-I135    type=invoice            scored 5/5  1.14s
FATURA-T36-I136    type=invoice            scored 5/5  1.20s
FATURA-T36-I137    type=invoice            scored 5/5  1.18s
FATURA-T36-I138    type=invoice            scored 4/4  1.14s
FATURA-T36-I139    type=invoice            scored 5/5  1.07s
FATURA-T36-I140    type=invoice            scored 5/5  1.15s
FATURA-T36-I141    type=invoice            scored 5/5  1.04s
FATURA-T36-I142    type=invoice            scored 5/5  1.12s
FATURA-T36-I143    type=invoice            scored 4/4  1.06s
FATURA-T36-I144    type=invoice            scored 5/5  1.09s
FATURA-T36-I145    type=invoice            scored 4/5  1.09s
FATURA-T36-I146    type=invoice            scored 5/5  1.15s
FATURA-T36-I147    type=invoice            scored 4/4  1.02s
FATURA-T36-I148    type=invoice            scored 5/5  1.17s
FATURA-T36-I149    type=invoice            scored 5/5  1.11s
FATURA-T37-I000    type=invoice            scored 6/6  1.00s
FATURA-T37-I001    type=invoice            scored 6/6  1.10s
FATURA-T37-I002    type=invoice            scored 7/7  1.06s
FATURA-T37-I003    type=invoice            scored 6/6  0.98s
FATURA-T37-I004    type=invoice            scored 7/7  0.97s
FATURA-T37-I005    type=invoice            scored 6/6  0.99s
FATURA-T37-I006    type=invoice            scored 6/6  0.93s
FATURA-T37-I007    type=invoice            scored 6/6  1.00s
FATURA-T37-I008    type=invoice            scored 7/7  0.96s
FATURA-T37-I009    type=invoice            scored 5/6  0.96s
FATURA-T37-I010    type=invoice            scored 7/7  1.07s
FATURA-T37-I011    type=invoice            scored 7/7  0.91s
FATURA-T37-I012    type=invoice            scored 6/6  0.89s
FATURA-T37-I013    type=invoice            scored 6/6  0.99s
FATURA-T37-I014    type=invoice            scored 7/7  0.97s
FATURA-T37-I015    type=invoice            scored 7/7  0.97s
FATURA-T37-I016    type=invoice            scored 6/6  0.92s
FATURA-T37-I017    type=invoice            scored 7/7  1.00s
FATURA-T37-I018    type=invoice            scored 7/7  0.98s
FATURA-T37-I019    type=invoice            scored 7/7  0.95s
FATURA-T37-I020    type=invoice            scored 7/7  0.99s
FATURA-T37-I021    type=invoice            scored 6/6  0.98s
FATURA-T37-I022    type=invoice            scored 7/7  1.03s
FATURA-T37-I023    type=invoice            scored 6/7  1.03s
FATURA-T37-I024    type=invoice            scored 7/7  1.02s
FATURA-T37-I025    type=invoice            scored 7/7  0.97s
FATURA-T37-I026    type=invoice            scored 6/6  1.01s
FATURA-T37-I027    type=invoice            scored 6/6  0.97s
FATURA-T37-I028    type=invoice            scored 7/7  1.06s
FATURA-T37-I029    type=invoice            scored 7/7  1.01s
FATURA-T37-I030    type=invoice            scored 7/7  0.96s
FATURA-T37-I031    type=invoice            scored 7/7  1.16s
FATURA-T37-I032    type=invoice            scored 7/7  1.03s
FATURA-T37-I033    type=invoice            scored 7/7  0.98s
FATURA-T37-I034    type=invoice            scored 7/7  1.07s
FATURA-T37-I035    type=invoice            scored 6/6  0.91s
FATURA-T37-I036    type=invoice            scored 6/6  0.95s
FATURA-T37-I037    type=invoice            scored 7/7  0.98s
FATURA-T37-I038    type=invoice            scored 7/7  0.99s
FATURA-T37-I039    type=invoice            scored 6/6  1.04s
FATURA-T37-I040    type=invoice            scored 7/7  1.04s
FATURA-T37-I041    type=invoice            scored 7/7  1.01s
FATURA-T37-I042    type=invoice            scored 7/7  0.99s
FATURA-T37-I043    type=invoice            scored 7/7  0.98s
FATURA-T37-I044    type=invoice            scored 7/7  0.99s
FATURA-T37-I045    type=invoice            scored 7/7  1.06s
FATURA-T37-I046    type=invoice            scored 7/7  1.05s
FATURA-T37-I047    type=invoice            scored 7/7  0.98s
FATURA-T37-I048    type=invoice            scored 6/6  1.02s
FATURA-T37-I049    type=invoice            scored 7/7  0.92s
FATURA-T37-I050    type=invoice            scored 7/7  1.03s
FATURA-T37-I051    type=invoice            scored 7/7  0.91s
FATURA-T37-I052    type=invoice            scored 6/6  1.01s
FATURA-T37-I053    type=invoice            scored 6/6  0.95s
FATURA-T37-I054    type=invoice            scored 6/7  1.03s
FATURA-T37-I055    type=invoice            scored 7/7  1.03s
FATURA-T37-I056    type=invoice            scored 7/7  0.95s
FATURA-T37-I057    type=invoice            scored 7/7  1.06s
FATURA-T37-I058    type=invoice            scored 7/7  1.09s
FATURA-T37-I059    type=invoice            scored 7/7  1.00s
FATURA-T37-I060    type=invoice            scored 7/7  0.96s
FATURA-T37-I061    type=invoice            scored 6/6  0.97s
FATURA-T37-I062    type=invoice            scored 7/7  0.96s
FATURA-T37-I063    type=invoice            scored 6/6  1.02s
FATURA-T37-I064    type=invoice            scored 6/6  1.00s
FATURA-T37-I065    type=invoice            scored 7/7  1.05s
FATURA-T37-I066    type=invoice            scored 7/7  0.92s
FATURA-T37-I067    type=invoice            scored 7/7  0.96s
FATURA-T37-I068    type=invoice            scored 6/6  0.92s
FATURA-T37-I069    type=invoice            scored 6/6  1.02s
FATURA-T37-I070    type=invoice            scored 6/6  0.92s
FATURA-T37-I071    type=invoice            scored 7/7  0.97s
FATURA-T37-I072    type=invoice            scored 6/6  0.96s
FATURA-T37-I073    type=invoice            scored 7/7  1.01s
FATURA-T37-I074    type=invoice            scored 6/6  1.05s
FATURA-T37-I075    type=invoice            scored 7/7  1.00s
FATURA-T37-I076    type=invoice            scored 7/7  1.02s
FATURA-T37-I077    type=invoice            scored 7/7  0.96s
FATURA-T37-I078    type=invoice            scored 6/6  1.00s
FATURA-T37-I079    type=invoice            scored 7/7  0.96s
FATURA-T37-I080    type=invoice            scored 6/6  0.99s
FATURA-T37-I081    type=invoice            scored 7/7  1.01s
FATURA-T37-I082    type=invoice            scored 6/6  1.05s
FATURA-T37-I083    type=invoice            scored 7/7  1.02s
FATURA-T37-I084    type=invoice            scored 7/7  0.98s
FATURA-T37-I085    type=invoice            scored 7/7  0.98s
FATURA-T37-I086    type=invoice            scored 6/6  1.01s
FATURA-T37-I087    type=invoice            scored 7/7  0.89s
FATURA-T37-I088    type=invoice            scored 7/7  1.02s
FATURA-T37-I089    type=invoice            scored 7/7  1.03s
FATURA-T37-I090    type=invoice            scored 7/7  1.05s
FATURA-T37-I091    type=invoice            scored 7/7  1.00s
FATURA-T37-I092    type=invoice            scored 6/6  0.94s
FATURA-T37-I093    type=invoice            scored 6/6  1.00s
FATURA-T37-I094    type=invoice            scored 7/7  0.99s
FATURA-T37-I095    type=invoice            scored 7/7  0.98s
FATURA-T37-I096    type=invoice            scored 7/7  0.97s
FATURA-T37-I097    type=invoice            scored 7/7  1.00s
FATURA-T37-I098    type=invoice            scored 7/7  1.05s
FATURA-T37-I099    type=invoice            scored 6/6  0.99s
FATURA-T37-I100    type=invoice            scored 7/7  0.97s
FATURA-T37-I101    type=invoice            scored 7/7  1.09s
FATURA-T37-I102    type=invoice            scored 7/7  0.93s
FATURA-T37-I103    type=invoice            scored 6/6  1.04s
FATURA-T37-I104    type=invoice            scored 7/7  0.97s
FATURA-T37-I105    type=invoice            scored 7/7  1.00s
FATURA-T37-I106    type=invoice            scored 7/7  0.91s
FATURA-T37-I107    type=invoice            scored 6/6  0.94s
FATURA-T37-I108    type=invoice            scored 7/7  1.04s
FATURA-T37-I109    type=invoice            scored 6/6  0.92s
FATURA-T37-I110    type=invoice            scored 6/6  1.02s
FATURA-T37-I111    type=invoice            scored 7/7  0.93s
FATURA-T37-I112    type=invoice            scored 7/7  0.98s
FATURA-T37-I113    type=invoice            scored 7/7  0.99s
FATURA-T37-I114    type=invoice            scored 7/7  1.07s
FATURA-T37-I115    type=invoice            scored 7/7  1.05s
FATURA-T37-I116    type=invoice            scored 7/7  0.97s
FATURA-T37-I117    type=invoice            scored 6/6  0.96s
FATURA-T37-I118    type=invoice            scored 7/7  1.02s
FATURA-T37-I119    type=invoice            scored 7/7  1.01s
FATURA-T37-I120    type=invoice            scored 6/6  0.91s
FATURA-T37-I121    type=invoice            scored 6/6  0.98s
FATURA-T37-I122    type=invoice            scored 7/7  0.97s
FATURA-T37-I123    type=invoice            scored 6/6  0.93s
FATURA-T37-I124    type=invoice            scored 7/7  0.99s
FATURA-T37-I125    type=invoice            scored 6/6  0.96s
FATURA-T37-I126    type=invoice            scored 6/6  1.03s
FATURA-T37-I127    type=invoice            scored 7/7  1.02s
FATURA-T37-I128    type=invoice            scored 7/7  1.04s
FATURA-T37-I129    type=invoice            scored 7/7  1.08s
FATURA-T37-I130    type=invoice            scored 6/6  1.03s
FATURA-T37-I131    type=invoice            scored 7/7  0.98s
FATURA-T37-I132    type=invoice            scored 6/6  0.98s
FATURA-T37-I133    type=invoice            scored 7/7  1.03s
FATURA-T37-I134    type=invoice            scored 7/7  0.96s
FATURA-T37-I135    type=invoice            scored 7/7  1.01s
FATURA-T37-I136    type=invoice            scored 7/7  0.98s
FATURA-T37-I137    type=invoice            scored 7/7  1.00s
FATURA-T37-I138    type=invoice            scored 7/7  1.00s
FATURA-T37-I139    type=invoice            scored 7/7  0.99s
FATURA-T37-I140    type=invoice            scored 7/7  0.98s
FATURA-T37-I141    type=invoice            scored 7/7  1.07s
FATURA-T37-I142    type=invoice            scored 7/7  1.01s
FATURA-T37-I143    type=invoice            scored 6/6  1.02s
FATURA-T37-I144    type=invoice            scored 6/6  0.97s
FATURA-T37-I145    type=invoice            scored 7/7  0.98s
FATURA-T37-I146    type=invoice            scored 6/6  0.96s
FATURA-T37-I147    type=invoice            scored 7/7  0.97s
FATURA-T37-I148    type=invoice            scored 7/7  1.06s
FATURA-T37-I149    type=invoice            scored 7/7  0.94s
FATURA-T38-I000    type=invoice            scored 5/5  1.33s
FATURA-T38-I001    type=invoice            scored 5/5  1.20s
FATURA-T38-I002    type=invoice            scored 5/5  1.16s
FATURA-T38-I003    type=invoice            scored 4/4  1.19s
FATURA-T38-I004    type=invoice            scored 5/5  1.42s
FATURA-T38-I005    type=invoice            scored 4/4  1.05s
FATURA-T38-I006    type=invoice            scored 5/5  1.26s
FATURA-T38-I007    type=invoice            scored 4/4  1.28s
FATURA-T38-I008    type=invoice            scored 5/5  1.26s
FATURA-T38-I009    type=invoice            scored 5/5  1.07s
FATURA-T38-I010    type=invoice            scored 4/4  1.32s
FATURA-T38-I011    type=invoice            scored 5/5  1.23s
FATURA-T38-I012    type=invoice            scored 5/5  1.24s
FATURA-T38-I013    type=invoice            scored 4/4  1.18s
FATURA-T38-I014    type=invoice            scored 5/5  1.24s
FATURA-T38-I015    type=invoice            scored 4/4  1.30s
FATURA-T38-I016    type=invoice            scored 5/5  1.29s
FATURA-T38-I017    type=invoice            scored 5/5  1.22s
FATURA-T38-I018    type=invoice            scored 4/4  1.25s
FATURA-T38-I019    type=invoice            scored 5/5  1.19s
FATURA-T38-I020    type=invoice            scored 5/5  1.35s
FATURA-T38-I021    type=invoice            scored 5/5  1.30s
FATURA-T38-I022    type=invoice            scored 4/4  1.31s
FATURA-T38-I023    type=invoice            scored 5/5  1.17s
FATURA-T38-I024    type=invoice            scored 5/5  1.23s
FATURA-T38-I025    type=invoice            scored 4/4  1.20s
FATURA-T38-I026    type=invoice            scored 4/4  1.16s
FATURA-T38-I027    type=invoice            scored 4/4  1.20s
FATURA-T38-I028    type=invoice            scored 4/4  1.10s
FATURA-T38-I029    type=invoice            scored 5/5  1.18s
FATURA-T38-I030    type=invoice            scored 4/4  1.21s
FATURA-T38-I031    type=invoice            scored 5/5  1.25s
FATURA-T38-I032    type=invoice            scored 5/5  1.29s
FATURA-T38-I033    type=invoice            scored 5/5  1.33s
FATURA-T38-I034    type=invoice            scored 4/4  1.22s
FATURA-T38-I035    type=invoice            scored 4/4  1.37s
FATURA-T38-I036    type=invoice            scored 4/4  1.38s
FATURA-T38-I037    type=invoice            scored 5/5  1.23s
FATURA-T38-I038    type=invoice            scored 5/5  1.31s
FATURA-T38-I039    type=invoice            scored 5/5  1.31s
FATURA-T38-I040    type=invoice            scored 5/5  1.26s
FATURA-T38-I041    type=invoice            scored 5/5  1.31s
FATURA-T38-I042    type=invoice            scored 4/4  1.20s
FATURA-T38-I043    type=invoice            scored 4/4  1.17s
FATURA-T38-I044    type=invoice            scored 5/5  1.22s
FATURA-T38-I045    type=invoice            scored 4/4  1.29s
FATURA-T38-I046    type=invoice            scored 5/5  1.19s
FATURA-T38-I047    type=invoice            scored 5/5  1.12s
FATURA-T38-I048    type=invoice            scored 5/5  1.15s
FATURA-T38-I049    type=invoice            scored 5/5  1.26s
FATURA-T38-I050    type=invoice            scored 5/5  1.30s
FATURA-T38-I051    type=invoice            scored 4/4  1.20s
FATURA-T38-I052    type=invoice            scored 5/5  1.23s
FATURA-T38-I053    type=invoice            scored 5/5  1.18s
FATURA-T38-I054    type=invoice            scored 5/5  1.16s
FATURA-T38-I055    type=invoice            scored 5/5  1.22s
FATURA-T38-I056    type=invoice            scored 4/4  1.35s
FATURA-T38-I057    type=invoice            scored 5/5  1.22s
FATURA-T38-I058    type=invoice            scored 4/4  1.26s
FATURA-T38-I059    type=invoice            scored 4/4  1.27s
FATURA-T38-I060    type=invoice            scored 5/5  1.33s
FATURA-T38-I061    type=invoice            scored 5/5  1.25s
FATURA-T38-I062    type=invoice            scored 5/5  1.22s
FATURA-T38-I063    type=invoice            scored 5/5  1.38s
FATURA-T38-I064    type=invoice            scored 5/5  1.46s
FATURA-T38-I065    type=invoice            scored 5/5  1.32s
FATURA-T38-I066    type=invoice            scored 5/5  1.34s
FATURA-T38-I067    type=invoice            scored 5/5  1.23s
FATURA-T38-I068    type=invoice            scored 3/4  1.34s
FATURA-T38-I069    type=invoice            scored 4/4  1.32s
FATURA-T38-I070    type=invoice            scored 5/5  1.24s
FATURA-T38-I071    type=invoice            scored 5/5  1.31s
FATURA-T38-I072    type=invoice            scored 5/5  1.14s
FATURA-T38-I073    type=invoice            scored 4/4  1.34s
FATURA-T38-I074    type=invoice            scored 5/5  1.25s
FATURA-T38-I075    type=invoice            scored 5/5  1.18s
FATURA-T38-I076    type=invoice            scored 5/5  1.34s
FATURA-T38-I077    type=invoice            scored 5/5  1.20s
FATURA-T38-I078    type=invoice            scored 5/5  1.05s
FATURA-T38-I079    type=invoice            scored 4/4  1.33s
FATURA-T38-I080    type=invoice            scored 5/5  1.28s
FATURA-T38-I081    type=invoice            scored 5/5  1.21s
FATURA-T38-I082    type=invoice            scored 4/4  1.24s
FATURA-T38-I083    type=invoice            scored 5/5  1.20s
FATURA-T38-I084    type=invoice            scored 5/5  1.30s
FATURA-T38-I085    type=invoice            scored 5/5  1.18s
FATURA-T38-I086    type=invoice            scored 4/5  1.22s
FATURA-T38-I087    type=invoice            scored 5/5  1.32s
FATURA-T38-I088    type=invoice            scored 4/4  1.35s
FATURA-T38-I089    type=invoice            scored 4/4  1.29s
FATURA-T38-I090    type=invoice            scored 5/5  1.23s
FATURA-T38-I091    type=invoice            scored 4/4  1.22s
FATURA-T38-I092    type=invoice            scored 5/5  1.33s
FATURA-T38-I093    type=invoice            scored 5/5  1.30s
FATURA-T38-I094    type=invoice            scored 4/4  1.44s
FATURA-T38-I095    type=invoice            scored 3/4  1.21s
FATURA-T38-I096    type=invoice            scored 4/4  1.26s
FATURA-T38-I097    type=invoice            scored 4/4  1.14s
FATURA-T38-I098    type=invoice            scored 5/5  1.13s
FATURA-T38-I099    type=invoice            scored 4/4  1.35s
FATURA-T38-I100    type=invoice            scored 4/4  1.16s
FATURA-T38-I101    type=invoice            scored 4/4  1.25s
FATURA-T38-I102    type=invoice            scored 4/4  1.19s
FATURA-T38-I103    type=invoice            scored 4/4  1.15s
FATURA-T38-I104    type=invoice            scored 5/5  1.21s
FATURA-T38-I105    type=invoice            scored 5/5  1.19s
FATURA-T38-I106    type=invoice            scored 4/5  1.48s
FATURA-T38-I107    type=invoice            scored 5/5  1.28s
FATURA-T38-I108    type=invoice            scored 5/5  1.19s
FATURA-T38-I109    type=invoice            scored 5/5  1.36s
FATURA-T38-I110    type=invoice            scored 5/5  1.20s
FATURA-T38-I111    type=invoice            scored 5/5  1.19s
FATURA-T38-I112    type=invoice            scored 5/5  1.19s
FATURA-T38-I113    type=invoice            scored 4/4  1.36s
FATURA-T38-I114    type=invoice            scored 5/5  1.25s
FATURA-T38-I115    type=invoice            scored 5/5  1.32s
FATURA-T38-I116    type=invoice            scored 5/5  1.16s
FATURA-T38-I117    type=invoice            scored 4/4  1.23s
FATURA-T38-I118    type=invoice            scored 4/4  1.34s
FATURA-T38-I119    type=invoice            scored 5/5  1.24s
FATURA-T38-I120    type=invoice            scored 4/4  1.28s
FATURA-T38-I121    type=invoice            scored 5/5  1.28s
FATURA-T38-I122    type=invoice            scored 5/5  1.29s
FATURA-T38-I123    type=invoice            scored 5/5  1.29s
FATURA-T38-I124    type=invoice            scored 5/5  1.37s
FATURA-T38-I125    type=invoice            scored 4/4  1.23s
FATURA-T38-I126    type=invoice            scored 5/5  1.29s
FATURA-T38-I127    type=invoice            scored 5/5  1.06s
FATURA-T38-I128    type=invoice            scored 3/3  1.12s
FATURA-T38-I129    type=invoice            scored 4/4  1.26s
FATURA-T38-I130    type=invoice            scored 5/5  1.19s
FATURA-T38-I131    type=invoice            scored 5/5  1.23s
FATURA-T38-I132    type=invoice            scored 4/4  1.33s
FATURA-T38-I133    type=invoice            scored 5/5  1.21s
FATURA-T38-I134    type=invoice            scored 5/5  1.19s
FATURA-T38-I135    type=invoice            scored 5/5  1.29s
FATURA-T38-I136    type=invoice            scored 5/5  1.21s
FATURA-T38-I137    type=invoice            scored 4/4  1.34s
FATURA-T38-I138    type=invoice            scored 4/4  1.16s
FATURA-T38-I139    type=invoice            scored 5/5  1.31s
FATURA-T38-I140    type=invoice            scored 5/5  1.20s
FATURA-T38-I141    type=invoice            scored 5/5  1.36s
FATURA-T38-I142    type=invoice            scored 5/5  1.31s
FATURA-T38-I143    type=invoice            scored 5/5  1.34s
FATURA-T38-I144    type=invoice            scored 5/5  1.28s
FATURA-T38-I145    type=invoice            scored 5/5  1.37s
FATURA-T38-I146    type=invoice            scored 5/5  1.30s
FATURA-T38-I147    type=invoice            scored 3/4  1.07s
FATURA-T38-I148    type=invoice            scored 4/4  1.16s
FATURA-T38-I149    type=invoice            scored 5/5  1.34s
FATURA-T39-I000    type=invoice            scored 5/5  1.22s
FATURA-T39-I001    type=invoice            scored 5/5  1.16s
FATURA-T39-I002    type=invoice            scored 5/5  1.25s
FATURA-T39-I003    type=invoice            scored 5/5  1.35s
FATURA-T39-I004    type=invoice            scored 5/5  1.12s
FATURA-T39-I005    type=invoice            scored 5/5  1.17s
FATURA-T39-I006    type=invoice            scored 5/5  1.08s
FATURA-T39-I007    type=invoice            scored 5/5  1.33s
FATURA-T39-I008    type=invoice            scored 5/5  1.17s
FATURA-T39-I009    type=invoice            scored 5/5  1.12s
FATURA-T39-I010    type=invoice            scored 5/5  1.34s
FATURA-T39-I011    type=invoice            scored 5/5  1.23s
FATURA-T39-I012    type=invoice            scored 5/5  1.15s
FATURA-T39-I013    type=invoice            scored 5/5  1.12s
FATURA-T39-I014    type=invoice            scored 5/5  1.16s
FATURA-T39-I015    type=invoice            scored 5/5  1.03s
FATURA-T39-I016    type=invoice            scored 5/5  1.19s
FATURA-T39-I017    type=invoice            scored 5/5  1.15s
FATURA-T39-I018    type=invoice            scored 5/5  1.28s
FATURA-T39-I019    type=invoice            scored 5/5  1.03s
FATURA-T39-I020    type=invoice            scored 5/5  1.03s
FATURA-T39-I021    type=invoice            scored 5/5  1.13s
FATURA-T39-I022    type=invoice            scored 5/5  1.14s
FATURA-T39-I023    type=invoice            scored 5/5  1.05s
FATURA-T39-I024    type=invoice            scored 5/5  1.09s
FATURA-T39-I025    type=invoice            scored 5/5  1.32s
FATURA-T39-I026    type=invoice            scored 5/5  1.14s
FATURA-T39-I027    type=invoice            scored 5/5  1.24s
FATURA-T39-I028    type=invoice            scored 5/5  1.27s
FATURA-T39-I029    type=invoice            scored 5/5  1.09s
FATURA-T39-I030    type=invoice            scored 5/5  1.11s
FATURA-T39-I031    type=invoice            scored 5/5  1.19s
FATURA-T39-I032    type=invoice            scored 5/5  1.14s
FATURA-T39-I033    type=invoice            scored 5/5  1.14s
FATURA-T39-I034    type=invoice            scored 5/5  1.13s
FATURA-T39-I035    type=invoice            scored 5/5  1.13s
FATURA-T39-I036    type=invoice            scored 5/5  1.20s
FATURA-T39-I037    type=invoice            scored 4/5  1.26s
FATURA-T39-I038    type=invoice            scored 5/5  1.13s
FATURA-T39-I039    type=invoice            scored 5/5  1.20s
FATURA-T39-I040    type=invoice            scored 5/5  1.11s
FATURA-T39-I041    type=invoice            scored 5/5  1.08s
FATURA-T39-I042    type=invoice            scored 5/5  1.16s
FATURA-T39-I043    type=invoice            scored 5/5  1.11s
FATURA-T39-I044    type=invoice            scored 5/5  1.22s
FATURA-T39-I045    type=invoice            scored 5/5  1.03s
FATURA-T39-I046    type=invoice            scored 5/5  1.28s
FATURA-T39-I047    type=invoice            scored 5/5  1.09s
FATURA-T39-I048    type=invoice            scored 5/5  1.23s
FATURA-T39-I049    type=invoice            scored 5/5  1.22s
FATURA-T39-I050    type=invoice            scored 5/5  1.09s
FATURA-T39-I051    type=invoice            scored 5/5  1.21s
FATURA-T39-I052    type=invoice            scored 5/5  1.22s
FATURA-T39-I053    type=invoice            scored 5/5  1.17s
FATURA-T39-I054    type=invoice            scored 5/5  1.24s
FATURA-T39-I055    type=invoice            scored 5/5  1.29s
FATURA-T39-I056    type=invoice            scored 5/5  1.26s
FATURA-T39-I057    type=invoice            scored 5/5  1.10s
FATURA-T39-I058    type=invoice            scored 5/5  1.14s
FATURA-T39-I059    type=invoice            scored 5/5  1.03s
FATURA-T39-I060    type=invoice            scored 5/5  1.14s
FATURA-T39-I061    type=invoice            scored 5/5  1.12s
FATURA-T39-I062    type=invoice            scored 5/5  1.26s
FATURA-T39-I063    type=invoice            scored 5/5  1.11s
FATURA-T39-I064    type=invoice            scored 5/5  1.22s
FATURA-T39-I065    type=invoice            scored 5/5  1.22s
FATURA-T39-I066    type=invoice            scored 5/5  1.26s
FATURA-T39-I067    type=invoice            scored 5/5  1.25s
FATURA-T39-I068    type=invoice            scored 5/5  1.10s
FATURA-T39-I069    type=invoice            scored 5/5  1.28s
FATURA-T39-I070    type=invoice            scored 5/5  1.16s
FATURA-T39-I071    type=invoice            scored 5/5  1.23s
FATURA-T39-I072    type=invoice            scored 5/5  1.12s
FATURA-T39-I073    type=invoice            scored 5/5  1.34s
FATURA-T39-I074    type=invoice            scored 5/5  1.09s
FATURA-T39-I075    type=invoice            scored 5/5  1.28s
FATURA-T39-I076    type=invoice            scored 5/5  1.17s
FATURA-T39-I077    type=invoice            scored 5/5  1.27s
FATURA-T39-I078    type=invoice            scored 5/5  1.05s
FATURA-T39-I079    type=invoice            scored 5/5  1.09s
FATURA-T39-I080    type=invoice            scored 5/5  1.26s
FATURA-T39-I081    type=invoice            scored 5/5  1.22s
FATURA-T39-I082    type=invoice            scored 5/5  1.03s
FATURA-T39-I083    type=invoice            scored 5/5  1.17s
FATURA-T39-I084    type=invoice            scored 5/5  1.16s
FATURA-T39-I085    type=invoice            scored 5/5  1.15s
FATURA-T39-I086    type=invoice            scored 5/5  1.15s
FATURA-T39-I087    type=invoice            scored 5/5  1.17s
FATURA-T39-I088    type=invoice            scored 5/5  1.12s
FATURA-T39-I089    type=invoice            scored 5/5  1.14s
FATURA-T39-I090    type=invoice            scored 5/5  1.21s
FATURA-T39-I091    type=invoice            scored 5/5  1.08s
FATURA-T39-I092    type=invoice            scored 5/5  1.18s
FATURA-T39-I093    type=invoice            scored 5/5  1.11s
FATURA-T39-I094    type=invoice            scored 5/5  1.18s
FATURA-T39-I095    type=invoice            scored 5/5  1.19s
FATURA-T39-I096    type=invoice            scored 5/5  1.18s
FATURA-T39-I097    type=invoice            scored 5/5  1.24s
FATURA-T39-I098    type=invoice            scored 5/5  1.17s
FATURA-T39-I099    type=invoice            scored 5/5  1.19s
FATURA-T39-I100    type=invoice            scored 5/5  1.23s
FATURA-T39-I101    type=invoice            scored 5/5  1.26s
FATURA-T39-I102    type=invoice            scored 5/5  1.16s
FATURA-T39-I103    type=invoice            scored 5/5  1.03s
FATURA-T39-I104    type=invoice            scored 5/5  1.12s
FATURA-T39-I105    type=invoice            scored 5/5  1.10s
FATURA-T39-I106    type=invoice            scored 5/5  1.24s
FATURA-T39-I107    type=invoice            scored 5/5  1.21s
FATURA-T39-I108    type=invoice            scored 5/5  1.18s
FATURA-T39-I109    type=invoice            scored 5/5  1.17s
FATURA-T39-I110    type=invoice            scored 5/5  1.23s
FATURA-T39-I111    type=invoice            scored 5/5  1.16s
FATURA-T39-I112    type=invoice            scored 5/5  1.18s
FATURA-T39-I113    type=invoice            scored 5/5  1.05s
FATURA-T39-I114    type=invoice            scored 5/5  1.31s
FATURA-T39-I115    type=invoice            scored 5/5  1.12s
FATURA-T39-I116    type=invoice            scored 5/5  1.18s
FATURA-T39-I117    type=invoice            scored 5/5  1.08s
FATURA-T39-I118    type=invoice            scored 5/5  1.23s
FATURA-T39-I119    type=invoice            scored 5/5  1.14s
FATURA-T39-I120    type=invoice            scored 5/5  1.03s
FATURA-T39-I121    type=invoice            scored 5/5  1.14s
FATURA-T39-I122    type=invoice            scored 5/5  1.09s
FATURA-T39-I123    type=invoice            scored 5/5  1.27s
FATURA-T39-I124    type=invoice            scored 5/5  1.16s
FATURA-T39-I125    type=invoice            scored 5/5  1.18s
FATURA-T39-I126    type=invoice            scored 5/5  1.08s
FATURA-T39-I127    type=invoice            scored 5/5  1.14s
FATURA-T39-I128    type=invoice            scored 5/5  1.02s
FATURA-T39-I129    type=invoice            scored 5/5  1.21s
FATURA-T39-I130    type=invoice            scored 5/5  1.14s
FATURA-T39-I131    type=invoice            scored 5/5  1.14s
FATURA-T39-I132    type=invoice            scored 5/5  1.24s
FATURA-T39-I133    type=invoice            scored 5/5  1.20s
FATURA-T39-I134    type=invoice            scored 5/5  1.15s
FATURA-T39-I135    type=invoice            scored 5/5  1.24s
FATURA-T39-I136    type=invoice            scored 5/5  1.01s
FATURA-T39-I137    type=invoice            scored 5/5  1.03s
FATURA-T39-I138    type=invoice            scored 5/5  1.24s
FATURA-T39-I139    type=invoice            scored 5/5  1.26s
FATURA-T39-I140    type=invoice            scored 5/5  1.29s
FATURA-T39-I141    type=invoice            scored 4/5  1.23s
FATURA-T39-I142    type=invoice            scored 5/5  1.14s
FATURA-T39-I143    type=invoice            scored 5/5  1.35s
FATURA-T39-I144    type=invoice            scored 4/5  1.30s
FATURA-T39-I145    type=invoice            scored 5/5  1.28s
FATURA-T39-I146    type=invoice            scored 5/5  1.05s
FATURA-T39-I147    type=invoice            scored 5/5  1.23s
FATURA-T39-I148    type=invoice            scored 5/5  1.23s
FATURA-T39-I149    type=invoice            scored 5/5  1.21s
FATURA-T40-I000    type=invoice            scored 7/7  1.13s
FATURA-T40-I001    type=invoice            scored 7/7  1.01s
FATURA-T40-I002    type=invoice            scored 7/7  1.01s
FATURA-T40-I003    type=invoice            scored 8/8  1.07s
FATURA-T40-I004    type=invoice            scored 8/8  1.12s
FATURA-T40-I005    type=invoice            scored 8/8  0.99s
FATURA-T40-I006    type=invoice            scored 8/8  1.14s
FATURA-T40-I007    type=invoice            scored 7/7  1.11s
FATURA-T40-I008    type=invoice            scored 8/8  1.17s
FATURA-T40-I009    type=invoice            scored 7/7  1.11s
FATURA-T40-I010    type=invoice            scored 8/8  1.17s
FATURA-T40-I011    type=invoice            scored 7/7  1.04s
FATURA-T40-I012    type=invoice            scored 8/8  1.14s
FATURA-T40-I013    type=invoice            scored 8/8  1.02s
FATURA-T40-I014    type=invoice            scored 7/7  1.13s
FATURA-T40-I015    type=invoice            scored 8/8  1.07s
FATURA-T40-I016    type=invoice            scored 8/8  1.20s
FATURA-T40-I017    type=invoice            scored 8/8  1.10s
FATURA-T40-I018    type=invoice            scored 8/8  1.03s
FATURA-T40-I019    type=invoice            scored 8/8  1.08s
FATURA-T40-I020    type=invoice            scored 8/8  1.09s
FATURA-T40-I021    type=invoice            scored 8/8  1.17s
FATURA-T40-I022    type=invoice            scored 7/7  1.14s
FATURA-T40-I023    type=invoice            scored 7/7  1.15s
FATURA-T40-I024    type=invoice            scored 7/7  1.02s
FATURA-T40-I025    type=invoice            scored 8/8  1.11s
FATURA-T40-I026    type=invoice            scored 8/8  1.02s
FATURA-T40-I027    type=invoice            scored 8/8  1.10s
FATURA-T40-I028    type=invoice            scored 8/8  1.05s
FATURA-T40-I029    type=invoice            scored 8/8  1.12s
FATURA-T40-I030    type=invoice            scored 7/7  1.09s
FATURA-T40-I031    type=invoice            scored 8/8  1.11s
FATURA-T40-I032    type=invoice            scored 7/7  1.08s
FATURA-T40-I033    type=invoice            scored 8/8  1.10s
FATURA-T40-I034    type=invoice            scored 8/8  1.10s
FATURA-T40-I035    type=invoice            scored 7/7  1.13s
FATURA-T40-I036    type=invoice            scored 7/7  1.03s
FATURA-T40-I037    type=invoice            scored 7/7  1.11s
FATURA-T40-I038    type=invoice            scored 7/7  1.09s
FATURA-T40-I039    type=invoice            scored 8/8  1.13s
FATURA-T40-I040    type=invoice            scored 8/8  1.04s
FATURA-T40-I041    type=invoice            scored 7/7  1.13s
FATURA-T40-I042    type=invoice            scored 8/8  1.01s
FATURA-T40-I043    type=invoice            scored 8/8  1.07s
FATURA-T40-I044    type=invoice            scored 8/8  1.01s
FATURA-T40-I045    type=invoice            scored 8/8  1.08s
FATURA-T40-I046    type=invoice            scored 8/8  1.09s
FATURA-T40-I047    type=invoice            scored 7/7  1.15s
FATURA-T40-I048    type=invoice            scored 7/7  1.12s
FATURA-T40-I049    type=invoice            scored 7/7  1.11s
FATURA-T40-I050    type=invoice            scored 8/8  1.11s
FATURA-T40-I051    type=invoice            scored 8/8  1.12s
FATURA-T40-I052    type=invoice            scored 8/8  1.10s
FATURA-T40-I053    type=invoice            scored 7/7  1.10s
FATURA-T40-I054    type=invoice            scored 7/7  1.11s
FATURA-T40-I055    type=invoice            scored 8/8  1.03s
FATURA-T40-I056    type=invoice            scored 8/8  1.13s
FATURA-T40-I057    type=invoice            scored 7/7  1.12s
FATURA-T40-I058    type=invoice            scored 6/6  1.09s
FATURA-T40-I059    type=invoice            scored 8/8  1.06s
FATURA-T40-I060    type=invoice            scored 7/7  1.03s
FATURA-T40-I061    type=invoice            scored 7/7  1.07s
FATURA-T40-I062    type=invoice            scored 7/7  1.15s
FATURA-T40-I063    type=invoice            scored 8/8  1.08s
FATURA-T40-I064    type=invoice            scored 8/8  1.22s
FATURA-T40-I065    type=invoice            scored 8/8  1.06s
FATURA-T40-I066    type=invoice            scored 7/7  1.08s
FATURA-T40-I067    type=invoice            scored 8/8  1.07s
FATURA-T40-I068    type=invoice            scored 8/8  1.06s
FATURA-T40-I069    type=invoice            scored 7/7  1.07s
FATURA-T40-I070    type=invoice            scored 8/8  1.07s
FATURA-T40-I071    type=invoice            scored 8/8  1.25s
FATURA-T40-I072    type=invoice            scored 7/7  1.21s
FATURA-T40-I073    type=invoice            scored 8/8  1.08s
FATURA-T40-I074    type=invoice            scored 8/8  1.10s
FATURA-T40-I075    type=invoice            scored 8/8  1.06s
FATURA-T40-I076    type=invoice            scored 8/8  1.09s
FATURA-T40-I077    type=invoice            scored 8/8  1.21s
FATURA-T40-I078    type=invoice            scored 8/8  1.14s
FATURA-T40-I079    type=invoice            scored 8/8  1.05s
FATURA-T40-I080    type=invoice            scored 8/8  1.06s
FATURA-T40-I081    type=invoice            scored 8/8  1.12s
FATURA-T40-I082    type=invoice            scored 7/7  1.13s
FATURA-T40-I083    type=invoice            scored 8/8  1.09s
FATURA-T40-I084    type=invoice            scored 8/8  1.13s
FATURA-T40-I085    type=invoice            scored 8/8  1.14s
FATURA-T40-I086    type=invoice            scored 8/8  1.08s
FATURA-T40-I087    type=invoice            scored 8/8  1.07s
FATURA-T40-I088    type=invoice            scored 8/8  1.14s
FATURA-T40-I089    type=invoice            scored 7/7  1.20s
FATURA-T40-I090    type=invoice            scored 8/8  1.09s
FATURA-T40-I091    type=invoice            scored 7/7  1.08s
FATURA-T40-I092    type=invoice            scored 8/8  1.18s
FATURA-T40-I093    type=invoice            scored 7/7  1.13s
FATURA-T40-I094    type=invoice            scored 7/7  1.07s
FATURA-T40-I095    type=invoice            scored 7/7  1.08s
FATURA-T40-I096    type=invoice            scored 8/8  1.05s
FATURA-T40-I097    type=invoice            scored 8/8  1.14s
FATURA-T40-I098    type=invoice            scored 8/8  1.04s
FATURA-T40-I099    type=invoice            scored 7/7  1.10s
FATURA-T40-I100    type=invoice            scored 8/8  1.07s
FATURA-T40-I101    type=invoice            scored 7/7  1.16s
FATURA-T40-I102    type=invoice            scored 7/7  1.13s
FATURA-T40-I103    type=invoice            scored 8/8  1.17s
FATURA-T40-I104    type=invoice            scored 8/8  1.04s
FATURA-T40-I105    type=invoice            scored 8/8  1.11s
FATURA-T40-I106    type=invoice            scored 7/7  1.11s
FATURA-T40-I107    type=invoice            scored 8/8  1.10s
FATURA-T40-I108    type=invoice            scored 8/8  1.11s
FATURA-T40-I109    type=invoice            scored 7/7  1.05s
FATURA-T40-I110    type=invoice            scored 7/7  1.15s
FATURA-T40-I111    type=invoice            scored 8/8  1.00s
FATURA-T40-I112    type=invoice            scored 8/8  1.16s
FATURA-T40-I113    type=invoice            scored 7/7  1.02s
FATURA-T40-I114    type=invoice            scored 7/7  1.19s
FATURA-T40-I115    type=invoice            scored 8/8  1.08s
FATURA-T40-I116    type=invoice            scored 8/8  1.06s
FATURA-T40-I117    type=invoice            scored 8/8  1.07s
FATURA-T40-I118    type=invoice            scored 8/8  1.01s
FATURA-T40-I119    type=invoice            scored 8/8  1.06s
FATURA-T40-I120    type=invoice            scored 7/7  1.04s
FATURA-T40-I121    type=invoice            scored 8/8  0.96s
FATURA-T40-I122    type=invoice            scored 8/8  1.14s
FATURA-T40-I123    type=invoice            scored 7/7  1.13s
FATURA-T40-I124    type=invoice            scored 8/8  1.04s
FATURA-T40-I125    type=invoice            scored 8/8  1.15s
FATURA-T40-I126    type=invoice            scored 8/8  1.07s
FATURA-T40-I127    type=invoice            scored 7/7  1.14s
FATURA-T40-I128    type=invoice            scored 8/8  1.05s
FATURA-T40-I129    type=invoice            scored 8/8  1.06s
FATURA-T40-I130    type=invoice            scored 8/8  1.02s
FATURA-T40-I131    type=invoice            scored 8/8  1.12s
FATURA-T40-I132    type=invoice            scored 7/7  1.13s
FATURA-T40-I133    type=invoice            scored 8/8  1.05s
FATURA-T40-I134    type=invoice            scored 7/7  1.03s
FATURA-T40-I135    type=invoice            scored 8/8  1.07s
FATURA-T40-I136    type=invoice            scored 8/8  1.22s
FATURA-T40-I137    type=invoice            scored 7/7  1.11s
FATURA-T40-I138    type=invoice            scored 8/8  1.24s
FATURA-T40-I139    type=invoice            scored 8/8  1.06s
FATURA-T40-I140    type=invoice            scored 7/7  1.15s
FATURA-T40-I141    type=invoice            scored 8/8  1.44s
FATURA-T40-I142    type=invoice            scored 8/8  1.23s
FATURA-T40-I143    type=invoice            scored 7/7  1.17s
FATURA-T40-I144    type=invoice            scored 8/8  1.23s
FATURA-T40-I145    type=invoice            scored 8/8  1.24s
FATURA-T40-I146    type=invoice            scored 7/7  1.02s
FATURA-T40-I147    type=invoice            scored 7/7  1.12s
FATURA-T40-I148    type=invoice            scored 7/7  1.18s
FATURA-T40-I149    type=invoice            scored 8/8  1.17s
FATURA-T41-I000    type=invoice            scored 6/7  1.26s
FATURA-T41-I001    type=invoice            scored 5/6  1.20s
FATURA-T41-I002    type=invoice            scored 6/7  1.26s
FATURA-T41-I003    type=invoice            scored 6/7  1.13s
FATURA-T41-I004    type=invoice            scored 5/6  1.21s
FATURA-T41-I005    type=invoice            scored 6/7  1.15s
FATURA-T41-I006    type=invoice            scored 6/7  1.28s
FATURA-T41-I007    type=invoice            scored 5/6  1.28s
FATURA-T41-I008    type=invoice            scored 6/7  1.19s
FATURA-T41-I009    type=invoice            scored 6/7  1.28s
FATURA-T41-I010    type=invoice            scored 6/7  1.16s
FATURA-T41-I011    type=invoice            scored 6/7  1.33s
FATURA-T41-I012    type=invoice            scored 6/7  1.19s
FATURA-T41-I013    type=invoice            scored 6/7  1.21s
FATURA-T41-I014    type=invoice            scored 5/6  1.21s
FATURA-T41-I015    type=invoice            scored 6/7  1.21s
FATURA-T41-I016    type=invoice            scored 6/7  1.09s
FATURA-T41-I017    type=invoice            scored 6/7  1.19s
FATURA-T41-I018    type=invoice            scored 6/7  1.26s
FATURA-T41-I019    type=invoice            scored 6/7  1.18s
FATURA-T41-I020    type=invoice            scored 5/6  1.23s
FATURA-T41-I021    type=invoice            scored 5/6  1.23s
FATURA-T41-I022    type=invoice            scored 6/7  1.30s
FATURA-T41-I023    type=invoice            scored 6/7  1.21s
FATURA-T41-I024    type=invoice            scored 6/7  1.21s
FATURA-T41-I025    type=invoice            scored 5/6  1.15s
FATURA-T41-I026    type=invoice            scored 5/6  1.22s
FATURA-T41-I027    type=invoice            scored 6/7  1.17s
FATURA-T41-I028    type=invoice            scored 5/6  1.34s
FATURA-T41-I029    type=invoice            scored 5/6  1.09s
FATURA-T41-I030    type=invoice            scored 6/7  1.25s
FATURA-T41-I031    type=invoice            scored 6/7  1.15s
FATURA-T41-I032    type=invoice            scored 6/7  1.23s
FATURA-T41-I033    type=invoice            scored 5/6  1.27s
FATURA-T41-I034    type=invoice            scored 6/7  1.30s
FATURA-T41-I035    type=invoice            scored 5/6  1.21s
FATURA-T41-I036    type=invoice            scored 6/7  1.13s
FATURA-T41-I037    type=invoice            scored 6/7  1.21s
FATURA-T41-I038    type=invoice            scored 6/7  1.09s
FATURA-T41-I039    type=invoice            scored 6/7  1.18s
FATURA-T41-I040    type=invoice            scored 6/7  1.30s
FATURA-T41-I041    type=invoice            scored 5/6  1.50s
FATURA-T41-I042    type=invoice            scored 6/7  1.28s
FATURA-T41-I043    type=invoice            scored 5/6  1.19s
FATURA-T41-I044    type=invoice            scored 5/6  1.22s
FATURA-T41-I045    type=invoice            scored 6/7  1.25s
FATURA-T41-I046    type=invoice            scored 6/7  1.20s
FATURA-T41-I047    type=invoice            scored 6/7  1.11s
FATURA-T41-I048    type=invoice            scored 5/6  1.17s
FATURA-T41-I049    type=invoice            scored 6/7  1.15s
FATURA-T41-I050    type=invoice            scored 6/7  1.21s
FATURA-T41-I051    type=invoice            scored 6/7  1.22s
FATURA-T41-I052    type=invoice            scored 5/6  1.16s
FATURA-T41-I053    type=invoice            scored 6/7  1.27s
FATURA-T41-I054    type=invoice            scored 5/6  1.25s
FATURA-T41-I055    type=invoice            scored 6/7  1.24s
FATURA-T41-I056    type=invoice            scored 5/6  1.18s
FATURA-T41-I057    type=invoice            scored 6/7  1.11s
FATURA-T41-I058    type=invoice            scored 6/7  1.25s
FATURA-T41-I059    type=invoice            scored 5/6  1.11s
FATURA-T41-I060    type=invoice            scored 6/7  1.27s
FATURA-T41-I061    type=invoice            scored 6/7  1.29s
FATURA-T41-I062    type=invoice            scored 6/7  1.19s
FATURA-T41-I063    type=invoice            scored 6/7  1.14s
FATURA-T41-I064    type=invoice            scored 6/7  1.07s
FATURA-T41-I065    type=invoice            scored 6/7  1.29s
FATURA-T41-I066    type=invoice            scored 6/7  1.17s
FATURA-T41-I067    type=invoice            scored 6/7  1.22s
FATURA-T41-I068    type=invoice            scored 6/7  1.32s
FATURA-T41-I069    type=invoice            scored 6/7  1.12s
FATURA-T41-I070    type=invoice            scored 6/7  1.20s
FATURA-T41-I071    type=invoice            scored 6/7  1.48s
FATURA-T41-I072    type=invoice            scored 6/7  1.44s
FATURA-T41-I073    type=invoice            scored 5/6  1.25s
FATURA-T41-I074    type=invoice            scored 6/7  1.15s
FATURA-T41-I075    type=invoice            scored 5/6  1.16s
FATURA-T41-I076    type=invoice            scored 6/7  1.19s
FATURA-T41-I077    type=invoice            scored 6/7  1.09s
FATURA-T41-I078    type=invoice            scored 6/7  1.28s
FATURA-T41-I079    type=invoice            scored 6/7  1.04s
FATURA-T41-I080    type=invoice            scored 6/7  1.28s
FATURA-T41-I081    type=invoice            scored 6/7  1.01s
FATURA-T41-I082    type=invoice            scored 5/6  1.11s
FATURA-T41-I083    type=invoice            scored 6/7  1.24s
FATURA-T41-I084    type=invoice            scored 6/7  1.14s
FATURA-T41-I085    type=invoice            scored 6/7  1.08s
FATURA-T41-I086    type=invoice            scored 6/7  1.19s
FATURA-T41-I087    type=invoice            scored 6/7  1.19s
FATURA-T41-I088    type=invoice            scored 6/7  1.11s
FATURA-T41-I089    type=invoice            scored 6/7  1.13s
FATURA-T41-I090    type=invoice            scored 5/6  1.20s
FATURA-T41-I091    type=invoice            scored 6/7  1.21s
FATURA-T41-I092    type=invoice            scored 6/7  1.30s
FATURA-T41-I093    type=invoice            scored 5/6  1.20s
FATURA-T41-I094    type=invoice            scored 6/7  1.14s
FATURA-T41-I095    type=invoice            scored 6/7  1.18s
FATURA-T41-I096    type=invoice            scored 6/7  1.19s
FATURA-T41-I097    type=invoice            scored 6/7  1.08s
FATURA-T41-I098    type=invoice            scored 5/6  1.24s
FATURA-T41-I099    type=invoice            scored 6/7  1.19s
FATURA-T41-I100    type=invoice            scored 5/6  1.17s
FATURA-T41-I101    type=invoice            scored 6/7  1.17s
FATURA-T41-I102    type=invoice            scored 6/7  1.26s
FATURA-T41-I103    type=invoice            scored 6/7  1.07s
FATURA-T41-I104    type=invoice            scored 6/7  1.14s
FATURA-T41-I105    type=invoice            scored 5/6  1.21s
FATURA-T41-I106    type=invoice            scored 6/7  1.23s
FATURA-T41-I107    type=invoice            scored 5/6  1.24s
FATURA-T41-I108    type=invoice            scored 5/6  1.21s
FATURA-T41-I109    type=invoice            scored 5/6  1.22s
FATURA-T41-I110    type=invoice            scored 5/6  1.18s
FATURA-T41-I111    type=invoice            scored 6/7  1.33s
FATURA-T41-I112    type=invoice            scored 6/7  1.14s
FATURA-T41-I113    type=invoice            scored 6/7  1.18s
FATURA-T41-I114    type=invoice            scored 6/7  1.08s
FATURA-T41-I115    type=invoice            scored 6/7  1.22s
FATURA-T41-I116    type=invoice            scored 6/7  1.25s
FATURA-T41-I117    type=invoice            scored 6/7  1.02s
FATURA-T41-I118    type=invoice            scored 6/7  1.35s
FATURA-T41-I119    type=invoice            scored 5/6  1.26s
FATURA-T41-I120    type=invoice            scored 6/7  1.35s
FATURA-T41-I121    type=invoice            scored 6/7  1.10s
FATURA-T41-I122    type=invoice            scored 6/7  1.18s
FATURA-T41-I123    type=invoice            scored 6/7  1.25s
FATURA-T41-I124    type=invoice            scored 5/6  1.14s
FATURA-T41-I125    type=invoice            scored 5/6  1.25s
FATURA-T41-I126    type=invoice            scored 5/6  1.31s
FATURA-T41-I127    type=invoice            scored 5/6  1.24s
FATURA-T41-I128    type=invoice            scored 6/7  1.24s
FATURA-T41-I129    type=invoice            scored 5/6  1.22s
FATURA-T41-I130    type=invoice            scored 6/7  1.23s
FATURA-T41-I131    type=invoice            scored 6/7  1.14s
FATURA-T41-I132    type=invoice            scored 6/7  1.21s
FATURA-T41-I133    type=invoice            scored 5/6  1.21s
FATURA-T41-I134    type=invoice            scored 6/7  1.25s
FATURA-T41-I135    type=invoice            scored 6/7  1.17s
FATURA-T41-I136    type=invoice            scored 6/7  1.08s
FATURA-T41-I137    type=invoice            scored 5/6  1.03s
FATURA-T41-I138    type=invoice            scored 6/7  1.27s
FATURA-T41-I139    type=invoice            scored 5/6  1.37s
FATURA-T41-I140    type=invoice            scored 5/6  1.06s
FATURA-T41-I141    type=invoice            scored 6/7  1.20s
FATURA-T41-I142    type=invoice            scored 5/6  1.20s
FATURA-T41-I143    type=invoice            scored 6/7  1.12s
FATURA-T41-I144    type=invoice            scored 6/7  1.25s
FATURA-T41-I145    type=invoice            scored 5/6  1.16s
FATURA-T41-I146    type=invoice            scored 5/6  1.21s
FATURA-T41-I147    type=invoice            scored 5/6  1.16s
FATURA-T41-I148    type=invoice            scored 6/7  1.22s
FATURA-T41-I149    type=invoice            scored 5/6  1.24s
FATURA-T42-I000    type=invoice            scored 6/6  1.02s
FATURA-T42-I001    type=invoice            scored 6/6  1.09s
FATURA-T42-I002    type=invoice            scored 6/6  1.07s
FATURA-T42-I003    type=invoice            scored 6/6  1.04s
FATURA-T42-I004    type=invoice            scored 6/6  1.08s
FATURA-T42-I005    type=invoice            scored 6/6  0.96s
FATURA-T42-I006    type=invoice            scored 6/6  1.12s
FATURA-T42-I007    type=invoice            scored 6/6  1.00s
FATURA-T42-I008    type=invoice            scored 6/6  1.04s
FATURA-T42-I009    type=invoice            scored 6/6  0.98s
FATURA-T42-I010    type=invoice            scored 6/6  1.12s
FATURA-T42-I011    type=invoice            scored 6/6  1.11s
FATURA-T42-I012    type=invoice            scored 6/6  1.01s
FATURA-T42-I013    type=invoice            scored 6/6  1.02s
FATURA-T42-I014    type=invoice            scored 6/6  1.04s
FATURA-T42-I015    type=invoice            scored 6/6  1.06s
FATURA-T42-I016    type=invoice            scored 6/6  1.08s
FATURA-T42-I017    type=invoice            scored 6/6  1.06s
FATURA-T42-I018    type=invoice            scored 6/6  1.16s
FATURA-T42-I019    type=invoice            scored 6/6  1.17s
FATURA-T42-I020    type=invoice            scored 6/6  1.04s
FATURA-T42-I021    type=invoice            scored 6/6  1.04s
FATURA-T42-I022    type=invoice            scored 6/6  1.03s
FATURA-T42-I023    type=invoice            scored 6/6  1.13s
FATURA-T42-I024    type=invoice            scored 6/6  1.01s
FATURA-T42-I025    type=invoice            scored 6/6  1.03s
FATURA-T42-I026    type=invoice            scored 6/6  1.08s
FATURA-T42-I027    type=invoice            scored 6/6  1.04s
FATURA-T42-I028    type=invoice            scored 6/6  1.04s
FATURA-T42-I029    type=invoice            scored 6/6  1.01s
FATURA-T42-I030    type=invoice            scored 6/6  1.01s
FATURA-T42-I031    type=invoice            scored 6/6  1.11s
FATURA-T42-I032    type=invoice            scored 6/6  0.98s
FATURA-T42-I033    type=invoice            scored 6/6  1.06s
FATURA-T42-I034    type=invoice            scored 6/6  0.99s
FATURA-T42-I035    type=invoice            scored 6/6  1.02s
FATURA-T42-I036    type=invoice            scored 6/6  0.97s
FATURA-T42-I037    type=invoice            scored 6/6  0.98s
FATURA-T42-I038    type=invoice            scored 6/6  1.11s
FATURA-T42-I039    type=invoice            scored 6/6  1.05s
FATURA-T42-I040    type=invoice            scored 6/6  1.11s
FATURA-T42-I041    type=invoice            scored 6/6  1.02s
FATURA-T42-I042    type=invoice            scored 6/6  1.01s
FATURA-T42-I043    type=invoice            scored 6/6  1.06s
FATURA-T42-I044    type=invoice            scored 6/6  1.06s
FATURA-T42-I045    type=invoice            scored 6/6  1.07s
FATURA-T42-I046    type=invoice            scored 6/6  1.10s
FATURA-T42-I047    type=invoice            scored 6/6  1.03s
FATURA-T42-I048    type=invoice            scored 6/6  1.00s
FATURA-T42-I049    type=invoice            scored 6/6  1.10s
FATURA-T42-I050    type=invoice            scored 6/6  1.11s
FATURA-T42-I051    type=invoice            scored 6/6  0.98s
FATURA-T42-I052    type=invoice            scored 6/6  1.06s
FATURA-T42-I053    type=invoice            scored 6/6  1.09s
FATURA-T42-I054    type=invoice            scored 6/6  1.02s
FATURA-T42-I055    type=invoice            scored 6/6  1.16s
FATURA-T42-I056    type=invoice            scored 6/6  1.10s
FATURA-T42-I057    type=invoice            scored 6/6  1.07s
FATURA-T42-I058    type=invoice            scored 6/6  1.07s
FATURA-T42-I059    type=invoice            scored 6/6  1.11s
FATURA-T42-I060    type=invoice            scored 6/6  1.10s
FATURA-T42-I061    type=invoice            scored 6/6  1.07s
FATURA-T42-I062    type=invoice            scored 6/6  1.18s
FATURA-T42-I063    type=invoice            scored 6/6  1.37s
FATURA-T42-I064    type=invoice            scored 6/6  1.40s
FATURA-T42-I065    type=invoice            scored 6/6  1.19s
FATURA-T42-I066    type=invoice            scored 6/6  1.27s
FATURA-T42-I067    type=invoice            scored 6/6  1.26s
FATURA-T42-I068    type=invoice            scored 6/6  1.38s
FATURA-T42-I069    type=invoice            scored 6/6  1.42s
FATURA-T42-I070    type=invoice            scored 6/6  1.31s
FATURA-T42-I071    type=invoice            scored 6/6  1.44s
FATURA-T42-I072    type=invoice            scored 6/6  1.28s
FATURA-T42-I073    type=invoice            scored 6/6  1.14s
FATURA-T42-I074    type=invoice            scored 6/6  1.35s
FATURA-T42-I075    type=invoice            scored 6/6  1.57s
FATURA-T42-I076    type=invoice            scored 6/6  1.47s
FATURA-T42-I077    type=invoice            scored 6/6  1.21s
FATURA-T42-I078    type=invoice            scored 6/6  1.19s
FATURA-T42-I079    type=invoice            scored 6/6  1.23s
FATURA-T42-I080    type=invoice            scored 6/6  1.21s
FATURA-T42-I081    type=invoice            scored 6/6  1.29s
FATURA-T42-I082    type=invoice            scored 6/6  1.20s
FATURA-T42-I083    type=invoice            scored 6/6  1.14s
FATURA-T42-I084    type=invoice            scored 6/6  1.14s
FATURA-T42-I085    type=invoice            scored 6/6  1.14s
FATURA-T42-I086    type=invoice            scored 6/6  1.10s
FATURA-T42-I087    type=invoice            scored 6/6  1.05s
FATURA-T42-I088    type=invoice            scored 6/6  1.00s
FATURA-T42-I089    type=invoice            scored 6/6  1.17s
FATURA-T42-I090    type=invoice            scored 6/6  1.22s
FATURA-T42-I091    type=invoice            scored 6/6  1.30s
FATURA-T42-I092    type=invoice            scored 6/6  1.29s
FATURA-T42-I093    type=invoice            scored 6/6  1.21s
FATURA-T42-I094    type=invoice            scored 6/6  1.22s
FATURA-T42-I095    type=invoice            scored 6/6  1.27s
FATURA-T42-I096    type=invoice            scored 6/6  1.33s
FATURA-T42-I097    type=invoice            scored 6/6  1.23s
FATURA-T42-I098    type=invoice            scored 6/6  1.10s
FATURA-T42-I099    type=invoice            scored 6/6  1.19s
FATURA-T42-I100    type=invoice            scored 6/6  1.12s
FATURA-T42-I101    type=invoice            scored 6/6  1.31s
FATURA-T42-I102    type=invoice            scored 6/6  1.26s
FATURA-T42-I103    type=invoice            scored 6/6  1.20s
FATURA-T42-I104    type=invoice            scored 6/6  1.02s
FATURA-T42-I105    type=invoice            scored 6/6  1.12s
FATURA-T42-I106    type=invoice            scored 6/6  1.22s
FATURA-T42-I107    type=invoice            scored 6/6  1.21s
FATURA-T42-I108    type=invoice            scored 6/6  1.14s
FATURA-T42-I109    type=invoice            scored 6/6  1.08s
FATURA-T42-I110    type=invoice            scored 6/6  1.38s
FATURA-T42-I111    type=invoice            scored 6/6  1.26s
FATURA-T42-I112    type=invoice            scored 6/6  1.20s
FATURA-T42-I113    type=invoice            scored 6/6  1.04s
FATURA-T42-I114    type=invoice            scored 6/6  1.13s
FATURA-T42-I115    type=invoice            scored 6/6  1.10s
FATURA-T42-I116    type=invoice            scored 6/6  1.05s
FATURA-T42-I117    type=invoice            scored 6/6  1.08s
FATURA-T42-I118    type=invoice            scored 6/6  1.21s
FATURA-T42-I119    type=invoice            scored 6/6  1.03s
FATURA-T42-I120    type=invoice            scored 6/6  1.06s
FATURA-T42-I121    type=invoice            scored 6/6  1.03s
FATURA-T42-I122    type=invoice            scored 6/6  1.02s
FATURA-T42-I123    type=invoice            scored 6/6  1.11s
FATURA-T42-I124    type=invoice            scored 6/6  1.16s
FATURA-T42-I125    type=invoice            scored 6/6  1.13s
FATURA-T42-I126    type=invoice            scored 6/6  1.02s
FATURA-T42-I127    type=invoice            scored 6/6  0.99s
FATURA-T42-I128    type=invoice            scored 6/6  1.13s
FATURA-T42-I129    type=invoice            scored 6/6  1.14s
FATURA-T42-I130    type=invoice            scored 6/6  1.11s
FATURA-T42-I131    type=invoice            scored 6/6  1.05s
FATURA-T42-I132    type=invoice            scored 6/6  0.99s
FATURA-T42-I133    type=invoice            scored 6/6  1.10s
FATURA-T42-I134    type=invoice            scored 6/6  1.06s
FATURA-T42-I135    type=invoice            scored 6/6  1.02s
FATURA-T42-I136    type=invoice            scored 6/6  1.01s
FATURA-T42-I137    type=invoice            scored 6/6  1.04s
FATURA-T42-I138    type=invoice            scored 6/6  1.05s
FATURA-T42-I139    type=invoice            scored 6/6  1.03s
FATURA-T42-I140    type=invoice            scored 6/6  1.10s
FATURA-T42-I141    type=invoice            scored 6/6  1.03s
FATURA-T42-I142    type=invoice            scored 6/6  1.08s
FATURA-T42-I143    type=invoice            scored 6/6  1.03s
FATURA-T42-I144    type=invoice            scored 6/6  1.11s
FATURA-T42-I145    type=invoice            scored 6/6  1.05s
FATURA-T42-I146    type=invoice            scored 6/6  1.07s
FATURA-T42-I147    type=invoice            scored 6/6  1.03s
FATURA-T42-I148    type=invoice            scored 6/6  1.13s
FATURA-T42-I149    type=invoice            scored 6/6  1.03s
FATURA-T43-I000    type=invoice            scored 7/7  1.09s
FATURA-T43-I001    type=invoice            scored 7/7  1.08s
FATURA-T43-I002    type=invoice            scored 6/6  1.16s
FATURA-T43-I003    type=invoice            scored 7/7  1.37s
FATURA-T43-I004    type=invoice            scored 7/7  1.17s
FATURA-T43-I005    type=invoice            scored 6/6  1.18s
FATURA-T43-I006    type=invoice            scored 7/7  1.35s
FATURA-T43-I007    type=invoice            scored 7/7  1.54s
FATURA-T43-I008    type=invoice            scored 6/6  1.49s
FATURA-T43-I009    type=invoice            scored 7/7  1.50s
FATURA-T43-I010    type=invoice            scored 7/7  1.62s
FATURA-T43-I011    type=invoice            scored 7/7  1.55s
FATURA-T43-I012    type=invoice            scored 7/7  1.28s
FATURA-T43-I013    type=invoice            scored 7/7  1.36s
FATURA-T43-I014    type=invoice            scored 7/7  1.36s
FATURA-T43-I015    type=invoice            scored 7/7  1.45s
FATURA-T43-I016    type=invoice            scored 6/6  1.51s
FATURA-T43-I017    type=invoice            scored 7/7  1.54s
FATURA-T43-I018    type=invoice            scored 5/6  1.68s
FATURA-T43-I019    type=invoice            scored 7/7  1.84s
FATURA-T43-I020    type=invoice            scored 7/7  1.85s
FATURA-T43-I021    type=invoice            scored 6/6  1.47s
FATURA-T43-I022    type=invoice            scored 6/6  1.32s
FATURA-T43-I023    type=invoice            scored 6/6  1.26s
FATURA-T43-I024    type=invoice            scored 7/7  1.24s
FATURA-T43-I025    type=invoice            scored 7/7  1.18s
FATURA-T43-I026    type=invoice            scored 7/7  1.13s
FATURA-T43-I027    type=invoice            scored 7/7  1.22s
FATURA-T43-I028    type=invoice            scored 7/7  1.14s
FATURA-T43-I029    type=invoice            scored 6/6  1.25s
FATURA-T43-I030    type=invoice            scored 6/6  1.21s
FATURA-T43-I031    type=invoice            scored 6/6  1.17s
FATURA-T43-I032    type=invoice            scored 7/7  1.32s
FATURA-T43-I033    type=invoice            scored 7/7  1.22s
FATURA-T43-I034    type=invoice            scored 6/6  1.16s
FATURA-T43-I035    type=invoice            scored 6/6  1.19s
FATURA-T43-I036    type=invoice            scored 6/6  1.24s
FATURA-T43-I037    type=invoice            scored 6/6  1.09s
FATURA-T43-I038    type=invoice            scored 6/6  1.25s
FATURA-T43-I039    type=invoice            scored 6/6  1.32s
FATURA-T43-I040    type=invoice            scored 7/7  1.23s
FATURA-T43-I041    type=invoice            scored 7/7  1.10s
FATURA-T43-I042    type=invoice            scored 7/7  1.15s
FATURA-T43-I043    type=invoice            scored 6/6  1.17s
FATURA-T43-I044    type=invoice            scored 7/7  1.10s
FATURA-T43-I045    type=invoice            scored 7/7  1.19s
FATURA-T43-I046    type=invoice            scored 6/6  1.14s
FATURA-T43-I047    type=invoice            scored 7/7  1.12s
FATURA-T43-I048    type=invoice            scored 7/7  1.17s
FATURA-T43-I049    type=invoice            scored 7/7  1.16s
FATURA-T43-I050    type=invoice            scored 7/7  1.18s
FATURA-T43-I051    type=invoice            scored 6/6  1.18s
FATURA-T43-I052    type=invoice            scored 7/7  1.25s
FATURA-T43-I053    type=invoice            scored 7/7  1.21s
FATURA-T43-I054    type=invoice            scored 7/7  1.15s
FATURA-T43-I055    type=invoice            scored 7/7  1.13s
FATURA-T43-I056    type=invoice            scored 7/7  1.23s
FATURA-T43-I057    type=invoice            scored 6/7  1.24s
FATURA-T43-I058    type=invoice            scored 7/7  1.23s
FATURA-T43-I059    type=invoice            scored 7/7  1.29s
FATURA-T43-I060    type=invoice            scored 7/7  1.18s
FATURA-T43-I061    type=invoice            scored 7/7  1.26s
FATURA-T43-I062    type=invoice            scored 7/7  1.15s
FATURA-T43-I063    type=invoice            scored 7/7  1.10s
FATURA-T43-I064    type=invoice            scored 7/7  1.15s
FATURA-T43-I065    type=invoice            scored 6/6  1.21s
FATURA-T43-I066    type=invoice            scored 6/6  1.18s
FATURA-T43-I067    type=invoice            scored 7/7  1.14s
FATURA-T43-I068    type=invoice            scored 7/7  1.24s
FATURA-T43-I069    type=invoice            scored 7/7  1.16s
FATURA-T43-I070    type=invoice            scored 7/7  1.16s
FATURA-T43-I071    type=invoice            scored 7/7  1.23s
FATURA-T43-I072    type=invoice            scored 7/7  1.15s
FATURA-T43-I073    type=invoice            scored 6/7  1.29s
FATURA-T43-I074    type=invoice            scored 6/6  1.13s
FATURA-T43-I075    type=invoice            scored 7/7  1.09s
FATURA-T43-I076    type=invoice            scored 7/7  1.18s
FATURA-T43-I077    type=invoice            scored 6/6  1.16s
FATURA-T43-I078    type=invoice            scored 7/7  1.14s
FATURA-T43-I079    type=invoice            scored 6/6  1.14s
FATURA-T43-I080    type=invoice            scored 7/7  1.14s
FATURA-T43-I081    type=invoice            scored 7/7  1.21s
FATURA-T43-I082    type=invoice            scored 7/7  1.17s
FATURA-T43-I083    type=invoice            scored 7/7  1.18s
FATURA-T43-I084    type=invoice            scored 7/7  1.17s
FATURA-T43-I085    type=invoice            scored 7/7  1.13s
FATURA-T43-I086    type=invoice            scored 7/7  1.15s
FATURA-T43-I087    type=invoice            scored 7/7  1.15s
FATURA-T43-I088    type=invoice            scored 6/6  1.20s
FATURA-T43-I089    type=invoice            scored 6/6  1.28s
FATURA-T43-I090    type=invoice            scored 7/7  1.32s
FATURA-T43-I091    type=invoice            scored 6/6  1.30s
FATURA-T43-I092    type=invoice            scored 6/7  1.14s
FATURA-T43-I093    type=invoice            scored 6/6  1.30s
FATURA-T43-I094    type=invoice            scored 6/6  1.14s
FATURA-T43-I095    type=invoice            scored 6/6  1.17s
FATURA-T43-I096    type=invoice            scored 6/6  1.11s
FATURA-T43-I097    type=invoice            scored 7/7  1.32s
FATURA-T43-I098    type=invoice            scored 7/7  1.84s
FATURA-T43-I099    type=invoice            scored 7/7  1.61s
FATURA-T43-I100    type=invoice            scored 6/6  1.53s
FATURA-T43-I101    type=invoice            scored 6/6  1.90s
FATURA-T43-I102    type=invoice            scored 7/7  1.90s
FATURA-T43-I103    type=invoice            scored 7/7  1.36s
FATURA-T43-I104    type=invoice            scored 7/7  1.60s
FATURA-T43-I105    type=invoice            scored 7/7  1.31s
FATURA-T43-I106    type=invoice            scored 6/6  1.34s
FATURA-T43-I107    type=invoice            scored 7/7  1.29s
FATURA-T43-I108    type=invoice            scored 7/7  1.64s
FATURA-T43-I109    type=invoice            scored 7/7  1.45s
FATURA-T43-I110    type=invoice            scored 6/7  1.55s
FATURA-T43-I111    type=invoice            scored 6/6  1.76s
FATURA-T43-I112    type=invoice            scored 6/6  1.53s
FATURA-T43-I113    type=invoice            scored 6/6  1.34s
FATURA-T43-I114    type=invoice            scored 6/6  1.47s
FATURA-T43-I115    type=invoice            scored 6/6  1.39s
FATURA-T43-I116    type=invoice            scored 7/7  1.35s
FATURA-T43-I117    type=invoice            scored 7/7  1.30s
FATURA-T43-I118    type=invoice            scored 7/7  1.24s
FATURA-T43-I119    type=invoice            scored 7/7  1.16s
FATURA-T43-I120    type=invoice            scored 7/7  1.26s
FATURA-T43-I121    type=invoice            scored 7/7  1.20s
FATURA-T43-I122    type=invoice            scored 7/7  1.38s
FATURA-T43-I123    type=invoice            scored 6/6  1.44s
FATURA-T43-I124    type=invoice            scored 7/7  1.26s
FATURA-T43-I125    type=invoice            scored 7/7  1.31s
FATURA-T43-I126    type=invoice            scored 7/7  1.10s
FATURA-T43-I127    type=invoice            scored 7/7  1.32s
FATURA-T43-I128    type=invoice            scored 7/7  1.30s
FATURA-T43-I129    type=invoice            scored 7/7  1.38s
FATURA-T43-I130    type=invoice            scored 7/7  1.24s
FATURA-T43-I131    type=invoice            scored 7/7  1.19s
FATURA-T43-I132    type=invoice            scored 7/7  1.35s
FATURA-T43-I133    type=invoice            scored 7/7  1.18s
FATURA-T43-I134    type=invoice            scored 7/7  1.19s
FATURA-T43-I135    type=invoice            scored 6/6  1.30s
FATURA-T43-I136    type=invoice            scored 6/7  1.17s
FATURA-T43-I137    type=invoice            scored 7/7  1.23s
FATURA-T43-I138    type=invoice            scored 7/7  1.31s
FATURA-T43-I139    type=invoice            scored 7/7  1.33s
FATURA-T43-I140    type=invoice            scored 6/6  1.31s
FATURA-T43-I141    type=invoice            scored 7/7  1.29s
FATURA-T43-I142    type=invoice            scored 6/6  1.40s
FATURA-T43-I143    type=invoice            scored 7/7  1.27s
FATURA-T43-I144    type=invoice            scored 6/6  1.24s
FATURA-T43-I145    type=invoice            scored 7/7  1.18s
FATURA-T43-I146    type=invoice            scored 7/7  1.13s
FATURA-T43-I147    type=invoice            scored 6/6  1.20s
FATURA-T43-I148    type=invoice            scored 7/7  1.21s
FATURA-T43-I149    type=invoice            scored 7/7  1.22s
FATURA-T44-I000    type=invoice            scored 7/7  1.09s
FATURA-T44-I001    type=invoice            scored 7/7  1.07s
FATURA-T44-I002    type=invoice            scored 7/7  1.15s
FATURA-T44-I003    type=invoice            scored 7/7  1.19s
FATURA-T44-I004    type=invoice            scored 6/6  1.55s
FATURA-T44-I005    type=invoice            scored 7/7  1.55s
FATURA-T44-I006    type=invoice            scored 7/7  1.27s
FATURA-T44-I007    type=invoice            scored 7/7  1.27s
FATURA-T44-I008    type=invoice            scored 6/6  1.19s
FATURA-T44-I009    type=invoice            scored 7/7  1.49s
FATURA-T44-I010    type=invoice            scored 7/7  1.14s
FATURA-T44-I011    type=invoice            scored 7/7  1.13s
FATURA-T44-I012    type=invoice            scored 6/6  1.11s
FATURA-T44-I013    type=invoice            scored 7/7  1.26s
FATURA-T44-I014    type=invoice            scored 7/7  1.14s
FATURA-T44-I015    type=invoice            scored 7/7  1.11s
FATURA-T44-I016    type=invoice            scored 7/7  1.08s
FATURA-T44-I017    type=invoice            scored 7/7  1.29s
FATURA-T44-I018    type=invoice            scored 6/6  1.48s
FATURA-T44-I019    type=invoice            scored 7/7  1.60s
FATURA-T44-I020    type=invoice            scored 6/6  1.09s
FATURA-T44-I021    type=invoice            scored 7/7  1.06s
FATURA-T44-I022    type=invoice            scored 7/7  1.08s
FATURA-T44-I023    type=invoice            scored 6/6  1.04s
FATURA-T44-I024    type=invoice            scored 6/6  1.16s
FATURA-T44-I025    type=invoice            scored 7/7  1.05s
FATURA-T44-I026    type=invoice            scored 7/7  1.09s
FATURA-T44-I027    type=invoice            scored 7/7  1.13s
FATURA-T44-I028    type=invoice            scored 6/6  1.20s
FATURA-T44-I029    type=invoice            scored 7/7  1.03s
FATURA-T44-I030    type=invoice            scored 6/6  1.06s
FATURA-T44-I031    type=invoice            scored 7/7  1.06s
FATURA-T44-I032    type=invoice            scored 7/7  1.07s
FATURA-T44-I033    type=invoice            scored 7/7  1.17s
FATURA-T44-I034    type=invoice            scored 7/7  1.06s
FATURA-T44-I035    type=invoice            scored 6/6  1.04s
FATURA-T44-I036    type=invoice            scored 7/7  1.31s
FATURA-T44-I037    type=invoice            scored 7/7  1.12s
FATURA-T44-I038    type=invoice            scored 6/6  1.14s
FATURA-T44-I039    type=invoice            scored 7/7  1.09s
FATURA-T44-I040    type=invoice            scored 7/7  1.15s
FATURA-T44-I041    type=invoice            scored 7/7  1.05s
FATURA-T44-I042    type=invoice            scored 7/7  1.22s
FATURA-T44-I043    type=invoice            scored 6/6  1.04s
FATURA-T44-I044    type=invoice            scored 7/7  1.15s
FATURA-T44-I045    type=invoice            scored 7/7  1.29s
FATURA-T44-I046    type=invoice            scored 6/6  1.18s
FATURA-T44-I047    type=invoice            scored 6/6  1.12s
FATURA-T44-I048    type=invoice            scored 7/7  1.19s
FATURA-T44-I049    type=invoice            scored 7/7  1.02s
FATURA-T44-I050    type=invoice            scored 7/7  1.06s
FATURA-T44-I051    type=invoice            scored 7/7  1.02s
FATURA-T44-I052    type=invoice            scored 7/7  1.04s
FATURA-T44-I053    type=invoice            scored 7/7  1.15s
FATURA-T44-I054    type=invoice            scored 7/7  1.01s
FATURA-T44-I055    type=invoice            scored 7/7  1.09s
FATURA-T44-I056    type=invoice            scored 7/7  1.15s
FATURA-T44-I057    type=invoice            scored 7/7  1.12s
FATURA-T44-I058    type=invoice            scored 7/7  1.02s
FATURA-T44-I059    type=invoice            scored 7/7  1.08s
FATURA-T44-I060    type=invoice            scored 6/6  1.09s
FATURA-T44-I061    type=invoice            scored 7/7  1.09s
FATURA-T44-I062    type=invoice            scored 7/7  1.08s
FATURA-T44-I063    type=invoice            scored 7/7  1.05s
FATURA-T44-I064    type=invoice            scored 7/7  1.08s
FATURA-T44-I065    type=invoice            scored 7/7  1.26s
FATURA-T44-I066    type=invoice            scored 7/7  1.18s
FATURA-T44-I067    type=invoice            scored 7/7  1.13s
FATURA-T44-I068    type=invoice            scored 7/7  0.97s
FATURA-T44-I069    type=invoice            scored 7/7  1.21s
FATURA-T44-I070    type=invoice            scored 7/7  1.72s
FATURA-T44-I071    type=invoice            scored 6/6  1.44s
FATURA-T44-I072    type=invoice            scored 7/7  1.27s
FATURA-T44-I073    type=invoice            scored 6/6  1.29s
FATURA-T44-I074    type=invoice            scored 6/6  1.28s
FATURA-T44-I075    type=invoice            scored 6/6  1.30s
FATURA-T44-I076    type=invoice            scored 6/6  1.18s
FATURA-T44-I077    type=invoice            scored 7/7  1.33s
FATURA-T44-I078    type=invoice            scored 6/6  1.23s
FATURA-T44-I079    type=invoice            scored 7/7  1.29s
FATURA-T44-I080    type=invoice            scored 7/7  1.40s
FATURA-T44-I081    type=invoice            scored 6/6  1.35s
FATURA-T44-I082    type=invoice            scored 6/6  1.33s
FATURA-T44-I083    type=invoice            scored 7/7  1.57s
FATURA-T44-I084    type=invoice            scored 7/7  1.43s
FATURA-T44-I085    type=invoice            scored 6/6  1.34s
FATURA-T44-I086    type=invoice            scored 6/6  1.19s
FATURA-T44-I087    type=invoice            scored 7/7  1.88s
FATURA-T44-I088    type=invoice            scored 7/7  1.20s
FATURA-T44-I089    type=invoice            scored 7/7  1.33s
FATURA-T44-I090    type=invoice            scored 7/7  1.21s
FATURA-T44-I091    type=invoice            scored 7/7  1.44s
FATURA-T44-I092    type=invoice            scored 6/6  1.38s
FATURA-T44-I093    type=invoice            scored 7/7  1.22s
FATURA-T44-I094    type=invoice            scored 6/6  1.07s
FATURA-T44-I095    type=invoice            scored 6/6  1.21s
FATURA-T44-I096    type=invoice            scored 6/6  1.20s
FATURA-T44-I097    type=invoice            scored 6/6  1.12s
FATURA-T44-I098    type=invoice            scored 6/6  1.23s
FATURA-T44-I099    type=invoice            scored 7/7  1.22s
FATURA-T44-I100    type=invoice            scored 7/7  1.49s
FATURA-T44-I101    type=invoice            scored 7/7  1.09s
FATURA-T44-I102    type=invoice            scored 7/7  1.07s
FATURA-T44-I103    type=invoice            scored 7/7  1.07s
FATURA-T44-I104    type=invoice            scored 6/6  1.04s
FATURA-T44-I105    type=invoice            scored 7/7  1.04s
FATURA-T44-I106    type=invoice            scored 7/7  1.03s
FATURA-T44-I107    type=invoice            scored 7/7  1.10s
FATURA-T44-I108    type=invoice            scored 6/6  1.12s
FATURA-T44-I109    type=invoice            scored 6/6  1.06s
FATURA-T44-I110    type=invoice            scored 7/7  1.09s
FATURA-T44-I111    type=invoice            scored 7/7  1.10s
FATURA-T44-I112    type=invoice            scored 7/7  1.15s
FATURA-T44-I113    type=invoice            scored 7/7  1.11s
FATURA-T44-I114    type=invoice            scored 7/7  1.15s
FATURA-T44-I115    type=invoice            scored 7/7  1.04s
FATURA-T44-I116    type=invoice            scored 7/7  1.20s
FATURA-T44-I117    type=invoice            scored 7/7  1.26s
FATURA-T44-I118    type=invoice            scored 7/7  1.09s
FATURA-T44-I119    type=invoice            scored 6/6  1.31s
FATURA-T44-I120    type=invoice            scored 6/6  1.17s
FATURA-T44-I121    type=invoice            scored 7/7  1.08s
FATURA-T44-I122    type=invoice            scored 7/7  1.03s
FATURA-T44-I123    type=invoice            scored 7/7  1.01s
FATURA-T44-I124    type=invoice            scored 7/7  1.09s
FATURA-T44-I125    type=invoice            scored 6/6  1.13s
FATURA-T44-I126    type=invoice            scored 6/6  1.01s
FATURA-T44-I127    type=invoice            scored 7/7  1.02s
FATURA-T44-I128    type=invoice            scored 7/7  1.20s
FATURA-T44-I129    type=invoice            scored 7/7  2.00s
FATURA-T44-I130    type=invoice            scored 6/6  1.89s
FATURA-T44-I131    type=invoice            scored 6/6  2.16s
FATURA-T44-I132    type=invoice            scored 7/7  1.99s
FATURA-T44-I133    type=invoice            scored 6/6  1.67s
FATURA-T44-I134    type=invoice            scored 7/7  2.10s
FATURA-T44-I135    type=invoice            scored 7/7  1.74s
FATURA-T44-I136    type=invoice            scored 7/7  2.12s
FATURA-T44-I137    type=invoice            scored 6/6  1.85s
FATURA-T44-I138    type=invoice            scored 6/6  1.91s
FATURA-T44-I139    type=invoice            scored 6/6  1.99s
FATURA-T44-I140    type=invoice            scored 6/6  1.76s
FATURA-T44-I141    type=invoice            scored 7/7  1.88s
FATURA-T44-I142    type=invoice            scored 6/6  2.12s
FATURA-T44-I143    type=invoice            scored 6/6  2.11s
FATURA-T44-I144    type=invoice            scored 6/6  2.03s
FATURA-T44-I145    type=invoice            scored 7/7  1.79s
FATURA-T44-I146    type=invoice            scored 6/6  1.87s
FATURA-T44-I147    type=invoice            scored 7/7  1.86s
FATURA-T44-I148    type=invoice            scored 6/6  1.82s
FATURA-T44-I149    type=invoice            scored 7/7  2.03s
FATURA-T45-I000    type=invoice            scored 4/5  2.42s
FATURA-T45-I001    type=invoice            scored 4/5  2.45s
FATURA-T45-I002    type=invoice            scored 4/5  2.35s
FATURA-T45-I003    type=invoice            scored 4/5  2.08s
FATURA-T45-I004    type=invoice            scored 4/5  2.02s
FATURA-T45-I005    type=invoice            scored 4/5  2.29s
FATURA-T45-I006    type=invoice            scored 4/5  2.05s
FATURA-T45-I007    type=invoice            scored 4/5  2.08s
FATURA-T45-I008    type=invoice            scored 4/5  2.07s
FATURA-T45-I009    type=invoice            scored 4/5  2.15s
FATURA-T45-I010    type=invoice            scored 4/5  1.86s
FATURA-T45-I011    type=invoice            scored 4/5  2.04s
FATURA-T45-I012    type=invoice            scored 4/5  2.08s
FATURA-T45-I013    type=invoice            scored 4/5  2.06s
FATURA-T45-I014    type=invoice            scored 4/5  2.04s
FATURA-T45-I015    type=invoice            scored 4/5  2.09s
FATURA-T45-I016    type=invoice            scored 4/5  1.94s
FATURA-T45-I017    type=invoice            scored 4/5  2.12s
FATURA-T45-I018    type=invoice            scored 4/5  2.10s
FATURA-T45-I019    type=invoice            scored 4/5  1.96s
FATURA-T45-I020    type=invoice            scored 4/5  2.07s
FATURA-T45-I021    type=invoice            scored 4/5  1.91s
FATURA-T45-I022    type=invoice            scored 4/5  2.01s
FATURA-T45-I023    type=invoice            scored 4/5  1.98s
FATURA-T45-I024    type=invoice            scored 4/5  1.96s
FATURA-T45-I025    type=invoice            scored 4/5  2.13s
FATURA-T45-I026    type=invoice            scored 4/5  2.20s
FATURA-T45-I027    type=invoice            scored 4/5  2.32s
FATURA-T45-I028    type=invoice            scored 4/5  2.09s
FATURA-T45-I029    type=invoice            scored 4/5  2.05s
FATURA-T45-I030    type=invoice            scored 4/5  1.76s
FATURA-T45-I031    type=invoice            scored 4/5  2.04s
FATURA-T45-I032    type=invoice            scored 4/5  2.30s
FATURA-T45-I033    type=invoice            scored 4/5  2.43s
FATURA-T45-I034    type=invoice            scored 4/5  2.20s
FATURA-T45-I035    type=invoice            scored 4/5  2.14s
FATURA-T45-I036    type=invoice            scored 4/5  2.49s
FATURA-T45-I037    type=invoice            scored 4/5  2.01s
FATURA-T45-I038    type=invoice            scored 4/5  2.23s
FATURA-T45-I039    type=invoice            scored 4/5  2.39s
FATURA-T45-I040    type=invoice            scored 4/5  2.30s
FATURA-T45-I041    type=invoice            scored 4/5  2.14s
FATURA-T45-I042    type=invoice            scored 4/5  2.14s
FATURA-T45-I043    type=invoice            scored 4/5  2.42s
FATURA-T45-I044    type=invoice            scored 4/5  2.12s
FATURA-T45-I045    type=invoice            scored 4/5  2.03s
FATURA-T45-I046    type=invoice            scored 4/5  2.14s
FATURA-T45-I047    type=invoice            scored 4/5  1.87s
FATURA-T45-I048    type=invoice            scored 4/5  2.09s
FATURA-T45-I049    type=invoice            scored 4/5  2.42s
FATURA-T45-I050    type=invoice            scored 4/5  2.11s
FATURA-T45-I051    type=invoice            scored 4/5  2.45s
FATURA-T45-I052    type=invoice            scored 4/5  2.31s
FATURA-T45-I053    type=invoice            scored 4/5  2.17s
FATURA-T45-I054    type=invoice            scored 4/5  2.11s
FATURA-T45-I055    type=invoice            scored 4/5  2.00s
FATURA-T45-I056    type=invoice            scored 4/5  2.36s
FATURA-T45-I057    type=invoice            scored 4/5  2.31s
FATURA-T45-I058    type=invoice            scored 4/5  2.08s
FATURA-T45-I059    type=invoice            scored 4/5  2.08s
FATURA-T45-I060    type=invoice            scored 4/5  2.11s
FATURA-T45-I061    type=invoice            scored 4/5  2.04s
FATURA-T45-I062    type=invoice            scored 4/5  2.19s
FATURA-T45-I063    type=invoice            scored 4/5  2.06s
FATURA-T45-I064    type=invoice            scored 4/5  1.85s
FATURA-T45-I065    type=invoice            scored 4/5  2.33s
FATURA-T45-I066    type=invoice            scored 4/5  2.26s
FATURA-T45-I067    type=invoice            scored 4/5  2.25s
FATURA-T45-I068    type=invoice            scored 4/5  2.13s
FATURA-T45-I069    type=invoice            scored 4/5  2.24s
FATURA-T45-I070    type=invoice            scored 4/5  2.15s
FATURA-T45-I071    type=invoice            scored 4/5  1.96s
FATURA-T45-I072    type=invoice            scored 4/5  2.02s
FATURA-T45-I073    type=invoice            scored 4/5  2.18s
FATURA-T45-I074    type=invoice            scored 4/5  2.08s
FATURA-T45-I075    type=invoice            scored 4/5  2.08s
FATURA-T45-I076    type=invoice            scored 4/5  2.04s
FATURA-T45-I077    type=invoice            scored 4/5  1.81s
FATURA-T45-I078    type=invoice            scored 4/5  2.27s
FATURA-T45-I079    type=invoice            scored 4/5  1.96s
FATURA-T45-I080    type=invoice            scored 4/5  2.12s
FATURA-T45-I081    type=invoice            scored 4/5  2.00s
FATURA-T45-I082    type=invoice            scored 4/5  1.99s
FATURA-T45-I083    type=invoice            scored 4/5  2.12s
FATURA-T45-I084    type=invoice            scored 4/5  2.31s
FATURA-T45-I085    type=invoice            scored 4/5  2.36s
FATURA-T45-I086    type=invoice            scored 4/5  2.64s
FATURA-T45-I087    type=invoice            scored 4/5  2.10s
FATURA-T45-I088    type=invoice            scored 4/5  2.43s
FATURA-T45-I089    type=invoice            scored 4/5  2.08s
FATURA-T45-I090    type=invoice            scored 4/5  2.03s
FATURA-T45-I091    type=invoice            scored 4/5  2.34s
FATURA-T45-I092    type=invoice            scored 4/5  2.09s
FATURA-T45-I093    type=invoice            scored 4/5  2.32s
FATURA-T45-I094    type=invoice            scored 4/5  2.13s
FATURA-T45-I095    type=invoice            scored 4/5  1.72s
FATURA-T45-I096    type=invoice            scored 4/5  2.19s
FATURA-T45-I097    type=invoice            scored 4/5  1.98s
FATURA-T45-I098    type=invoice            scored 4/5  2.21s
FATURA-T45-I099    type=invoice            scored 4/5  1.91s
FATURA-T45-I100    type=invoice            scored 4/5  2.32s
FATURA-T45-I101    type=invoice            scored 4/5  1.51s
FATURA-T45-I102    type=invoice            scored 4/5  1.97s
FATURA-T45-I103    type=invoice            scored 4/5  2.07s
FATURA-T45-I104    type=invoice            scored 4/5  2.09s
FATURA-T45-I105    type=invoice            scored 4/5  2.24s
FATURA-T45-I106    type=invoice            scored 4/5  2.32s
FATURA-T45-I107    type=invoice            scored 4/5  1.95s
FATURA-T45-I108    type=invoice            scored 4/5  2.26s
FATURA-T45-I109    type=invoice            scored 4/5  2.12s
FATURA-T45-I110    type=invoice            scored 4/5  2.24s
FATURA-T45-I111    type=invoice            scored 4/5  2.21s
FATURA-T45-I112    type=invoice            scored 4/5  2.34s
FATURA-T45-I113    type=invoice            scored 4/5  2.06s
FATURA-T45-I114    type=invoice            scored 4/5  2.12s
FATURA-T45-I115    type=invoice            scored 4/5  1.94s
FATURA-T45-I116    type=invoice            scored 4/5  2.07s
FATURA-T45-I117    type=invoice            scored 4/5  2.08s
FATURA-T45-I118    type=invoice            scored 4/5  2.28s
FATURA-T45-I119    type=invoice            scored 4/5  2.12s
FATURA-T45-I120    type=invoice            scored 4/5  2.15s
FATURA-T45-I121    type=invoice            scored 4/5  1.86s
FATURA-T45-I122    type=invoice            scored 3/5  2.06s
FATURA-T45-I123    type=invoice            scored 4/5  2.05s
FATURA-T45-I124    type=invoice            scored 4/5  2.24s
FATURA-T45-I125    type=invoice            scored 4/5  2.07s
FATURA-T45-I126    type=invoice            scored 4/5  2.19s
FATURA-T45-I127    type=invoice            scored 4/5  1.99s
FATURA-T45-I128    type=invoice            scored 4/5  2.25s
FATURA-T45-I129    type=invoice            scored 4/5  2.22s
FATURA-T45-I130    type=invoice            scored 4/5  2.13s
FATURA-T45-I131    type=invoice            scored 4/5  2.26s
FATURA-T45-I132    type=invoice            scored 4/5  2.38s
FATURA-T45-I133    type=invoice            scored 4/5  2.04s
FATURA-T45-I134    type=invoice            scored 4/5  1.98s
FATURA-T45-I135    type=invoice            scored 4/5  2.03s
FATURA-T45-I136    type=invoice            scored 4/5  2.02s
FATURA-T45-I137    type=invoice            scored 4/5  2.21s
FATURA-T45-I138    type=invoice            scored 4/5  2.40s
FATURA-T45-I139    type=invoice            scored 4/5  2.66s
FATURA-T45-I140    type=invoice            scored 4/5  2.38s
FATURA-T45-I141    type=invoice            scored 4/5  2.16s
FATURA-T45-I142    type=invoice            scored 4/5  2.45s
FATURA-T45-I143    type=invoice            scored 4/5  2.62s
FATURA-T45-I144    type=invoice            scored 3/5  2.33s
FATURA-T45-I145    type=invoice            scored 4/5  2.46s
FATURA-T45-I146    type=invoice            scored 4/5  2.20s
FATURA-T45-I147    type=invoice            scored 4/5  2.39s
FATURA-T45-I148    type=invoice            scored 4/5  1.96s
FATURA-T45-I149    type=invoice            scored 4/5  2.20s
FATURA-T46-I000    type=invoice            scored 7/8  2.14s
FATURA-T46-I001    type=invoice            scored 7/8  2.41s
FATURA-T46-I002    type=invoice            scored 7/8  1.93s
FATURA-T46-I003    type=invoice            scored 7/8  1.99s
FATURA-T46-I004    type=invoice            scored 7/8  2.24s
FATURA-T46-I005    type=invoice            scored 7/8  2.19s
FATURA-T46-I006    type=invoice            scored 7/8  2.50s
FATURA-T46-I007    type=invoice            scored 7/8  1.97s
FATURA-T46-I008    type=invoice            scored 7/8  2.26s
FATURA-T46-I009    type=invoice            scored 7/8  1.79s
FATURA-T46-I010    type=invoice            scored 7/8  2.04s
FATURA-T46-I011    type=invoice            scored 7/8  2.01s
FATURA-T46-I012    type=invoice            scored 7/8  2.35s
FATURA-T46-I013    type=invoice            scored 7/8  2.25s
FATURA-T46-I014    type=invoice            scored 7/8  1.99s
FATURA-T46-I015    type=invoice            scored 7/8  2.24s
FATURA-T46-I016    type=invoice            scored 7/8  2.10s
FATURA-T46-I017    type=invoice            scored 6/8  2.15s
FATURA-T46-I018    type=invoice            scored 7/8  2.39s
FATURA-T46-I019    type=invoice            scored 7/8  2.22s
FATURA-T46-I020    type=invoice            scored 7/8  2.34s
FATURA-T46-I021    type=invoice            scored 7/8  2.26s
FATURA-T46-I022    type=invoice            scored 7/8  1.98s
FATURA-T46-I023    type=invoice            scored 7/8  2.36s
FATURA-T46-I024    type=invoice            scored 7/8  2.00s
FATURA-T46-I025    type=invoice            scored 7/8  2.22s
FATURA-T46-I026    type=invoice            scored 7/8  2.41s
FATURA-T46-I027    type=invoice            scored 7/8  2.34s
FATURA-T46-I028    type=invoice            scored 7/8  2.13s
FATURA-T46-I029    type=invoice            scored 7/8  2.34s
FATURA-T46-I030    type=invoice            scored 7/8  2.20s
FATURA-T46-I031    type=invoice            scored 7/8  2.00s
FATURA-T46-I032    type=invoice            scored 7/8  2.08s
FATURA-T46-I033    type=invoice            scored 7/8  2.35s
FATURA-T46-I034    type=invoice            scored 7/8  2.69s
FATURA-T46-I035    type=invoice            scored 7/8  2.48s
FATURA-T46-I036    type=invoice            scored 7/8  2.27s
FATURA-T46-I037    type=invoice            scored 7/8  2.36s
FATURA-T46-I038    type=invoice            scored 7/8  2.39s
FATURA-T46-I039    type=invoice            scored 7/8  2.48s
FATURA-T46-I040    type=invoice            scored 7/8  2.52s
FATURA-T46-I041    type=invoice            scored 7/8  2.23s
FATURA-T46-I042    type=invoice            scored 7/8  2.04s
FATURA-T46-I043    type=invoice            scored 7/8  2.20s
FATURA-T46-I044    type=invoice            scored 7/8  2.23s
FATURA-T46-I045    type=invoice            scored 7/8  2.28s
FATURA-T46-I046    type=invoice            scored 7/8  2.41s
FATURA-T46-I047    type=invoice            scored 7/8  2.36s
FATURA-T46-I048    type=invoice            scored 7/8  2.42s
FATURA-T46-I049    type=invoice            scored 7/8  2.37s
FATURA-T46-I050    type=invoice            scored 7/8  2.33s
FATURA-T46-I051    type=invoice            scored 7/8  2.46s
FATURA-T46-I052    type=invoice            scored 7/8  2.18s
FATURA-T46-I053    type=invoice            scored 7/8  2.45s
FATURA-T46-I054    type=invoice            scored 7/8  2.54s
FATURA-T46-I055    type=invoice            scored 7/8  2.17s
FATURA-T46-I056    type=invoice            scored 7/8  2.08s
FATURA-T46-I057    type=invoice            scored 7/8  2.16s
FATURA-T46-I058    type=invoice            scored 7/8  1.96s
FATURA-T46-I059    type=invoice            scored 7/8  2.09s
FATURA-T46-I060    type=invoice            scored 7/8  2.49s
FATURA-T46-I061    type=invoice            scored 7/8  2.19s
FATURA-T46-I062    type=invoice            scored 7/8  2.35s
FATURA-T46-I063    type=invoice            scored 7/8  2.26s
FATURA-T46-I064    type=invoice            scored 7/8  2.21s
FATURA-T46-I065    type=invoice            scored 7/8  2.78s
FATURA-T46-I066    type=invoice            scored 7/8  3.44s
FATURA-T46-I067    type=invoice            scored 7/8  3.03s
FATURA-T46-I068    type=invoice            scored 7/8  3.21s
FATURA-T46-I069    type=invoice            scored 7/8  3.37s
FATURA-T46-I070    type=invoice            scored 6/8  2.28s
FATURA-T46-I071    type=invoice            scored 7/8  2.07s
FATURA-T46-I072    type=invoice            scored 7/8  2.26s
FATURA-T46-I073    type=invoice            scored 7/8  2.31s
FATURA-T46-I074    type=invoice            scored 7/8  2.42s
FATURA-T46-I075    type=invoice            scored 7/8  2.28s
FATURA-T46-I076    type=invoice            scored 7/8  2.31s
FATURA-T46-I077    type=invoice            scored 7/8  2.48s
FATURA-T46-I078    type=invoice            scored 7/8  2.34s
FATURA-T46-I079    type=invoice            scored 7/8  2.16s
FATURA-T46-I080    type=invoice            scored 7/8  1.94s
FATURA-T46-I081    type=invoice            scored 7/8  2.40s
FATURA-T46-I082    type=invoice            scored 7/8  2.48s
FATURA-T46-I083    type=invoice            scored 7/8  2.20s
FATURA-T46-I084    type=invoice            scored 6/8  2.37s
FATURA-T46-I085    type=invoice            scored 7/8  2.33s
FATURA-T46-I086    type=invoice            scored 7/8  2.22s
FATURA-T46-I087    type=invoice            scored 7/8  2.22s
FATURA-T46-I088    type=invoice            scored 7/8  2.07s
FATURA-T46-I089    type=invoice            scored 7/8  2.14s
FATURA-T46-I090    type=invoice            scored 7/8  2.43s
FATURA-T46-I091    type=invoice            scored 7/8  2.30s
FATURA-T46-I092    type=invoice            scored 7/8  2.28s
FATURA-T46-I093    type=invoice            scored 7/8  2.30s
FATURA-T46-I094    type=invoice            scored 7/8  2.32s
FATURA-T46-I095    type=invoice            scored 7/8  2.32s
FATURA-T46-I096    type=invoice            scored 7/8  2.22s
FATURA-T46-I097    type=invoice            scored 7/8  2.35s
FATURA-T46-I098    type=invoice            scored 7/8  2.23s
FATURA-T46-I099    type=invoice            scored 7/8  2.12s
FATURA-T46-I100    type=invoice            scored 7/8  2.46s
FATURA-T46-I101    type=invoice            scored 7/8  2.23s
FATURA-T46-I102    type=invoice            scored 7/8  2.34s
FATURA-T46-I103    type=invoice            scored 7/8  2.39s
FATURA-T46-I104    type=invoice            scored 7/8  2.29s
FATURA-T46-I105    type=invoice            scored 7/8  2.50s
FATURA-T46-I106    type=invoice            scored 7/8  2.12s
FATURA-T46-I107    type=invoice            scored 7/8  2.21s
FATURA-T46-I108    type=invoice            scored 7/8  2.47s
FATURA-T46-I109    type=invoice            scored 7/8  2.29s
FATURA-T46-I110    type=invoice            scored 7/8  2.34s
FATURA-T46-I111    type=invoice            scored 7/8  2.17s
FATURA-T46-I112    type=invoice            scored 7/8  2.31s
FATURA-T46-I113    type=invoice            scored 7/8  2.25s
FATURA-T46-I114    type=invoice            scored 7/8  2.07s
FATURA-T46-I115    type=invoice            scored 6/8  2.13s
FATURA-T46-I116    type=invoice            scored 7/8  2.33s
FATURA-T46-I117    type=invoice            scored 5/8  2.35s
FATURA-T46-I118    type=invoice            scored 7/8  2.43s
FATURA-T46-I119    type=invoice            scored 7/8  2.46s
FATURA-T46-I120    type=invoice            scored 7/8  2.20s
FATURA-T46-I121    type=invoice            scored 7/8  2.72s
FATURA-T46-I122    type=invoice            scored 7/8  2.29s
FATURA-T46-I123    type=invoice            scored 7/8  2.44s
FATURA-T46-I124    type=invoice            scored 7/8  2.27s
FATURA-T46-I125    type=invoice            scored 7/8  2.48s
FATURA-T46-I126    type=invoice            scored 7/8  2.33s
FATURA-T46-I127    type=invoice            scored 7/8  2.32s
FATURA-T46-I128    type=invoice            scored 7/8  1.94s
FATURA-T46-I129    type=invoice            scored 7/8  2.29s
FATURA-T46-I130    type=invoice            scored 7/8  2.24s
FATURA-T46-I131    type=invoice            scored 7/8  2.36s
FATURA-T46-I132    type=invoice            scored 7/8  2.29s
FATURA-T46-I133    type=invoice            scored 7/8  2.22s
FATURA-T46-I134    type=invoice            scored 7/8  2.04s
FATURA-T46-I135    type=invoice            scored 7/8  2.34s
FATURA-T46-I136    type=invoice            scored 6/8  2.31s
FATURA-T46-I137    type=invoice            scored 7/8  2.30s
FATURA-T46-I138    type=invoice            scored 7/8  2.40s
FATURA-T46-I139    type=invoice            scored 7/8  2.29s
FATURA-T46-I140    type=invoice            scored 7/8  1.91s
FATURA-T46-I141    type=invoice            scored 7/8  2.17s
FATURA-T46-I142    type=invoice            scored 7/8  2.16s
FATURA-T46-I143    type=invoice            scored 7/8  2.44s
FATURA-T46-I144    type=invoice            scored 7/8  2.43s
FATURA-T46-I145    type=invoice            scored 7/8  2.13s
FATURA-T46-I146    type=invoice            scored 7/8  2.12s
FATURA-T46-I147    type=invoice            scored 7/8  2.01s
FATURA-T46-I148    type=invoice            scored 7/8  1.94s
FATURA-T46-I149    type=invoice            scored 7/8  2.25s
FATURA-T47-I000    type=invoice            scored 7/7  1.89s
FATURA-T47-I001    type=invoice            scored 7/7  1.62s
FATURA-T47-I002    type=invoice            scored 7/7  1.91s
FATURA-T47-I003    type=invoice            scored 7/7  1.86s
FATURA-T47-I004    type=invoice            scored 7/7  2.00s
FATURA-T47-I005    type=invoice            scored 7/7  1.66s
FATURA-T47-I006    type=invoice            scored 6/6  1.88s
FATURA-T47-I007    type=invoice            scored 7/7  1.63s
FATURA-T47-I008    type=invoice            scored 7/7  1.78s
FATURA-T47-I009    type=invoice            scored 7/7  1.95s
FATURA-T47-I010    type=invoice            scored 6/6  2.24s
FATURA-T47-I011    type=invoice            scored 7/7  1.83s
FATURA-T47-I012    type=invoice            scored 7/7  2.23s
FATURA-T47-I013    type=invoice            scored 6/6  1.70s
FATURA-T47-I014    type=invoice            scored 7/7  1.85s
FATURA-T47-I015    type=invoice            scored 7/7  1.89s
FATURA-T47-I016    type=invoice            scored 7/7  1.86s
FATURA-T47-I017    type=invoice            scored 7/7  1.62s
FATURA-T47-I018    type=invoice            scored 7/7  1.73s
FATURA-T47-I019    type=invoice            scored 7/7  1.61s
FATURA-T47-I020    type=invoice            scored 7/7  1.64s
FATURA-T47-I021    type=invoice            scored 6/6  1.62s
FATURA-T47-I022    type=invoice            scored 6/6  1.93s
FATURA-T47-I023    type=invoice            scored 7/7  1.83s
FATURA-T47-I024    type=invoice            scored 7/7  2.02s
FATURA-T47-I025    type=invoice            scored 6/6  1.60s
FATURA-T47-I026    type=invoice            scored 7/7  1.92s
FATURA-T47-I027    type=invoice            scored 7/7  1.94s
FATURA-T47-I028    type=invoice            scored 6/6  1.76s
FATURA-T47-I029    type=invoice            scored 6/6  1.98s
FATURA-T47-I030    type=invoice            scored 7/7  1.85s
FATURA-T47-I031    type=invoice            scored 7/7  2.15s
FATURA-T47-I032    type=invoice            scored 7/7  1.83s
FATURA-T47-I033    type=invoice            scored 6/6  2.36s
FATURA-T47-I034    type=invoice            scored 6/6  1.96s
FATURA-T47-I035    type=invoice            scored 6/6  2.19s
FATURA-T47-I036    type=invoice            scored 7/7  2.01s
FATURA-T47-I037    type=invoice            scored 6/6  1.98s
FATURA-T47-I038    type=invoice            scored 7/7  2.23s
FATURA-T47-I039    type=invoice            scored 7/7  2.17s
FATURA-T47-I040    type=invoice            scored 7/7  2.15s
FATURA-T47-I041    type=invoice            scored 7/7  1.78s
FATURA-T47-I042    type=invoice            scored 7/7  1.77s
FATURA-T47-I043    type=invoice            scored 7/7  1.89s
FATURA-T47-I044    type=invoice            scored 7/7  2.15s
FATURA-T47-I045    type=invoice            scored 7/7  1.80s
FATURA-T47-I046    type=invoice            scored 7/7  2.25s
FATURA-T47-I047    type=invoice            scored 7/7  1.95s
FATURA-T47-I048    type=invoice            scored 6/6  1.72s
FATURA-T47-I049    type=invoice            scored 7/7  2.07s
FATURA-T47-I050    type=invoice            scored 7/7  2.05s
FATURA-T47-I051    type=invoice            scored 7/7  1.81s
FATURA-T47-I052    type=invoice            scored 7/7  1.52s
FATURA-T47-I053    type=invoice            scored 6/6  1.80s
FATURA-T47-I054    type=invoice            scored 6/6  1.87s
FATURA-T47-I055    type=invoice            scored 7/7  1.70s
FATURA-T47-I056    type=invoice            scored 7/7  1.70s
FATURA-T47-I057    type=invoice            scored 7/7  1.81s
FATURA-T47-I058    type=invoice            scored 6/6  1.83s
FATURA-T47-I059    type=invoice            scored 6/6  1.88s
FATURA-T47-I060    type=invoice            scored 7/7  1.90s
FATURA-T47-I061    type=invoice            scored 7/7  1.76s
FATURA-T47-I062    type=invoice            scored 7/7  1.86s
FATURA-T47-I063    type=invoice            scored 6/6  1.84s
FATURA-T47-I064    type=invoice            scored 7/7  1.84s
FATURA-T47-I065    type=invoice            scored 6/6  1.81s
FATURA-T47-I066    type=invoice            scored 6/6  1.75s
FATURA-T47-I067    type=invoice            scored 7/7  1.89s
FATURA-T47-I068    type=invoice            scored 7/7  1.72s
FATURA-T47-I069    type=invoice            scored 7/7  1.97s
FATURA-T47-I070    type=invoice            scored 7/7  1.80s
FATURA-T47-I071    type=invoice            scored 7/7  2.01s
FATURA-T47-I072    type=invoice            scored 7/7  1.84s
FATURA-T47-I073    type=invoice            scored 7/7  1.97s
FATURA-T47-I074    type=invoice            scored 7/7  1.74s
FATURA-T47-I075    type=invoice            scored 7/7  1.86s
FATURA-T47-I076    type=invoice            scored 7/7  1.81s
FATURA-T47-I077    type=invoice            scored 6/6  1.60s
FATURA-T47-I078    type=invoice            scored 7/7  1.66s
FATURA-T47-I079    type=invoice            scored 6/6  2.09s
FATURA-T47-I080    type=invoice            scored 6/6  2.15s
FATURA-T47-I081    type=invoice            scored 6/6  2.01s
FATURA-T47-I082    type=invoice            scored 7/7  1.77s
FATURA-T47-I083    type=invoice            scored 7/7  1.75s
FATURA-T47-I084    type=invoice            scored 7/7  1.99s
FATURA-T47-I085    type=invoice            scored 7/7  1.95s
FATURA-T47-I086    type=invoice            scored 7/7  2.11s
FATURA-T47-I087    type=invoice            scored 7/7  2.08s
FATURA-T47-I088    type=invoice            scored 6/6  2.11s
FATURA-T47-I089    type=invoice            scored 6/6  1.91s
FATURA-T47-I090    type=invoice            scored 6/6  1.83s
FATURA-T47-I091    type=invoice            scored 7/7  1.88s
FATURA-T47-I092    type=invoice            scored 6/6  1.95s
FATURA-T47-I093    type=invoice            scored 7/7  2.19s
FATURA-T47-I094    type=invoice            scored 6/6  1.93s
FATURA-T47-I095    type=invoice            scored 6/6  2.01s
FATURA-T47-I096    type=invoice            scored 7/7  1.71s
FATURA-T47-I097    type=invoice            scored 6/6  2.02s
FATURA-T47-I098    type=invoice            scored 6/6  1.80s
FATURA-T47-I099    type=invoice            scored 7/7  1.80s
FATURA-T47-I100    type=invoice            scored 7/7  1.95s
FATURA-T47-I101    type=invoice            scored 6/6  1.71s
FATURA-T47-I102    type=invoice            scored 7/7  1.73s
FATURA-T47-I103    type=invoice            scored 7/7  1.88s
FATURA-T47-I104    type=invoice            scored 7/7  2.12s
FATURA-T47-I105    type=invoice            scored 7/7  1.94s
FATURA-T47-I106    type=invoice            scored 7/7  1.81s
FATURA-T47-I107    type=invoice            scored 7/7  2.05s
FATURA-T47-I108    type=invoice            scored 6/6  2.09s
FATURA-T47-I109    type=invoice            scored 7/7  1.97s
FATURA-T47-I110    type=invoice            scored 7/7  2.01s
FATURA-T47-I111    type=invoice            scored 6/6  1.98s
FATURA-T47-I112    type=invoice            scored 7/7  1.90s
FATURA-T47-I113    type=invoice            scored 7/7  1.88s
FATURA-T47-I114    type=invoice            scored 7/7  2.14s
FATURA-T47-I115    type=invoice            scored 6/6  1.75s
FATURA-T47-I116    type=invoice            scored 6/6  1.51s
FATURA-T47-I117    type=invoice            scored 6/6  1.78s
FATURA-T47-I118    type=invoice            scored 7/7  1.63s
FATURA-T47-I119    type=invoice            scored 7/7  1.96s
FATURA-T47-I120    type=invoice            scored 7/7  1.93s
FATURA-T47-I121    type=invoice            scored 7/7  2.38s
FATURA-T47-I122    type=invoice            scored 7/7  2.22s
FATURA-T47-I123    type=invoice            scored 6/6  2.15s
FATURA-T47-I124    type=invoice            scored 7/7  2.02s
FATURA-T47-I125    type=invoice            scored 7/7  2.16s
FATURA-T47-I126    type=invoice            scored 7/7  1.88s
FATURA-T47-I127    type=invoice            scored 7/7  1.76s
FATURA-T47-I128    type=invoice            scored 7/7  1.97s
FATURA-T47-I129    type=invoice            scored 7/7  2.13s
FATURA-T47-I130    type=invoice            scored 7/7  1.71s
FATURA-T47-I131    type=invoice            scored 7/7  2.14s
FATURA-T47-I132    type=invoice            scored 6/6  1.91s
FATURA-T47-I133    type=invoice            scored 7/7  1.84s
FATURA-T47-I134    type=invoice            scored 6/6  1.84s
FATURA-T47-I135    type=invoice            scored 7/7  2.15s
FATURA-T47-I136    type=invoice            scored 7/7  1.78s
FATURA-T47-I137    type=invoice            scored 7/7  2.11s
FATURA-T47-I138    type=invoice            scored 6/6  2.09s
FATURA-T47-I139    type=invoice            scored 7/7  1.87s
FATURA-T47-I140    type=invoice            scored 7/7  2.03s
FATURA-T47-I141    type=invoice            scored 7/7  2.13s
FATURA-T47-I142    type=invoice            scored 7/7  1.89s
FATURA-T47-I143    type=invoice            scored 6/6  2.17s
FATURA-T47-I144    type=invoice            scored 7/7  2.07s
FATURA-T47-I145    type=invoice            scored 6/6  2.17s
FATURA-T47-I146    type=invoice            scored 7/7  2.15s
FATURA-T47-I147    type=invoice            scored 7/7  2.23s
FATURA-T47-I148    type=invoice            scored 7/7  2.05s
FATURA-T47-I149    type=invoice            scored 7/7  2.17s
FATURA-T48-I000    type=invoice            scored 6/7  2.50s
FATURA-T48-I001    type=invoice            scored 6/7  2.43s
FATURA-T48-I002    type=invoice            scored 6/7  2.51s
FATURA-T48-I003    type=invoice            scored 6/7  2.32s
FATURA-T48-I004    type=invoice            scored 6/7  2.62s
FATURA-T48-I005    type=invoice            scored 6/7  2.54s
FATURA-T48-I006    type=invoice            scored 5/6  2.47s
FATURA-T48-I007    type=invoice            scored 6/7  2.60s
FATURA-T48-I008    type=invoice            scored 6/7  2.44s
FATURA-T48-I009    type=invoice            scored 5/6  2.44s
FATURA-T48-I010    type=invoice            scored 5/6  2.64s
FATURA-T48-I011    type=invoice            scored 6/7  2.72s
FATURA-T48-I012    type=invoice            scored 5/6  2.59s
FATURA-T48-I013    type=invoice            scored 6/7  2.80s
FATURA-T48-I014    type=invoice            scored 6/7  2.39s
FATURA-T48-I015    type=invoice            scored 6/7  2.40s
FATURA-T48-I016    type=invoice            scored 5/6  2.52s
FATURA-T48-I017    type=invoice            scored 6/7  2.71s
FATURA-T48-I018    type=invoice            scored 6/7  2.62s
FATURA-T48-I019    type=invoice            scored 5/6  2.41s
FATURA-T48-I020    type=invoice            scored 5/6  2.69s
FATURA-T48-I021    type=invoice            scored 5/6  2.56s
FATURA-T48-I022    type=invoice            scored 5/7  2.54s
FATURA-T48-I023    type=invoice            scored 6/7  2.64s
FATURA-T48-I024    type=invoice            scored 5/6  2.42s
FATURA-T48-I025    type=invoice            scored 6/7  2.29s
FATURA-T48-I026    type=invoice            scored 5/6  2.76s
FATURA-T48-I027    type=invoice            scored 6/7  2.35s
FATURA-T48-I028    type=invoice            scored 6/7  2.62s
FATURA-T48-I029    type=invoice            scored 5/6  2.57s
FATURA-T48-I030    type=invoice            scored 5/6  2.49s
FATURA-T48-I031    type=invoice            scored 6/7  2.41s
FATURA-T48-I032    type=invoice            scored 6/7  2.72s
FATURA-T48-I033    type=invoice            scored 5/6  2.28s
FATURA-T48-I034    type=invoice            scored 6/7  2.24s
FATURA-T48-I035    type=invoice            scored 6/7  2.38s
FATURA-T48-I036    type=invoice            scored 6/7  2.45s
FATURA-T48-I037    type=invoice            scored 5/6  2.33s
FATURA-T48-I038    type=invoice            scored 5/6  2.50s
FATURA-T48-I039    type=invoice            scored 6/7  2.43s
FATURA-T48-I040    type=invoice            scored 5/7  2.37s
FATURA-T48-I041    type=invoice            scored 5/6  2.76s
FATURA-T48-I042    type=invoice            scored 6/7  2.46s
FATURA-T48-I043    type=invoice            scored 5/6  2.54s
FATURA-T48-I044    type=invoice            scored 6/7  2.53s
FATURA-T48-I045    type=invoice            scored 6/7  2.87s
FATURA-T48-I046    type=invoice            scored 6/7  2.78s
FATURA-T48-I047    type=invoice            scored 5/6  2.23s
FATURA-T48-I048    type=invoice            scored 5/6  2.36s
FATURA-T48-I049    type=invoice            scored 6/7  2.35s
FATURA-T48-I050    type=invoice            scored 6/7  2.64s
FATURA-T48-I051    type=invoice            scored 5/6  2.82s
FATURA-T48-I052    type=invoice            scored 5/6  2.93s
FATURA-T48-I053    type=invoice            scored 5/6  2.43s
FATURA-T48-I054    type=invoice            scored 5/6  2.46s
FATURA-T48-I055    type=invoice            scored 6/7  2.43s
FATURA-T48-I056    type=invoice            scored 6/7  2.75s
FATURA-T48-I057    type=invoice            scored 6/7  2.75s
FATURA-T48-I058    type=invoice            scored 6/7  2.87s
FATURA-T48-I059    type=invoice            scored 4/6  2.81s
FATURA-T48-I060    type=invoice            scored 6/7  2.88s
FATURA-T48-I061    type=invoice            scored 6/7  2.49s
FATURA-T48-I062    type=invoice            scored 5/6  2.55s
FATURA-T48-I063    type=invoice            scored 5/6  2.53s
FATURA-T48-I064    type=invoice            scored 6/7  2.40s
FATURA-T48-I065    type=invoice            scored 5/6  2.45s
FATURA-T48-I066    type=invoice            scored 6/7  2.32s
FATURA-T48-I067    type=invoice            scored 5/6  2.51s
FATURA-T48-I068    type=invoice            scored 6/7  2.28s
FATURA-T48-I069    type=invoice            scored 6/7  2.32s
FATURA-T48-I070    type=invoice            scored 5/6  2.35s
FATURA-T48-I071    type=invoice            scored 5/6  2.32s
FATURA-T48-I072    type=invoice            scored 5/6  2.44s
FATURA-T48-I073    type=invoice            scored 5/6  2.65s
FATURA-T48-I074    type=invoice            scored 6/7  2.50s
FATURA-T48-I075    type=invoice            scored 6/7  2.50s
FATURA-T48-I076    type=invoice            scored 5/6  2.54s
FATURA-T48-I077    type=invoice            scored 6/7  2.46s
FATURA-T48-I078    type=invoice            scored 6/7  2.38s
FATURA-T48-I079    type=invoice            scored 6/7  2.15s
FATURA-T48-I080    type=invoice            scored 6/7  2.44s
FATURA-T48-I081    type=invoice            scored 6/7  2.40s
FATURA-T48-I082    type=invoice            scored 6/7  2.17s
FATURA-T48-I083    type=invoice            scored 6/7  2.70s
FATURA-T48-I084    type=invoice            scored 6/7  2.47s
FATURA-T48-I085    type=invoice            scored 6/7  2.54s
FATURA-T48-I086    type=invoice            scored 6/7  2.47s
FATURA-T48-I087    type=invoice            scored 6/7  2.49s
FATURA-T48-I088    type=invoice            scored 5/6  2.33s
FATURA-T48-I089    type=invoice            scored 6/7  2.23s
FATURA-T48-I090    type=invoice            scored 6/7  2.24s
FATURA-T48-I091    type=invoice            scored 5/6  2.61s
FATURA-T48-I092    type=invoice            scored 6/7  2.61s
FATURA-T48-I093    type=invoice            scored 6/7  2.39s
FATURA-T48-I094    type=invoice            scored 5/6  2.31s
FATURA-T48-I095    type=invoice            scored 6/7  2.62s
FATURA-T48-I096    type=invoice            scored 6/7  2.44s
FATURA-T48-I097    type=invoice            scored 6/7  2.43s
FATURA-T48-I098    type=invoice            scored 6/7  2.60s
FATURA-T48-I099    type=invoice            scored 6/7  2.45s
FATURA-T48-I100    type=invoice            scored 5/6  2.24s
FATURA-T48-I101    type=invoice            scored 6/7  2.15s
FATURA-T48-I102    type=invoice            scored 6/7  2.20s
FATURA-T48-I103    type=invoice            scored 6/7  2.23s
FATURA-T48-I104    type=invoice            scored 6/7  2.52s
FATURA-T48-I105    type=invoice            scored 5/6  2.15s
FATURA-T48-I106    type=invoice            scored 6/7  2.30s
FATURA-T48-I107    type=invoice            scored 6/7  2.17s
FATURA-T48-I108    type=invoice            scored 5/6  2.37s
FATURA-T48-I109    type=invoice            scored 6/7  2.14s
FATURA-T48-I110    type=invoice            scored 6/7  2.53s
FATURA-T48-I111    type=invoice            scored 5/6  2.22s
FATURA-T48-I112    type=invoice            scored 6/7  2.38s
FATURA-T48-I113    type=invoice            scored 6/7  2.38s
FATURA-T48-I114    type=invoice            scored 5/6  2.34s
FATURA-T48-I115    type=invoice            scored 6/7  2.18s
FATURA-T48-I116    type=invoice            scored 6/7  2.31s
FATURA-T48-I117    type=invoice            scored 5/6  2.10s
FATURA-T48-I118    type=invoice            scored 6/7  2.41s
FATURA-T48-I119    type=invoice            scored 5/6  2.34s
FATURA-T48-I120    type=invoice            scored 6/7  2.44s
FATURA-T48-I121    type=invoice            scored 6/7  2.24s
FATURA-T48-I122    type=invoice            scored 6/7  2.15s
FATURA-T48-I123    type=invoice            scored 6/7  2.45s
FATURA-T48-I124    type=invoice            scored 6/7  2.48s
FATURA-T48-I125    type=invoice            scored 5/6  2.16s
FATURA-T48-I126    type=invoice            scored 5/6  2.11s
FATURA-T48-I127    type=invoice            scored 5/6  2.21s
FATURA-T48-I128    type=invoice            scored 6/7  2.04s
FATURA-T48-I129    type=invoice            scored 6/7  2.60s
FATURA-T48-I130    type=invoice            scored 6/7  2.26s
FATURA-T48-I131    type=invoice            scored 5/6  2.15s
FATURA-T48-I132    type=invoice            scored 6/7  2.65s
FATURA-T48-I133    type=invoice            scored 6/7  2.53s
FATURA-T48-I134    type=invoice            scored 6/7  2.45s
FATURA-T48-I135    type=invoice            scored 6/7  2.32s
FATURA-T48-I136    type=invoice            scored 6/7  2.73s
FATURA-T48-I137    type=invoice            scored 6/7  2.46s
FATURA-T48-I138    type=invoice            scored 5/6  2.57s
FATURA-T48-I139    type=invoice            scored 6/7  2.55s
FATURA-T48-I140    type=invoice            scored 6/7  2.53s
FATURA-T48-I141    type=invoice            scored 6/7  2.49s
FATURA-T48-I142    type=invoice            scored 6/7  2.42s
FATURA-T48-I143    type=invoice            scored 6/7  2.80s
FATURA-T48-I144    type=invoice            scored 6/7  2.40s
FATURA-T48-I145    type=invoice            scored 6/7  2.76s
FATURA-T48-I146    type=invoice            scored 5/6  2.69s
FATURA-T48-I147    type=invoice            scored 6/7  2.69s
FATURA-T48-I148    type=invoice            scored 6/7  2.58s
FATURA-T48-I149    type=invoice            scored 5/6  2.68s
FATURA-T49-I000    type=invoice            scored 4/4  2.39s
FATURA-T49-I001    type=invoice            scored 4/4  2.30s
FATURA-T49-I002    type=invoice            scored 4/4  2.39s
FATURA-T49-I003    type=invoice            scored 4/4  2.31s
FATURA-T49-I004    type=invoice            scored 4/4  2.33s
FATURA-T49-I005    type=invoice            scored 4/4  2.37s
FATURA-T49-I006    type=invoice            scored 4/4  2.40s
FATURA-T49-I007    type=invoice            scored 4/4  2.23s
FATURA-T49-I008    type=invoice            scored 4/4  2.15s
FATURA-T49-I009    type=invoice            scored 4/4  2.07s
FATURA-T49-I010    type=invoice            scored 4/4  2.15s
FATURA-T49-I011    type=invoice            scored 4/4  1.97s
FATURA-T49-I012    type=invoice            scored 3/4  2.37s
FATURA-T49-I013    type=invoice            scored 4/4  2.19s
FATURA-T49-I014    type=invoice            scored 4/4  2.26s
FATURA-T49-I015    type=invoice            scored 4/4  2.10s
FATURA-T49-I016    type=invoice            scored 4/4  2.09s
FATURA-T49-I017    type=invoice            scored 4/4  2.20s
FATURA-T49-I018    type=invoice            scored 3/4  2.58s
FATURA-T49-I019    type=invoice            scored 4/4  2.10s
FATURA-T49-I020    type=invoice            scored 4/4  2.44s
FATURA-T49-I021    type=invoice            scored 4/4  2.20s
FATURA-T49-I022    type=invoice            scored 4/4  2.20s
FATURA-T49-I023    type=invoice            scored 4/4  2.67s
FATURA-T49-I024    type=invoice            scored 4/4  2.32s
FATURA-T49-I025    type=invoice            scored 4/4  2.34s
FATURA-T49-I026    type=invoice            scored 4/4  2.30s
FATURA-T49-I027    type=invoice            scored 4/4  2.15s
FATURA-T49-I028    type=invoice            scored 4/4  2.48s
FATURA-T49-I029    type=invoice            scored 4/4  2.16s
FATURA-T49-I030    type=invoice            scored 4/4  2.51s
FATURA-T49-I031    type=invoice            scored 4/4  2.39s
FATURA-T49-I032    type=invoice            scored 4/4  2.16s
FATURA-T49-I033    type=invoice            scored 4/4  2.20s
FATURA-T49-I034    type=invoice            scored 4/4  2.72s
FATURA-T49-I035    type=invoice            scored 4/4  2.35s
FATURA-T49-I036    type=invoice            scored 4/4  2.56s
FATURA-T49-I037    type=invoice            scored 4/4  2.22s
FATURA-T49-I038    type=invoice            scored 4/4  2.10s
FATURA-T49-I039    type=invoice            scored 4/4  2.11s
FATURA-T49-I040    type=invoice            scored 4/4  2.05s
FATURA-T49-I041    type=invoice            scored 4/4  1.99s
FATURA-T49-I042    type=invoice            scored 4/4  2.21s
FATURA-T49-I043    type=invoice            scored 4/4  1.95s
FATURA-T49-I044    type=invoice            scored 4/4  2.09s
FATURA-T49-I045    type=invoice            scored 4/4  1.84s
FATURA-T49-I046    type=invoice            scored 4/4  2.02s
FATURA-T49-I047    type=invoice            scored 4/4  1.93s
FATURA-T49-I048    type=invoice            scored 4/4  2.23s
FATURA-T49-I049    type=invoice            scored 4/4  1.99s
FATURA-T49-I050    type=invoice            scored 4/4  2.07s
FATURA-T49-I051    type=invoice            scored 4/4  2.13s
FATURA-T49-I052    type=invoice            scored 4/4  1.96s
FATURA-T49-I053    type=invoice            scored 4/4  2.14s
FATURA-T49-I054    type=invoice            scored 4/4  1.96s
FATURA-T49-I055    type=invoice            scored 4/4  2.08s
FATURA-T49-I056    type=invoice            scored 4/4  2.33s
FATURA-T49-I057    type=invoice            scored 4/4  2.25s
FATURA-T49-I058    type=invoice            scored 4/4  2.28s
FATURA-T49-I059    type=invoice            scored 4/4  2.09s
FATURA-T49-I060    type=invoice            scored 4/4  2.24s
FATURA-T49-I061    type=invoice            scored 4/4  2.21s
FATURA-T49-I062    type=invoice            scored 4/4  2.18s
FATURA-T49-I063    type=invoice            scored 4/4  2.07s
FATURA-T49-I064    type=invoice            scored 4/4  2.07s
FATURA-T49-I065    type=invoice            scored 4/4  2.15s
FATURA-T49-I066    type=invoice            scored 4/4  2.33s
FATURA-T49-I067    type=invoice            scored 4/4  2.03s
FATURA-T49-I068    type=invoice            scored 4/4  1.99s
FATURA-T49-I069    type=invoice            scored 4/4  2.28s
FATURA-T49-I070    type=invoice            scored 4/4  2.36s
FATURA-T49-I071    type=invoice            scored 4/4  2.11s
FATURA-T49-I072    type=invoice            scored 4/4  2.10s
FATURA-T49-I073    type=invoice            scored 4/4  2.12s
FATURA-T49-I074    type=invoice            scored 4/4  2.06s
FATURA-T49-I075    type=invoice            scored 4/4  2.35s
FATURA-T49-I076    type=invoice            scored 3/4  2.17s
FATURA-T49-I077    type=invoice            scored 4/4  2.15s
FATURA-T49-I078    type=invoice            scored 4/4  2.28s
FATURA-T49-I079    type=invoice            scored 4/4  2.00s
FATURA-T49-I080    type=invoice            scored 4/4  2.38s
FATURA-T49-I081    type=invoice            scored 4/4  2.27s
FATURA-T49-I082    type=invoice            scored 4/4  2.43s
FATURA-T49-I083    type=invoice            scored 4/4  2.24s
FATURA-T49-I084    type=invoice            scored 4/4  2.22s
FATURA-T49-I085    type=invoice            scored 4/4  2.11s
FATURA-T49-I086    type=invoice            scored 4/4  2.06s
FATURA-T49-I087    type=invoice            scored 4/4  2.14s
FATURA-T49-I088    type=invoice            scored 4/4  2.06s
FATURA-T49-I089    type=invoice            scored 4/4  2.18s
FATURA-T49-I090    type=invoice            scored 4/4  2.28s
FATURA-T49-I091    type=invoice            scored 4/4  1.94s
FATURA-T49-I092    type=invoice            scored 4/4  2.03s
FATURA-T49-I093    type=invoice            scored 4/4  1.94s
FATURA-T49-I094    type=invoice            scored 4/4  1.96s
FATURA-T49-I095    type=invoice            scored 4/4  2.16s
FATURA-T49-I096    type=invoice            scored 4/4  2.27s
FATURA-T49-I097    type=invoice            scored 4/4  2.18s
FATURA-T49-I098    type=invoice            scored 4/4  2.02s
FATURA-T49-I099    type=invoice            scored 4/4  2.38s
FATURA-T49-I100    type=invoice            scored 4/4  2.43s
FATURA-T49-I101    type=invoice            scored 4/4  2.80s
FATURA-T49-I102    type=invoice            scored 4/4  3.21s
FATURA-T49-I103    type=invoice            scored 4/4  2.72s
FATURA-T49-I104    type=invoice            scored 4/4  2.27s
FATURA-T49-I105    type=invoice            scored 4/4  2.52s
FATURA-T49-I106    type=invoice            scored 4/4  2.54s
FATURA-T49-I107    type=invoice            scored 4/4  2.25s
FATURA-T49-I108    type=invoice            scored 4/4  2.26s
FATURA-T49-I109    type=invoice            scored 4/4  2.32s
FATURA-T49-I110    type=invoice            scored 4/4  2.51s
FATURA-T49-I111    type=invoice            scored 4/4  2.39s
FATURA-T49-I112    type=invoice            scored 4/4  2.44s
FATURA-T49-I113    type=invoice            scored 4/4  2.42s
FATURA-T49-I114    type=invoice            scored 4/4  2.04s
FATURA-T49-I115    type=invoice            scored 4/4  2.49s
FATURA-T49-I116    type=invoice            scored 4/4  2.27s
FATURA-T49-I117    type=invoice            scored 4/4  1.96s
FATURA-T49-I118    type=invoice            scored 4/4  2.11s
FATURA-T49-I119    type=invoice            scored 4/4  2.09s
FATURA-T49-I120    type=invoice            scored 4/4  2.18s
FATURA-T49-I121    type=invoice            scored 4/4  2.43s
FATURA-T49-I122    type=invoice            scored 4/4  2.20s
FATURA-T49-I123    type=invoice            scored 4/4  2.04s
FATURA-T49-I124    type=invoice            scored 4/4  2.09s
FATURA-T49-I125    type=invoice            scored 4/4  2.15s
FATURA-T49-I126    type=invoice            scored 4/4  1.90s
FATURA-T49-I127    type=invoice            scored 3/4  2.37s
FATURA-T49-I128    type=invoice            scored 4/4  2.15s
FATURA-T49-I129    type=invoice            scored 4/4  2.02s
FATURA-T49-I130    type=invoice            scored 4/4  2.38s
FATURA-T49-I131    type=invoice            scored 4/4  2.17s
FATURA-T49-I132    type=invoice            scored 4/4  2.00s
FATURA-T49-I133    type=invoice            scored 4/4  2.05s
FATURA-T49-I134    type=invoice            scored 4/4  2.10s
FATURA-T49-I135    type=invoice            scored 4/4  2.22s
FATURA-T49-I136    type=invoice            scored 4/4  2.12s
FATURA-T49-I137    type=invoice            scored 4/4  2.34s
FATURA-T49-I138    type=invoice            scored 4/4  2.19s
FATURA-T49-I139    type=invoice            scored 4/4  2.09s
FATURA-T49-I140    type=invoice            scored 4/4  2.43s
FATURA-T49-I141    type=invoice            scored 4/4  2.80s
FATURA-T49-I142    type=invoice            scored 4/4  2.17s
FATURA-T49-I143    type=invoice            scored 4/4  2.31s
FATURA-T49-I144    type=invoice            scored 4/4  2.52s
FATURA-T49-I145    type=invoice            scored 4/4  2.51s
FATURA-T49-I146    type=invoice            scored 4/4  2.48s
FATURA-T49-I147    type=invoice            scored 4/4  2.22s
FATURA-T49-I148    type=invoice            scored 4/4  2.33s
FATURA-T49-I149    type=invoice            scored 4/4  2.67s
FATURA-T50-I000    type=invoice            scored 4/7  2.85s
FATURA-T50-I001    type=invoice            scored 6/6  2.88s
FATURA-T50-I002    type=invoice            scored 4/6  2.88s
FATURA-T50-I003    type=invoice            scored 4/7  2.62s
FATURA-T50-I004    type=invoice            scored 4/7  2.82s
FATURA-T50-I005    type=invoice            scored 4/7  2.69s
FATURA-T50-I006    type=invoice            scored 7/7  2.75s
FATURA-T50-I007    type=invoice            scored 6/6  2.42s
FATURA-T50-I008    type=invoice            scored 6/6  2.20s
FATURA-T50-I009    type=invoice            scored 4/6  3.58s
FATURA-T50-I010    type=invoice            scored 6/6  3.58s
FATURA-T50-I011    type=invoice            scored 7/7  3.07s
FATURA-T50-I012    type=invoice            scored 4/7  2.61s
FATURA-T50-I013    type=invoice            scored 4/6  2.62s
FATURA-T50-I014    type=invoice            scored 4/7  2.83s
FATURA-T50-I015    type=invoice            scored 7/7  2.81s
FATURA-T50-I016    type=invoice            scored 7/7  2.89s
FATURA-T50-I017    type=invoice            scored 4/7  2.75s
FATURA-T50-I018    type=invoice            scored 4/6  3.29s
FATURA-T50-I019    type=invoice            scored 6/6  3.49s
FATURA-T50-I020    type=invoice            scored 4/6  2.67s
FATURA-T50-I021    type=invoice            scored 6/7  2.85s
FATURA-T50-I022    type=invoice            scored 7/7  3.19s
FATURA-T50-I023    type=invoice            scored 4/7  2.48s
FATURA-T50-I024    type=invoice            scored 6/7  2.92s
FATURA-T50-I025    type=invoice            scored 6/6  3.09s
FATURA-T50-I026    type=invoice            scored 4/6  2.74s
FATURA-T50-I027    type=invoice            scored 7/7  3.19s
FATURA-T50-I028    type=invoice            scored 7/7  3.21s
FATURA-T50-I029    type=invoice            scored 4/7  2.82s
FATURA-T50-I030    type=invoice            scored 4/6  2.79s
FATURA-T50-I031    type=invoice            scored 4/7  2.45s
FATURA-T50-I032    type=invoice            scored 7/7  3.19s
FATURA-T50-I033    type=invoice            scored 6/6  2.90s
FATURA-T50-I034    type=invoice            scored 7/7  2.78s
FATURA-T50-I035    type=invoice            scored 6/7  2.75s
FATURA-T50-I036    type=invoice            scored 7/7  2.59s
FATURA-T50-I037    type=invoice            scored 6/6  2.73s
FATURA-T50-I038    type=invoice            scored 7/7  2.73s
FATURA-T50-I039    type=invoice            scored 7/7  2.80s
FATURA-T50-I040    type=invoice            scored 7/7  2.75s
FATURA-T50-I041    type=invoice            scored 7/7  2.73s
FATURA-T50-I042    type=invoice            scored 4/7  2.56s
FATURA-T50-I043    type=invoice            scored 4/7  2.80s
FATURA-T50-I044    type=invoice            scored 7/7  2.67s
FATURA-T50-I045    type=invoice            scored 7/7  2.84s
FATURA-T50-I046    type=invoice            scored 4/6  2.63s
FATURA-T50-I047    type=invoice            scored 6/6  2.87s
FATURA-T50-I048    type=invoice            scored 7/7  2.59s
FATURA-T50-I049    type=invoice            scored 7/7  2.76s
FATURA-T50-I050    type=invoice            scored 4/7  2.56s
FATURA-T50-I051    type=invoice            scored 7/7  2.81s
FATURA-T50-I052    type=invoice            scored 6/6  2.94s
FATURA-T50-I053    type=invoice            scored 7/7  2.87s
FATURA-T50-I054    type=invoice            scored 4/7  2.86s
FATURA-T50-I055    type=invoice            scored 7/7  2.93s
FATURA-T50-I056    type=invoice            scored 6/6  2.71s
FATURA-T50-I057    type=invoice            scored 4/7  2.67s
FATURA-T50-I058    type=invoice            scored 4/7  2.81s
FATURA-T50-I059    type=invoice            scored 6/6  2.94s
FATURA-T50-I060    type=invoice            scored 7/7  2.66s
FATURA-T50-I061    type=invoice            scored 4/7  2.34s
FATURA-T50-I062    type=invoice            scored 4/7  2.45s
FATURA-T50-I063    type=invoice            scored 7/7  2.74s
FATURA-T50-I064    type=invoice            scored 6/6  2.76s
FATURA-T50-I065    type=invoice            scored 7/7  2.98s
FATURA-T50-I066    type=invoice            scored 6/6  2.81s
FATURA-T50-I067    type=invoice            scored 4/7  2.40s
FATURA-T50-I068    type=invoice            scored 7/7  2.90s
FATURA-T50-I069    type=invoice            scored 4/6  2.78s
FATURA-T50-I070    type=invoice            scored 4/6  2.67s
FATURA-T50-I071    type=invoice            scored 4/7  2.51s
FATURA-T50-I072    type=invoice            scored 7/7  2.70s
FATURA-T50-I073    type=invoice            scored 7/7  2.91s
FATURA-T50-I074    type=invoice            scored 7/7  2.79s
FATURA-T50-I075    type=invoice            scored 4/7  2.53s
FATURA-T50-I076    type=invoice            scored 4/7  2.51s
FATURA-T50-I077    type=invoice            scored 6/7  2.46s
FATURA-T50-I078    type=invoice            scored 6/6  2.83s
FATURA-T50-I079    type=invoice            scored 4/6  2.56s
FATURA-T50-I080    type=invoice            scored 4/6  2.55s
FATURA-T50-I081    type=invoice            scored 7/7  3.04s
FATURA-T50-I082    type=invoice            scored 4/6  2.77s
FATURA-T50-I083    type=invoice            scored 7/7  3.09s
FATURA-T50-I084    type=invoice            scored 4/6  2.68s
FATURA-T50-I085    type=invoice            scored 7/7  2.24s
FATURA-T50-I086    type=invoice            scored 7/7  3.30s
FATURA-T50-I087    type=invoice            scored 4/7  2.72s
FATURA-T50-I088    type=invoice            scored 4/6  2.61s
FATURA-T50-I089    type=invoice            scored 4/7  3.05s
FATURA-T50-I090    type=invoice            scored 4/7  2.69s
FATURA-T50-I091    type=invoice            scored 7/7  3.13s
FATURA-T50-I092    type=invoice            scored 7/7  2.87s
FATURA-T50-I093    type=invoice            scored 4/7  2.51s
FATURA-T50-I094    type=invoice            scored 4/7  2.70s
FATURA-T50-I095    type=invoice            scored 7/7  2.65s
FATURA-T50-I096    type=invoice            scored 4/7  2.97s
FATURA-T50-I097    type=invoice            scored 4/7  2.48s
FATURA-T50-I098    type=invoice            scored 6/6  2.80s
FATURA-T50-I099    type=invoice            scored 7/7  2.88s
FATURA-T50-I100    type=invoice            scored 7/7  2.87s
FATURA-T50-I101    type=invoice            scored 3/6  2.76s
FATURA-T50-I102    type=invoice            scored 4/7  2.60s
FATURA-T50-I103    type=invoice            scored 7/7  2.73s
FATURA-T50-I104    type=invoice            scored 4/6  2.72s
FATURA-T50-I105    type=invoice            scored 7/7  2.86s
FATURA-T50-I106    type=invoice            scored 4/7  2.66s
FATURA-T50-I107    type=invoice            scored 4/7  2.84s
FATURA-T50-I108    type=invoice            scored 4/7  2.40s
FATURA-T50-I109    type=invoice            scored 6/6  2.62s
FATURA-T50-I110    type=invoice            scored 4/6  2.54s
FATURA-T50-I111    type=invoice            scored 4/6  2.35s
FATURA-T50-I112    type=invoice            scored 6/6  3.21s
FATURA-T50-I113    type=invoice            scored 4/7  2.54s
FATURA-T50-I114    type=invoice            scored 7/7  3.13s
FATURA-T50-I115    type=invoice            scored 4/7  2.73s
FATURA-T50-I116    type=invoice            scored 7/7  3.09s
FATURA-T50-I117    type=invoice            scored 7/7  2.74s
FATURA-T50-I118    type=invoice            scored 6/6  2.80s
FATURA-T50-I119    type=invoice            scored 7/7  2.74s
FATURA-T50-I120    type=invoice            scored 6/6  2.84s
FATURA-T50-I121    type=invoice            scored 7/7  2.87s
FATURA-T50-I122    type=invoice            scored 4/7  2.33s
FATURA-T50-I123    type=invoice            scored 4/6  1.80s
FATURA-T50-I124    type=invoice            scored 4/7  2.35s
FATURA-T50-I125    type=invoice            scored 7/7  2.79s
FATURA-T50-I126    type=invoice            scored 4/7  2.49s
FATURA-T50-I127    type=invoice            scored 7/7  2.95s
FATURA-T50-I128    type=invoice            scored 4/6  2.78s
FATURA-T50-I129    type=invoice            scored 4/6  2.74s
FATURA-T50-I130    type=invoice            scored 4/7  2.57s
FATURA-T50-I131    type=invoice            scored 7/7  3.14s
FATURA-T50-I132    type=invoice            scored 7/7  2.95s
FATURA-T50-I133    type=invoice            scored 4/7  2.60s
FATURA-T50-I134    type=invoice            scored 4/6  2.96s
FATURA-T50-I135    type=invoice            scored 4/7  2.52s
FATURA-T50-I136    type=invoice            scored 4/7  2.44s
FATURA-T50-I137    type=invoice            scored 4/7  2.79s
FATURA-T50-I138    type=invoice            scored 6/6  2.89s
FATURA-T50-I139    type=invoice            scored 7/7  2.71s
FATURA-T50-I140    type=invoice            scored 7/7  2.76s
FATURA-T50-I141    type=invoice            scored 7/7  2.55s
FATURA-T50-I142    type=invoice            scored 4/7  2.98s
FATURA-T50-I143    type=invoice            scored 7/7  3.25s
FATURA-T50-I144    type=invoice            scored 4/7  3.07s
FATURA-T50-I145    type=invoice            scored 7/7  2.73s
FATURA-T50-I146    type=invoice            scored 6/6  2.93s
FATURA-T50-I147    type=invoice            scored 4/7  2.64s
FATURA-T50-I148    type=invoice            scored 4/6  2.62s
FATURA-T50-I149    type=invoice            scored 7/7  2.88s
```

## Failure Details (3493 fields)

| Document | Field | Outcome | Expected | Found |
| :--- | :--- | :--- | :--- | :--- |
| `FATURA-T01-I082` | `document.due_date` | `missed` | `2006-06-09` | `None` |
| `FATURA-T02-I000` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I001` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I002` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I003` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I004` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I005` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I006` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I007` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I008` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I009` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I010` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I011` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I012` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I013` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I014` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I015` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I016` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I017` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I018` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I019` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I020` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I021` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I022` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I023` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I024` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I025` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I026` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I027` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I028` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I029` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I030` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I031` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I032` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I033` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I034` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I035` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I036` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I037` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I038` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I039` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I040` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I041` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I042` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I043` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I044` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I045` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I046` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I047` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I048` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I049` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I050` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I051` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I052` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I053` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I054` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I055` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I056` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I057` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I058` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I059` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I060` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I061` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I062` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I063` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I064` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I065` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I066` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I067` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I068` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I069` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I070` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I071` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I072` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I073` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I074` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I075` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I076` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I077` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I078` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I079` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I080` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I081` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I082` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I083` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I084` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I085` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I086` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I087` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I088` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I089` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I090` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I091` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I092` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I093` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I094` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I095` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I096` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I097` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I098` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I099` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I100` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I101` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I102` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I103` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I104` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I105` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I106` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I107` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I108` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I109` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I110` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I111` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I112` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I113` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I114` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I115` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I116` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I117` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I118` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I119` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I120` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I121` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I122` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I123` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I124` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I125` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I126` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I127` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I128` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I129` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I130` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I131` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I132` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I133` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I134` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I135` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I136` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I137` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I138` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I139` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I140` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I141` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I142` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I143` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I144` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I145` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I146` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I147` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I148` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T02-I149` | `document.supplier.name` | `missed` | `Barnes, Garcia and Martin` | `None` |
| `FATURA-T03-I036` | `document.due_date` | `missed` | `2017-05-30` | `None` |
| `FATURA-T03-I053` | `document.due_date` | `missed` | `2008-01-09` | `None` |
| `FATURA-T03-I082` | `document.due_date` | `missed` | `2006-05-30` | `None` |
| `FATURA-T03-I113` | `document.due_date` | `missed` | `2022-06-09` | `None` |
| `FATURA-T04-I021` | `document.due_date` | `missed` | `1999-11-09` | `None` |
| `FATURA-T04-I040` | `document.buyer.name` | `wrong_silent` | `Cody Murray` | `Coury Mray` |
| `FATURA-T04-I086` | `document.buyer.name` | `wrong_flagged` | `Paul Jones` | `Paulll nes` |
| `FATURA-T04-I133` | `document.buyer.name` | `wrong_flagged` | `Thomas Torres` | `Tho ss mres` |
| `FATURA-T05-I000` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I001` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I001` | `document.totals.total_excl_tax` | `invalid` | `615.84` | `None` |
| `FATURA-T05-I002` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I003` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I003` | `document.totals.total_excl_tax` | `invalid` | `201.98` | `None` |
| `FATURA-T05-I004` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I005` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I006` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I006` | `document.buyer.name` | `missed` | `Jesse Wagner` | `None` |
| `FATURA-T05-I006` | `document.totals.total_excl_tax` | `invalid` | `193.98` | `None` |
| `FATURA-T05-I007` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I008` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I009` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I010` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I011` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I012` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I013` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I014` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I014` | `document.totals.total_excl_tax` | `invalid` | `198.10` | `None` |
| `FATURA-T05-I015` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I016` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I017` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I017` | `document.totals.total_excl_tax` | `invalid` | `555.32` | `None` |
| `FATURA-T05-I018` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I019` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I020` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I021` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I022` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I022` | `document.totals.total_excl_tax` | `invalid` | `383.13` | `None` |
| `FATURA-T05-I023` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I023` | `document.totals.total_excl_tax` | `invalid` | `530.59` | `None` |
| `FATURA-T05-I024` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I025` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I026` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I026` | `document.totals.total_excl_tax` | `invalid` | `324.60` | `None` |
| `FATURA-T05-I027` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I028` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I029` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I030` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I030` | `document.totals.total_excl_tax` | `invalid` | `564.89` | `None` |
| `FATURA-T05-I031` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I032` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I033` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I034` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I035` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I036` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I037` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I038` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I039` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I040` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I040` | `document.totals.total_excl_tax` | `invalid` | `287.77` | `None` |
| `FATURA-T05-I041` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I042` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I043` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I044` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I045` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I045` | `document.totals.total_excl_tax` | `invalid` | `550.86` | `None` |
| `FATURA-T05-I046` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I047` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I048` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I049` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I050` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I051` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I052` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I053` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I054` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I054` | `document.totals.total_excl_tax` | `invalid` | `348.32` | `None` |
| `FATURA-T05-I055` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I056` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I057` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I058` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I059` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I060` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I061` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I061` | `document.totals.total_excl_tax` | `invalid` | `325.80` | `None` |
| `FATURA-T05-I062` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I063` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I064` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I065` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I065` | `document.totals.total_excl_tax` | `invalid` | `339.64` | `None` |
| `FATURA-T05-I066` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I067` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I068` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I069` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I069` | `document.totals.total_excl_tax` | `invalid` | `390.82` | `None` |
| `FATURA-T05-I070` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I071` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I072` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I073` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I074` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I074` | `document.totals.total_excl_tax` | `invalid` | `437.55` | `None` |
| `FATURA-T05-I075` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I076` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I077` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I078` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I079` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I080` | `document.invoice_number` | `missed` | `4Y3M8d-156` | `None` |
| `FATURA-T05-I080` | `document.invoice_date` | `missed` | `2005-03-16` | `None` |
| `FATURA-T05-I080` | `document.po_reference` | `missed` | `53` | `None` |
| `FATURA-T05-I080` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I080` | `document.buyer.name` | `missed` | `Robert Weaver` | `None` |
| `FATURA-T05-I080` | `document.totals.total_excl_tax` | `missed` | `1037.98` | `None` |
| `FATURA-T05-I080` | `document.totals.total_tax` | `missed` | `45.21` | `None` |
| `FATURA-T05-I080` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T05-I081` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I082` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I083` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I083` | `document.totals.total_tax` | `missed` | `13.97` | `None` |
| `FATURA-T05-I084` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I084` | `document.totals.total_excl_tax` | `invalid` | `202.21` | `None` |
| `FATURA-T05-I085` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I086` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I087` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I087` | `document.totals.total_excl_tax` | `invalid` | `595.68` | `None` |
| `FATURA-T05-I088` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I089` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I089` | `document.totals.total_excl_tax` | `invalid` | `707.98` | `None` |
| `FATURA-T05-I090` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I090` | `document.totals.total_excl_tax` | `invalid` | `530.26` | `None` |
| `FATURA-T05-I091` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I092` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I093` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I094` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I095` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I095` | `document.totals.total_excl_tax` | `invalid` | `829.56` | `None` |
| `FATURA-T05-I096` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I097` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I098` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I099` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I100` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I101` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I102` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I103` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I104` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I104` | `document.totals.total_excl_tax` | `invalid` | `825.02` | `None` |
| `FATURA-T05-I105` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I106` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I107` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I108` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I109` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I110` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I111` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I112` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I112` | `document.totals.total_excl_tax` | `invalid` | `680.79` | `None` |
| `FATURA-T05-I113` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I114` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I115` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I116` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I117` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I118` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I119` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I120` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I120` | `document.totals.total_excl_tax` | `invalid` | `692.89` | `None` |
| `FATURA-T05-I121` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I122` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I123` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I123` | `document.totals.total_excl_tax` | `invalid` | `838.92` | `None` |
| `FATURA-T05-I124` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I124` | `document.totals.total_excl_tax` | `invalid` | `565.14` | `None` |
| `FATURA-T05-I125` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I126` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I127` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I128` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I129` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I129` | `document.totals.total_excl_tax` | `invalid` | `569.45` | `None` |
| `FATURA-T05-I130` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I131` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I132` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I133` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I134` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I134` | `document.totals.total_excl_tax` | `invalid` | `893.96` | `None` |
| `FATURA-T05-I135` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I136` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I136` | `document.totals.total_excl_tax` | `invalid` | `452.81` | `None` |
| `FATURA-T05-I137` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I137` | `document.totals.total_excl_tax` | `invalid` | `916.85` | `None` |
| `FATURA-T05-I138` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I139` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I139` | `document.totals.total_excl_tax` | `invalid` | `135.85` | `None` |
| `FATURA-T05-I140` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I141` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I142` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I142` | `document.totals.total_excl_tax` | `invalid` | `684.12` | `None` |
| `FATURA-T05-I143` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I144` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I145` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I146` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I147` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I147` | `document.totals.total_excl_tax` | `invalid` | `649.83` | `None` |
| `FATURA-T05-I148` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T05-I148` | `document.totals.total_excl_tax` | `invalid` | `835.62` | `None` |
| `FATURA-T05-I149` | `document.supplier.name` | `missed` | `Bailey Group` | `None` |
| `FATURA-T06-I060` | `document.buyer.name` | `missed` | `Todd Lewis` | `None` |
| `FATURA-T06-I066` | `document.invoice_number` | `missed` | `INV/80-84/868` | `None` |
| `FATURA-T06-I124` | `document.buyer.name` | `missed` | `Todd Chang` | `None` |
| `FATURA-T07-I002` | `document.due_date` | `missed` | `2011-09-09` | `None` |
| `FATURA-T07-I122` | `document.invoice_date` | `missed` | `2008-11-09` | `None` |
| `FATURA-T07-I143` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T08-I009` | `document.due_date` | `missed` | `1993-11-09` | `None` |
| `FATURA-T08-I011` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T08-I033` | `document.due_date` | `missed` | `2001-07-09` | `None` |
| `FATURA-T08-I051` | `document.buyer.name` | `missed` | `Mary Walters` | `None` |
| `FATURA-T08-I058` | `document.supplier.name` | `missed` | `Graham, Carrillo and Stark` | `None` |
| `FATURA-T09-I000` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I001` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I002` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I003` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I004` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I005` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I006` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I007` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I008` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I009` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I010` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I011` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I012` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I013` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I014` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I015` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I016` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I017` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I018` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I019` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I020` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I021` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I022` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I023` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I024` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I025` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I026` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I027` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I028` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I029` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I030` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I031` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I032` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I033` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I034` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I035` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I036` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I037` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I038` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I039` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I040` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I041` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I042` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I043` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I044` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I045` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I046` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I047` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I048` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I049` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I050` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I051` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I052` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I053` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I054` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I055` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I056` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I057` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I058` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I059` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I060` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I061` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I062` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I063` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I064` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I065` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I066` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I067` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I068` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I069` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I070` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I071` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I072` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I073` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I074` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I075` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I076` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I077` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I078` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I079` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I080` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I081` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I082` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I083` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I084` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I085` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I086` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I087` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I088` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I089` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I090` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I091` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I092` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I093` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I094` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I095` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I096` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I097` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I098` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I099` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I100` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I101` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I102` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I103` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I104` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I105` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I106` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I107` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I108` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I109` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I110` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I111` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I112` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I113` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I114` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I115` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I116` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I117` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I118` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I119` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I120` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I120` | `document.buyer.name` | `missed` | `Sandra Cantu` | `None` |
| `FATURA-T09-I121` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I122` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I123` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I124` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I125` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I126` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I127` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I128` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I129` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I130` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I131` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I132` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I133` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I134` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I135` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I136` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I137` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I138` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I139` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I140` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I141` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I142` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I143` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I144` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I145` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I146` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I147` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I148` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T09-I149` | `document.supplier.name` | `missed` | `Navarro, Ford and Bryan` | `None` |
| `FATURA-T10-I000` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I001` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I002` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I003` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I004` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I005` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I006` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I007` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I008` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I009` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I010` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I011` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I012` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I013` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I014` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I015` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I016` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I017` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I018` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I019` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I020` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I021` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I022` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I023` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I024` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I025` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I026` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I027` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I028` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I029` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I030` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I031` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I032` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I033` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I034` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I035` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I036` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I037` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I038` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I038` | `document.buyer.name` | `missed` | `Donald Wood` | `None` |
| `FATURA-T10-I039` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I040` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I041` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I042` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I042` | `document.buyer.name` | `missed` | `Todd Valdez` | `None` |
| `FATURA-T10-I043` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I044` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I045` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I046` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I047` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I048` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I049` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I050` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I051` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I052` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I053` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I054` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I055` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I056` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I057` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I058` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I059` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I060` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I061` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I062` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I063` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I064` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I065` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I066` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I067` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I068` | `document.invoice_number` | `missed` | `INV/43-64/174` | `None` |
| `FATURA-T10-I068` | `document.invoice_date` | `missed` | `2004-12-05` | `None` |
| `FATURA-T10-I068` | `document.due_date` | `missed` | `2013-03-06` | `None` |
| `FATURA-T10-I068` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I068` | `document.buyer.name` | `missed` | `Juan Hernandez` | `None` |
| `FATURA-T10-I068` | `document.totals.total_incl_tax` | `missed` | `474.79` | `None` |
| `FATURA-T10-I069` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I070` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I071` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I072` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I073` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I074` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I075` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I076` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I077` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I078` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I079` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I080` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I081` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I082` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I083` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I084` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I085` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I086` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I087` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I088` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I089` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I090` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I091` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I092` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I093` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I094` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I095` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I096` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I097` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I098` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I099` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I100` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I101` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I102` | `document.invoice_number` | `missed` | `INV/43-51/346` | `None` |
| `FATURA-T10-I102` | `document.invoice_date` | `missed` | `2007-07-26` | `None` |
| `FATURA-T10-I102` | `document.due_date` | `missed` | `1998-05-29` | `None` |
| `FATURA-T10-I102` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I102` | `document.buyer.name` | `missed` | `Richard Combs` | `None` |
| `FATURA-T10-I102` | `document.totals.total_incl_tax` | `missed` | `705.26` | `None` |
| `FATURA-T10-I103` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I104` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I105` | `document.invoice_number` | `missed` | `4Y4M8d-044` | `None` |
| `FATURA-T10-I105` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I106` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I107` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I108` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I109` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I110` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I111` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I112` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I113` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I114` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I115` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I116` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I117` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I118` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I119` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I120` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I121` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I122` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I123` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I124` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I125` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I126` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I127` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I128` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I129` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I130` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I131` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I132` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I133` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I134` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I135` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I136` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I137` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I138` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I139` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I140` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I141` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I142` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I143` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I144` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I145` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I146` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I147` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I148` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T10-I149` | `document.supplier.name` | `missed` | `Mclean-Cochran` | `None` |
| `FATURA-T11-I000` | `document.totals.total_incl_tax` | `missed` | `264.25` | `None` |
| `FATURA-T11-I000` | `document.totals.total_tax` | `missed` | `10.26` | `None` |
| `FATURA-T11-I001` | `document.totals.total_incl_tax` | `missed` | `505.92` | `None` |
| `FATURA-T11-I001` | `document.totals.total_tax` | `missed` | `23.40` | `None` |
| `FATURA-T11-I002` | `document.totals.total_incl_tax` | `missed` | `107.54` | `None` |
| `FATURA-T11-I002` | `document.totals.total_tax` | `missed` | `7.23` | `None` |
| `FATURA-T11-I003` | `document.totals.total_incl_tax` | `missed` | `587.05` | `None` |
| `FATURA-T11-I003` | `document.totals.total_tax` | `missed` | `19.48` | `None` |
| `FATURA-T11-I004` | `document.totals.total_incl_tax` | `missed` | `459.11` | `None` |
| `FATURA-T11-I004` | `document.totals.total_tax` | `missed` | `23.44` | `None` |
| `FATURA-T11-I005` | `document.totals.total_incl_tax` | `missed` | `748.33` | `None` |
| `FATURA-T11-I005` | `document.totals.total_tax` | `missed` | `46.44` | `None` |
| `FATURA-T11-I006` | `document.totals.total_incl_tax` | `missed` | `818.21` | `None` |
| `FATURA-T11-I006` | `document.totals.total_tax` | `missed` | `52.73` | `None` |
| `FATURA-T11-I007` | `document.totals.total_incl_tax` | `missed` | `186.87` | `None` |
| `FATURA-T11-I007` | `document.totals.total_tax` | `missed` | `8.09` | `None` |
| `FATURA-T11-I008` | `document.totals.total_incl_tax` | `missed` | `1027.34` | `None` |
| `FATURA-T11-I008` | `document.totals.total_tax` | `missed` | `63.64` | `None` |
| `FATURA-T11-I009` | `document.totals.total_incl_tax` | `missed` | `325.67` | `None` |
| `FATURA-T11-I009` | `document.totals.total_tax` | `missed` | `14.57` | `None` |
| `FATURA-T11-I010` | `document.totals.total_incl_tax` | `missed` | `201.11` | `None` |
| `FATURA-T11-I010` | `document.totals.total_tax` | `missed` | `9.90` | `None` |
| `FATURA-T11-I011` | `document.totals.total_tax` | `missed` | `58.92` | `None` |
| `FATURA-T11-I012` | `document.totals.total_incl_tax` | `missed` | `536.48` | `None` |
| `FATURA-T11-I012` | `document.totals.total_tax` | `missed` | `35.49` | `None` |
| `FATURA-T11-I013` | `document.totals.total_incl_tax` | `missed` | `166.22` | `None` |
| `FATURA-T11-I013` | `document.totals.total_tax` | `missed` | `9.11` | `None` |
| `FATURA-T11-I014` | `document.totals.total_incl_tax` | `missed` | `965.56` | `None` |
| `FATURA-T11-I014` | `document.totals.total_tax` | `missed` | `43.14` | `None` |
| `FATURA-T11-I015` | `document.totals.total_incl_tax` | `missed` | `673.05` | `None` |
| `FATURA-T11-I015` | `document.totals.total_tax` | `missed` | `44.07` | `None` |
| `FATURA-T11-I016` | `document.totals.total_incl_tax` | `missed` | `558.87` | `None` |
| `FATURA-T11-I016` | `document.totals.total_tax` | `missed` | `20.30` | `None` |
| `FATURA-T11-I017` | `document.totals.total_incl_tax` | `missed` | `1109.61` | `None` |
| `FATURA-T11-I017` | `document.totals.total_tax` | `missed` | `63.46` | `None` |
| `FATURA-T11-I018` | `document.totals.total_incl_tax` | `missed` | `382.11` | `None` |
| `FATURA-T11-I018` | `document.totals.total_tax` | `missed` | `19.32` | `None` |
| `FATURA-T11-I019` | `document.totals.total_incl_tax` | `missed` | `637.00` | `None` |
| `FATURA-T11-I019` | `document.totals.total_tax` | `missed` | `41.15` | `None` |
| `FATURA-T11-I020` | `document.totals.total_incl_tax` | `missed` | `1346.41` | `None` |
| `FATURA-T11-I020` | `document.totals.total_tax` | `missed` | `55.54` | `None` |
| `FATURA-T11-I021` | `document.totals.total_incl_tax` | `missed` | `438.11` | `None` |
| `FATURA-T11-I021` | `document.totals.total_tax` | `missed` | `28.30` | `None` |
| `FATURA-T11-I022` | `document.totals.total_incl_tax` | `missed` | `511.53` | `None` |
| `FATURA-T11-I022` | `document.totals.total_tax` | `missed` | `32.52` | `None` |
| `FATURA-T11-I023` | `document.totals.total_incl_tax` | `missed` | `911.82` | `None` |
| `FATURA-T11-I023` | `document.totals.total_tax` | `missed` | `51.74` | `None` |
| `FATURA-T11-I024` | `document.totals.total_incl_tax` | `missed` | `554.97` | `None` |
| `FATURA-T11-I024` | `document.totals.total_tax` | `missed` | `26.29` | `None` |
| `FATURA-T11-I025` | `document.totals.total_tax` | `missed` | `80.23` | `None` |
| `FATURA-T11-I026` | `document.totals.total_incl_tax` | `missed` | `326.88` | `None` |
| `FATURA-T11-I026` | `document.totals.total_tax` | `missed` | `13.33` | `None` |
| `FATURA-T11-I027` | `document.totals.total_incl_tax` | `missed` | `217.52` | `None` |
| `FATURA-T11-I027` | `document.totals.total_tax` | `missed` | `10.95` | `None` |
| `FATURA-T11-I028` | `document.totals.total_incl_tax` | `missed` | `1069.30` | `None` |
| `FATURA-T11-I028` | `document.totals.total_tax` | `missed` | `33.06` | `None` |
| `FATURA-T11-I029` | `document.totals.total_incl_tax` | `missed` | `534.87` | `None` |
| `FATURA-T11-I029` | `document.totals.total_tax` | `missed` | `19.66` | `None` |
| `FATURA-T11-I030` | `document.totals.total_incl_tax` | `missed` | `306.44` | `None` |
| `FATURA-T11-I030` | `document.totals.total_tax` | `missed` | `13.15` | `None` |
| `FATURA-T11-I031` | `document.totals.total_incl_tax` | `missed` | `480.91` | `None` |
| `FATURA-T11-I031` | `document.totals.total_tax` | `missed` | `25.19` | `None` |
| `FATURA-T11-I032` | `document.totals.total_incl_tax` | `missed` | `534.71` | `None` |
| `FATURA-T11-I032` | `document.totals.total_tax` | `missed` | `18.65` | `None` |
| `FATURA-T11-I033` | `document.totals.total_incl_tax` | `missed` | `434.26` | `None` |
| `FATURA-T11-I033` | `document.totals.total_tax` | `missed` | `24.75` | `None` |
| `FATURA-T11-I034` | `document.totals.total_incl_tax` | `missed` | `721.20` | `None` |
| `FATURA-T11-I034` | `document.totals.total_tax` | `missed` | `29.22` | `None` |
| `FATURA-T11-I035` | `document.totals.total_incl_tax` | `missed` | `461.34` | `None` |
| `FATURA-T11-I035` | `document.totals.total_tax` | `missed` | `20.32` | `None` |
| `FATURA-T11-I036` | `document.totals.total_incl_tax` | `missed` | `1430.35` | `None` |
| `FATURA-T11-I036` | `document.totals.total_tax` | `missed` | `53.14` | `None` |
| `FATURA-T11-I037` | `document.totals.total_incl_tax` | `missed` | `934.90` | `None` |
| `FATURA-T11-I037` | `document.totals.total_tax` | `missed` | `47.26` | `None` |
| `FATURA-T11-I038` | `document.totals.total_incl_tax` | `missed` | `420.90` | `None` |
| `FATURA-T11-I038` | `document.totals.total_tax` | `missed` | `21.43` | `None` |
| `FATURA-T11-I039` | `document.totals.total_incl_tax` | `missed` | `205.53` | `None` |
| `FATURA-T11-I039` | `document.totals.total_tax` | `missed` | `13.31` | `None` |
| `FATURA-T11-I040` | `document.totals.total_incl_tax` | `missed` | `301.55` | `None` |
| `FATURA-T11-I040` | `document.totals.total_tax` | `missed` | `12.06` | `None` |
| `FATURA-T11-I041` | `document.totals.total_incl_tax` | `missed` | `782.72` | `None` |
| `FATURA-T11-I041` | `document.totals.total_tax` | `missed` | `25.81` | `None` |
| `FATURA-T11-I042` | `document.totals.total_incl_tax` | `missed` | `391.46` | `None` |
| `FATURA-T11-I042` | `document.totals.total_tax` | `missed` | `20.82` | `None` |
| `FATURA-T11-I043` | `document.totals.total_incl_tax` | `missed` | `599.19` | `None` |
| `FATURA-T11-I043` | `document.totals.total_tax` | `missed` | `38.48` | `None` |
| `FATURA-T11-I044` | `document.totals.total_incl_tax` | `missed` | `1126.34` | `None` |
| `FATURA-T11-I044` | `document.totals.total_tax` | `missed` | `62.25` | `None` |
| `FATURA-T11-I045` | `document.totals.total_incl_tax` | `missed` | `1139.84` | `None` |
| `FATURA-T11-I045` | `document.totals.total_tax` | `missed` | `42.68` | `None` |
| `FATURA-T11-I046` | `document.totals.total_incl_tax` | `missed` | `1025.53` | `None` |
| `FATURA-T11-I046` | `document.totals.total_tax` | `missed` | `46.76` | `None` |
| `FATURA-T11-I047` | `document.totals.total_incl_tax` | `missed` | `833.85` | `None` |
| `FATURA-T11-I047` | `document.totals.total_tax` | `missed` | `38.90` | `None` |
| `FATURA-T11-I048` | `document.totals.total_incl_tax` | `missed` | `388.67` | `None` |
| `FATURA-T11-I048` | `document.totals.total_tax` | `missed` | `14.52` | `None` |
| `FATURA-T11-I049` | `document.totals.total_incl_tax` | `missed` | `633.26` | `None` |
| `FATURA-T11-I049` | `document.totals.total_tax` | `missed` | `33.85` | `None` |
| `FATURA-T11-I050` | `document.totals.total_incl_tax` | `missed` | `805.01` | `None` |
| `FATURA-T11-I050` | `document.totals.total_tax` | `missed` | `35.13` | `None` |
| `FATURA-T11-I051` | `document.totals.total_incl_tax` | `missed` | `403.09` | `None` |
| `FATURA-T11-I051` | `document.totals.total_tax` | `missed` | `22.81` | `None` |
| `FATURA-T11-I052` | `document.totals.total_incl_tax` | `missed` | `663.23` | `None` |
| `FATURA-T11-I052` | `document.totals.total_tax` | `missed` | `25.23` | `None` |
| `FATURA-T11-I053` | `document.totals.total_incl_tax` | `missed` | `817.02` | `None` |
| `FATURA-T11-I053` | `document.totals.total_tax` | `missed` | `46.86` | `None` |
| `FATURA-T11-I054` | `document.totals.total_incl_tax` | `missed` | `1362.11` | `None` |
| `FATURA-T11-I054` | `document.totals.total_tax` | `missed` | `86.73` | `None` |
| `FATURA-T11-I055` | `document.totals.total_incl_tax` | `missed` | `490.19` | `None` |
| `FATURA-T11-I055` | `document.totals.total_tax` | `missed` | `16.98` | `None` |
| `FATURA-T11-I056` | `document.totals.total_incl_tax` | `missed` | `551.46` | `None` |
| `FATURA-T11-I056` | `document.totals.total_tax` | `missed` | `31.89` | `None` |
| `FATURA-T11-I057` | `document.totals.total_incl_tax` | `missed` | `693.59` | `None` |
| `FATURA-T11-I057` | `document.totals.total_tax` | `missed` | `39.50` | `None` |
| `FATURA-T11-I058` | `document.invoice_date` | `missed` | `2001-07-09` | `None` |
| `FATURA-T11-I058` | `document.totals.total_incl_tax` | `missed` | `850.26` | `None` |
| `FATURA-T11-I058` | `document.totals.total_tax` | `missed` | `55.90` | `None` |
| `FATURA-T11-I059` | `document.totals.total_incl_tax` | `missed` | `985.39` | `None` |
| `FATURA-T11-I059` | `document.totals.total_tax` | `missed` | `55.25` | `None` |
| `FATURA-T11-I060` | `document.totals.total_incl_tax` | `missed` | `965.89` | `None` |
| `FATURA-T11-I060` | `document.totals.total_tax` | `missed` | `50.77` | `None` |
| `FATURA-T11-I061` | `document.totals.total_incl_tax` | `missed` | `921.29` | `None` |
| `FATURA-T11-I061` | `document.totals.total_tax` | `missed` | `37.59` | `None` |
| `FATURA-T11-I062` | `document.totals.total_incl_tax` | `missed` | `176.44` | `None` |
| `FATURA-T11-I062` | `document.totals.total_tax` | `missed` | `9.75` | `None` |
| `FATURA-T11-I063` | `document.totals.total_incl_tax` | `missed` | `891.79` | `None` |
| `FATURA-T11-I063` | `document.totals.total_tax` | `missed` | `49.55` | `None` |
| `FATURA-T11-I064` | `document.totals.total_incl_tax` | `missed` | `660.59` | `None` |
| `FATURA-T11-I064` | `document.totals.total_tax` | `missed` | `39.37` | `None` |
| `FATURA-T11-I065` | `document.totals.total_incl_tax` | `missed` | `467.97` | `None` |
| `FATURA-T11-I065` | `document.totals.total_tax` | `missed` | `24.26` | `None` |
| `FATURA-T11-I066` | `document.totals.total_incl_tax` | `missed` | `586.35` | `None` |
| `FATURA-T11-I066` | `document.totals.total_tax` | `missed` | `29.02` | `None` |
| `FATURA-T11-I067` | `document.totals.total_incl_tax` | `missed` | `603.77` | `None` |
| `FATURA-T11-I067` | `document.totals.total_tax` | `missed` | `22.54` | `None` |
| `FATURA-T11-I068` | `document.totals.total_incl_tax` | `missed` | `768.48` | `None` |
| `FATURA-T11-I068` | `document.totals.total_tax` | `missed` | `36.48` | `None` |
| `FATURA-T11-I069` | `document.totals.total_incl_tax` | `missed` | `1141.46` | `None` |
| `FATURA-T11-I069` | `document.totals.total_tax` | `missed` | `51.08` | `None` |
| `FATURA-T11-I070` | `document.totals.total_incl_tax` | `missed` | `67.92` | `None` |
| `FATURA-T11-I070` | `document.totals.total_tax` | `missed` | `3.99` | `None` |
| `FATURA-T11-I071` | `document.totals.total_incl_tax` | `missed` | `470.99` | `None` |
| `FATURA-T11-I071` | `document.totals.total_tax` | `missed` | `15.59` | `None` |
| `FATURA-T11-I072` | `document.totals.total_incl_tax` | `missed` | `535.50` | `None` |
| `FATURA-T11-I072` | `document.totals.total_tax` | `missed` | `33.97` | `None` |
| `FATURA-T11-I073` | `document.totals.total_incl_tax` | `missed` | `564.69` | `None` |
| `FATURA-T11-I073` | `document.totals.total_tax` | `missed` | `17.85` | `None` |
| `FATURA-T11-I074` | `document.totals.total_incl_tax` | `missed` | `692.36` | `None` |
| `FATURA-T11-I074` | `document.totals.total_tax` | `missed` | `39.59` | `None` |
| `FATURA-T11-I075` | `document.totals.total_incl_tax` | `missed` | `19.45` | `None` |
| `FATURA-T11-I075` | `document.totals.total_tax` | `missed` | `0.59` | `None` |
| `FATURA-T11-I076` | `document.totals.total_incl_tax` | `missed` | `303.32` | `None` |
| `FATURA-T11-I076` | `document.totals.total_tax` | `missed` | `19.30` | `None` |
| `FATURA-T11-I077` | `document.totals.total_incl_tax` | `missed` | `889.53` | `None` |
| `FATURA-T11-I077` | `document.totals.total_tax` | `missed` | `56.40` | `None` |
| `FATURA-T11-I078` | `document.totals.total_incl_tax` | `missed` | `316.60` | `None` |
| `FATURA-T11-I078` | `document.totals.total_tax` | `missed` | `19.03` | `None` |
| `FATURA-T11-I079` | `document.totals.total_incl_tax` | `missed` | `312.35` | `None` |
| `FATURA-T11-I079` | `document.totals.total_tax` | `missed` | `17.06` | `None` |
| `FATURA-T11-I080` | `document.totals.total_incl_tax` | `missed` | `165.85` | `None` |
| `FATURA-T11-I080` | `document.totals.total_tax` | `missed` | `8.25` | `None` |
| `FATURA-T11-I081` | `document.totals.total_tax` | `missed` | `47.24` | `None` |
| `FATURA-T11-I082` | `document.totals.total_incl_tax` | `missed` | `500.60` | `None` |
| `FATURA-T11-I082` | `document.totals.total_tax` | `missed` | `20.33` | `None` |
| `FATURA-T11-I084` | `document.totals.total_incl_tax` | `missed` | `167.44` | `None` |
| `FATURA-T11-I084` | `document.totals.total_tax` | `missed` | `7.03` | `None` |
| `FATURA-T11-I085` | `document.totals.total_incl_tax` | `missed` | `322.07` | `None` |
| `FATURA-T11-I085` | `document.totals.total_tax` | `missed` | `13.26` | `None` |
| `FATURA-T11-I086` | `document.totals.total_incl_tax` | `missed` | `652.78` | `None` |
| `FATURA-T11-I086` | `document.totals.total_tax` | `missed` | `25.67` | `None` |
| `FATURA-T11-I087` | `document.totals.total_incl_tax` | `missed` | `573.29` | `None` |
| `FATURA-T11-I087` | `document.totals.total_tax` | `missed` | `29.54` | `None` |
| `FATURA-T11-I088` | `document.totals.total_incl_tax` | `missed` | `1071.42` | `None` |
| `FATURA-T11-I088` | `document.totals.total_tax` | `missed` | `36.19` | `None` |
| `FATURA-T11-I089` | `document.totals.total_incl_tax` | `missed` | `1083.93` | `None` |
| `FATURA-T11-I089` | `document.totals.total_tax` | `missed` | `45.74` | `None` |
| `FATURA-T11-I090` | `document.totals.total_incl_tax` | `missed` | `268.31` | `None` |
| `FATURA-T11-I090` | `document.totals.total_tax` | `missed` | `16.01` | `None` |
| `FATURA-T11-I091` | `document.totals.total_incl_tax` | `missed` | `437.20` | `None` |
| `FATURA-T11-I091` | `document.totals.total_tax` | `missed` | `13.30` | `None` |
| `FATURA-T11-I092` | `document.totals.total_incl_tax` | `missed` | `642.69` | `None` |
| `FATURA-T11-I092` | `document.totals.total_tax` | `missed` | `41.12` | `None` |
| `FATURA-T11-I093` | `document.totals.total_incl_tax` | `missed` | `553.33` | `None` |
| `FATURA-T11-I093` | `document.totals.total_tax` | `missed` | `33.69` | `None` |
| `FATURA-T11-I094` | `document.totals.total_incl_tax` | `missed` | `535.16` | `None` |
| `FATURA-T11-I094` | `document.totals.total_tax` | `missed` | `30.18` | `None` |
| `FATURA-T11-I095` | `document.totals.total_incl_tax` | `missed` | `1190.72` | `None` |
| `FATURA-T11-I095` | `document.totals.total_tax` | `missed` | `41.43` | `None` |
| `FATURA-T11-I096` | `document.totals.total_incl_tax` | `missed` | `1114.54` | `None` |
| `FATURA-T11-I096` | `document.totals.total_tax` | `missed` | `57.85` | `None` |
| `FATURA-T11-I097` | `document.totals.total_incl_tax` | `missed` | `785.08` | `None` |
| `FATURA-T11-I097` | `document.totals.total_tax` | `missed` | `31.40` | `None` |
| `FATURA-T11-I098` | `document.totals.total_incl_tax` | `missed` | `556.53` | `None` |
| `FATURA-T11-I098` | `document.totals.total_tax` | `missed` | `24.20` | `None` |
| `FATURA-T11-I099` | `document.totals.total_incl_tax` | `missed` | `240.44` | `None` |
| `FATURA-T11-I099` | `document.totals.total_tax` | `missed` | `12.35` | `None` |
| `FATURA-T11-I100` | `document.totals.total_incl_tax` | `missed` | `122.81` | `None` |
| `FATURA-T11-I100` | `document.totals.total_tax` | `missed` | `6.83` | `None` |
| `FATURA-T11-I101` | `document.totals.total_incl_tax` | `missed` | `722.43` | `None` |
| `FATURA-T11-I101` | `document.totals.total_tax` | `missed` | `27.73` | `None` |
| `FATURA-T11-I102` | `document.invoice_date` | `missed` | `1994-06-09` | `None` |
| `FATURA-T11-I102` | `document.totals.total_incl_tax` | `missed` | `1106.11` | `None` |
| `FATURA-T11-I102` | `document.totals.total_tax` | `missed` | `60.39` | `None` |
| `FATURA-T11-I103` | `document.totals.total_incl_tax` | `missed` | `264.70` | `None` |
| `FATURA-T11-I103` | `document.totals.total_tax` | `missed` | `9.51` | `None` |
| `FATURA-T11-I104` | `document.totals.total_incl_tax` | `missed` | `376.94` | `None` |
| `FATURA-T11-I104` | `document.totals.total_tax` | `missed` | `22.89` | `None` |
| `FATURA-T11-I105` | `document.totals.total_incl_tax` | `missed` | `557.32` | `None` |
| `FATURA-T11-I105` | `document.totals.total_tax` | `missed` | `29.41` | `None` |
| `FATURA-T11-I106` | `document.totals.total_incl_tax` | `missed` | `1362.63` | `None` |
| `FATURA-T11-I106` | `document.totals.total_tax` | `missed` | `51.12` | `None` |
| `FATURA-T11-I107` | `document.totals.total_incl_tax` | `missed` | `86.40` | `None` |
| `FATURA-T11-I107` | `document.totals.total_tax` | `missed` | `2.75` | `None` |
| `FATURA-T11-I108` | `document.totals.total_incl_tax` | `missed` | `122.48` | `None` |
| `FATURA-T11-I108` | `document.totals.total_tax` | `missed` | `4.00` | `None` |
| `FATURA-T11-I109` | `document.totals.total_incl_tax` | `missed` | `784.23` | `None` |
| `FATURA-T11-I109` | `document.totals.total_tax` | `missed` | `45.39` | `None` |
| `FATURA-T11-I110` | `document.totals.total_incl_tax` | `missed` | `290.67` | `None` |
| `FATURA-T11-I110` | `document.totals.total_tax` | `missed` | `9.07` | `None` |
| `FATURA-T11-I111` | `document.totals.total_incl_tax` | `missed` | `972.18` | `None` |
| `FATURA-T11-I111` | `document.totals.total_tax` | `missed` | `54.44` | `None` |
| `FATURA-T11-I112` | `document.totals.total_incl_tax` | `missed` | `939.24` | `None` |
| `FATURA-T11-I112` | `document.totals.total_tax` | `missed` | `45.93` | `None` |
| `FATURA-T11-I113` | `document.totals.total_incl_tax` | `missed` | `394.34` | `None` |
| `FATURA-T11-I113` | `document.totals.total_tax` | `missed` | `14.07` | `None` |
| `FATURA-T11-I114` | `document.due_date` | `missed` | `2017-07-09` | `None` |
| `FATURA-T11-I114` | `document.totals.total_incl_tax` | `missed` | `529.94` | `None` |
| `FATURA-T11-I114` | `document.totals.total_tax` | `missed` | `29.21` | `None` |
| `FATURA-T11-I115` | `document.totals.total_incl_tax` | `missed` | `523.43` | `None` |
| `FATURA-T11-I115` | `document.totals.total_tax` | `missed` | `17.44` | `None` |
| `FATURA-T11-I116` | `document.totals.total_incl_tax` | `missed` | `885.18` | `None` |
| `FATURA-T11-I116` | `document.totals.total_tax` | `missed` | `44.88` | `None` |
| `FATURA-T11-I117` | `document.totals.total_incl_tax` | `missed` | `470.10` | `None` |
| `FATURA-T11-I117` | `document.totals.total_tax` | `missed` | `16.75` | `None` |
| `FATURA-T11-I118` | `document.totals.total_incl_tax` | `missed` | `402.80` | `None` |
| `FATURA-T11-I118` | `document.totals.total_tax` | `missed` | `21.98` | `None` |
| `FATURA-T11-I119` | `document.totals.total_incl_tax` | `missed` | `381.92` | `None` |
| `FATURA-T11-I119` | `document.totals.total_tax` | `missed` | `24.93` | `None` |
| `FATURA-T11-I120` | `document.totals.total_incl_tax` | `missed` | `531.89` | `None` |
| `FATURA-T11-I120` | `document.totals.total_tax` | `missed` | `33.90` | `None` |
| `FATURA-T11-I121` | `document.totals.total_incl_tax` | `missed` | `529.75` | `None` |
| `FATURA-T11-I121` | `document.totals.total_tax` | `missed` | `32.38` | `None` |
| `FATURA-T11-I122` | `document.totals.total_incl_tax` | `missed` | `301.25` | `None` |
| `FATURA-T11-I122` | `document.totals.total_tax` | `missed` | `18.34` | `None` |
| `FATURA-T11-I123` | `document.totals.total_incl_tax` | `missed` | `1080.82` | `None` |
| `FATURA-T11-I123` | `document.totals.total_tax` | `missed` | `69.29` | `None` |
| `FATURA-T11-I124` | `document.totals.total_incl_tax` | `missed` | `614.10` | `None` |
| `FATURA-T11-I124` | `document.totals.total_tax` | `missed` | `25.97` | `None` |
| `FATURA-T11-I125` | `document.totals.total_incl_tax` | `missed` | `135.70` | `None` |
| `FATURA-T11-I125` | `document.totals.total_tax` | `missed` | `7.19` | `None` |
| `FATURA-T11-I126` | `document.totals.total_incl_tax` | `missed` | `1147.85` | `None` |
| `FATURA-T11-I126` | `document.totals.total_tax` | `missed` | `39.16` | `None` |
| `FATURA-T11-I127` | `document.totals.total_incl_tax` | `missed` | `1168.48` | `None` |
| `FATURA-T11-I127` | `document.totals.total_tax` | `missed` | `66.76` | `None` |
| `FATURA-T11-I128` | `document.totals.total_incl_tax` | `missed` | `694.51` | `None` |
| `FATURA-T11-I128` | `document.totals.total_tax` | `missed` | `46.11` | `None` |
| `FATURA-T11-I129` | `document.totals.total_incl_tax` | `missed` | `473.25` | `None` |
| `FATURA-T11-I129` | `document.totals.total_tax` | `missed` | `30.69` | `None` |
| `FATURA-T11-I130` | `document.totals.total_incl_tax` | `missed` | `485.97` | `None` |
| `FATURA-T11-I130` | `document.totals.total_tax` | `missed` | `23.24` | `None` |
| `FATURA-T11-I131` | `document.totals.total_incl_tax` | `missed` | `348.76` | `None` |
| `FATURA-T11-I131` | `document.totals.total_tax` | `missed` | `16.87` | `None` |
| `FATURA-T11-I132` | `document.totals.total_incl_tax` | `missed` | `689.06` | `None` |
| `FATURA-T11-I132` | `document.totals.total_tax` | `missed` | `41.84` | `None` |
| `FATURA-T11-I133` | `document.totals.total_incl_tax` | `missed` | `371.11` | `None` |
| `FATURA-T11-I133` | `document.totals.total_tax` | `missed` | `23.82` | `None` |
| `FATURA-T11-I134` | `document.due_date` | `missed` | `2015-07-09` | `None` |
| `FATURA-T11-I134` | `document.totals.total_incl_tax` | `missed` | `228.83` | `None` |
| `FATURA-T11-I134` | `document.totals.total_tax` | `missed` | `13.85` | `None` |
| `FATURA-T11-I135` | `document.totals.total_incl_tax` | `missed` | `992.08` | `None` |
| `FATURA-T11-I135` | `document.totals.total_tax` | `missed` | `41.11` | `None` |
| `FATURA-T11-I136` | `document.totals.total_incl_tax` | `missed` | `739.78` | `None` |
| `FATURA-T11-I136` | `document.totals.total_tax` | `missed` | `45.55` | `None` |
| `FATURA-T11-I137` | `document.totals.total_incl_tax` | `missed` | `384.89` | `None` |
| `FATURA-T11-I137` | `document.totals.total_tax` | `missed` | `12.07` | `None` |
| `FATURA-T11-I138` | `document.totals.total_incl_tax` | `missed` | `333.52` | `None` |
| `FATURA-T11-I138` | `document.totals.total_tax` | `missed` | `13.23` | `None` |
| `FATURA-T11-I139` | `document.totals.total_incl_tax` | `missed` | `835.09` | `None` |
| `FATURA-T11-I139` | `document.totals.total_tax` | `missed` | `45.39` | `None` |
| `FATURA-T11-I140` | `document.totals.total_incl_tax` | `missed` | `926.17` | `None` |
| `FATURA-T11-I140` | `document.totals.total_tax` | `missed` | `35.62` | `None` |
| `FATURA-T11-I141` | `document.totals.total_incl_tax` | `missed` | `60.26` | `None` |
| `FATURA-T11-I141` | `document.totals.total_tax` | `missed` | `2.77` | `None` |
| `FATURA-T11-I142` | `document.totals.total_incl_tax` | `missed` | `737.74` | `None` |
| `FATURA-T11-I142` | `document.totals.total_tax` | `missed` | `23.34` | `None` |
| `FATURA-T11-I143` | `document.totals.total_incl_tax` | `missed` | `911.66` | `None` |
| `FATURA-T11-I143` | `document.totals.total_tax` | `missed` | `61.26` | `None` |
| `FATURA-T11-I144` | `document.totals.total_incl_tax` | `missed` | `972.16` | `None` |
| `FATURA-T11-I144` | `document.totals.total_tax` | `missed` | `30.35` | `None` |
| `FATURA-T11-I145` | `document.totals.total_incl_tax` | `missed` | `68.44` | `None` |
| `FATURA-T11-I145` | `document.totals.total_tax` | `missed` | `3.58` | `None` |
| `FATURA-T11-I146` | `document.totals.total_incl_tax` | `missed` | `755.77` | `None` |
| `FATURA-T11-I146` | `document.totals.total_tax` | `missed` | `37.57` | `None` |
| `FATURA-T11-I147` | `document.totals.total_incl_tax` | `missed` | `867.56` | `None` |
| `FATURA-T11-I147` | `document.totals.total_tax` | `missed` | `36.50` | `None` |
| `FATURA-T11-I148` | `document.totals.total_incl_tax` | `missed` | `479.59` | `None` |
| `FATURA-T11-I148` | `document.totals.total_tax` | `missed` | `26.27` | `None` |
| `FATURA-T11-I149` | `document.totals.total_incl_tax` | `missed` | `442.02` | `None` |
| `FATURA-T11-I149` | `document.totals.total_tax` | `missed` | `26.87` | `None` |
| `FATURA-T12-I000` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I001` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I002` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I003` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I004` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I005` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I006` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I007` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I008` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I009` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I009` | `document.totals.total_tax` | `missed` | `67.08` | `None` |
| `FATURA-T12-I010` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I011` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I012` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I013` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I014` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I015` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I016` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I017` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I018` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I019` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I020` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I020` | `document.totals.total_incl_tax` | `missed` | `744.49` | `None` |
| `FATURA-T12-I021` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I022` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I023` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I024` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I025` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I026` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I027` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I028` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I029` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I030` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I031` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I032` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I033` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I034` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I035` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I036` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I037` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I038` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I039` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I040` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I041` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I042` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I043` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I044` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I045` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I046` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I047` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I048` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I049` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I050` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I051` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I052` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I053` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I054` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I055` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I056` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I057` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I058` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I059` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I060` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I061` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I062` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I063` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I064` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I065` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I066` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I067` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I068` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I069` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I070` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I071` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I072` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I073` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I074` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I075` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I076` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I077` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I078` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I079` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I080` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I081` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I082` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I083` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I084` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I085` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I086` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I087` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I088` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I089` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I090` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I091` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I092` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I093` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I094` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I095` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I096` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I097` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I098` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I099` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I100` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I101` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I102` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I103` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I104` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I105` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I106` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I106` | `document.totals.total_tax` | `missed` | `24.95` | `None` |
| `FATURA-T12-I107` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I108` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I109` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I110` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I111` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I112` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I113` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I114` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I115` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I116` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I117` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I118` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I119` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I120` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I121` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I122` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I123` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I124` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I124` | `document.buyer.name` | `missed` | `David Webster` | `None` |
| `FATURA-T12-I125` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I126` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I127` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I128` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I129` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I130` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I131` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I132` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I133` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I134` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I135` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I136` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I137` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I138` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I139` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I140` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I141` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I142` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I143` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I144` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I145` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I146` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I147` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I148` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T12-I149` | `document.supplier.name` | `missed` | `Richardson-Davis` | `None` |
| `FATURA-T13-I000` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I001` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I002` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I003` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I004` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I005` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I006` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I007` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I008` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGD` |
| `FATURA-T13-I009` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I010` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I011` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I012` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I013` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I014` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I015` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I016` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I017` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I018` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I019` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I020` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I021` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGD` |
| `FATURA-T13-I022` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGO` |
| `FATURA-T13-I023` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I024` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I025` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I026` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I027` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I028` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I029` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I030` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I031` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I032` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I033` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I034` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I035` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I036` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGD` |
| `FATURA-T13-I037` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I038` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I039` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I040` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I041` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I042` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I043` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGD` |
| `FATURA-T13-I044` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I045` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I046` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I047` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I048` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I049` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I050` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I051` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I052` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I053` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I054` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I055` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I056` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I057` | `document.due_date` | `missed` | `2002-01-09` | `None` |
| `FATURA-T13-I057` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I058` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I059` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I060` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I061` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I062` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I063` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I064` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I065` | `document.due_date` | `missed` | `1997-11-05` | `None` |
| `FATURA-T13-I065` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I066` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I067` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I068` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I069` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I070` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I071` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGD` |
| `FATURA-T13-I072` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I073` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I074` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I075` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I076` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I077` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I078` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I079` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I080` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I081` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I082` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGO` |
| `FATURA-T13-I083` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I084` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I085` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I086` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I087` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I088` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I089` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I090` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I091` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I092` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I093` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I094` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I095` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I096` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I097` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I098` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I099` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I100` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I101` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I102` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGO` |
| `FATURA-T13-I103` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I104` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I105` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I106` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I107` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I108` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I109` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I110` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I111` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I112` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I113` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I114` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I115` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I116` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I117` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I118` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I119` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I120` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I121` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I122` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I123` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I124` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I125` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I126` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I127` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGO` |
| `FATURA-T13-I128` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I129` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I130` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I131` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I132` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I133` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I134` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGO` |
| `FATURA-T13-I135` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGO` |
| `FATURA-T13-I136` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I137` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I138` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I139` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I140` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I141` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I142` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I143` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I144` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I145` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I146` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T13-I147` | `document.supplier.name` | `wrong_silent` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I148` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AGA` |
| `FATURA-T13-I149` | `document.supplier.name` | `wrong_flagged` | `Fernandez PLC` | `AIGA` |
| `FATURA-T14-I042` | `document.due_date` | `missed` | `2014-05-09` | `None` |
| `FATURA-T14-I139` | `document.buyer.name` | `missed` | `Todd Johnson` | `None` |
| `FATURA-T15-I069` | `document.invoice_number` | `missed` | `4Y4M6d-894` | `None` |
| `FATURA-T15-I137` | `document.invoice_date` | `missed` | `2013-06-09` | `None` |
| `FATURA-T16-I030` | `document.buyer.name` | `missed` | `Sandra Taylor` | `None` |
| `FATURA-T16-I044` | `document.buyer.name` | `missed` | `Diamond Johnson` | `None` |
| `FATURA-T17-I010` | `document.invoice_number` | `wrong_flagged` | `INV/84-27/750` | `5776 Whitney Meadow` |
| `FATURA-T17-I012` | `document.totals.total_incl_tax` | `missed` | `889.99` | `None` |
| `FATURA-T17-I025` | `document.buyer.name` | `missed` | `Brandon King` | `None` |
| `FATURA-T17-I026` | `document.buyer.name` | `wrong_silent` | `Ian Thomas` | `lan Thomas` |
| `FATURA-T17-I038` | `document.buyer.name` | `missed` | `Maria Decker` | `None` |
| `FATURA-T17-I065` | `document.buyer.name` | `missed` | `Mary Jacobs` | `None` |
| `FATURA-T17-I088` | `document.supplier.name` | `wrong_flagged` | `Berg, Ward and Wright` | `Ber g ' ght` |
| `FATURA-T17-I088` | `document.buyer.name` | `missed` | `Marvin Jones` | `None` |
| `FATURA-T18-I000` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I001` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I002` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I003` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I004` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I005` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I006` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I007` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I008` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I009` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I010` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I011` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I012` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I013` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I014` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I015` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I016` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I017` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I018` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I019` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I020` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I021` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I022` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I023` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I024` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I025` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I026` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I027` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I028` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I029` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I030` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I031` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I032` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I033` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I034` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I035` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I036` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I037` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I038` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I039` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I040` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I041` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I042` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I043` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I044` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I045` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I046` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I047` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I048` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I049` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I050` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I051` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I052` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I053` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I054` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I055` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I056` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I057` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I058` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I059` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I060` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I061` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I062` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I063` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I064` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I065` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I066` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I067` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I068` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I069` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I070` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I071` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I072` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I073` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I074` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I075` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I076` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I077` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I078` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I079` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I080` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I081` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I082` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I083` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I084` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I085` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I086` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I087` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I088` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I089` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I090` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I091` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I092` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I093` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I094` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I095` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I096` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I097` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I098` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I099` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I100` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I101` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I102` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I103` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I104` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I105` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I106` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I107` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I108` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I109` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I110` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I111` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I112` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I113` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I114` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I115` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I116` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I117` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I118` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I119` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I120` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I121` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I122` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I123` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I124` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I125` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I126` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I127` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I128` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I129` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I130` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I131` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I132` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I133` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I134` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I135` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I136` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I137` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I138` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I139` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I140` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I141` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I142` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I143` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I144` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I145` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I146` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I147` | `document.supplier.name` | `wrong_silent` | `Montgomery, Harrison and Vaughan` | `COMMERCIAL INV` |
| `FATURA-T18-I148` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T18-I149` | `document.supplier.name` | `missed` | `Montgomery, Harrison and Vaughan` | `None` |
| `FATURA-T19-I007` | `document.invoice_number` | `missed` | `4Y1M3d-504` | `None` |
| `FATURA-T19-I007` | `document.invoice_date` | `missed` | `2003-10-01` | `None` |
| `FATURA-T19-I007` | `document.due_date` | `missed` | `2002-07-21` | `None` |
| `FATURA-T19-I007` | `document.supplier.name` | `missed` | `Yoder LLC` | `None` |
| `FATURA-T19-I007` | `document.buyer.name` | `missed` | `Matthew Crawford` | `None` |
| `FATURA-T19-I009` | `document.buyer.name` | `missed` | `Joshua Ward` | `None` |
| `FATURA-T21-I000` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I001` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I002` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I003` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I004` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I005` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I006` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I007` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I008` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I009` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I010` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I011` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I012` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I013` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I014` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I015` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I016` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I017` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I018` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I019` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I020` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I021` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I022` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I023` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I024` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I025` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I026` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I027` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I028` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I029` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I030` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I031` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I032` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I033` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I034` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I035` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I036` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I037` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I038` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I039` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I040` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I041` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I042` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I043` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I044` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I045` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I046` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I047` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I048` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I049` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I050` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I051` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I052` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I053` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I054` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I055` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I056` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I057` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I058` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I059` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I060` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I061` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I062` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I063` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I064` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I065` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I066` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I067` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I068` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I069` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I070` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I071` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I072` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I073` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I074` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I075` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I076` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I077` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I078` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I079` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I080` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I081` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I082` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I083` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I084` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I085` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I086` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I087` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I088` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I089` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I090` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I091` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I092` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I093` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I094` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I095` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I096` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I097` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I098` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I099` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I100` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I101` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I102` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I103` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I104` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I105` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I106` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I107` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I108` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I109` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I110` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I111` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I112` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I113` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I114` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I115` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I116` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I117` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I118` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I119` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I120` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I121` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I122` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I123` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I124` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I125` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I126` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I127` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I128` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I129` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I130` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I131` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I132` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I133` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I134` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I135` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I136` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I137` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I138` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I139` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I140` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I141` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I142` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I143` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I144` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I145` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I146` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I147` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I148` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T21-I149` | `document.supplier.name` | `missed` | `Murphy-Gallegos` | `None` |
| `FATURA-T23-I000` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I001` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I002` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I003` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I004` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I005` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I006` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I007` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I008` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I009` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I010` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I011` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I012` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I013` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I014` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I015` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I016` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I017` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I018` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I019` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I020` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I021` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I022` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I023` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I024` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I025` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I026` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I027` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I028` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I029` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I030` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I031` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I032` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I033` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I034` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I035` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I036` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I037` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I038` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I039` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I040` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I041` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I042` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I043` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I044` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I045` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I046` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I047` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I048` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I049` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I050` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I051` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I052` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I053` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I054` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I055` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I056` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I057` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I058` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I059` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I060` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I061` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I062` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I063` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I064` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I065` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I066` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I067` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I068` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I069` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I070` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I071` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I072` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I073` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I074` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I075` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I076` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I077` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I078` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I079` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I080` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I081` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I082` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I083` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I084` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I085` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I086` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I087` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I088` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I089` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I090` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I091` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I092` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I093` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I094` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I095` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I096` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I097` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I098` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I099` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I100` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I101` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I102` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I103` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I104` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I105` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I106` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I107` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I108` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I109` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I110` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I111` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I112` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I113` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I114` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I115` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I116` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I117` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I118` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I119` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I120` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I121` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I122` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I123` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I124` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I125` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I126` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I127` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I128` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I129` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I130` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I131` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I132` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I133` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I134` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I135` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I136` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I137` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I138` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I139` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I140` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I141` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I142` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I143` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I144` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I145` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I146` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I147` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I148` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T23-I149` | `document.supplier.name` | `missed` | `King, Richards and Roy` | `None` |
| `FATURA-T24-I000` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I001` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I002` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I003` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I004` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I005` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I006` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I007` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I008` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I009` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I010` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I011` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I012` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I013` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I014` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I015` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I016` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I017` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I018` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I019` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I019` | `document.buyer.name` | `wrong_silent` | `Ian Brown` | `lan Brown` |
| `FATURA-T24-I020` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I020` | `document.buyer.name` | `missed` | `Julia Williams` | `None` |
| `FATURA-T24-I021` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I022` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I023` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I024` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I025` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I026` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I027` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I028` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I029` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I030` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I031` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I032` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I033` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I034` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I035` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I036` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I037` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I038` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I039` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I040` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I041` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I042` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I043` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I044` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I045` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I046` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I047` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I048` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I049` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I050` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I051` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I052` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I053` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I054` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I055` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I056` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I057` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I057` | `document.buyer.name` | `missed` | `Harold Miller` | `None` |
| `FATURA-T24-I058` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I059` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I060` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I061` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I062` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I063` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I064` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I065` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I066` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I067` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I068` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I069` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I070` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I071` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I072` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I073` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I074` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I075` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I076` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I077` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I078` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I079` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I080` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I081` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I082` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I083` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I084` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I085` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I086` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I087` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I088` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I089` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I090` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I091` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I092` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I093` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I094` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I095` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I096` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I097` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I098` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I099` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I100` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I101` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I102` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I103` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I104` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I105` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I106` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I107` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I108` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I109` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I110` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I111` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I112` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I113` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I114` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I115` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I116` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I117` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I118` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I119` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I120` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I121` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I122` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I123` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I124` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I125` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I126` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I127` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I128` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I129` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I130` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I130` | `document.buyer.name` | `missed` | `Sandra Wheeler` | `None` |
| `FATURA-T24-I131` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I132` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I133` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I134` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I135` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I136` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I137` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I138` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I139` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I140` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I141` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I142` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I143` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I144` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I145` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I146` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I147` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I148` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T24-I149` | `document.supplier.name` | `missed` | `Patel-Reid` | `None` |
| `FATURA-T25-I000` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I000` | `document.buyer.name` | `wrong_silent` | `Ian Elliott` | `lan Elliott` |
| `FATURA-T25-I001` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I002` | `document.invoice_number` | `missed` | `8Y2M9d-590` | `None` |
| `FATURA-T25-I002` | `document.invoice_date` | `missed` | `1998-10-13` | `None` |
| `FATURA-T25-I002` | `document.due_date` | `missed` | `2020-06-09` | `None` |
| `FATURA-T25-I002` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I002` | `document.buyer.name` | `missed` | `William Hardy` | `None` |
| `FATURA-T25-I002` | `document.totals.total_incl_tax` | `missed` | `1426.74` | `None` |
| `FATURA-T25-I002` | `document.totals.total_excl_tax` | `missed` | `1421.90` | `None` |
| `FATURA-T25-I003` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I004` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I005` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I006` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I007` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I008` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I009` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I010` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I011` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I012` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I013` | `document.invoice_number` | `missed` | `4Y8M6d-664` | `None` |
| `FATURA-T25-I013` | `document.invoice_date` | `missed` | `1993-08-11` | `None` |
| `FATURA-T25-I013` | `document.due_date` | `missed` | `2012-03-22` | `None` |
| `FATURA-T25-I013` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I013` | `document.buyer.name` | `missed` | `Cody Smith` | `None` |
| `FATURA-T25-I013` | `document.totals.total_incl_tax` | `missed` | `395.95` | `None` |
| `FATURA-T25-I013` | `document.totals.total_excl_tax` | `missed` | `377.03` | `None` |
| `FATURA-T25-I014` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I015` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I016` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I017` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I018` | `document.invoice_number` | `missed` | `8Y5M9d-526` | `None` |
| `FATURA-T25-I018` | `document.invoice_date` | `missed` | `2016-08-01` | `None` |
| `FATURA-T25-I018` | `document.due_date` | `missed` | `2017-12-27` | `None` |
| `FATURA-T25-I018` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I018` | `document.buyer.name` | `missed` | `Lisa Carpenter` | `None` |
| `FATURA-T25-I018` | `document.totals.total_incl_tax` | `missed` | `792.95` | `None` |
| `FATURA-T25-I018` | `document.totals.total_excl_tax` | `missed` | `780.70` | `None` |
| `FATURA-T25-I019` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I020` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I021` | `document.supplier.name` | `wrong_flagged` | `Kelly-Moss` | `Ssite. . :omm/` |
| `FATURA-T25-I022` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I023` | `document.invoice_number` | `missed` | `8Y7M2d-519` | `None` |
| `FATURA-T25-I023` | `document.invoice_date` | `missed` | `2020-10-03` | `None` |
| `FATURA-T25-I023` | `document.due_date` | `missed` | `2008-04-21` | `None` |
| `FATURA-T25-I023` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I023` | `document.buyer.name` | `missed` | `Madison Garcia` | `None` |
| `FATURA-T25-I023` | `document.totals.total_incl_tax` | `missed` | `917.06` | `None` |
| `FATURA-T25-I023` | `document.totals.total_excl_tax` | `missed` | `902.96` | `None` |
| `FATURA-T25-I024` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I025` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I026` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I027` | `document.supplier.name` | `wrong_flagged` | `Kelly-Moss` | `Bi ker` |
| `FATURA-T25-I027` | `document.buyer.name` | `missed` | `David Walker` | `None` |
| `FATURA-T25-I028` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I029` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I030` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I031` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I032` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I033` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I034` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I035` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I036` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I037` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I038` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I039` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I040` | `document.invoice_number` | `missed` | `3Y8M5d-616` | `None` |
| `FATURA-T25-I040` | `document.invoice_date` | `missed` | `2019-11-16` | `None` |
| `FATURA-T25-I040` | `document.due_date` | `missed` | `2015-08-01` | `None` |
| `FATURA-T25-I040` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I040` | `document.buyer.name` | `missed` | `Tamara Sanchez` | `None` |
| `FATURA-T25-I040` | `document.totals.total_incl_tax` | `missed` | `207.44` | `None` |
| `FATURA-T25-I040` | `document.totals.total_excl_tax` | `missed` | `206.25` | `None` |
| `FATURA-T25-I041` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I042` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I043` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I044` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I045` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I046` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I047` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I048` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I049` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I050` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I051` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I052` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I053` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I054` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I055` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I056` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I057` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I058` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I059` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I060` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I061` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I062` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I063` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I064` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I065` | `document.invoice_number` | `missed` | `9Y6M4d-475` | `None` |
| `FATURA-T25-I065` | `document.invoice_date` | `missed` | `2014-07-25` | `None` |
| `FATURA-T25-I065` | `document.due_date` | `missed` | `2003-11-25` | `None` |
| `FATURA-T25-I065` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I065` | `document.buyer.name` | `missed` | `Jessica Fowler` | `None` |
| `FATURA-T25-I065` | `document.totals.total_incl_tax` | `missed` | `813.68` | `None` |
| `FATURA-T25-I065` | `document.totals.total_excl_tax` | `missed` | `782.40` | `None` |
| `FATURA-T25-I066` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I067` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I068` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I069` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I070` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I071` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I072` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I073` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I074` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I075` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I076` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I077` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I078` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I079` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I080` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I081` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I082` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I083` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I084` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I085` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I086` | `document.supplier.name` | `wrong_flagged` | `Kelly-Moss` | `Sit . . :rfo/` |
| `FATURA-T25-I087` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I088` | `document.invoice_number` | `missed` | `4Y5M1d-071` | `None` |
| `FATURA-T25-I088` | `document.invoice_date` | `missed` | `2000-05-15` | `None` |
| `FATURA-T25-I088` | `document.due_date` | `missed` | `2020-05-05` | `None` |
| `FATURA-T25-I088` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I088` | `document.buyer.name` | `missed` | `Ronald Smith` | `None` |
| `FATURA-T25-I088` | `document.totals.total_incl_tax` | `missed` | `482.20` | `None` |
| `FATURA-T25-I088` | `document.totals.total_excl_tax` | `missed` | `465.38` | `None` |
| `FATURA-T25-I089` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I090` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I091` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I092` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I093` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I094` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I095` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I096` | `document.invoice_number` | `missed` | `7Y9M2d-087` | `None` |
| `FATURA-T25-I096` | `document.invoice_date` | `missed` | `1999-04-10` | `None` |
| `FATURA-T25-I096` | `document.due_date` | `missed` | `2009-06-27` | `None` |
| `FATURA-T25-I096` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I096` | `document.buyer.name` | `missed` | `Gloria Carroll` | `None` |
| `FATURA-T25-I096` | `document.totals.total_incl_tax` | `missed` | `468.61` | `None` |
| `FATURA-T25-I096` | `document.totals.total_excl_tax` | `missed` | `447.12` | `None` |
| `FATURA-T25-I097` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I098` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I099` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I100` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I101` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I102` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I103` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I104` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I105` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I106` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I107` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I108` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I109` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I110` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I111` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I112` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I113` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I114` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I115` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I116` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I117` | `document.supplier.name` | `wrong_flagged` | `Kelly-Moss` | `Sit :rfo/` |
| `FATURA-T25-I118` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I119` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I120` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I121` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I122` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I123` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I124` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I125` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I126` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I127` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I128` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I129` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I130` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I131` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I132` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I133` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I134` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I135` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I136` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I137` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I138` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I139` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I140` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I141` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I142` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I143` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I144` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I145` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I146` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I147` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I148` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T25-I149` | `document.supplier.name` | `missed` | `Kelly-Moss` | `None` |
| `FATURA-T26-I091` | `document.invoice_number` | `missed` | `4Y4M6d-566` | `None` |
| `FATURA-T26-I096` | `document.invoice_date` | `missed` | `2012-09-03` | `None` |
| `FATURA-T26-I130` | `document.invoice_number` | `missed` | `4Y4M9d-924` | `None` |
| `FATURA-T28-I126` | `document.totals.total_tax` | `missed` | `11.76` | `None` |
| `FATURA-T29-I049` | `document.buyer.name` | `missed` | `Madison Perry` | `None` |
| `FATURA-T29-I143` | `document.buyer.name` | `missed` | `Timothy Garza` | `None` |
| `FATURA-T31-I105` | `document.invoice_number` | `missed` | `INV45374962` | `None` |
| `FATURA-T31-I148` | `document.totals.total_tax` | `missed` | `15.55` | `None` |
| `FATURA-T32-I000` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I001` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I002` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I003` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I004` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I005` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I006` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I007` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I008` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I009` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I010` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I011` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I012` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I013` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I014` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I015` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I016` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I017` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I018` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I019` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I020` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I021` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I022` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I023` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I024` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I025` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I026` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I027` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I028` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I029` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I030` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I031` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I032` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I033` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I034` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I035` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I036` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I037` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I038` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I039` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I040` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I041` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I042` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I043` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I044` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I045` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I046` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I047` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I048` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I049` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I050` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I051` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I052` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I053` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I054` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I055` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I056` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I057` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I058` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I059` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I060` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I061` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I062` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I063` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I064` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I065` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I066` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I067` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I068` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I069` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I070` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I071` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I072` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I073` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I074` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I075` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I076` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I077` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I078` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I079` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I080` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I081` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I082` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I083` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I084` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I085` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I086` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I087` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I088` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I089` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I090` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I091` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I092` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I093` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I094` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I095` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I096` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I097` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I098` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I099` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I100` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I101` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I102` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I103` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I104` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I105` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I106` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I107` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I108` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I109` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I110` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I111` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I112` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I113` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I114` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I115` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I116` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I117` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I118` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I119` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I120` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I121` | `document.invoice_number` | `missed` | `INV47547849` | `None` |
| `FATURA-T32-I121` | `document.invoice_date` | `missed` | `2020-02-29` | `None` |
| `FATURA-T32-I121` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I121` | `document.buyer.name` | `missed` | `Erin Gonzalez` | `None` |
| `FATURA-T32-I121` | `document.totals.total_incl_tax` | `missed` | `405.97` | `None` |
| `FATURA-T32-I121` | `document.totals.total_excl_tax` | `missed` | `401.19` | `None` |
| `FATURA-T32-I122` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I123` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I124` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I125` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I126` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I127` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I128` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I129` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I130` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I131` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I132` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I133` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I134` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I135` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I136` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I137` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I138` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I139` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I140` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I141` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I142` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I143` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I144` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I145` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I146` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I147` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I148` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T32-I149` | `document.supplier.name` | `missed` | `Miller Inc` | `None` |
| `FATURA-T33-I000` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I001` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I002` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I003` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I004` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I005` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I006` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I007` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I008` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I009` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I010` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn r an rpeaz` |
| `FATURA-T33-I011` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I012` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur nn upeaz` |
| `FATURA-T33-I013` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I014` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I015` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I016` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur nn upeaz` |
| `FATURA-T33-I017` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `urn n ur an ur eaz` |
| `FATURA-T33-I018` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I019` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I020` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn r an rpeaz` |
| `FATURA-T33-I021` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an ur eaz` |
| `FATURA-T33-I022` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I023` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I024` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I025` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an r an rpeaz` |
| `FATURA-T33-I026` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I027` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I028` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I029` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I030` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I031` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I032` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I033` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn ur nn upeaz` |
| `FATURA-T33-I034` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur nn upeaz` |
| `FATURA-T33-I035` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I036` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I037` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I038` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I039` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I040` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I041` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an ur an upeaz` |
| `FATURA-T33-I041` | `document.buyer.name` | `missed` | `Jesus Brown` | `None` |
| `FATURA-T33-I042` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an urr an upeaz` |
| `FATURA-T33-I043` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I044` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I045` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an urr an upeaz` |
| `FATURA-T33-I046` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn urr an ur eaz` |
| `FATURA-T33-I047` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I048` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I049` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I050` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `urn n r ad urgpea` |
| `FATURA-T33-I051` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn ur nn upeaz` |
| `FATURA-T33-I052` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I053` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an ur an upeaz` |
| `FATURA-T33-I054` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn r an rpeaz` |
| `FATURA-T33-I055` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I056` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an ur an upeaz` |
| `FATURA-T33-I057` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I058` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an ur eaz` |
| `FATURA-T33-I059` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `urn n r ad urgpea` |
| `FATURA-T33-I060` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn r an rpeaz` |
| `FATURA-T33-I061` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I062` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I063` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I064` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an urr an upeaz` |
| `FATURA-T33-I065` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I066` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an urr an upeaz` |
| `FATURA-T33-I067` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an ur nn upeaz` |
| `FATURA-T33-I068` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `urn n ur an u eaz` |
| `FATURA-T33-I069` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an ur eaz` |
| `FATURA-T33-I070` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I071` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `urn a rr nd rpeaz` |
| `FATURA-T33-I072` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I073` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I074` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `urn a rr nd rpeaz` |
| `FATURA-T33-I075` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I076` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I077` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I078` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I079` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an ur an upeaz` |
| `FATURA-T33-I080` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I081` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an ur an upeaz` |
| `FATURA-T33-I082` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an r an rpeaz` |
| `FATURA-T33-I083` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I084` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn urr an ur eaz` |
| `FATURA-T33-I085` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an urr an upeaz` |
| `FATURA-T33-I086` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I087` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I088` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur nn upeaz` |
| `FATURA-T33-I089` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I090` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I091` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an urr an u eaz` |
| `FATURA-T33-I092` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I093` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I094` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an ur an upeaz` |
| `FATURA-T33-I095` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I096` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an urr an upeaz` |
| `FATURA-T33-I097` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an ur eaz` |
| `FATURA-T33-I098` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I099` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I100` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn r an rpeaz` |
| `FATURA-T33-I101` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I102` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an ur an upeaz` |
| `FATURA-T33-I103` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an ur an upeaz` |
| `FATURA-T33-I104` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn upeaz` |
| `FATURA-T33-I105` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I106` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I107` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an r an rpeaz` |
| `FATURA-T33-I108` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I109` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I110` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I111` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an ur an upeaz` |
| `FATURA-T33-I112` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I113` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn ur nn upeaz` |
| `FATURA-T33-I114` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I115` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n ran urr an ur ea` |
| `FATURA-T33-I116` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I117` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an urr an upeaz` |
| `FATURA-T33-I118` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I119` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I120` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `urn n r ad urgpea` |
| `FATURA-T33-I121` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `urn a ur ad upeaz` |
| `FATURA-T33-I122` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I123` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I124` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an ur an upeaz` |
| `FATURA-T33-I125` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `urn n r ad urgpea` |
| `FATURA-T33-I126` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I127` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I128` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I129` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an r an rpeaz` |
| `FATURA-T33-I130` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I131` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `urn n ur an ur eaz` |
| `FATURA-T33-I132` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn urr an ur eaz` |
| `FATURA-T33-I133` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I134` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I135` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I136` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I137` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I138` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u an r nn rpeaz` |
| `FATURA-T33-I139` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I140` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `urn n ur an u eaz` |
| `FATURA-T33-I141` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I142` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `urn n r ad urgpea` |
| `FATURA-T33-I143` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n nn ur an upeaz` |
| `FATURA-T33-I144` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I145` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u n an ur an upeaz` |
| `FATURA-T33-I146` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I147` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `u nn r nn rpeaz` |
| `FATURA-T33-I148` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `urn a rr nd rpeaz` |
| `FATURA-T33-I149` | `document.supplier.name` | `wrong_flagged` | `Duran, Morgan and Lopez` | `urn a r ad urpeaz` |
| `FATURA-T35-I000` | `document.totals.total_incl_tax` | `missed` | `645.06` | `None` |
| `FATURA-T35-I000` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I001` | `document.totals.total_incl_tax` | `missed` | `783.13` | `None` |
| `FATURA-T35-I002` | `document.totals.total_incl_tax` | `missed` | `254.52` | `None` |
| `FATURA-T35-I002` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I003` | `document.totals.total_incl_tax` | `missed` | `533.47` | `None` |
| `FATURA-T35-I004` | `document.totals.total_incl_tax` | `missed` | `780.31` | `None` |
| `FATURA-T35-I004` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I005` | `document.totals.total_incl_tax` | `missed` | `705.54` | `None` |
| `FATURA-T35-I005` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I006` | `document.totals.total_incl_tax` | `missed` | `80.45` | `None` |
| `FATURA-T35-I006` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I007` | `document.totals.total_incl_tax` | `missed` | `598.44` | `None` |
| `FATURA-T35-I008` | `document.totals.total_incl_tax` | `missed` | `1063.39` | `None` |
| `FATURA-T35-I009` | `document.totals.total_incl_tax` | `missed` | `1267.52` | `None` |
| `FATURA-T35-I009` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I010` | `document.totals.total_incl_tax` | `missed` | `989.72` | `None` |
| `FATURA-T35-I010` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I011` | `document.totals.total_incl_tax` | `missed` | `557.28` | `None` |
| `FATURA-T35-I011` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I012` | `document.totals.total_incl_tax` | `missed` | `296.53` | `None` |
| `FATURA-T35-I013` | `document.totals.total_incl_tax` | `missed` | `481.13` | `None` |
| `FATURA-T35-I013` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I014` | `document.totals.total_incl_tax` | `missed` | `801.45` | `None` |
| `FATURA-T35-I015` | `document.totals.total_incl_tax` | `missed` | `98.72` | `None` |
| `FATURA-T35-I015` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I016` | `document.totals.total_incl_tax` | `missed` | `199.94` | `None` |
| `FATURA-T35-I016` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I017` | `document.totals.total_incl_tax` | `missed` | `324.46` | `None` |
| `FATURA-T35-I018` | `document.totals.total_incl_tax` | `missed` | `752.05` | `None` |
| `FATURA-T35-I019` | `document.totals.total_incl_tax` | `missed` | `222.79` | `None` |
| `FATURA-T35-I019` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I020` | `document.totals.total_incl_tax` | `missed` | `772.20` | `None` |
| `FATURA-T35-I020` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I021` | `document.totals.total_incl_tax` | `missed` | `874.84` | `None` |
| `FATURA-T35-I022` | `document.totals.total_incl_tax` | `missed` | `954.33` | `None` |
| `FATURA-T35-I022` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I023` | `document.totals.total_incl_tax` | `missed` | `1063.23` | `None` |
| `FATURA-T35-I024` | `document.totals.total_incl_tax` | `missed` | `220.24` | `None` |
| `FATURA-T35-I025` | `document.totals.total_incl_tax` | `missed` | `393.14` | `None` |
| `FATURA-T35-I026` | `document.totals.total_incl_tax` | `missed` | `638.37` | `None` |
| `FATURA-T35-I026` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I027` | `document.totals.total_incl_tax` | `missed` | `493.39` | `None` |
| `FATURA-T35-I028` | `document.totals.total_incl_tax` | `missed` | `732.32` | `None` |
| `FATURA-T35-I029` | `document.totals.total_incl_tax` | `missed` | `250.34` | `None` |
| `FATURA-T35-I029` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I030` | `document.totals.total_incl_tax` | `missed` | `394.71` | `None` |
| `FATURA-T35-I031` | `document.totals.total_incl_tax` | `missed` | `372.00` | `None` |
| `FATURA-T35-I031` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I032` | `document.totals.total_incl_tax` | `missed` | `464.71` | `None` |
| `FATURA-T35-I032` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I033` | `document.totals.total_incl_tax` | `missed` | `215.68` | `None` |
| `FATURA-T35-I033` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I034` | `document.totals.total_incl_tax` | `missed` | `645.14` | `None` |
| `FATURA-T35-I034` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I035` | `document.totals.total_incl_tax` | `missed` | `212.81` | `None` |
| `FATURA-T35-I035` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I036` | `document.totals.total_incl_tax` | `missed` | `1051.55` | `None` |
| `FATURA-T35-I036` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I037` | `document.totals.total_incl_tax` | `missed` | `617.77` | `None` |
| `FATURA-T35-I038` | `document.totals.total_incl_tax` | `missed` | `975.57` | `None` |
| `FATURA-T35-I038` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I039` | `document.totals.total_incl_tax` | `missed` | `1176.35` | `None` |
| `FATURA-T35-I040` | `document.totals.total_incl_tax` | `missed` | `353.28` | `None` |
| `FATURA-T35-I041` | `document.totals.total_incl_tax` | `missed` | `867.71` | `None` |
| `FATURA-T35-I041` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I042` | `document.totals.total_incl_tax` | `missed` | `158.94` | `None` |
| `FATURA-T35-I042` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I043` | `document.totals.total_incl_tax` | `missed` | `735.09` | `None` |
| `FATURA-T35-I044` | `document.totals.total_incl_tax` | `missed` | `647.51` | `None` |
| `FATURA-T35-I044` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I045` | `document.totals.total_incl_tax` | `missed` | `796.84` | `None` |
| `FATURA-T35-I046` | `document.totals.total_incl_tax` | `missed` | `815.31` | `None` |
| `FATURA-T35-I046` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I047` | `document.totals.total_incl_tax` | `missed` | `35.49` | `None` |
| `FATURA-T35-I047` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I048` | `document.totals.total_incl_tax` | `missed` | `918.51` | `None` |
| `FATURA-T35-I048` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I049` | `document.totals.total_incl_tax` | `missed` | `1127.71` | `None` |
| `FATURA-T35-I049` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I050` | `document.totals.total_incl_tax` | `missed` | `343.38` | `None` |
| `FATURA-T35-I050` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I051` | `document.totals.total_incl_tax` | `missed` | `736.01` | `None` |
| `FATURA-T35-I052` | `document.totals.total_incl_tax` | `missed` | `1019.01` | `None` |
| `FATURA-T35-I053` | `document.totals.total_incl_tax` | `missed` | `1563.44` | `None` |
| `FATURA-T35-I054` | `document.totals.total_incl_tax` | `missed` | `1245.89` | `None` |
| `FATURA-T35-I054` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I055` | `document.totals.total_incl_tax` | `missed` | `169.29` | `None` |
| `FATURA-T35-I055` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I056` | `document.totals.total_incl_tax` | `missed` | `778.43` | `None` |
| `FATURA-T35-I056` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I057` | `document.totals.total_incl_tax` | `missed` | `677.27` | `None` |
| `FATURA-T35-I057` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I058` | `document.totals.total_incl_tax` | `missed` | `514.34` | `None` |
| `FATURA-T35-I058` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I059` | `document.totals.total_incl_tax` | `missed` | `324.09` | `None` |
| `FATURA-T35-I059` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I060` | `document.totals.total_incl_tax` | `missed` | `691.31` | `None` |
| `FATURA-T35-I060` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I061` | `document.totals.total_incl_tax` | `missed` | `911.54` | `None` |
| `FATURA-T35-I061` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I062` | `document.totals.total_incl_tax` | `missed` | `461.20` | `None` |
| `FATURA-T35-I063` | `document.totals.total_incl_tax` | `missed` | `963.83` | `None` |
| `FATURA-T35-I063` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I064` | `document.totals.total_incl_tax` | `missed` | `694.23` | `None` |
| `FATURA-T35-I064` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I065` | `document.totals.total_incl_tax` | `missed` | `397.39` | `None` |
| `FATURA-T35-I066` | `document.totals.total_incl_tax` | `missed` | `410.26` | `None` |
| `FATURA-T35-I066` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I067` | `document.totals.total_incl_tax` | `missed` | `254.41` | `None` |
| `FATURA-T35-I067` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I068` | `document.totals.total_incl_tax` | `missed` | `714.97` | `None` |
| `FATURA-T35-I069` | `document.totals.total_incl_tax` | `missed` | `1038.57` | `None` |
| `FATURA-T35-I070` | `document.totals.total_incl_tax` | `missed` | `724.25` | `None` |
| `FATURA-T35-I071` | `document.totals.total_incl_tax` | `missed` | `322.08` | `None` |
| `FATURA-T35-I072` | `document.totals.total_incl_tax` | `missed` | `1622.28` | `None` |
| `FATURA-T35-I072` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I073` | `document.totals.total_incl_tax` | `missed` | `182.92` | `None` |
| `FATURA-T35-I073` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I074` | `document.totals.total_incl_tax` | `missed` | `107.46` | `None` |
| `FATURA-T35-I075` | `document.totals.total_incl_tax` | `missed` | `610.50` | `None` |
| `FATURA-T35-I075` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I076` | `document.totals.total_incl_tax` | `missed` | `789.66` | `None` |
| `FATURA-T35-I077` | `document.totals.total_incl_tax` | `missed` | `438.97` | `None` |
| `FATURA-T35-I077` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I078` | `document.totals.total_incl_tax` | `missed` | `543.59` | `None` |
| `FATURA-T35-I078` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I079` | `document.totals.total_incl_tax` | `missed` | `538.61` | `None` |
| `FATURA-T35-I079` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I080` | `document.totals.total_incl_tax` | `missed` | `742.61` | `None` |
| `FATURA-T35-I082` | `document.totals.total_incl_tax` | `missed` | `1198.56` | `None` |
| `FATURA-T35-I083` | `document.totals.total_incl_tax` | `missed` | `681.55` | `None` |
| `FATURA-T35-I083` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I084` | `document.totals.total_incl_tax` | `missed` | `955.60` | `None` |
| `FATURA-T35-I084` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I085` | `document.totals.total_incl_tax` | `missed` | `289.04` | `None` |
| `FATURA-T35-I085` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I086` | `document.totals.total_incl_tax` | `missed` | `399.16` | `None` |
| `FATURA-T35-I086` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I087` | `document.totals.total_incl_tax` | `missed` | `459.10` | `None` |
| `FATURA-T35-I087` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I088` | `document.totals.total_incl_tax` | `missed` | `662.21` | `None` |
| `FATURA-T35-I088` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I089` | `document.totals.total_incl_tax` | `missed` | `433.89` | `None` |
| `FATURA-T35-I089` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I090` | `document.totals.total_incl_tax` | `missed` | `285.30` | `None` |
| `FATURA-T35-I091` | `document.totals.total_incl_tax` | `missed` | `803.41` | `None` |
| `FATURA-T35-I091` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I092` | `document.totals.total_incl_tax` | `missed` | `238.46` | `None` |
| `FATURA-T35-I092` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I093` | `document.totals.total_incl_tax` | `missed` | `684.15` | `None` |
| `FATURA-T35-I094` | `document.totals.total_incl_tax` | `missed` | `358.00` | `None` |
| `FATURA-T35-I094` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I095` | `document.totals.total_incl_tax` | `missed` | `248.59` | `None` |
| `FATURA-T35-I095` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I096` | `document.totals.total_incl_tax` | `missed` | `562.36` | `None` |
| `FATURA-T35-I096` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I097` | `document.totals.total_incl_tax` | `missed` | `305.38` | `None` |
| `FATURA-T35-I097` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I098` | `document.totals.total_incl_tax` | `missed` | `764.42` | `None` |
| `FATURA-T35-I098` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I099` | `document.totals.total_incl_tax` | `missed` | `398.80` | `None` |
| `FATURA-T35-I099` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I100` | `document.totals.total_incl_tax` | `missed` | `186.95` | `None` |
| `FATURA-T35-I100` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I101` | `document.totals.total_incl_tax` | `missed` | `486.92` | `None` |
| `FATURA-T35-I102` | `document.totals.total_incl_tax` | `missed` | `409.32` | `None` |
| `FATURA-T35-I102` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I103` | `document.totals.total_incl_tax` | `missed` | `876.98` | `None` |
| `FATURA-T35-I103` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I104` | `document.totals.total_incl_tax` | `missed` | `697.75` | `None` |
| `FATURA-T35-I104` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I105` | `document.totals.total_incl_tax` | `missed` | `429.86` | `None` |
| `FATURA-T35-I105` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I106` | `document.totals.total_incl_tax` | `missed` | `736.79` | `None` |
| `FATURA-T35-I106` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I107` | `document.totals.total_incl_tax` | `missed` | `1663.40` | `None` |
| `FATURA-T35-I107` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I108` | `document.totals.total_incl_tax` | `missed` | `253.24` | `None` |
| `FATURA-T35-I109` | `document.totals.total_incl_tax` | `missed` | `307.50` | `None` |
| `FATURA-T35-I109` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I110` | `document.totals.total_incl_tax` | `missed` | `231.08` | `None` |
| `FATURA-T35-I110` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I111` | `document.totals.total_incl_tax` | `missed` | `1044.01` | `None` |
| `FATURA-T35-I112` | `document.totals.total_incl_tax` | `missed` | `1043.51` | `None` |
| `FATURA-T35-I113` | `document.totals.total_incl_tax` | `missed` | `1298.67` | `None` |
| `FATURA-T35-I113` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I114` | `document.totals.total_incl_tax` | `missed` | `239.96` | `None` |
| `FATURA-T35-I115` | `document.totals.total_incl_tax` | `missed` | `338.20` | `None` |
| `FATURA-T35-I115` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I116` | `document.totals.total_incl_tax` | `missed` | `138.49` | `None` |
| `FATURA-T35-I116` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I117` | `document.totals.total_incl_tax` | `missed` | `410.39` | `None` |
| `FATURA-T35-I117` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I118` | `document.totals.total_incl_tax` | `missed` | `642.76` | `None` |
| `FATURA-T35-I119` | `document.totals.total_incl_tax` | `missed` | `316.73` | `None` |
| `FATURA-T35-I120` | `document.totals.total_incl_tax` | `missed` | `188.55` | `None` |
| `FATURA-T35-I120` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I121` | `document.totals.total_incl_tax` | `missed` | `1286.45` | `None` |
| `FATURA-T35-I121` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I122` | `document.totals.total_incl_tax` | `missed` | `359.47` | `None` |
| `FATURA-T35-I122` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I123` | `document.totals.total_incl_tax` | `missed` | `33.25` | `None` |
| `FATURA-T35-I123` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I124` | `document.totals.total_incl_tax` | `missed` | `535.92` | `None` |
| `FATURA-T35-I125` | `document.totals.total_incl_tax` | `missed` | `855.24` | `None` |
| `FATURA-T35-I126` | `document.totals.total_incl_tax` | `missed` | `390.01` | `None` |
| `FATURA-T35-I127` | `document.totals.total_incl_tax` | `missed` | `445.16` | `None` |
| `FATURA-T35-I128` | `document.totals.total_incl_tax` | `missed` | `747.16` | `None` |
| `FATURA-T35-I128` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I129` | `document.totals.total_incl_tax` | `missed` | `1285.38` | `None` |
| `FATURA-T35-I129` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I130` | `document.totals.total_incl_tax` | `missed` | `974.52` | `None` |
| `FATURA-T35-I130` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I131` | `document.totals.total_incl_tax` | `missed` | `340.53` | `None` |
| `FATURA-T35-I132` | `document.totals.total_incl_tax` | `missed` | `238.06` | `None` |
| `FATURA-T35-I133` | `document.totals.total_incl_tax` | `missed` | `1210.91` | `None` |
| `FATURA-T35-I134` | `document.totals.total_incl_tax` | `missed` | `145.74` | `None` |
| `FATURA-T35-I134` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I135` | `document.totals.total_incl_tax` | `missed` | `549.96` | `None` |
| `FATURA-T35-I136` | `document.totals.total_incl_tax` | `missed` | `1063.00` | `None` |
| `FATURA-T35-I137` | `document.totals.total_incl_tax` | `missed` | `1069.30` | `None` |
| `FATURA-T35-I137` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I138` | `document.totals.total_incl_tax` | `missed` | `391.32` | `None` |
| `FATURA-T35-I138` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I139` | `document.totals.total_incl_tax` | `missed` | `689.00` | `None` |
| `FATURA-T35-I139` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I140` | `document.totals.total_incl_tax` | `missed` | `1000.29` | `None` |
| `FATURA-T35-I140` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I141` | `document.totals.total_incl_tax` | `missed` | `672.80` | `None` |
| `FATURA-T35-I142` | `document.totals.total_incl_tax` | `missed` | `957.40` | `None` |
| `FATURA-T35-I142` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I143` | `document.totals.total_incl_tax` | `missed` | `235.79` | `None` |
| `FATURA-T35-I144` | `document.totals.total_incl_tax` | `missed` | `620.38` | `None` |
| `FATURA-T35-I144` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I145` | `document.totals.total_incl_tax` | `missed` | `655.92` | `None` |
| `FATURA-T35-I145` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I146` | `document.totals.total_incl_tax` | `missed` | `695.00` | `None` |
| `FATURA-T35-I146` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I147` | `document.totals.total_incl_tax` | `missed` | `911.63` | `None` |
| `FATURA-T35-I147` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T35-I148` | `document.totals.total_incl_tax` | `missed` | `1203.25` | `None` |
| `FATURA-T35-I148` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T35-I149` | `document.totals.total_incl_tax` | `missed` | `133.97` | `None` |
| `FATURA-T35-I149` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T36-I091` | `document.buyer.name` | `missed` | `Omar Washington` | `None` |
| `FATURA-T36-I106` | `document.buyer.name` | `missed` | `Donald Ryan` | `None` |
| `FATURA-T36-I111` | `document.buyer.name` | `missed` | `Sandra Miller` | `None` |
| `FATURA-T36-I145` | `document.buyer.name` | `missed` | `Leonard David` | `None` |
| `FATURA-T37-I009` | `document.invoice_date` | `missed` | `2011-06-09` | `None` |
| `FATURA-T37-I023` | `document.buyer.name` | `missed` | `Todd Hayes` | `None` |
| `FATURA-T37-I054` | `document.due_date` | `missed` | `1996-01-09` | `None` |
| `FATURA-T38-I068` | `document.totals.total_excl_tax` | `invalid` | `387.83` | `None` |
| `FATURA-T38-I086` | `document.due_date` | `missed` | `2010-06-09` | `None` |
| `FATURA-T38-I095` | `document.due_date` | `missed` | `2012-07-09` | `None` |
| `FATURA-T38-I106` | `document.due_date` | `missed` | `2011-10-09` | `None` |
| `FATURA-T38-I147` | `document.totals.total_excl_tax` | `invalid` | `477.88` | `None` |
| `FATURA-T39-I037` | `document.totals.total_tax` | `missed` | `54.83` | `None` |
| `FATURA-T39-I141` | `document.totals.total_tax` | `missed` | `30.93` | `None` |
| `FATURA-T39-I144` | `document.due_date` | `missed` | `2022-06-09` | `None` |
| `FATURA-T41-I000` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I001` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I002` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I003` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I004` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I005` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I006` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I007` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I008` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I009` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I010` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I011` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I012` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I013` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I014` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I015` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I016` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I017` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I018` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I019` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I020` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I021` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I022` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I023` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I024` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I025` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I026` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I027` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I028` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I029` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I030` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I031` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I032` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I033` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I034` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I035` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I036` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I037` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I038` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I039` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I040` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I041` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I042` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I043` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I044` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I045` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I046` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I047` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I048` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I049` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I050` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I051` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I052` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I053` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I054` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I055` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I056` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I057` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I058` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I059` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I060` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I061` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I062` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I063` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I064` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I065` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I066` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I067` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I068` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I069` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I070` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I071` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I072` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I073` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I074` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I075` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I076` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I077` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I078` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I079` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I080` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I081` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I082` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I083` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I084` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I085` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I086` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I087` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I088` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I089` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I090` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I091` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I092` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I093` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I094` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I095` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I096` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I097` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I098` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I099` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I100` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I101` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I102` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I103` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I104` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I105` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I106` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I107` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I108` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I109` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I110` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I111` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I112` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I113` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I114` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I115` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I116` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I117` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I118` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I119` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I120` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I121` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I122` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I123` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I124` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I125` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I126` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I127` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I128` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I129` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I130` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I131` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I132` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I133` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I134` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I135` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I136` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I137` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I138` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I139` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I140` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I141` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I142` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I143` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I144` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I145` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I146` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I147` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I148` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T41-I149` | `document.supplier.name` | `missed` | `Buchanan and Sons` | `None` |
| `FATURA-T43-I018` | `document.buyer.name` | `wrong_flagged` | `Aaron Thomas` | `Aar Tomas` |
| `FATURA-T43-I057` | `document.buyer.name` | `wrong_flagged` | `Tina Jones` | `Tinaa nes` |
| `FATURA-T43-I073` | `document.invoice_date` | `missed` | `2018-11-09` | `None` |
| `FATURA-T43-I092` | `document.buyer.name` | `wrong_flagged` | `Joshua Jones` | `Jos a nes` |
| `FATURA-T43-I110` | `document.buyer.name` | `wrong_flagged` | `Donald Wood` | `Dondd no d` |
| `FATURA-T43-I136` | `document.buyer.name` | `wrong_flagged` | `Douglas Rush` | `Dou s R ush` |
| `FATURA-T45-I000` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I001` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I002` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I003` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I004` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I005` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I006` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I007` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I008` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I009` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I010` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I011` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I012` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I013` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I014` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I015` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I016` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I017` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I018` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I019` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I020` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I021` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I022` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `DVST` |
| `FATURA-T45-I023` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I024` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I025` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I026` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I027` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I028` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I029` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I030` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I031` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I032` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I033` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I034` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I035` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I036` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I037` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I038` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I039` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I040` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I041` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I042` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I043` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I044` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I045` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I046` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I047` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I048` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I049` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I050` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I051` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I052` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I053` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I054` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I055` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I056` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I057` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I058` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I059` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I060` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I061` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I062` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I063` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I064` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I065` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I066` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I067` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I068` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I069` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I070` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I071` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I072` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I073` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I074` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I075` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I076` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I077` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I078` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I079` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I080` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I081` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I082` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I083` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I084` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I085` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I086` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I087` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I088` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I089` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `DVST` |
| `FATURA-T45-I090` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I091` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I092` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I093` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I094` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I095` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I096` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `DVST` |
| `FATURA-T45-I097` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I098` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I099` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I100` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I101` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I102` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I103` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I104` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I105` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I106` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I107` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I108` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I109` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I110` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I111` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I112` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I113` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I114` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I115` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I116` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `DVST` |
| `FATURA-T45-I117` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I118` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I119` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I120` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I121` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I122` | `document.invoice_number` | `wrong_flagged` | `INV94995500` | `07924 Daniel View` |
| `FATURA-T45-I122` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I123` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I124` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I125` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I126` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I127` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I128` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I129` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I130` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I131` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PvST` |
| `FATURA-T45-I132` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I133` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I134` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I135` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I136` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I137` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I138` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I139` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I140` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I141` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I142` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I143` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `IVST` |
| `FATURA-T45-I144` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I144` | `document.buyer.name` | `missed` | `Holly Johnson` | `None` |
| `FATURA-T45-I145` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I146` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I147` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I148` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T45-I149` | `document.supplier.name` | `wrong_flagged` | `Patton, Ortiz and Moore` | `PVST` |
| `FATURA-T46-I000` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I001` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I002` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I003` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I004` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I005` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I006` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I007` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I008` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I009` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I010` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I011` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I012` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I013` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I014` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I015` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I016` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I017` | `document.invoice_number` | `wrong_flagged` | `INV/42-12/085` | `98324 Espinoza View` |
| `FATURA-T46-I017` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I018` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I019` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I020` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I021` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I022` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I023` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I024` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I025` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I026` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I027` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I028` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I029` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I030` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I031` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I032` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I033` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I034` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I035` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I036` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I037` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I038` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I039` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I040` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I041` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I042` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I043` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I044` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I045` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I046` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I047` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I048` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I049` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I050` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I051` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I052` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I053` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I054` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I055` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I056` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I057` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I058` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I059` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I060` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I061` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I062` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I063` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I064` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I065` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I066` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I067` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I068` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I069` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I070` | `document.invoice_number` | `wrong_flagged` | `INV/42-13/129` | `98324 Espinoza View` |
| `FATURA-T46-I070` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I071` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I072` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I073` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I074` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I075` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I076` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I077` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I078` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I079` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I080` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I081` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I082` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I083` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I084` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I084` | `document.totals.total_tax` | `missed` | `19.57` | `None` |
| `FATURA-T46-I085` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I086` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I087` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I088` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I089` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I090` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I091` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I092` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I093` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I094` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I095` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I096` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I097` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I098` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I099` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I100` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I101` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I102` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I103` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I104` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I105` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I106` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I107` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I108` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I109` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I110` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I111` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I112` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I113` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I114` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I115` | `document.due_date` | `missed` | `2003-07-09` | `None` |
| `FATURA-T46-I115` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I116` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I117` | `document.invoice_number` | `wrong_silent` | `INV/39-62/316` | `INV/39-62/316 Invoice Date: 31-Aug-2021` |
| `FATURA-T46-I117` | `document.invoice_date` | `missed` | `2021-08-31` | `None` |
| `FATURA-T46-I117` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I118` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I119` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I120` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I121` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I122` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I123` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I124` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I125` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I126` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I127` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I128` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I129` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I130` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I131` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I132` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I133` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I134` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I135` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I136` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I136` | `document.totals.total_tax` | `missed` | `37.45` | `None` |
| `FATURA-T46-I137` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I138` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I139` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I140` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I141` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I142` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I143` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I144` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I145` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I146` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I147` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I148` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T46-I149` | `document.supplier.name` | `missed` | `Morton-Leach` | `None` |
| `FATURA-T48-I000` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I001` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I002` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I003` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I004` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I005` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I006` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I007` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I008` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I009` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I010` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I011` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I012` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I013` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I014` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I015` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I016` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I017` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I018` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I019` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I020` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I021` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I022` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I022` | `document.buyer.name` | `missed` | `Tracy Jensen` | `None` |
| `FATURA-T48-I023` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I024` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I025` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I026` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I027` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I028` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I029` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I030` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I031` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I032` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I033` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I034` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I035` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I036` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I037` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I038` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I039` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I040` | `document.invoice_date` | `missed` | `2010-06-09` | `None` |
| `FATURA-T48-I040` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I041` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I042` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I043` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I044` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I045` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I046` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I047` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I048` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I049` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I050` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I051` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I052` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I053` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I054` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I055` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I056` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I057` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I058` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I059` | `document.invoice_date` | `missed` | `2005-01-09` | `None` |
| `FATURA-T48-I059` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I060` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I061` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I062` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I063` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I064` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I065` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I066` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I067` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I068` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I069` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I070` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I071` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I072` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I073` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I074` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I075` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I076` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I077` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I078` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I079` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I080` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I081` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I082` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I083` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I084` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I085` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I086` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I087` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I088` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I089` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I090` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I091` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I092` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I093` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I094` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I095` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I096` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I097` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I098` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I099` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I100` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I101` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I102` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I103` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I104` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I105` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I106` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I107` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I108` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I109` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I110` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I111` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I112` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I113` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I114` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I115` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I116` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I117` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I118` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I119` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I120` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I121` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I122` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I123` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I124` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I125` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I126` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I127` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I128` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I129` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I130` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I131` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I132` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I133` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I134` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I135` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I136` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I137` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I138` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I139` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I140` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I141` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I142` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I143` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I144` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I145` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I146` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I147` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I148` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T48-I149` | `document.supplier.name` | `missed` | `Brooks LLC` | `None` |
| `FATURA-T49-I012` | `document.supplier.name` | `missed` | `Robinson-Carson` | `None` |
| `FATURA-T49-I018` | `document.supplier.name` | `missed` | `Robinson-Carson` | `None` |
| `FATURA-T49-I076` | `document.supplier.name` | `missed` | `Robinson-Carson` | `None` |
| `FATURA-T49-I127` | `document.supplier.name` | `missed` | `Robinson-Carson` | `None` |
| `FATURA-T50-I000` | `document.totals.total_incl_tax` | `missed` | `456.23` | `None` |
| `FATURA-T50-I000` | `document.totals.total_tax` | `missed` | `27.62` | `None` |
| `FATURA-T50-I000` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I002` | `document.totals.total_incl_tax` | `missed` | `482.50` | `None` |
| `FATURA-T50-I002` | `document.totals.total_tax` | `missed` | `29.87` | `None` |
| `FATURA-T50-I003` | `document.totals.total_incl_tax` | `missed` | `464.25` | `None` |
| `FATURA-T50-I003` | `document.totals.total_tax` | `missed` | `20.94` | `None` |
| `FATURA-T50-I003` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I004` | `document.totals.total_incl_tax` | `missed` | `904.15` | `None` |
| `FATURA-T50-I004` | `document.totals.total_tax` | `missed` | `31.33` | `None` |
| `FATURA-T50-I004` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I005` | `document.totals.total_incl_tax` | `missed` | `919.74` | `None` |
| `FATURA-T50-I005` | `document.totals.total_tax` | `missed` | `45.78` | `None` |
| `FATURA-T50-I005` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I009` | `document.totals.total_incl_tax` | `missed` | `112.93` | `None` |
| `FATURA-T50-I009` | `document.totals.total_tax` | `missed` | `7.25` | `None` |
| `FATURA-T50-I012` | `document.totals.total_incl_tax` | `missed` | `658.29` | `None` |
| `FATURA-T50-I012` | `document.totals.total_tax` | `missed` | `21.59` | `None` |
| `FATURA-T50-I012` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I013` | `document.totals.total_incl_tax` | `missed` | `481.57` | `None` |
| `FATURA-T50-I013` | `document.totals.total_tax` | `missed` | `17.72` | `None` |
| `FATURA-T50-I014` | `document.totals.total_incl_tax` | `missed` | `1381.57` | `None` |
| `FATURA-T50-I014` | `document.totals.total_tax` | `missed` | `72.18` | `None` |
| `FATURA-T50-I014` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I017` | `document.totals.total_incl_tax` | `missed` | `869.20` | `None` |
| `FATURA-T50-I017` | `document.totals.total_tax` | `missed` | `33.99` | `None` |
| `FATURA-T50-I017` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I018` | `document.totals.total_incl_tax` | `missed` | `799.39` | `None` |
| `FATURA-T50-I018` | `document.totals.total_tax` | `missed` | `52.62` | `None` |
| `FATURA-T50-I020` | `document.totals.total_incl_tax` | `missed` | `801.21` | `None` |
| `FATURA-T50-I020` | `document.totals.total_tax` | `missed` | `40.93` | `None` |
| `FATURA-T50-I021` | `document.totals.total_tax` | `missed` | `47.49` | `None` |
| `FATURA-T50-I023` | `document.totals.total_incl_tax` | `missed` | `128.40` | `None` |
| `FATURA-T50-I023` | `document.totals.total_tax` | `missed` | `6.39` | `None` |
| `FATURA-T50-I023` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I024` | `document.totals.total_tax` | `missed` | `31.57` | `None` |
| `FATURA-T50-I026` | `document.totals.total_incl_tax` | `missed` | `390.80` | `None` |
| `FATURA-T50-I026` | `document.totals.total_tax` | `missed` | `21.95` | `None` |
| `FATURA-T50-I029` | `document.totals.total_incl_tax` | `missed` | `1084.78` | `None` |
| `FATURA-T50-I029` | `document.totals.total_tax` | `missed` | `51.86` | `None` |
| `FATURA-T50-I029` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I030` | `document.totals.total_incl_tax` | `missed` | `867.32` | `None` |
| `FATURA-T50-I030` | `document.totals.total_tax` | `missed` | `32.59` | `None` |
| `FATURA-T50-I031` | `document.totals.total_incl_tax` | `missed` | `492.18` | `None` |
| `FATURA-T50-I031` | `document.totals.total_tax` | `missed` | `16.35` | `None` |
| `FATURA-T50-I031` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I035` | `document.due_date` | `missed` | `2002-07-09` | `None` |
| `FATURA-T50-I042` | `document.totals.total_incl_tax` | `missed` | `460.64` | `None` |
| `FATURA-T50-I042` | `document.totals.total_tax` | `missed` | `19.86` | `None` |
| `FATURA-T50-I042` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I043` | `document.totals.total_incl_tax` | `missed` | `549.20` | `None` |
| `FATURA-T50-I043` | `document.totals.total_tax` | `missed` | `33.10` | `None` |
| `FATURA-T50-I043` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I046` | `document.totals.total_incl_tax` | `missed` | `945.36` | `None` |
| `FATURA-T50-I046` | `document.totals.total_tax` | `missed` | `32.20` | `None` |
| `FATURA-T50-I050` | `document.totals.total_incl_tax` | `missed` | `48.70` | `None` |
| `FATURA-T50-I050` | `document.totals.total_tax` | `missed` | `1.49` | `None` |
| `FATURA-T50-I050` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I054` | `document.totals.total_incl_tax` | `missed` | `983.98` | `None` |
| `FATURA-T50-I054` | `document.totals.total_tax` | `missed` | `44.38` | `None` |
| `FATURA-T50-I054` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I057` | `document.totals.total_incl_tax` | `missed` | `859.39` | `None` |
| `FATURA-T50-I057` | `document.totals.total_tax` | `missed` | `30.99` | `None` |
| `FATURA-T50-I057` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I058` | `document.totals.total_incl_tax` | `missed` | `1000.22` | `None` |
| `FATURA-T50-I058` | `document.totals.total_tax` | `missed` | `52.60` | `None` |
| `FATURA-T50-I058` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I061` | `document.totals.total_incl_tax` | `missed` | `415.56` | `None` |
| `FATURA-T50-I061` | `document.totals.total_tax` | `missed` | `25.96` | `None` |
| `FATURA-T50-I061` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I062` | `document.totals.total_incl_tax` | `missed` | `442.02` | `None` |
| `FATURA-T50-I062` | `document.totals.total_tax` | `missed` | `28.62` | `None` |
| `FATURA-T50-I062` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I067` | `document.totals.total_incl_tax` | `missed` | `356.10` | `None` |
| `FATURA-T50-I067` | `document.totals.total_tax` | `missed` | `16.23` | `None` |
| `FATURA-T50-I067` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I069` | `document.totals.total_incl_tax` | `missed` | `1118.84` | `None` |
| `FATURA-T50-I069` | `document.totals.total_tax` | `missed` | `72.58` | `None` |
| `FATURA-T50-I070` | `document.totals.total_incl_tax` | `missed` | `1518.28` | `None` |
| `FATURA-T50-I070` | `document.totals.total_tax` | `missed` | `66.89` | `None` |
| `FATURA-T50-I071` | `document.totals.total_incl_tax` | `missed` | `160.82` | `None` |
| `FATURA-T50-I071` | `document.totals.total_tax` | `missed` | `10.08` | `None` |
| `FATURA-T50-I071` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I075` | `document.totals.total_incl_tax` | `missed` | `584.46` | `None` |
| `FATURA-T50-I075` | `document.totals.total_tax` | `missed` | `27.91` | `None` |
| `FATURA-T50-I075` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I076` | `document.totals.total_incl_tax` | `missed` | `930.27` | `None` |
| `FATURA-T50-I076` | `document.totals.total_tax` | `missed` | `57.23` | `None` |
| `FATURA-T50-I076` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I077` | `document.totals.total_tax` | `missed` | `11.00` | `None` |
| `FATURA-T50-I079` | `document.totals.total_incl_tax` | `missed` | `379.99` | `None` |
| `FATURA-T50-I079` | `document.totals.total_tax` | `missed` | `16.21` | `None` |
| `FATURA-T50-I080` | `document.totals.total_incl_tax` | `missed` | `1154.33` | `None` |
| `FATURA-T50-I080` | `document.totals.total_tax` | `missed` | `47.48` | `None` |
| `FATURA-T50-I082` | `document.totals.total_incl_tax` | `missed` | `1068.76` | `None` |
| `FATURA-T50-I082` | `document.totals.total_tax` | `missed` | `47.60` | `None` |
| `FATURA-T50-I084` | `document.totals.total_incl_tax` | `missed` | `1424.89` | `None` |
| `FATURA-T50-I084` | `document.totals.total_tax` | `missed` | `75.41` | `None` |
| `FATURA-T50-I087` | `document.totals.total_incl_tax` | `missed` | `567.72` | `None` |
| `FATURA-T50-I087` | `document.totals.total_tax` | `missed` | `18.81` | `None` |
| `FATURA-T50-I087` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I088` | `document.totals.total_incl_tax` | `missed` | `633.84` | `None` |
| `FATURA-T50-I088` | `document.totals.total_tax` | `missed` | `34.85` | `None` |
| `FATURA-T50-I089` | `document.totals.total_incl_tax` | `missed` | `582.79` | `None` |
| `FATURA-T50-I089` | `document.totals.total_tax` | `missed` | `20.67` | `None` |
| `FATURA-T50-I089` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I090` | `document.totals.total_incl_tax` | `missed` | `560.12` | `None` |
| `FATURA-T50-I090` | `document.totals.total_tax` | `missed` | `26.83` | `None` |
| `FATURA-T50-I090` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I093` | `document.totals.total_incl_tax` | `missed` | `507.28` | `None` |
| `FATURA-T50-I093` | `document.totals.total_tax` | `missed` | `22.28` | `None` |
| `FATURA-T50-I093` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I094` | `document.totals.total_incl_tax` | `missed` | `438.67` | `None` |
| `FATURA-T50-I094` | `document.totals.total_tax` | `missed` | `15.24` | `None` |
| `FATURA-T50-I094` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I096` | `document.totals.total_incl_tax` | `missed` | `536.61` | `None` |
| `FATURA-T50-I096` | `document.totals.total_tax` | `missed` | `20.29` | `None` |
| `FATURA-T50-I096` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I097` | `document.totals.total_incl_tax` | `missed` | `387.47` | `None` |
| `FATURA-T50-I097` | `document.totals.total_tax` | `missed` | `21.47` | `None` |
| `FATURA-T50-I097` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I101` | `document.due_date` | `missed` | `2015-06-09` | `None` |
| `FATURA-T50-I101` | `document.totals.total_incl_tax` | `missed` | `756.01` | `None` |
| `FATURA-T50-I101` | `document.totals.total_tax` | `missed` | `45.33` | `None` |
| `FATURA-T50-I102` | `document.totals.total_incl_tax` | `missed` | `714.69` | `None` |
| `FATURA-T50-I102` | `document.totals.total_tax` | `missed` | `34.68` | `None` |
| `FATURA-T50-I102` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I104` | `document.totals.total_incl_tax` | `missed` | `242.19` | `None` |
| `FATURA-T50-I104` | `document.totals.total_tax` | `missed` | `14.21` | `None` |
| `FATURA-T50-I106` | `document.totals.total_incl_tax` | `missed` | `628.29` | `None` |
| `FATURA-T50-I106` | `document.totals.total_tax` | `missed` | `39.55` | `None` |
| `FATURA-T50-I106` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I107` | `document.totals.total_incl_tax` | `missed` | `999.81` | `None` |
| `FATURA-T50-I107` | `document.totals.total_tax` | `missed` | `39.19` | `None` |
| `FATURA-T50-I107` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I108` | `document.totals.total_incl_tax` | `missed` | `579.34` | `None` |
| `FATURA-T50-I108` | `document.totals.total_tax` | `missed` | `36.52` | `None` |
| `FATURA-T50-I108` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I110` | `document.totals.total_incl_tax` | `missed` | `497.55` | `None` |
| `FATURA-T50-I110` | `document.totals.total_tax` | `missed` | `32.90` | `None` |
| `FATURA-T50-I111` | `document.totals.total_incl_tax` | `missed` | `223.79` | `None` |
| `FATURA-T50-I111` | `document.totals.total_tax` | `missed` | `11.67` | `None` |
| `FATURA-T50-I113` | `document.totals.total_incl_tax` | `missed` | `405.83` | `None` |
| `FATURA-T50-I113` | `document.totals.total_tax` | `missed` | `14.55` | `None` |
| `FATURA-T50-I113` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I115` | `document.totals.total_incl_tax` | `missed` | `402.35` | `None` |
| `FATURA-T50-I115` | `document.totals.total_tax` | `missed` | `14.18` | `None` |
| `FATURA-T50-I115` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I122` | `document.totals.total_incl_tax` | `missed` | `564.97` | `None` |
| `FATURA-T50-I122` | `document.totals.total_tax` | `missed` | `20.21` | `None` |
| `FATURA-T50-I122` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I123` | `document.totals.total_incl_tax` | `missed` | `370.50` | `None` |
| `FATURA-T50-I123` | `document.totals.total_tax` | `missed` | `17.64` | `None` |
| `FATURA-T50-I124` | `document.totals.total_incl_tax` | `missed` | `729.53` | `None` |
| `FATURA-T50-I124` | `document.totals.total_tax` | `missed` | `37.71` | `None` |
| `FATURA-T50-I124` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I126` | `document.totals.total_incl_tax` | `missed` | `102.54` | `None` |
| `FATURA-T50-I126` | `document.totals.total_tax` | `missed` | `3.58` | `None` |
| `FATURA-T50-I126` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I128` | `document.totals.total_incl_tax` | `missed` | `834.26` | `None` |
| `FATURA-T50-I128` | `document.totals.total_tax` | `missed` | `27.50` | `None` |
| `FATURA-T50-I129` | `document.totals.total_incl_tax` | `missed` | `1057.80` | `None` |
| `FATURA-T50-I129` | `document.totals.total_tax` | `missed` | `60.23` | `None` |
| `FATURA-T50-I130` | `document.totals.total_incl_tax` | `missed` | `554.97` | `None` |
| `FATURA-T50-I130` | `document.totals.total_tax` | `missed` | `16.82` | `None` |
| `FATURA-T50-I130` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I133` | `document.totals.total_incl_tax` | `missed` | `766.64` | `None` |
| `FATURA-T50-I133` | `document.totals.total_tax` | `missed` | `23.91` | `None` |
| `FATURA-T50-I133` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I134` | `document.totals.total_incl_tax` | `missed` | `893.17` | `None` |
| `FATURA-T50-I134` | `document.totals.total_tax` | `missed` | `60.46` | `None` |
| `FATURA-T50-I135` | `document.totals.total_incl_tax` | `missed` | `634.91` | `None` |
| `FATURA-T50-I135` | `document.totals.total_tax` | `missed` | `35.70` | `None` |
| `FATURA-T50-I135` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I136` | `document.totals.total_incl_tax` | `missed` | `564.05` | `None` |
| `FATURA-T50-I136` | `document.totals.total_tax` | `missed` | `33.66` | `None` |
| `FATURA-T50-I136` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I137` | `document.totals.total_incl_tax` | `missed` | `340.88` | `None` |
| `FATURA-T50-I137` | `document.totals.total_tax` | `missed` | `21.45` | `None` |
| `FATURA-T50-I137` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I142` | `document.totals.total_incl_tax` | `missed` | `600.17` | `None` |
| `FATURA-T50-I142` | `document.totals.total_tax` | `missed` | `20.77` | `None` |
| `FATURA-T50-I142` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I144` | `document.totals.total_incl_tax` | `missed` | `581.58` | `None` |
| `FATURA-T50-I144` | `document.totals.total_tax` | `missed` | `37.42` | `None` |
| `FATURA-T50-I144` | `document.currency` | `missed` | `USD` | `None` |
| `FATURA-T50-I147` | `document.totals.total_incl_tax` | `missed` | `413.96` | `None` |
| `FATURA-T50-I147` | `document.totals.total_tax` | `missed` | `16.98` | `None` |
| `FATURA-T50-I147` | `document.currency` | `missed` | `EUR` | `None` |
| `FATURA-T50-I148` | `document.totals.total_incl_tax` | `missed` | `615.82` | `None` |
| `FATURA-T50-I148` | `document.totals.total_tax` | `missed` | `21.78` | `None` |
