# Andreessen lens — round 1

**Restatement:** An AI-run, pre-registered research loop turns published papers into systematic-macro ETF strategies, paper-tests them on a tamper-evident ledger, and hands the signals to Kenneth to trade by hand with his own capital and later with borrowed capital. The only customer is Kenneth, and the revenue is trading returns.

## Through this lens

The framework comes from "The Only Thing That Matters" (pmarchive, 2007). Of team, product and market, market matters most. A great market pulls a product out of a startup, and a bad market beats even a great team. You can see product/market fit when customers buy faster than you can deliver. A trading firm has no product buyers, so its "market" is whoever pays for the return stream: Kenneth's own capital, lenders and allocators. I price each of the three below from `FACTS.md`.

1. **How many real customers, and what they spend today.** In this version there is one customer: "No outside customer and no product revenue" (`PITCH.md`). His capital is `UNKNOWN` (FACTS §7). The lender pool is `UNSOURCED` and legally walled: under *Stoiber v. SEC*, notes that fund your own trading account are securities (FACTS §2, §6a). The only buyers with a sourced budget for this kind of output are allocators to systematic macro. Their AUM is $135B–$347B, and the sources disagree by more than 2x (FACTS §2). The money is real, but it already buys a finished product: DBMF, CTA and KMLM, about $7.6B combined at 0.75–0.90% fees (FACTS §1). The "later" solo/student market is `UNKNOWN`, with no buyer count. Prop-firm evaluation revenue of $2–4B/yr is an industry estimate with no primary source (FACTS §2).

2. **Growing, flat or shrinking.** The population of traders is growing: retail is 20–25% of US equity volume, there were record net inflows of about $308B in 2025, and DBMF passed $5B in Sept 2026 (FACTS §2, §4). But the supply of the thing being sold, published edge, shrinks as that population grows. Returns fall about 58% after publication (`PITCH.md`), and LLM-sentiment returns "fall as LLM adoption rises" (FACTS §4). The lab's own subperiods show the same: S6's Sharpe fell from 0.63 to 0.08 and S1-LS's from 0.49 to 0.11 (`RESULTS-v2.md`). The cited regulatory tailwind, the end of the PDT rule, doesn't reach this product: every GO-PAPER strategy rebalances monthly (`RESULTS-v2.md`, "Interpretations").

3. **Pull or push.** It would have to be pushed. Anyone paying for a return stream can buy a better one for free or for under 1%. Over the same 2012-05→2026-10 window, S1-U returned 6.0% CAGR at a 0.59 Sharpe, against SPY's 14.6% at 0.80 and 60/40's 9.3% at 0.78 (`RESULTS-v2.md`). No trial beat SPY's Sharpe on its own window (FACTS §6). The prototype's own chart headline concedes it: "Buy-and-hold made more." The one real selling point, a shallower drawdown (S1-U post-pub maxDD −15.4%), is exactly what the trend ETFs already sell in a liquid, regulated, daily-priced wrapper. DBMF has returned 9.99%/yr since its 2019 inception at 0.85% (FACTS §1). The borrow-to-trade model is also roughly break-even. The lab costs borrowed money at DTB3 + 1.50% (FACTS §4), and DTB3 was 4.05% on 2026-10-07 (`lab/.cache/fred_DTB3.csv`), so the cost is 5.55% against S1-U's 6.0%. That leaves about 0.45 pp/yr before tax, carrying a −15.4% drawdown. At *Stoiber*'s 6–12% note rates the spread is zero or negative.

4. **What PMF would look like here.** For the firm, a non-family allocator or lender commits capital after seeing a forward record that beats the cheapest substitute (60/40 or DBMF) net of tax and costs, with counsel's sign-off on the structure. None of that can be measured before the 2027-04-09 gate, and outside capital comes "Oct 2027 at earliest" (prototype clock). Today there are 0 realized forward sessions, $0 live capital and $0 outside capital (FACTS §6.3, §6.5). For the "later" market, PMF would mean outside traders or student funds paying for the loop. No one has been asked (`PITCH.md`).

5. **Is software eating this industry, and is this the software doing it?** Per "Why Software Is Eating the World" (*WSJ*, 2011), the opportunity is a non-software industry that software is about to take over. Systematic asset management was taken over long ago, and these exact premia (time-series momentum, carry, 1/N) are already sold as software-run ETFs. The closest well-funded attempts at software-sourced alpha died on returns, not on product. Quantopian had $48.8M of funding and 210k+ members and returned capital "due to the underperformance of its investment strategies." Sentient was liquidated in under two years (FACTS §3). The survivor, Numerai (about $550M AUM, self-reported), wins by pooling thousands of outside modelers, not by running one person's loop (FACTS §1). The near-zero LLM research cost in "why now" is near zero for every competitor too, which compresses the edge rather than opening a market (FACTS §4).

