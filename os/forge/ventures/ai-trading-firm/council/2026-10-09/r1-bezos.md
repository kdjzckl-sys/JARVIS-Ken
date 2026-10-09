# Bezos lens, round 1

**Restatement:** An AI-built personal research lab turns published trend, rates and news-sentiment papers into pre-registered, deflation-tested ETF strategies with a tamper-evident forward paper record, so Kenneth can trade his own capital and later borrowed capital. Today Kenneth is the only customer.

Lens sources: the PR/FAQ method as *Working Backwards* (Bryar & Carr, 2021) documents it; the 1997 shareholder letter (long term, customer obsession); the 2016 letter ("Day 1": resist proxies, embrace external trends); the 2015 letter (Type 1 and Type 2 decisions); the 2012 re:Invent remarks on what won't change; the flywheel (after Collins, *Good to Great*). Everything below paraphrases those works. Nothing is quoted from them.

## Through this lens

**1. The press release: does it describe a benefit the customer feels?**
*Working Backwards* says to write the finished product's launch release first and to stop if it doesn't excite a customer. Here is the honest release, written only from the lab's own numbers:

> *Student-run systematic macro desk opens its book.* The flagship rules-only ETF strategy, built from peer-reviewed trend research, earned 6.0% a year from May 2012 to October 2026, with a worst drawdown of 15%. Over the same window the S&P 500 earned 14.6% a year and a 60/40 portfolio 9.3%. Lenders may take part from October 2027 at the earliest, subject to securities counsel.

The only person who could be quoted in that release is the founder. The PR/FAQ's first FAQ, "why not just buy SPY, 60/40 or DBMF?", has its answer printed on the prototype: the chart's own headline reads "Buy-and-hold made more. The paper book fell far less", and the book section says "No trial beat it" (prototype; `RESULTS-v2.md`, "Post-publication against buy-and-hold"). That matches the first instant-PASS pattern on my lens: the release only makes sense to the founder.

**2. Which need won't change in 10 years?**
"Grow my money without blowing up, and don't fool myself" is durable, and the lab's discipline (sealed rules, DSR across every trial, a hash-chained record) serves it well. The edges the product sells are not durable, and the lab proves it on its own data. After publication S6 fell from a 0.63 Sharpe to 0.08, S2 from 0.48 to −0.20, S1-LS from 0.49 to 0.11 and S4 from 0.47 to 0.04 (`RESULTS-v2.md` subperiods). Lopez-Lira & Tang find that LLM-sentiment returns fall as adoption rises (FACTS §4). The durable need is already met at scale by trend ETFs: DBMF charges 0.85% and holds $5.61B (FACTS §1).

**3. Obsessed with customers or with competitors?**
Neither. The pitch is obsessed with its own process. The prototype opens on "How the firm turns a paper into a position" and a seven-station operating map, which is the company's view of itself, not a customer's outcome. The 2016 letter warns that process can quietly replace the result it was meant to serve, and that happens here: every gate measures against cash (DSR > 0.95, post-publication Sharpe > 0.30, forward Sharpe > 0), while the comparison against the customer's real alternative (SPY or 60/40) is "reported, not gates" (`RESULTS-v2.md`; FACTS §6.3). The machine can pass every gate it set and still leave its customer worse off than doing nothing.

**4. What's the flywheel?**
None turns with customers. The research loop gets harder with every idea by design, because each new trial raises the deflation bar (N = 10; FACTS §6.2). On the capital side every lender costs the same to reach, since each needs a personal pitch, counsel and a structure, and the law limits how many there can be (Reves; Stoiber v. SEC, FACTS §6a). The spread is thin too. By my rough arithmetic on lab numbers, S1-U's post-publication excess over T-bills is about 0.59 Sharpe × 7.4% vol ≈ 4.4%/yr. Take away the modeled borrowing cost of DTB3 + 1.50% and about 2.9%/yr is left before tax, from an unsecured note that a lender could beat on risk with a T-bill.

**5. One-way or two-way door?**
The pitch puts two doors behind one question. The research habit is a two-way door: it already exists, the daily task costs $0 and uses no LLM, and no money moves before 2027-04-09 (FACTS §4, §6.3). The "firm" is a one-way door, a Type 1 decision in the 2015 letter's terms. Borrowing from several people to fund one's own trading account is presumptively a securities offering, and antifraud liability applies either way (FACTS §6a). Long-game timing: the binding constraint is calendar time, not founder hours. Six months of forward record takes six months however many hours Kenneth puts in, so real time spent on a "firm" before the gate buys nothing the $0 habit doesn't.

