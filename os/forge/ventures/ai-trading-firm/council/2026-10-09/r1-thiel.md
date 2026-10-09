# Thiel lens — round 1

**Restatement:** An AI-run, pre-registered research lab that turns published macro, trend and news-sentiment papers into gated ETF strategies with a tamper-evident forward paper record, so that Kenneth alone can trade his own capital and, later, borrowed capital.

Framework used: *Zero to One* (Thiel with Masters, 2014), ch. 3 (monopoly vs. perfect competition), ch. 5 (the four monopoly sources and last-mover advantage), ch. 8 (secrets) and ch. 13 (the seven questions), plus the 2014 *Wall Street Journal* essay "Competition Is for Losers." Paraphrased throughout. Nothing below is a quote from either work.

## Through this lens

**1. What is the secret, in one sentence most smart people would disagree with?**
The best candidate in the pitch is "a solo trader's edge is refusing to fool himself: pre-register, deflate for every trial, lock the record." Smart people don't disagree with that. It's the consensus of the quant literature the lab itself implements (deflated Sharpe, publication decay), so in ch. 8's terms it's a conventional truth, not a secret. The signals aren't secrets either, by construction: every one of the ten trials is sourced to a published journal article (`RESULTS-v2.md`, "Post-publication start dates and sources"), so anyone who read the same papers would build the same book. That is this seat's instant-PASS pattern, word for word. The lab's own output then sides with the consensus view: "No trial beat SPY's post-publication Sharpe on its own window" (`FACTS.md` §6). The one near-miss, S5 (0.68 vs 0.71), is a 2015 paper run on today's revised data, and it sits at WATCH.

**2. What is the smallest market this can dominate first, and who exactly is in it?**
The pitch names one buyer, "Kenneth, first" (`PITCH.md`), with $0 live capital and his own capital `UNKNOWN` (`FACTS.md` §6.5, §7). A one-person market with no capital in it can't be won in any sense that's worth anything. The market the returns would come from is the global liquid-ETF market, where the firm is a price-taker alongside every CTA. That's the opposite of ch. 3's small market you can own. The "later" market of solo and student traders is `UNKNOWN` and untested (`PITCH.md`). It's already served by Composer's "Trade With AI" and QuantConnect at $84/mo (`FACTS.md` §1), and by Collective2's marketplace of forward-recorded strategies (its own description, linked in the evidence).

**3. Which of the four monopoly sources does it build, and how fast?**
None of the four.
- *Proprietary technology:* none. It's stdlib Python implementing published rules (`FACTS.md` §6.1). The flagship S1 is Moskowitz–Ooi–Pedersen time-series momentum, which DBMF, CTA and KMLM already sell for 0.75–0.90%, on about $7.6B combined (`FACTS.md` §1–2).
- *Network effects:* none. There is one user and no outside contributors. Numerai built this mechanism with outside data scientists. Quantopian built it with 210,000+ members and still shut down "due to the underperformance of its investment strategies" (`FACTS.md` §1, §3).
- *Economies of scale:* none. In trading, scale works against you through capacity and market impact.
- *Branding:* none, and there's no record to build one on yet: 0 realized forward sessions (`FACTS.md` §6.3).

**4. Is it 10x better at something that matters, or 20% better at many things?**
Neither. At the thing a trading firm exists for, it does worse than the free substitute. The real-money candidate, S1-U, compounded 6.0%/yr after publication, against 14.6% for SPY and 9.3% for 60/40, at a Sharpe of 0.59 against 0.80 and 0.78 (`RESULTS-v2.md`). The prototype's own chart headline says so: "Buy-and-hold made more. The paper book fell far less." The smaller drawdown is real (S1-U's full-sample max drawdown was -19.0%, SPY's -55.2%). But that's the crisis-hedge property trend ETFs already package, so at best this is parity with DBMF, not 10x. The process is rigorous and well built (37 passing tests and a hash-chained ledger, per the prototype). Here, though, that rigor is hygiene. What it did was report honestly that there is no edge yet.

**5. Will this position hold in 2036? What erodes it?**
The pitch's own evidence erodes it. Published edges lose about 58% after publication (`PITCH.md`). In the lab, S6's Sharpe fell from 0.63 to 0.08 and S2's from 0.48 to -0.20 once their papers came out (`RESULTS-v2.md`, subperiods). LLM headline signals weaken: "strategy returns fall as LLM adoption rises" (`FACTS.md` §4). The "why now" is that LLM agents cut the cost of a research loop toward zero, but they cut it for every competitor at the same moment. That's a commoditization signal, the reverse of ch. 5's last-mover logic. Nothing in the design compounds with time or with users.

### The seven questions (ch. 13), scored plainly