**Instant-PASS check (seat file).** The lender market size is `UNSOURCED`: hit. The buyers with a budget line, allocators, already spend it on cheaper ETFs, and lenders to an individual's account have no sourced budget line: hit. Every lender would have to be persuaded, using a backtest that loses to SPY, and the persuading is itself a likely unregistered offering until counsel reads it (FACTS §6a): hit.

## The deciding reason

The only buyer with a sourced budget for this output is the allocator to systematic-macro returns, and that buyer already has a cheaper, better, liquid product. Trend ETFs charge 0.75–0.90%, and SPY and 60/40 beat every one of the ten trials on the lab's own post-publication windows. The pitched customer count is one, his capital is `UNKNOWN`, the lender pool is `UNSOURCED` and legally walled, and borrowing to trade the lead strategy nets about 0.45 pp/yr at today's bill rate. Under a market-first framework, no pull means PASS however good the build is, and the build's pre-registration discipline is genuinely good. This lens doesn't argue against the loop as a personal research habit. It argues against spending firm-building time on a market that isn't pulling.

```vote
{
  "seat": "andreessen",
  "round": 1,
  "restatement": "An AI-run, pre-registered research loop turns published papers into systematic-macro ETF strategies, paper-tests them on a tamper-evident ledger, and hands the signals to Kenneth to trade by hand with his own capital and later with borrowed capital; the only customer is Kenneth and the revenue is trading returns.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md: 'No outside customer and no product revenue in this version.' Capital sizes: UNKNOWN (Kenneth's own and lenders' both).",
    "FACTS.md §2: 'Lenders to an individual's trading account. Market size UNSOURCED. Legally constrained (§6a)'; §6a Stoiber v. SEC: notes funding one's own trading account were held to be securities.",
    "RESULTS-v2.md: post-publication 2012-05-01 to 2026-10-08, S1-U CAGR 6.0% / Sharpe 0.59 vs SPY 14.6% / 0.80 and 60/40 9.3% / 0.78; FACTS.md §6: no trial beat SPY's post-publication Sharpe.",
    "FACTS.md §1: DBMF 0.85% fee, $5.61B AUM, 9.99%/yr since 2019 inception; DBMF + CTA + KMLM about $7.6B at 0.75-0.90% fees. That is the substitute a capital provider already buys.",
    "FACTS.md §2: managed-futures AUM $135B (eVestment) vs $347B (BarclayHedge), conflicting by more than 2x.",
    "lab/.cache/fred_DTB3.csv: DTB3 4.05% on 2026-10-07; at the lab's borrow cost of DTB3 + 1.50% (FACTS.md §4) = 5.55% vs S1-U's 6.0% post-publication CAGR, a spread of about 0.45 pp/yr before tax.",
    "FACTS.md §3: Quantopian ($48.8M raised, 210,000+ members) returned capital in 2020 'due to the underperformance of its investment strategies'; Sentient liquidated in under two years.",
    "FACTS.md §4: Lopez-Lira & Tang, 'strategy returns fall as LLM adoption rises'.",
    "prototype: chart headline 'Buy-and-hold made more. The paper book fell far less.'; status chips show Live capital $0 and Outside capital $0; the clock puts outside capital at 'Oct 2027 at earliest'."
  ],
  "falsifier": "Sourced pull from someone other than Kenneth. Either outside traders or student-managed funds agree to pay for the loop's output at a stated price (at least 3 of 20 priced asks), or a non-family capital provider commits money under a structure securities counsel has cleared. For the firm version, a forward record that beats 60/40 and DBMF net of costs over the same window would also reopen it.",
  "kill_condition": "If by 2026-10-23 no one other than Kenneth has agreed to pay for any output of the loop (fewer than 3 of 20 priced asks), the firm framing is dead and this stays a zero-added-hours personal research habit. If by the 2027-04-09 gate review the forward record trails 60/40 net of costs, the borrowed-capital plan is dead too.",
  "test": "14 days, 2026-10-09 to 2026-10-23: offer the research loop (pre-registration, deflated backtest, hash-chained forward ledger) as a priced semester pilot ($500 per fund, or $20/mo per individual) to 20 officers of student-managed funds at other schools and active solo traders. No capital is solicited, so no securities exposure. Pass: at least 3 of 20 agree to a paid pilot, or at least 5% of 200 or more targeted visitors leave an email on a landing page showing that price. Kill: 0 of 20.",
  "changed": false,
  "new_evidence": ""
}
```
