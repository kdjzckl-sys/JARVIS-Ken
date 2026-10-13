# STRL deck numbers, model v7 (Bloomberg as of 10/7/26)

> **Superseded for slide 12 (10/13, 01:00).** The bull case is now v7 Scenarios grid cell I36: our EPS +5% at 24.0x, **$720**. It replaces the Yahoo Street-high bull at $700 (Change Log v7, row 170). Expected value is $602.50 (+12.8%). The slides were built from `deck/numbers.json` and read every number from v7 cells; `deck/numbers.md` is the current tie-out. Everything else below still holds.

Generated 10/13/26 from the recalculated `os/career/strl-valuation/STRL_PE_Comps_DCF_v7.xlsx`, read back after the Excel recalc rather than from cached values. `audit_xlsx.py` reports 0 errors and 0 warnings. An independent recompute from the typed inputs ties every number below to the cent (`runtime/overnight/2026-10-12/work/strl-model/recompute_v7.out`). Street citation: **"Bloomberg BEst, as of 10/7/26"**, except where a line says Yahoo. Source pack: `bloomberg-2026-10-07/SOURCES.md`.

VERIFY before the pitch: (1) the Street-high 2027E EPS behind the bull case ($28.09, Yahoo 10/9, not in the Bloomberg export: pull EEO at the terminal); (2) the 25 / 50 / 25 scenario probabilities, a team assumption with no source; (3) the peer mean leans on FIX at 28.9x, and on the median the target is $630.

## Slides 1-2: headline

| Item | Value | v7 cell | Source |
|---|---|---|---|
| 12-month price target | **$645** | Summary D18 | P/E 2027E at the peer mean x our 2027E adj. EPS, rolled forward at Ke, rounded to $5 |
| Unrounded target | $645.43 | Comps H61 x (1 + WACC D28) | |
| Implied upside | **20.8%** | Summary D19 | vs. $534.13 |
| Reference price | **$534.13, October 7, 2026 close** | Market Data C6 / C7 | Bloomberg (ANR / EEO / GP) |
| Recommendation | Overweight / Buy | Summary D20 | >+10% upside rule |
| Street consensus target | $822.00 (9 Buy / 0 Hold / 0 Sell; 9 targets, low $700, high $1,000) | Summary D13:E13, I13 | Bloomberg ANR 10/7/26 |
| Street return potential | +53.9% | (memo) | Bloomberg ANR 10/7/26 |
| 52-week range | $281.58 - $1,005.68 | Market Data C8:C9 | Yahoo intraday (low 12/17/25, high 6/4/26) |

Replace on slides 1-2: "$630 / 22.8% upside / $513 reference price, October 7th" becomes **"$645 / 20.8% upside / $534.13 reference price, October 7th"**.

## v7 vs. v6 bridge

| Step | Target (unrounded) | Change |
|---|---|---|
| v6: 22.11x x $25.85 x 1.1081 | $633.25 (shown $635) | |
| 1. Peer closes 10/9 → 10/7 (Yahoo EPS held) | $645.26 | +$12.02 |
| 2. Peer EPS Yahoo 10/9 → Bloomberg BEst 10/7 | $645.16 | -$0.10 |
| 3. Our 2027E adj. EPS ($25.85, unchanged) | $645.16 | $0.00 |
| 4. Ke 10.81% → 10.86% (rf 5.24% → 5.28%; relevered at 10/7 caps) | $645.43 (shown $645) | +$0.26 |

Peer P/E 2027E, v6 → v7: EME 21.48 → 21.06, FIX 28.51 → 28.94, IESC 22.02 → 22.86, MYRG 21.37 → 21.94, MTZ 17.15 → 17.81. The target moved because three of the five peers closed higher on 10/7 than on 10/9: IESC +3.8% ($308.83 vs. $297.52), MTZ +5.0% ($223.37 vs. $212.65), FIX +1.5% ($1,741.36 vs. $1,715.69); EME closed 0.6% lower and MYRG was flat. Swapping Yahoo EPS for Bloomberg BEst nets out (EME and MTZ down, MYRG up: -$0.10). No input was picked for its effect on the target. The change is the 10/7 pricing date Kenneth set.

Sensitivity of the target: $2.87 per 0.1x of peer-mean P/E; $24.97 per $1.00 of 2027E EPS; $5.82 per 1pt of Ke.

## Slide 9: comps with EMCOR

Peer set (n=5): EME, FIX, IESC, MYRG, MTZ. Forward P/E is Bloomberg BEst (BI Peers screen) and ties to the screen exactly. EV/EBITDA is model EV (one bridge, 10/7 close) over Bloomberg BEst EBITDA. Revenue growth for the peers is Yahoo 10/9 (not in the export); STRL's is BEst.