**External trends (2016 letter).** The trends cited don't drive the customer benefit. The PDT repeal touches none of the three GO-PAPER strategies, which rebalance at month-end (S4 at week-end) and never day-trade (`RESULTS-v2.md`, "Interpretations"). LLMs cut the cost of building the lab, which was built in one day (FACTS §4), but not the cost of earning a return. The sentiment layer is unscored, and the literature says it decays with adoption.

**Unknown:** whether a second customer (other student or solo traders) wants the research discipline as a tool. PITCH.md marks it `UNKNOWN`. It is the only customer I can't rule out, and it is a different product from a trading firm.

## The deciding reason

I can't write a press release that a real customer would forward. For Kenneth, the only customer, the lab's own GO-PAPER strategies returned 6.0–7.7% a year after publication, against 14.6% for SPY and 9.3% for 60/40. For a lender, the FAQ "why not DBMF at 0.85%, or a T-bill?" has no answer, and the loan itself is likely a security. There is no flywheel, and the only thing that compounds, the forward record, compounds on the calendar rather than on Kenneth's hours. So the firm doesn't clear the bar for a one-way door, and the habit is a two-way door that needs no greenlight.

```vote
{
  "seat": "bezos",
  "round": 1,
  "restatement": "An AI-built personal research lab that turns published trend, rates and news-sentiment papers into pre-registered, deflation-tested ETF strategies with a tamper-evident forward paper record, so Kenneth can trade his own capital and later borrowed capital; today Kenneth is the only customer.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §6.2 / RESULTS-v2.md: GO-PAPER post-publication CAGR S1-U 6.0%, S1-LF 7.7% vs SPY 14.6% and 60/40 9.3% (2012-05 to 2026-10-08); BOOK-EW 7.5% vs 17.2% / 10.2%. No trial beat SPY's post-publication Sharpe.",
    "prototype: chart headline 'Buy-and-hold made more. The paper book fell far less.'; book section 'No trial beat it.'; page opens on an internal seven-station operating map, not a customer outcome",
    "PITCH.md: 'No outside customer and no product revenue in this version'; second market 'UNKNOWN and untested'",
    "FACTS.md §1: DBMF, the lender's substitute, 0.85% fee, $5.61B AUM, 9.99%/yr since 2019 inception",
    "FACTS.md §6a: Reves (1990) and Stoiber v. SEC (1998), where notes funding a borrower's own trading account were held to be securities",
    "RESULTS-v2.md subperiods: post-publication decay S6 0.63->0.08, S2 0.48->-0.20, S1-LS 0.49->0.11, S4 0.47->0.04; FACTS.md §4: LLM-sentiment returns fall as adoption rises (Lopez-Lira & Tang)",
    "RESULTS-v2.md: all gates are measured against cash; SPY/60/40 comparisons are 'reported, not gates'",
    "FACTS.md §4 / §6.3: daily task is $0 with no LLM; the real-money gate needs 6 months of forward record, reviewed 2027-04-09; realized forward sessions: 0",
    "RESULTS-v2.md Interpretations: the GO-PAPER strategies rebalance month-end, so the PDT change cited in PITCH.md's 'why now' touches none of them"
  ],
  "falsifier": "A one-page PR/FAQ with no capital ask, shown to 10 student or solo traders who trade their own money, gets at least 4 who say unprompted that they'd pay for or switch to the research loop and name what they'd drop (QuantConnect, Composer, discretionary trading). That would show a customer beyond Kenneth. A forward record in which S1-U beats 60/40 over the same window would also make a lender's release writable, but that can't arrive before 2027-04-09.",
  "kill_condition": "By 2026-10-23, if fewer than 4 of 10 target traders shown the PR/FAQ say unprompted they'd pay or switch, there is no customer beyond Kenneth: the 'firm' is dead and the lab stays a $0 personal habit. Separately, at the 2027-04-09 gate, if S1-U's forward record fails its pre-registered gate or trails 60/40 over the same window, no outside-capital step is ever taken on this book.",
  "test": "Kenneth writes the one-page PR/FAQ: a headline, a first paragraph in the customer's words, and the FAQ 'why not SPY, 60/40 or DBMF?' answered with the lab's own numbers. It carries no capital ask and no terms. He puts it in front of 10 student traders who trade their own money (e.g., Hall Street Fund peers) by 2026-10-23. Pass: at least 4 of 10 say unprompted they'd pay or switch and name what they'd stop using. 0 to 3 means this PASS stands.",
  "changed": false,
  "new_evidence": ""
}
```
