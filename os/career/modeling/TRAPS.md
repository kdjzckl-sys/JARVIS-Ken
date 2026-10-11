# Traps

Where valuation research usually goes wrong, and the check that catches it. Traps 1-16 come from
the STRL build (`os/career/strl-valuation/STRL_PE_Comps_DCF_ANSWER_KEY.xlsx`, `Answer Key Notes`
tab), where every one of them showed up in real data. 17-22 are the standard ones.

An audit walks this list and marks each trap **clean / hit / n/a** with cell references.

## 0. Backsolving

Tuning inputs until the model shows the answer someone wanted.
**Check:** for any requested conclusion, solve for the input value that gets there, holding the rest at
base. Compare it with history, peers and guidance. **Why it matters:** in
`os/career/strl-valuation/STRL_PE_Comps_DCF_ANSWER_KEY_v2.xlsx` (reverse DCF, DCF rows 118-140; computed
2026-10-11 from the 10/9/2026 close), getting STRL's perpetuity DCF to its $513 price took a 34.2% flat
2027-30 gross margin (guide 25.25%, best peer 26.3%), a 6.9% WACC (beta 0.46 against an observed 1.86), or
6.3% growth forever. Report that. Don't type it in.

## From the STRL build

1. **Pricing date.** Every price comes from one close. A stale target price next to fresh peer prices
   moves every multiple, and STRL moved 8% in one day.
2. **Diluted shares.** Cover-page basic shares plus the TSM increment from the EPS note. Watch splits
   after the 10-Q cover date (IESC 2-for-1 halves its equity value if missed). Count converts as debt
   or as shares, never both. In a loss quarter, diluted equals basic.
3. **Subsequent events.** Debt repaid or raised after the balance-sheet date (STRL repaid a $285mm term
   loan on 7/2/26). Read the subsequent-events note, not only the balance sheet.
4. **Cash quality.** JV / VIE cash is partly the partners' money (STRL: $158mm of $465mm). Treat
   restricted cash and marketable securities the same way across every peer.
5. **EV bridge.** One bridge everywhere: equity + debt + NCI (+ preferred) - cash - equity-method
   investments. Book NCI can understate the partners' claim badly: STRL's $33mm book NCI against ~$600mm
   at market is ~$18/share.
6. **EPS basis.** Adjusted against adjusted, GAAP against GAAP. LTM = the last four reported quarters on
   the same basis (STRL $15.95 adjusted vs $13.88 GAAP).
7. **Calendarization.** Non-December fiscal years: IESC ends in September, DY in January. A January-FYE
   "FY2027" is mostly calendar 2026.
8. **Forward EBITDA.** No free consensus exists. Consensus revenue x LTM margin is a proxy, so label it
   and replace it with FactSet / CapIQ before anything goes out.
9. **XBRL tag errors.** FIX's Q1-26 10-Q tagged a quarter as FY2025 revenue and SEC's frames API picked
   it up ($4.0B LTM instead of $11.2B). Classify periods by their dates and use original filings;
   `bin/edgar.py` does both.
10. **Restated history.** Discontinued operations and restatements change history (STRL 2021: $1,414mm
    restated vs $1,582mm first reported). Pick one basis on purpose; `edgar.py` lists every restated period.
11. **One-offs.** Gains below EBIT (STRL's $91mm deconsolidation gain) stay out of EBIT. Build "other
    operating" as the plug that makes EBIT tie to the 10-K, and say so.
12. **Working capital.** NWC = (current assets - cash) - (current liabilities - current debt - current
    leases). Customer float (STRL -13.8% of revenue) unwinds when growth slows. Acquisitions distort
    historical deltas.
13. **Stub period.** Part of the current year is already earned and sitting in the balance sheet.
    Discount only what's left of it.
14. **Cost of capital.** Relevered peer beta or observed beta, which rf date, which ERP source: each
    choice is a line in the notes. Show the per-share move per 1pt of WACC (STRL: ~$40).
15. **Exit multiple.** An LTM median at the top of a cycle is a peak multiple. Check the perpetual growth
    the exit multiple implies; above nominal GDP makes it the optimistic bookend.
16. **Peer set.** Exclude distressed names and say why (PRIM: negative operating income from project
    overruns). Use the median over the mean. One line of rationale per peer.

## Standard

17. **Leases.** EBITDA before rent needs lease liabilities in EV. Keep ASC 842 and IFRS 16 peers on the same basis.
18. **Units.** Thousands against millions across filings; per-share figures in $, not $mm.
19. **Circularity.** Interest on average debt, or TSM at the implied price. Either turn on iterative
    calculation on purpose or break the loop with beginning balances. Write down which.
20. **Thin consensus.** Show the analyst count. A one-analyst "consensus" (IESC forward) is one opinion.
21. **Tax.** Cash vs book tax, NOLs, and the guided ETR against statutory in the terminal year.
22. **SBC.** Adjusted metrics add it back. In a DCF it is either a cash cost or a dilution, never neither.