| Metric | STRL | EME | FIX | IESC | MYRG | MTZ | Peer mean | Peer median | v7 cells |
|---|---|---|---|---|---|---|---|---|---|
| Share price 10/7 ($) | 534.13 | 784.66 | 1,741.36 | 308.83 | 313.08 | 223.37 | | | Comps D8:D12, D23 |
| Market cap ($bn, Bloomberg) | 16.34 | 34.61 | 61.29 | 12.44 | 4.87 | 17.94 | | | Peer Build C43:C51 |
| P/E 2026E | 26.7x | 23.8x | 35.8x | 25.6x | 26.0x | 24.0x | 27.0x | 25.6x | Comps O8:O23 |
| P/E 2027E | 20.8x | 21.1x | 28.9x | 22.9x | 21.9x | 17.8x | 22.5x | 21.9x | Comps P8:P23 |
| EPS growth 26-27E | 27.9% | 13.0% | 23.7% | 12.1% | 18.5% | 34.9% | 20.4% | 18.5% | Comps Q8:Q23 |
| PEG 2027E | 0.75 | 1.62 | 1.22 | 1.90 | 1.19 | 0.51 | 1.29 | 1.22 | Comps R8:R23 |
| EV/EBITDA 2026E | 19.3x | 15.5x | 25.1x | 18.4x | 14.0x | 12.4x | 17.1x | 15.5x | Comps W8:W23 |
| EV/EBITDA 2027E | 15.1x | 13.9x | 20.6x | 14.5x | 11.9x | 9.9x | 14.2x | 13.9x | Comps X8:X23 |
| Revenue growth 26-27E | 21.5% | 9.9% | 19.0% | 32.2% | 15.5% | 18.4% | 19.0% | 18.4% | Comps G29:G44 |
| Gross margin, LTM | 23.8% | 19.4% | 25.7% | 26.3% | 12.5% | 10.1% | 18.8% | 19.4% | Comps H29:H44 |
| EBITDA margin, LTM | 20.2% | 11.5% | 17.9% | 13.8% | 7.4% | 8.0% | 11.7% | 11.5% | Comps I29:I44 |
| ROIC, LTM | 37.5% | 45.8% | 97.9% | 43.9% | 26.9% | 10.3% | 45.0% | 43.9% | Comps K29:K44 |
| Backlog / LTM revenue | 1.23x | 0.92x | 1.25x | 0.70x | 0.71x | 1.01x | 0.92x | 0.92x | Comps M29:M44 |

- STRL P/E 2027E vs. peer mean: **-7.4%** (Comps P24); vs. EMCOR -1.0%. P/E 2026E vs. mean: -1.4% (O24).
- STRL EV/EBITDA 2027E: 15.1x on the model EV (NCI at value, +6.5% vs. the peer mean, Comps X24). On Bloomberg's own screen (book NCI): **13.98x vs. a peer mean of 14.33x, a 2.4% discount**. The v6 "+17.8% EV/EBITDA premium" came from the proxy EBITDA. On BEst EBITDA the premium is gone.
- Bloomberg EQRV (blended 12-month forward): STRL 22.0x P/E vs. 19.6x for the whole-firm comps average; EMCOR 21.6x. That is slide 7's source. It is a different peer set and basis from the table above: keep slide 7 as it is and footnote the basis.
- The peer-mean P/E 2027E (22.52x) sits above the median (21.94x) because of FIX at 28.94x.

## Slide 10: our estimates vs. Bloomberg BEst

| | 2026E ours | 2026E BEst | Diff. | 2027E ours | 2027E BEst | Diff. | Ours: v7 cell | BEst source |
|---|---|---|---|---|---|---|---|---|
| Revenue | $4,279.9mm | $4,104.7mm | +4.3% | $5,252.2mm | $4,987.2mm | +5.3% | DCF I23 / J23 | FS Annuals p.1 |
| Adj. EPS | $20.71 | $20.03 | +3.4% | $25.85 | $25.62 | +0.9% | Comps C60 / C61 | sheet Adjusted EPS E13 / F13 |
| Gross margin | 25.25% | 25.07% | +18bp | 25.80% | 25.89% | -9bp | DCF I28 / J28 | sheet Gross Margin % E13 / F13 |
| G&A ($mm; % of rev.) | $235.4mm; 5.5% | $216.8mm; 5.3% | | $315.1mm; 6.0% | $261.4mm; 5.2% | | DCF I29:J30 | FS Annuals p.1 |
| EBITDA (ours GAAP; BEst adjusted) | $911.6mm | $908.2mm | +0.4% | $1,136.7mm | $1,162.2mm | -2.2% | DCF I36 / J36 | sheet EBITDA E13 / F13 |
| GAAP EPS (ours ex net interest) | $18.13 | $17.78 | | $22.66 | $23.81 | | DCF I116 / J116 | FS Annuals p.2 |

