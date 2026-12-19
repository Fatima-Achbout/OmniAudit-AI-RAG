# E3-S0-02 — Matching, Tolerance, and Discrepancy Rules

> **Ticket:** `E3-S0-02` (Sprint 0 — Research, Scope, and Shared Contracts)  
> **Owner:** Engineer 3  
> **Principle:** *AI explains; business code decides.* All calculations use Python `Decimal` (never `float`, never LLM math).

---

## 1. Document & Line-Item Matching Keys

### Header-Level Matching (`Invoice ↔ PO ↔ GRN`)
1. **PO Reference Link:**
   - `invoice.po_reference` == `purchase_order.po_number`
   - `goods_received_note.po_reference` == `purchase_order.po_number`
   - If PO or GRN is missing → route dossier to **`À vérifier`** (`missing_document`).
2. **Supplier Match:**
   - Match via `supplier.ice` (preferred) or normalized `supplier.name` (case-insensitive, trimmed, whitespace-collapsed).
   - Map `(ice / name)` → internal `supplier_id` (e.g. `SUP-001`) and `contract_id` (e.g. `CTR-FR-001`) for `rag_service`.
3. **Currency Consistency:**
   - `invoice.currency` == `purchase_order.currency` (ISO 4217, e.g. `EUR`, `MAD`, `USD`).
   - Unknown or mismatched currency → route to **`À vérifier`** (no implicit FX conversion).

### Line-Item Matching
- **Primary Key:** `line.reference` (SKU / article code, e.g. `ROUL-6204`, `JOINT-T40`).
- **Multiple GRNs:** Sum admissible received quantities across all GRNs referencing the same `po_number` and `line.reference`.
- **Unit Comparability:** `invoice_line.unit` must match `po_line.unit` and `grn_line.unit` (after basic normalization such as `pcs` / `pièce` / `u`). Non-comparable units → route to **`À vérifier`**.
- **Unmatched Invoice Line:** Invoice line has no matching `po_line` → flag `unmatched_line` (`high` severity).

---

## 2. Deterministic Arithmetic Formulas (`Decimal`)

All numeric strings from `doc_service` are parsed with `Decimal(str_val)` (never `float`).

| Check | Formula | Notes |
|---|---|---|
| **Line Total** | `expected_line_total = qty * unit_price - line_discount` | Compare against `invoice_line.line_total` |
| **Subtotal** | `expected_subtotal = sum(line_totals)` | Compare against `invoice.subtotal_ht` |
| **Tax Amount** | `expected_tax = expected_subtotal * (tax_rate / 100)` | Compare against `invoice.tax_amount` |
| **Grand Total** | `expected_total = expected_subtotal - global_discount + transport + expected_tax` | Compare against `invoice.total_ttc` |
| **Price Delta** | `Δ price = invoiced_unit_price - ordered_unit_price` | Positive = overcharge |
| **Price Delta %** | `Δ price % = (Δ price / ordered_unit_price) * 100` | Guard `ordered_unit_price == 0` |
| **Quantity Delta** | `Δ qty = invoiced_qty - admissible_received_qty` | `admissible_received_qty` comes from GRN(s) |
| **Delivery Delay** | `Δ days = actual_delivery_date - expected_delivery_date` | `grn.receipt_date - po.expected_delivery_date` |
| **Payment Term Check** | `actual_term_days = invoice.due_date - invoice.invoice_date` | Compare against PO / contract `payment_term_days` |

---

## 3. Configurable Tolerances (Default Prototype Values)

Tolerances are externalized in `config.py` (and versioned in every audit report):

| Parameter | Default | Meaning |
|---|---|---|
| `rounding_epsilon` | `Decimal("0.02")` | Max allowed rounding difference on line/subtotal/tax/total arithmetic |
| `price_tolerance_percent` | `Decimal("0.00")` | Max unit price % increase allowed without contract justification (strict by default) |
| `price_tolerance_abs` | `Decimal("0.00")` | Max unit price absolute difference allowed |
| `qty_tolerance_percent` | `Decimal("0.00")` | Max invoiced-vs-GRN quantity % overage allowed without contract justification |
| `delivery_grace_days` | `0` | Grace days after `po.expected_delivery_date` before flagging `late_delivery` |

*(If a contract clause in `rag_service` specifies e.g. `tolerance_percent: "2"` or `price_revision_cap_percent: "3"`, Engineer 3's Python `Decimal` code evaluates whether `Δ <= contract_cap`.)*

---

## 4. Discrepancy Categories & `rag_service` Mapping

| Discrepancy `type` | Trigger Condition | Sent to `rag_service /analyze`? | Default Severity |
|---|---|---|---|
| `price_variance` | `Δ price > price_tolerance` | Yes (`price_variance`) | `medium` (≤ 5%) / `high` (> 5%) |
| `quantity_over_po` | `Δ qty > qty_tolerance` | Yes (`quantity_over_po`) | `high` |
| `late_delivery` | `Δ days > delivery_grace_days` | Yes (`late_delivery`) | `low` (≤ 3d) / `medium` (> 3d) |
| `discount` | Expected discount missing or lower than PO | Yes (`discount`) | `medium` |
| `transport` | Unordered or higher transport fee on invoice | Yes (`transport`) | `medium` |
| `tax` | Tax rate or tax calculation mismatch | Yes (`tax`) | `high` |
| `payment_terms` | `due_date - invoice_date` shorter than PO/contract | Yes (`payment_terms`) | `low` / `medium` |
| `arithmetic_error` | Recalculated line/subtotal/tax/total differs by `> rounding_epsilon` | No (purely deterministic) | `high` |
| `duplicate_invoice` | Same `(supplier_id, invoice_number)` or same `(supplier_id, total_ttc, invoice_date)` | No (purely deterministic) | `critical` |
| `missing_document` | Missing PO or GRN | No | `high` (routes to `À vérifier`) |
| `unmatched_line` | Invoice line reference not in PO | No | `high` |

---

## 5. Severity & Escalation Rules

| Severity | Meaning | Escalation |
|---|---|---|
| **`low`** | Minor variance (e.g. small late delivery, minor payment term diff) | AP Analyst review |
| **`medium`** | Moderate financial impact or contract-dependent variance | AP Analyst review; attach contract citation |
| **`high`** | Over-billing, over-quantity, tax/arithmetic error, missing doc | Finance Manager approval required; draft dispute if unjustified |
| **`critical`** | Duplicate invoice or severe variance | Immediate hold + Finance Manager escalation |
