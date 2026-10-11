# Model standards

How a model gets built in this lane. The bar: a desk analyst opens the file cold and can tell
within a minute what was typed, where it came from, and whether it ties.

## Workbook layout

1. **Cover**: company, ticker, pricing date, valuation date, units, sign convention, version, the date sources were pulled.
2. **Market Data**: price, diluted shares (TSM), debt, cash, NCI, equity-method investments. One pricing date for everything.
3. **Historicals / operating model**: segments, P&L, the lines the projections drive from.
4. **Method tabs**: Comps, WACC, DCF, LBO, merger model, whatever the question needs.
5. **Summary**: football field, the call, the weighting and why, thesis, kill condition, catalyst date.
6. **Notes / Answer Key Notes** when it is a teaching build.

Every tab has labels in column B, periods across from D, and a **Notes / Source** column last.
`audit_xlsx.py` finds that column by its header, so name it that.

## Cells

- **Blue font = typed input, black = formula, green = link to another sheet.** One look tells a reviewer what was typed.
- One input lives in one cell. Everything else references it; the number is never typed twice.
- No constants inside formulas, except unit conversions (100, 1,000, 1e6), period counts (4, 12, 365)
  and 0.5 for mid-year. Growth rates, margins, multiples and tax rates are input cells.
- Percentages are stored as decimals. Units in every header: $mm, $/share, x, %.
- Historical columns are marked A, projections E. State the fiscal year end.
- One sign convention per model, stated on the Cover. In the UFCF build, cash outflows (capex, NWC build) are negative.

## Checks

Label every check row with the word "check" so `audit_xlsx.py` tests it.

- Balance sheet balances, every period (three-statement models).
- Cash-flow ending cash ties to balance-sheet cash.
- Historicals tie to reported: revenue, EBIT and diluted EPS within rounding, one tie-out row per line.
- Segments sum to consolidated.
- The EV bridge in the DCF matches the one on Market Data and Comps.

## DCF

- Stub period plus mid-year convention when the valuation date falls inside a fiscal year. Terminal value
  is discounted from the end of the final projection year.
- Run both terminal methods and cross-check them: the exit multiple the perpetuity method implies,
  and the perpetual growth the exit multiple implies. When terminal value is over ~75% of EV, say so on the Summary.
- Sensitivity grids: WACC x terminal growth and WACC x exit multiple, centred on base, in even steps.
  Also state the per-share move per 1pt of WACC.
- SBC is a real cost: either deduct it in UFCF or dilute the share count for it, never neither.
- Diluted shares by TSM. Note the circularity with the implied price rather than hiding it.

## Comps

- One pricing date. One EPS basis, adjusted or GAAP, never mixed. Calendarize to the target's fiscal year.
- Show 25th / median / 75th and the implied value at each. One line of rationale per peer, including the excluded ones.
- Forward EBITDA from consensus when it exists. A proxy (consensus revenue x LTM margin) is labelled as one.
- Show the consensus analyst count. One analyst is not a consensus.

## Scenarios

- Base, bull and bear are separate files or a scenario switch, never edits to the base.
  Each changed input carries its own source and why it differs from base.
- **Reverse before bull.** Solve for what the current price implies (margin path, growth, WACC, exit multiple)
  and say whether that is plausible against history, peers and guidance.
- A method that disagrees with the call stays in the Summary with its reason.
  Seven methods that all agree is a reason to suspect the inputs, not proof the call is right.

## Versioning

`_v1`, `_v2` for revisions. `_Template` (blank) next to `_ANSWER_KEY` (filled) for teaching builds.
`_BULL` / `_BEAR` for scenarios. Read a file before replacing it. Never overwrite one Kenneth has edited.

## Writing the call

- Run the slop layer on any written brief: `python bin/slop/score.py <brief> --fix` (repo root).
- These words must carry a number or get cut: *conservative* (than what?), *significant upside*,
  *cheap* / *expensive* (on which multiple, against which peer), *robust*, *synergies* (cost or revenue,
  $mm, which year), *best-in-class*, *fully priced*, *margin of safety* (what %).
- Thesis points are claim + number + source. A kill condition names a metric, a threshold and a date.