EBITDA basis: BEst is adjusted EBITDA (company definition; FY25 $503.8mm vs. $483.0mm GAAP). Ours is EBIT + D&A on a GAAP basis, so compare EBITDA on the slide with a footnote, or drop the row.

**Q&A trap. Where our 2027E EPS beat comes from** (DCF J116, Comps C65 / C69 vs. BEst):

| Piece of 2027E adj. EPS | Ours | Street (BEst) | Difference |
|---|---|---|---|
| GAAP operating EPS, ex net interest | $22.66 | ~$23.89 | -$1.23 |
| GAAP-to-adjusted add-back | $2.43 (FY26 guide gap, held flat) | $1.81 ($25.62 - $23.81) | $0.62 |
| Net interest | +$0.76 (interest income on net cash, ESTIMATE) | ~-$0.08 (BEst net interest expense $3.6mm, after tax and NCI) | ~+$0.84 |
| Adjusted EPS | $25.85 | $25.62 | +$0.23 |

(unverified: BEst GAAP and adjusted EPS can come from different analyst sets, so the Street split is approximate.) Read: on GAAP operating earnings our 2027E sits *below* the Street, despite 5.3% more revenue. The cause is G&A at 6.0% of revenue vs. the Street's 5.2% (Nicholas's call). The adjusted beat comes from the add-back held at the FY26 guide gap and from interest income on net cash. Know this before a judge asks.

## Slide 11: valuation

**Build:** our 2027E adj. EPS **$25.85** (Comps C61) x peer-mean P/E 2027E **22.52x** (Comps P18, Bloomberg BEst 10/7/26) = **$582.21** today (Comps H61) x (1 + Ke **10.86%**, WACC D28) = **$645.43** → **$645** (Summary D18).

Ke = 5.28% rf (10Y CMT, 10/7/26) + 1.508 relevered peer beta x 3.70% ERP (Damodaran, 10/1/26).

**Football field / cross-checks** (Summary rows 6-13; point = peer mean or grid midpoint):

| Method | Low | High | Point | vs. $534.13 | v7 cells |
|---|---|---|---|---|---|
| P/E LTM (Street adj. EPS) | $437 | $474 | $491 | -8.1% | Summary D7:G7 |
| P/E 2026E, our EPS | $498 | $538 | $560 | +4.9% | Summary D8:G8 |
| P/E 2027E, our EPS | $544 | $591 | $582 | +9.0% | Summary D9:G9 |
| EV/EBITDA 2026E, our EBITDA | $392 | $511 | $476 | -10.9% | Summary D10:G10 |
| DCF, perpetuity growth (3.0%, WACC 10.8%) | $323 | $405 | $364 | -31.9% | Summary D11:G11 |
| DCF, exit multiple (14.2x 2030E EBITDA) | $488 | $566 | $527 | -1.3% | Summary D12:G12 |
| 52-week range | $282 | $1,006 | $644 | +20.5% | Summary D6:G6 |
| Street targets (Bloomberg ANR) | $700 | $1,000 | $850 | +59.1% | Summary D13:G13 |

Point values outside the grid: DCF-PGM base **$358.73** (DCF D76, -32.8%), DCF exit base **$526.45** (E76, -1.4%), EV/EBITDA 2027E on our EBITDA $491.18 (Comps H63).

**Sensitivity, 12-month target** (Scenarios rows 32-37; same formula as Summary D18; $5 rounding):

| Our 2027E adj. EPS | 20.0x (fixed) 20.00x | 25th pct 21.06x | Median 21.94x | Mean (target) 22.52x | 75th pct 22.86x | 24.0x (fixed) 24.00x |
|---|---|---|---|---|---|---|
| $23.27 (-10%) | $515 | $545 | $565 | $580 | $590 | $620 |
| $24.56 (-5%) | $545 | $575 | $595 | $615 | $620 | $655 |
| $25.85 (+0%) | $575 | $605 | $630 | **$645** | $655 | $690 |
| $27.14 (+5%) | $600 | $635 | $660 | $680 | $690 | $720 |
| $28.44 (+10%) | $630 | $665 | $690 | $710 | $720 | $755 |

29 of 30 cells sit at or above $534.13 (Scenarios D39). The floor is $515: EPS 10% below ours at 20.0x. At today's price the stock trades at 20.7x our 2027E EPS (Summary E53): below the peer 25th percentile (21.06x), above only MTZ (17.81x).

