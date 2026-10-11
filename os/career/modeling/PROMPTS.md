# Prompt library

Request templates for gordon, structured **Context / Input / Output / Exceptions**. Fill the
brackets and paste, or say "gordon, <template name> on <ticker>" and it fills the defaults.

Built from our own work rather than downloaded. The public libraries (WallStreetMojo, Techpresso,
Saladi) are generic. They don't know TRAPS.md, and one of the most-shared DCF prompts asks for "beta of [Y]%".
Beta is a coefficient, not a percentage.

---

## 1. DCF

- **Context:** valuing [TICKER] for [the pitch / a position / interview prep]. Valuation date [date], pricing date [close].
- **Input:** history from `edgar.py` (original filings); guidance from the latest 8-K Ex.99; [template path, if any].
- **Output:** UFCF build (EBIT x (1-t) + D&A - capex - change in NWC), 5-year projection by segment, WACC tab
  (relevered peer beta, FRED DGS10, Damodaran ERP), both terminal methods cross-checked, stub + mid-year,
  bridge, WACC x g and WACC x multiple grids, per-share move per 1pt WACC.
- **Exceptions:** any input without a source is ESTIMATE with the reason; TV > 75% of EV is stated on the Summary;
  the headline is recomputed outside the workbook before it is reported.

## 2. Trading comps

- **Context:** [TICKER] against [peer set or "propose one"], pricing date [close].
- **Input:** prices, diluted shares, debt, cash, NCI per peer; LTM from filings; forward EPS consensus with analyst count.
- **Output:** P/E (LTM, NTM, +1), EV/EBITDA (LTM, NTM), PEG; 25th / median / 75th; implied value per method;
  operating benchmarking (growth, margins, ROIC, backlog); rationale per peer, excluded peers included.
- **Exceptions:** calendarize non-December FYEs; same EPS basis throughout; label any forward-EBITDA proxy.

## 3. Three-statement model

- **Context:** [company], [annual / monthly], [5] years, [purpose].
- **Input:** 3 years of history; revenue drivers ([units x price / tiers / segments]); cost structure; headcount plan if relevant.
- **Output:** IS, BS, CF linked; revenue build tab; COGS / opex tab; capex and D&A schedule; working-capital
  schedule; debt schedule with interest; balance check row = 0 every period; CF ending cash = BS cash.
- **Exceptions:** circularity (interest on average debt) is handled on purpose and documented; no plugs except a
  labelled revolver draw or cash sweep.

## 4. LBO

- **Context:** [target], entry [date], hold [5] years.
- **Input:** entry multiple, leverage by tranche (revolver / TLB / notes) with pricing, fees, minimum cash, exit multiple.
- **Output:** sources & uses, debt schedule with mandatory amortization and cash sweep, FCF build, exit equity,
  IRR and MOIC; returns bridge (EBITDA growth / multiple / deleveraging); exit multiple x entry multiple grid.
- **Exceptions:** covenant headroom checked each year; the multiple-expansion share of returns is stated.

## 5. Accretion / dilution

- **Context:** [acquirer] buying [target] at [price or premium], [cash / stock / debt mix].
- **Input:** both companies' consensus EPS, share prices, diluted shares; cost of new debt; foregone interest on cash;
  synergies ($mm, phase-in, cost vs revenue); intangible write-up and amortization life.
- **Output:** pro forma EPS years 1-2, accretion / dilution %, the synergies needed to break even, sensitivity
  to price and mix.
- **Exceptions:** synergies carry a source or are labelled ESTIMATE; the P/E cross-over rule is checked against the full math.

## 6. Reverse DCF: what does the price imply?

- **Context:** [TICKER] at [price].
- **Input:** an existing base-case DCF (or build one with prompt 1).
- **Output:** the margin path, growth, WACC and exit multiple the price implies, one at a time with the rest at base;
  each labelled defensible / stretch / indefensible against history, peers and guidance.
- **Exceptions:** none. This runs before any bull or bear case.

## 7. Bull / bear case

- **Context:** a [long / short] case on [TICKER], built off [base file].
- **Input:** the base model plus the specific assumptions that differ, each with its evidence.
- **Output:** separate `_BULL` / `_BEAR` files; a change log (input, base value, new value, source, why); the
  football field across base / bull / bear.
- **Exceptions:** **inputs are never tuned to reach a target price.** If a method can't reach the price on
  defensible inputs, it stays below it in the Summary with the reason. That reads stronger than every method agreeing.

## 8. Model audit

- **Context:** [whose model], [what it's for], [deadline].
- **Input:** [file path].
- **Output:** `audit_xlsx.py` result; the TRAPS.md walk (clean / hit / n/a with cells); independent recompute of the
  headline; findings ranked by $/share impact, each with the fix.
- **Exceptions:** the audited file is not edited. A corrected `_v2` only on request. If it is graded coursework,
  findings are explained so Kenneth fixes them himself.

## 9. Filing extraction

- **Context:** need [line items / a note] from [TICKER]'s [10-K / 10-Q / deck].
- **Input:** `edgar.py TICKER` for tagged numbers; `pdf2md.py FILE --find "<note title>"`, then `--pages`, for untagged ones (backlog, contract estimates, segment detail).
- **Output:** a tidy table (line, period, value, units, filing, page or tag) ready to paste into Market Data.
- **Exceptions:** restated periods are flagged with both values; figures from a deck rather than a filing are marked as such.

## 10. Teach (coursework-safe)

- **Context:** learning [concept] for [class / interview].
- **Input:** Kenneth's own attempt or question.
- **Output:** the mechanic explained on a small worked example that is not the assignment; his file audited
  (prompt 8); quiz questions with the answers held back until he answers.
- **Exceptions:** never fills in the graded template or writes the graded deliverable.
