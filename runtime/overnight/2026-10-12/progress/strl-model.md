STATUS: DONE

## Done
- [x] Read rules + brief + memory context; dumped v6 (work/strl-model/v6_*.txt)
- [x] Read every Bloomberg export: xlsx sheets, 13 screenshots, 4 PDFs
- [x] Pulled the non-Bloomberg 10/7 inputs: peer closes (Yahoo chart), 10Y CMT 5.28% (Treasury); 52-week range unchanged
- [x] A: source pack, 9 CSVs + SOURCES.md (CSV-to-source map + historical reconciliation)
- [x] B: v7 built from v6 (build_v7.py). Street inputs now Bloomberg 10/7; BEst EBITDA replaces the proxy; formulas live; Change Log v7 tab has 156 input/text rows plus an outputs block
- [x] C: Excel COM recalc (no LibreOffice on the box); breakeven WACC re-solved for $534.13 (solve_wacc.py); recalculated again. audit_xlsx: 0 errors / 0 warnings
- [x] D: Scenarios tab: bear/base/bull from model cells, editable probabilities (TEAM ASSUMPTION 25/50/25), alternative-probability table, breakeven bear weight, P/E sensitivity grid
- [x] E: independent recompute from typed inputs (recompute_v7.py -> recompute_v7.out): 29/29 tie to the cent, plus the v6->v7 bridge
- [x] F: deck-numbers-v7.md (generated from recalculated cells, every number cell-cited) + slides-9-12-v7.md (slide 12 kept)
- [x] G: v7 copied to Downloads (byte-identical)
- [x] gordon wiki brief written (raw/agents/gordon), slop-scored, contrast phrase fixed

## Files
- C:\Users\lionelke\Downloads\JARVIS\os\career\strl-valuation\STRL_PE_Comps_DCF_v7.xlsx
- C:\Users\lionelke\Downloads\STRL_PE_Comps_DCF_v7.xlsx (copy)
- C:\Users\lionelke\Downloads\JARVIS\os\career\strl-valuation\2026-10-13-deck-numbers-v7.md  <- strl-deck's input
- C:\Users\lionelke\Downloads\JARVIS\os\career\strl-valuation\2026-10-13-slides-9-12-v7.md
- C:\Users\lionelke\Downloads\JARVIS\os\career\strl-valuation\bloomberg-2026-10-07\ (SOURCES.md + 9 CSVs)
- C:\Users\lionelke\Downloads\JARVIS\JARVIS\wiki\raw\agents\gordon\2026-10-13-strl-v7-bloomberg.md
- C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\work\strl-model\ (build_v7.py, solve_wacc.py, recompute_v7.py + .out, gen_numbers.py, build_sourcepack.py, dumps)

## Next
Nothing. strl-deck builds from 2026-10-13-deck-numbers-v7.md.

## Notes for Kenneth
1. v7 target $645 vs. v6 $635; upside +20.8% vs. $534.13 (10/7). Bridge: peer closes 10/9->10/7 lift the peer-mean P/E 2027E from 22.11x to 22.52x (+$12.0; IESC +3.8%, MTZ +5.0%, FIX +1.5% on 10/7); Yahoo->BEst EPS -$0.10; Ke +$0.26. Our EPS unchanged at $25.85. Slides 1-2: "$645 / 20.8% / $534.13, Oct 7".
2. Historicals: Bloomberg contradicts none. FY25 segment margins (23.6/12.1/10.2%) and GAAP EBIT $405.9mm confirmed ($467mm is Bloomberg's adjusted headline). Notes fixed: Q2-26 E-Infra revenue $905.0mm (not ~$911mm); segment GM IS disclosed.
3. Team decision: the disclosed FY25 segment GM (E-Infra 28.9%) in the mix build gives a $650 target. Not applied: it's the team's v6 build, and the swap raises a STRETCH input.
4. Slide 12 probabilities are a TEAM ASSUMPTION (proposed 25/50/25): bear $400 / base $645 / bull $700, expected $597.50 (+11.9%). The return turns negative above a 51% bear weight.
5. Before Friday, at a terminal: STRL EEO high 2027E EPS (bull uses the Yahoo $28.09) and peer revenue FY1/FY2 (slide 9 growth row). These are the last Yahoo numbers on slides 9-12.
6. Q&A risk (slide 10): our 2027E EPS beat is not operating. GAAP operating EPS is ~$1.23 below the Street (G&A 6.0% vs. the Street's 5.2%); the beat comes from the add-back gap (+$0.62) and interest income (+$0.84). Nicholas should know.
7. EV/EBITDA: v6's +17.8% premium was a proxy artifact. On BEst EBITDA it's +6.5% on our EV and -2.4% on Bloomberg's screen.
8. Not readable or not in the export: STRL EPS analyst count, Street high/low EPS, peer revenue consensus, peer prices (used 10/7 Yahoo closes, which tie to the Bloomberg market caps). Two Bloomberg STRL P/Es exist: BI Peers 26.67x / 20.85x (used) vs. the multiples screen 26.46x / 20.69x.
