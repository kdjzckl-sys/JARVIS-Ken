# t01 answer key (Level 1), computed by code

**Status:** MEASURED. Written by `data/make_data.py` (seed 20261106), which re-reads `data/sales_q1.csv` from disk and computes every number below. Do not edit by hand; re-run the script.

**Synthetic:** Larkspur Supply is a made-up office-supply wholesaler. Every row is generated.

## Step 1: the question and the columns

- Question: net revenue by region by month, Q1 2026.
- File columns: A Date, B Region, C Product, D Units, E Revenue. The viewer adds **F Month** in Step 4.
- Add up **E Revenue**. Group by **B Region** and by month, which comes from **A Date**. Product and Units are not needed for this question.

## Step 2: check the rows

- Data rows: **60** (grid rows 2 to 61).
- Region filter lists exactly **4** names: East, North, South, West.
- Months present: 2026-01, 2026-02, 2026-03.
- Refund rows (negative Revenue): **3**, total **-686.00**. They stay in: the question is net revenue.
  - 2026-01-27, East, Toner, -2 units, -178.00
  - 2026-02-18, North, Desk chair, -2 units, -298.00
  - 2026-03-24, South, Copy paper, -5 units, -210.00
- Sorting Revenue smallest first puts these 3 rows at the top.
- Rows per month: 2026-01: 20, 2026-02: 19, 2026-03: 21.
- Exact repeat (every column the same): 2026-01-19, East, Desk chair, 3 units, 447.00, at grid rows 12 and 13. The file has no order ID, so a second identical order and a double entry look the same. Keep both and note it for whoever owns the export; every total below includes both.
  - Not planted: the seeded random draw produced it. It was found when the Level 3 run flagged it (`ai-run.md`), then confirmed here by code.

## Step 3: control total

- SUM of Revenue (control total): **25,226.00**
- COUNT of Revenue: **60**
- Gross sales without the refunds would be 25,912.00, which is 686.00 too high for a net-revenue question.

## Steps 5 to 7: the Summary sheet (SUMIFS), with totals and the tie-out

| | A Region | B 2026-01 | C 2026-02 | D 2026-03 | E Total |
|---|---|---|---|---|---|
| 2 | North | 2,524.00 | 4,051.00 | 2,649.50 | 9,224.50 |
| 3 | South | 2,112.00 | 3,011.00 | 2,035.00 | 7,158.00 |
| 4 | East | 1,156.50 | 1,346.50 | 1,430.00 | 3,933.00 |
| 5 | West | 1,128.00 | 1,470.00 | 2,312.50 | 4,910.50 |
| 6 | Total | 6,920.50 | 9,878.50 | 8,427.00 | 25,226.00 |
| 8 | Control | 25,226.00 | | | |
| 9 | Check | 0.00 | | | |

Rows per cell (how many orders each SUMIFS adds up):

| Region | 2026-01 | 2026-02 | 2026-03 |
|---|---|---|---|
| North | 6 | 6 | 5 |
| South | 5 | 4 | 6 |
| East | 6 | 5 | 4 |
| West | 3 | 4 | 6 |

Formulas (Summary sheet): B2 `=SUMIFS(Data!$E:$E,Data!$B:$B,$A2,Data!$F:$F,B$1)` filled to D5; E2 `=SUM(B2:D2)` filled to E5; B6 `=SUM(B2:B5)` filled to E6; B8 the control total typed in; B9 `=E6-B8`.

## Step 8: the PivotTable

- A PivotTable sorts row labels A to Z: East, North, South, West. Same numbers as above, different row order. Compare by name, not by position.
- Pivot grand total: **25,226.00** = Summary E6.

## Step 9: the takeaway

| Region | Jan to Feb | Feb to Mar | Jan to Mar | Grows every month |
|---|---|---|---|---|
| North | +60.5% | -34.6% | +5.0% | no |
| South | +42.6% | -32.4% | -3.6% | no |
| East | +16.4% | +6.2% | +23.6% | yes |
| West | +30.3% | +57.3% | +105.0% | yes |

- Q1 leader: **North**, 9,224.50 (next: South, 7,158.00).
- Fastest growth, January to March: **West**, 1,128.00 to 2,312.50 = +105.0% ((March - January) / January).
- One takeaway that passes: "North led Q1 with 9,224.50 in net revenue, while West grew fastest, from 1,128.00 in January to 2,312.50 in March (+105.0%)."

## Spot checks used in Level 2

- West, 2026-03: 6 rows, sum 2,312.50 (filter Data to that region and month, select the Revenue cells, read Sum in the status bar).
- North, 2026-01: 6 rows, sum 2,524.00 (filter Data to that region and month, select the Revenue cells, read Sum in the status bar).
