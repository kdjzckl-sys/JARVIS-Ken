# How the Q1 2026 net revenue summary was built

1. I opened `sales_q1.csv`. It has 60 order rows (plus a header) and the columns Date, Region, Product, Units and Revenue.
2. I checked what the file contains. Every date falls between January and March 2026: 20 rows in January, 19 in February and 21 in March. There are 4 regions (East, North, South, West) with no spelling variants or extra spaces. No values are missing.
3. I worked out the month from the Date column by keeping the year and month and dropping the day (for example, 2026-01-27 becomes January 2026). In the workbook this is a new Month column on the Data sheet. It holds the first day of each month, displayed as `yyyy-mm`.
4. The column I added up was **Revenue**. Units were not used in any total.
5. Negative rows: 3 rows have negative Revenue. They are refunds (East Toner −178.00 in January, North Desk chair −298.00 in February, South Copy paper −210.00 in March), adding up to −686.00. I kept them as they are, so they reduce the totals and the result is **net** revenue. Gross sales (positive rows only) were 25,912.00, and 25,912.00 − 686.00 = 25,226.00.
6. My control total, the plain sum of every value in the Revenue column, is **25,226.00**.
7. I built the Summary sheet with one row per region and one column per month. Each cell is a `SUMIFS` formula that adds Data!Revenue where Data!Region matches the row's region and Data!Month matches the column's month. A Total column adds each row, and a Total row adds each column. The bottom-right cell is the grand total.
8. I built the Check sheet. It shows the grand total from Summary next to `SUM` of the whole Data Revenue column, their difference (rounded to cents) and an OK/MISMATCH flag.
9. I checked the grand total in two ways. First, the script recomputed the whole table on its own in exact decimal arithmetic, and its grand total (25,226.00) equals the control total. Second, I read the saved workbook back and applied each SUMIFS rule to the Data sheet rows. Every cell matched `summary.csv`, so the difference is 0.00.
10. I saved the same table, as computed values, to `summary.csv`.
11. Note: one row appears twice with identical values (2026-01-19, East, Desk chair, 3 units, 447.00). The file has one row per order, and two identical orders on the same day are possible, so I kept both. If it is a duplicate entry, East's January figure and the grand total are 447.00 too high.

| Region | Jan 2026 | Feb 2026 | Mar 2026 | Total |
|---|---:|---:|---:|---:|
| East | 1,156.50 | 1,346.50 | 1,430.00 | 3,933.00 |
| North | 2,524.00 | 4,051.00 | 2,649.50 | 9,224.50 |
| South | 2,112.00 | 3,011.00 | 2,035.00 | 7,158.00 |
| West | 1,128.00 | 1,470.00 | 2,312.50 | 4,910.50 |
| **Total** | **6,920.50** | **9,878.50** | **8,427.00** | **25,226.00** |

**Takeaway:** Q1 2026 net revenue was 25,226.00, with February the strongest month at 9,878.50 and North the biggest region at 9,224.50 (about 37% of the total).
