# STRL source pack: Bloomberg as of 10/7/26

Kenneth pulled these exports from a Bloomberg terminal on 10/7/26 (files dated 10/7 19:07 in `C:\Users\lionelke\Downloads\`). The CSVs here were transcribed on 10/12-13/26 for model v7 (`../STRL_PE_Comps_DCF_v7.xlsx`). Citation for the deck: **"Bloomberg BEst, as of 10/7/26"**.

Bloomberg files:

| Code | File | What it holds |
|---|---|---|
| XL | `STRL Bloomberg Data.xlsx` | Sheets: Random Stats, Ownership (screenshots only), Adjusted EPS, EBITDA, Gross Margin %, Adjusted Net Income (BEst by quarter and year, 2023-2028), ERN EPS / Revenue / Gross Margin % (earnings history plus forward estimates), Comps (EQRV table B51:J92 plus BI Peers screenshots) |
| FSA | `STRL Bloomberg Financial Statements Annuals.PDF` | 2018-2025 actuals, 2026E-2027E BEst (3 pages, printed 10/07/2026 16:07) |
| FSQ | `STRL Bloomberg Financial Statements Quarters.PDF` | Q3-24 to Q2-26 actuals, Q3-26E-Q4-26E BEst (3 pages, 16:08) |
| SEGA | `STRL Bloomberg Segments Annual.PDF` | Segment revenue, OI, margins, and segment GP and cost for FY24-25 (3 pages, 17:34) |
| SEGQ | `STRL Bloomberg Segments Quarterly.PDF` | Segment quarters, Q3-24 to Q4-26E (2 pages) |

Screenshots embedded in XL (extracted to `bbg_media/image1..13.png` in the 10-12 session scratchpad):

| Image | Screen | Used for |
|---|---|---|
| image1 | STRL multiples (Last 4Q / Next 4Q / FY26-28) | memo only: P/E FY26 26.46x / FY27 20.69x, on a different EPS set than the BI Peers screen |
| image2 | EEO / ERN summary | price $534.13, Buy/Hold/Sell 9/0/0, target $822, next print 11/03/26 (E), Q2-26 surprise |
| image3 | ANR | 12M target $822 (9 broker targets, low $700, high $1,000), the analyst list |
| image4 | GP, YTD | last $534.13; YTD high close $993.74 (6/4), low $297.62 (1/8) |
| image5, image6 | HDS / ownership | memo only |
| image7, image8, image9 | Q3/Q4-26 EPS, revenue and GM estimate history | Q3-26E EPS $6.15, Q4 $4.39; revenue $1.176B / $934.78M; GM 26.51% / 24.99% |
| image10, image11 | EQRV charts | BF P/E STRL 22.0x vs comps 19.6x; BF EV/EBITDA 14.7x vs 12.2x |
| image12, image13 | **BI Peers** | **peer P/E FY1/FY2 and EV/EBITDA FY1/FY2 (drive the v7 comps and the target)** |

## CSV → source map

| CSV | Rows | Source |
|---|---|---|
| `peer_multiples_bi_peers.csv` | 27 names: market cap, EV, EV/EBITDA LTM/FY1/FY2, P/E LTM/FY1/FY2 | XL Comps, image12 + image13 (typed by hand from the screenshot) |
| `peer_eqrv_blended_forward.csv` | 26 names: market cap (full precision), BF P/E, BF EV/EBITDA | XL sheet Comps rows 64-92 (read by openpyxl) |
| `strl_consensus_best.csv` | STRL BEst by quarter and year: adj. EPS, adj. EBITDA, GM %, adj. NI; FY26E/27E revenue, segments, G&A, OI, D&A, NCI, GAAP NI/EPS, capex, tax, SBC | XL sheets Adjusted EPS / EBITDA / Gross Margin % / Adjusted Net Income (cell refs in each row); FSA p.1-3 |
| `strl_financials_annual.csv` | 2021-2025 actuals | FSA p.1-3; SEGA p.1 for GAAP operating income |
| `strl_financials_quarterly.csv` | Q3-24 to Q4-26E | FSQ p.1; SEGQ p.1 |
| `strl_segments.csv` | segment revenue / OI / margin 2021-2027E; **segment GP and cost of revenue FY24-25** | SEGA p.1-2 |
| `strl_market.csv`, `strl_analyst_targets.csv` | price, target, ratings, the analyst list | image2, image3, image4 |
| `market_inputs_non_bloomberg.csv` | 10/7 closes for the peers, 52-week range, 10Y CMT | **not Bloomberg**: Yahoo chart API and U.S. Treasury, pulled 10/12/26 (see below) |

## What v7 takes from where

| v7 input | Value | Source |
|---|---|---|
| STRL price | $534.13 | image2 / image3 / image4 (Yahoo 10/7 close ties) |
| STRL BEst adj. EPS 2026E / 2027E | $20.03 / $25.62 | XL Adjusted EPS E13 / F13 |
| STRL BEst adj. EBITDA 2026E / 2027E | $908.2mm / $1,162.2mm | XL EBITDA E13 / F13 (replaces the v6 proxy Comps T23:U23) |
| STRL BEst revenue 2026E / 2027E | $4,104.7mm / $4,987.2mm | FSA p.1 |
| STRL LTM adj. EPS | $15.95 = 3.48 + 3.08 + 3.59 + 5.80 | XL Adjusted EPS D10, D11, E8, E9 (= ERN "Comp" column) |
| Consensus 12M target | $822, 9 Buy / 0 Hold / 0 Sell; low $700, high $1,000 (9 targets) | image3 |
| Peer P/E FY1 / FY2 | EME 23.80/21.06, FIX 35.79/28.94, IESC 26.69/22.86, MYRG 25.99/21.94, MTZ 24.02/17.81 | image12 / image13 |
| Peer EV/EBITDA FY1 / FY2 and EV | EME 15.63/13.99 ($34.24B), FIX 25.16/20.65 ($59.80B), IESC 20.32/14.64 ($12.13B), MYRG 14.05/11.87 ($4.80B), MTZ 13.18/10.48 ($20.98B) | image12 / image13 |

FY1/FY2 mapping: for December-FYE names FY1 = 2026, FY2 = 2027. STRL ties: $534.13 / $20.03 = 26.67x and / $25.62 = 20.85x, the same as the screen. IESC (September FYE) has FY1 = FY Sep-26 and FY2 = FY Sep-27: $308.83 / 26.69 = $11.57, which is the Yahoo FY26 mean v6 used. The calendarization stays as in v6: CY26 = 75% FY26 + 25% FY27; CY27 = FY27 proxy.

## Not in the Bloomberg export (kept from other sources, labelled in the model)

1. **Peer prices on 10/7.** Bloomberg gives market cap and multiples but no prices. Closes come from the Yahoo chart API (10/7/26). Cross-check: close x shares lands on the EQRV market cap (EME $784.66 x 44.1mm = $34.61B).
2. **10Y Treasury.** 5.28% on 10/7/26 (U.S. Treasury par yield curve). v6 used 5.24% at 10/9.
3. **Betas.** Yahoo 5Y monthly (10/9/26). Monthly betas don't move between 10/7 and 10/9 because no month-end falls in between.
4. **Peer revenue consensus 2026E/27E** (Yahoo 10/9). It only drives the comps revenue-growth column. Replace from Bloomberg (BI Peers, Revenue FY1/FY2).
5. **Peer LTM adjusted EPS** (Yahoo quarterly history). It only drives the LTM P/E row, which is context.
6. **Street-high 2027E EPS ($28.09) and revenue ($5,390mm)** (Yahoo 10/9, n=8 / 7). They drive the bull scenario and a reverse-DCF label. **Replace with the Bloomberg EEO high before the pitch.**
7. **STRL EPS analyst count.** Not in the export. The ANR screen counts 13 sources, 9 with ratings in consensus.
8. **52-week range** ($281.58 / $1,005.68, intraday, Yahoo). Unchanged on a 10/7 window. Bloomberg's GP screenshot is YTD and on closes only.

## Reconciliation: v6 historicals vs. Bloomberg

| Line | v6 (DCF tab) | Bloomberg | Verdict |
|---|---|---|---|
| Segment revenue 2021-25 (E-Infra / Transp / Building) | rows 17/19/21 | FSA p.1, SEGA p.1 | **ties to the $0.01mm**, every year |
| Consolidated revenue 2022-25 | row 23 | FSA p.1 | ties. 2021: v6 $1,414.4mm restated continuing ops vs. Bloomberg $1,581.8mm as first reported; Bloomberg's own 2021 segments sum to $1,414.4mm. Basis, not error. |
| Gross profit 2022-25 | row 27 | FSA p.1 | ties. 2021 basis as above ($203.5mm vs. $214.8mm). |
| G&A 2022-25 | row 29 | FSA p.1 | ties |
| Operating income 2022-24 | row 104 | FSA p.1 | ties |
| Operating income 2025 | $405.9mm GAAP | FSA headline $467.37mm; **SEGA p.1 "Operating Income or Losses" $405.92mm**; FSA's own line items (572.31 - 154.81 - 22.19 - 8.33 + 18.93) = $405.91mm | v6 confirmed. $467mm is Bloomberg's adjusted headline, which answers Nicholas's H32 comment for good. |
| Operating income 2021 | $107.0mm | segments 80.48 + 19.89 + 32.56 - 22.04 corporate - 3.88 acquisition = $107.01mm | ties |
| D&A 2023-25 | row 34 | FSA p.1 | ties. 2021-22 v6 is continuing ops ($32.5 / $50.6mm) vs. Bloomberg as reported ($34.2 / $52.1mm). Basis. |
| Capex, SBC 2021-25 | rows 45, 52 | FSA p.3 | ties |
| Tax rate 2023-25 | row 42 | FSA p.1 | within 0.1pt (memo row; projections use the 24.5% guide) |
| 6M-25 / 6M-26 revenue, GP, EBIT, D&A, adj. EBITDA, NCI | Market Data rows 39-45, C56 | FSQ p.1 (Q1 + Q2) | ties |
| FY25 adj. EBITDA, NCI, GAAP / adj. EPS | Market Data C44, H55, C46, C47 | FSA p.1-2 | ties ($503.82mm, $19.57mm, $9.38, $10.88) |
| RPO 6/30/26 | $4,233.6mm | FSQ "Order Backlog Value" Q2-26 $4,233.62mm | ties |
| **FY25 segment operating margins (DCF D143:D145)** | 23.6% / 12.1% / 10.2% | SEGA p.1: 346.04/1,466.78 = 23.59%, 77.81/640.67 = 12.15%, 39.07/382.60 = 10.21% | **confirmed** |
| Q2-26 E-Infra revenue (DCF O18 text) | "~$911mm = 78%" | FSQ / SEGQ: **$905.00mm = 77.5%** | **text corrected in v7**; no value depends on it (H1 E-Infra $1,502.7mm still ties to the "$1,503mm" note) |
| Segment gross margin (DCF O147 text) | "segment GM is not disclosed" | **SEGA p.1-2: FY25 segment GP E-Infra $424.55mm (28.9%), Transp $90.30mm (14.1%), Building $57.46mm (15.0%); FY24 27.6% / 12.9% / 17.2%** | **text corrected in v7.** The value change is a team decision (see deck-numbers file): v7 keeps the operating-margin proxy. |

No historical value changed in v7. Two notes were corrected (see the `Change Log v7` sheet).