| # | Question | Score | Why |
|---|---|---|---|
| 1 | Engineering | Weak | Not 10x. Below the free substitute on both return and Sharpe (Q4) |
| 2 | Timing | Weak | The PDT repeal matters to day traders. This book rebalances at month-end (S1/S3/S5/BOOK) and week-end (S4) (`RESULTS-v2.md`, "Interpretations"), so the repeal doesn't touch the product. The cheaper LLM research loop is cheaper for everyone |
| 3 | Monopoly | Fail | No starting market it can own (Q2). None of the four sources (Q3) |
| 4 | People | Not scored here | Another seat's function. For the record: a rigorous builder with no live trading record in the repo, and the FOMC Engine lost to a free proxy, 65.3% vs 91.7% (`FACTS.md` §3, §5) |
| 5 | Distribution | Weak | A trading firm's distribution is its capital. It has $0 of its own and $0 from outside. Outside money is fenced by Reves and Stoiber, and the plan puts it at "Oct 2027 at earliest" (`FACTS.md` §6a; prototype clock) |
| 6 | Durability | Fail | Q5 |
| 7 | Secret | Fail | Q1 |

**Strong answers: 0 of 7. The bar for INVEST is 5.** Two instant-PASS patterns apply. The first is a crowded category: liquid markets are the textbook case of the competition the 2014 essay says grinds profits toward zero. The second is no secret: the signal set is the published literature, by design.

## The deciding reason

The idea has no secret, and that's built into it. Every strategy comes from a published paper, the pitch itself cites the roughly 58% decay that follows publication, and the lab's own ten trials confirm the consensus: none beat SPY's Sharpe after publication. The firm would compete as a price-taker with no capital in the most competitive market there is, with none of the four monopoly mechanisms, and its "why now" lowers the same costs for every rival. What Kenneth has built is a good honesty machine. It is telling him, correctly, that he doesn't hold an edge, and a firm with no edge has nothing to build a monopoly on.

*(Web searches used: 1 of 3, on Collective2's forward-recorded track records.)*

```vote
{
  "seat": "thiel",
  "round": 1,
  "restatement": "An AI-run, pre-registered research lab that turns published macro, trend and news-sentiment papers into gated ETF strategies with a tamper-evident forward paper record, so that Kenneth alone can trade his own capital and, later, borrowed capital.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "RESULTS-v2.md: all ten trials are sourced to published journal articles (Moskowitz-Ooi-Pedersen 2012, Lucca-Moench 2015, Brogaard-Detzel 2015, Koijen et al. 2018, Cieslak et al. 2019, Shapiro et al. 2022), so the signal set is non-secret by construction",
    "FACTS.md §6: 'No trial beat SPY's post-publication Sharpe on its own window. The closest was S5 at 0.68 vs 0.71.'",
    "RESULTS-v2.md: S1-U post-publication CAGR 6.0% vs SPY 14.6% and 60/40 9.3%; Sharpe 0.59 vs 0.80 and 0.78",
    "RESULTS-v2.md subperiods: S6 Sharpe 0.63 before publication, 0.08 after; S2 0.48, then -0.20",
    "PITCH.md: 'Published edges lose about 58% of their returns after publication (McLean & Pontiff 2016)'",
    "FACTS.md §4: Lopez-Lira & Tang, 'strategy returns fall as LLM adoption rises'",
    "FACTS.md §1: DBMF (0.85%, $5.61B), CTA (0.75%, ~$1.56B) and KMLM (0.90%, $392.7M) already sell trend and managed-futures exposure; Composer 'Trade With AI' and QuantConnect serve the 'later' retail market",
    "FACTS.md §6.5 and §7: live capital $0, outside capital $0, Kenneth's own capital UNKNOWN",
    "prototype: chart headline 'Buy-and-hold made more. The paper book fell far less.'; S1-U card shows post-paper Sharpe 0.59 against 'SPY same' 0.80",
    "RESULTS-v2.md Interpretations: S1/S3/S5/BOOK rebalance at month-end and S4 at week-end, so the PDT-rule 'why now' doesn't apply to this book",
    "https://uk.trustpilot.com/review/collective2.com?page=2 : Collective2 says (self-reported) that it records strategy results forward from start, not from backtests, and lets subscribers copy the trades, so verifiable forward records are already a product"
  ],
  "falsifier": "A strategy built on a signal that appears in no published paper (Kenneth's own, for example from his forward-only news archive), which clears the lab's existing gates AND beats 60/40's Sharpe over the same holdout window sealed before the first run. Or: 5 named members of a tight starting market (for example, student-managed fund PMs) saying on a call, in their own words, that nothing they use gives them a verifiable systematic record, with at least one willing to pilot.",
  "kill_condition": "At the pre-registered gate review on 2027-04-09, if no paper strategy's realized forward Sharpe beats 60/40's Sharpe over the same forward window, and Kenneth still can't name in one sentence a signal absent from the published literature, the firm is dead and the lab continues only as a personal research habit.",
  "test": "By 2026-10-23, Kenneth writes his secret in one sentence and pre-registers one strategy built on it that no published paper describes. The rules and a sealed holdout (2021-10-01 to 2026-10-08) are hashed into the ledger before the first run, and the strategy runs through the existing gates at N = 11. Pass: DSR > 0.95 at N = 11 AND holdout Sharpe above 60/40's Sharpe on the same holdout. Any shortfall confirms there is no secret in hand. Cost: $0, no contact with anyone.",
  "changed": false,
  "new_evidence": ""
}
```