**Reverse DCF: what $534.13 needs, one input at a time** (Summary rows 45-53):

| Input | Base | Breakeven | Label |
|---|---|---|---|
| Terminal growth (PGM) | 3.0% | 6.0% | indefensible |
| WACC (PGM) | 10.8% | 8.2% | indefensible |
| Beta implied (PGM) | 1.51 | 0.79 | indefensible |
| Exit multiple (x 2030E EBITDA) | 14.2x | 14.4x | defensible |
| Flat 2027-30E GM (PGM) | 26.2% | 36.1% | indefensible |
| 2027E revenue, 2027-30 scaled (PGM) | $5,252.2mm | $7,823.7mm | indefensible |
| P/E 2027E on our EPS | 22.5x | 20.7x | stretch |

Diagnostics: terminal value is 73% (PGM) / 81% (exit) of EV (DCF D69:E69); $45/share per 1pt of WACC (PGM, DCF D110); $18/share per 1pt of 2027-30E GM (D112). The PGM value implies 8.5x 2030E EBITDA (D79); the exit multiple implies 5.9% growth forever (E80).

## Slide 12: probability-weighted return

| Scenario | Method (model cells) | Value today | 12-month price | Probability | Return vs. $534.13 |
|---|---|---|---|---|---|
| Bear | DCF perpetuity growth (DCF D76), rolled at Ke | $358.73 | **$400** | 25% | -25.1% |
| Base | P/E 2027E peer mean x our EPS = target (Summary D18) | $582.21 | **$645** | 50% | +20.8% |
| Bull | Street-high 2027E EPS $28.09 x peer-mean P/E, rolled at Ke | $632.64 | **$700** | 25% | +31.1% |
| **Probability-weighted** | | | **$597.50** | 100% | **+11.9%** |

Cells: Scenarios D6:H9. The probabilities (G6:G8) are a **TEAM ASSUMPTION**, proposed 25 / 50 / 25 and editable. The bull EPS ($28.09) is Yahoo 10/9 (VERIFY on Bloomberg EEO).

| Probability set (bear / base / bull) | Expected price | Expected return | Return if the bear is today's DCF value ($360) |
|---|---|---|---|
| Proposed (team assumption, rows 6-8) (25 / 50 / 25) | $597.50 | +11.9% | +10.0% |
| Equal weight (33 / 34 / 33) | $582.30 | +9.0% | +6.5% |
| Base-heavy (20 / 60 / 20) | $607.00 | +13.6% | +12.1% |
| Bear-heavy (40 / 45 / 15) | $555.25 | +4.0% | +1.0% |
| Bull-heavy (15 / 45 / 40) | $630.25 | +18.0% | +16.9% |
| No bull (50 / 50 / 0) | $522.50 | -2.2% | -5.9% |

Breakeven: with the bull held at 25%, a bear weight above **50.9%** turns the expected return negative (Scenarios D29).

## What is still not Bloomberg (flag in footnotes or replace)

1. Peer revenue consensus, 2026E/27E (Yahoo 10/9): only the slide 9 revenue-growth row.
2. Peer LTM adjusted EPS (Yahoo quarterly history): only the LTM P/E row (Summary row 7).
3. Street-high STRL 2027E EPS $28.09 and revenue $5,390mm (Yahoo 10/9): the bull case and one reverse-DCF label.
4. Betas (Yahoo 5Y monthly, 10/9) and the 52-week range (Yahoo intraday): market statistics, not estimates.
5. Peer 10/7 closes (Yahoo chart). Close x shares ties to Bloomberg's market cap for each peer; the P/E multiples are Bloomberg's own.

## Historicals vs. Bloomberg

No historical changed. Bloomberg ties the model's 2021-25 segment revenue, 2022-25 P&L, capex, SBC, and the 6M-25 / 6M-26 LTM legs. It confirms the FY25 segment margins (23.6% / 12.1% / 10.2%) and GAAP EBIT of $405.9mm: Bloomberg's $467mm is its adjusted headline. Two notes were corrected: the Q2-26 E-Infra revenue is $905.0mm, not ~$911mm; and segment gross margin *is* disclosed for FY24-25. Full table: `bloomberg-2026-10-07/SOURCES.md`.

**Team decision (not applied):** Bloomberg's FY25 segment gross margins (E-Infra 28.9%, Transportation 14.1%, Building 15.0%; DCF rows 149-155) give a wider mix gap than the operating-margin proxy. Using them lifts 2027E GM from 25.80% to 25.92%, our 2027E EPS from $25.85 to $25.99, and the target to **$650** (unrounded $648.80); DCF-PGM $359 → $362. v7 keeps v6's proxy: it is the team's ratified build, and the swap raises a STRETCH input.
