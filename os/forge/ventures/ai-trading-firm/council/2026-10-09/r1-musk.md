# Musk lens: round 1

**Restatement:** An AI-run, pre-registered research loop that turns published trend, rates and news-sentiment papers into hash-ledgered paper strategies, which Kenneth would trade by hand with his own money and later with borrowed money. The only customer is Kenneth.

Lens sources, paraphrased: first-principles reasoning from his public interviews (TED 2013, the battery example: price the raw inputs, then ask why the finished thing costs so much more); "the algorithm" and the idiot index as Isaacson describes them in *Elon Musk* (2023); and his public position that a goal can justify poor odds if it's important enough, provided the odds are priced honestly.

## Through this lens

**1. What does the incumbent cost, what's the floor, and what's the idiot index?**
The product here is return on capital. The incumbent is a broad index fund, and SPY's gross expense ratio is 0.0945% (State Street fund page), so its idiot index is about 1 and there's nothing to collapse. The nearest product for trend specifically is DBMF at 0.85% (FACTS §1). S1-U's largest current position, UUP at 41.4% (prototype paper book), carries about 0.75–0.78% itself, which adds roughly 0.31 pp to the DIY book's cost from that one fund. So doing it yourself saves at most about 0.54 pp/yr against DBMF, or under $54 per $10k, before Kenneth's hours are counted. The input the pitch makes cheaper, research labor, has already been made nearly free. Both pre-registrations, all the backtests and the ledger were built in one day, and the daily task costs $0 (FACTS §4). That near-free loop produced ten trials, and none beat SPY's Sharpe after publication (FACTS §6). So the binding constraint is out-of-sample edge, not research cost. Edge also erodes faster as research gets cheaper for everyone: published edges lose about 58% of their returns (McLean & Pontiff), and LLM sentiment returns "fall as LLM adoption rises" (FACTS §4).

**2. Which requirements are assumed rather than true, and who owns each?**
- *"A solo trader needs a quant research team."* Kenneth owns this one, and it's false. Free papers plus one day of agent time already reproduce what the team would have built.
- *"Execution needs training."* No owner inside this venture. The Trading Floor "does not generate direction" (FACTS §6.7), and the real-money candidate rebalances liquid ETFs once a month. Its post-publication Sharpe only moves from 0.62 to 0.48 between 0 and 25 bps of costs (RESULTS-v2 cost table), so execution skill isn't what moves its P&L.
- *"The firm needs lenders and a deck."* Nobody owns this. No counsel has reviewed it, and *Stoiber* treated notes from 13 lenders funding one person's trading account as securities (FACTS §6a).
- *"The six-month gate tells signal from noise."* It doesn't. The lab's own Sharpe standard error is 0.27 over 14.4 years, which works out to about 1.45 over six months. A strategy with zero true edge passes "Sharpe > 0" about 50% of the time, and S1-U at its backtest Sharpe passes about 66% of the time.

**3. What can v1 delete?**
Delete the lenders and the deck, the "firm", the news-sentiment sleeves (S4 post-publication Sharpe 0.04; the collector has 39 headlines and no scorer), the Trading Floor link, S1-LF (it needs margin) and BOOK-EW (it inherits revised-vintage data). What survives is S1-U: a monthly, unlevered rebalance of six or seven ETFs in Kenneth's own account, plus the ledger, which is already built and costs $0. Compared directly with 60/40, that survivor loses: Sharpe 0.59 vs 0.78 and CAGR −3.3 pp/yr over 2012–2026 (RESULTS-v2). So the pitch is optimizing a firm that shouldn't exist. Once everything that doesn't survive questioning is deleted, the residual is a personal allocation habit, which is the second option in the pitch's own ask.

**4. Unit economics at 100 and at 10,000 customers.**
There are no customers. The second market is `UNKNOWN` and untested (PITCH). The only unit is a dollar of capital, and Kenneth's capital is `UNKNOWN` (FACTS §7). Math from the lab's own numbers:
- **Own capital, per $10k:** S1-U earns about $600/yr against $930/yr for 60/40, a loss of $330/yr relative to doing nothing (FACTS §2).
- **Borrowed capital, per $10k:** S1-U's excess over T-bills is 0.59 × 7.4% vol ≈ 4.4%/yr. Borrowing costs DTB3 + 1.50% (FACTS §4), which leaves a spread of about 2.9 pp, or about $290/yr pre-tax. With 7.4% vol, about one year in three loses money (Φ(−0.39) ≈ 0.35). The kill switch sits at 1.5 × 19.0% = 28.5% drawdown, up to $2,850 per $10k that must be repaid "from other income" (prototype, Capital station). Auctus has "zero paying clients" (FACTS §5).
- **Scale:** at 100 lenders this is a securities offering, not a business (*Stoiber*, 13 lenders). Earning $100k/yr at a 2.9 pp spread takes about $3.45M of lawfully borrowed capital, and nothing in the record shows a path to that. If you read "customers" instead as buyers of a research tool at Composer-to-QuantConnect prices ($48–$888/yr), 100 users is $4.8k–$89k/yr. But that's a different product the pitch explicitly excludes, and Quantopian died with 210,000 members and $48.8M raised (FACTS §3).

**5. Is the outcome important enough for Kenneth's hours?**
Data and compute cost $0, so the only real input is Kenneth's hours. The best-case output is a few hundred dollars a year per $10k, against base rates where better-funded attempts died: Quantopian, Sentient ($143M raised), and his own FOMC Engine, which lost to a free proxy 65.3% vs 91.7% (FACTS §3). This is not an important-but-long-odds bet. It's a small outcome at poor odds, and the lens only excuses poor odds when the outcome is large.

## The deciding reason

The pitch makes the wrong input cheaper. Research labor already costs about $0, and that free loop found no edge over a 0.09%-fee index fund: the real-money candidate S1-U trails 60/40 by 3.3 pp/yr, and no trial beat SPY's Sharpe after publication. The only positive spread left is borrowing at DTB3 + 1.5% to run S1-U. That's about +2.9 pp pre-tax ($290 per $10k), it loses money about one year in three, and raising it from several lenders is a securities offering. Delete everything that doesn't survive questioning and what's left is a monthly ETF rebalance in Kenneth's own account. That's a habit, not a firm.

```vote
{
  "seat": "musk",
  "round": 1,
  "restatement": "An AI-run, pre-registered research loop that turns published trend, rates and news-sentiment papers into hash-ledgered paper strategies, which Kenneth would trade by hand with his own money and later with borrowed money. The only customer is Kenneth.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §6: No trial beat SPY's post-publication Sharpe on its own window. The closest was S5 at 0.68 vs 0.71.",
    "RESULTS-v2.md: S1-U post-publication Sharpe 0.59, vol 7.4%, CAGR 6.0% vs SPY 14.6% / 60/40 9.3%, excess -3.3 pp/yr over 60/40.",
    "FACTS.md §2: on $10,000, S1-U about $600/yr, SPY $1,460, 60/40 $930.",
    "FACTS.md §4: pre-registrations, backtests and ledger produced in one day; the proposed daily task costs $0 and uses no LLM.",
    "FACTS.md §4: the lab models borrowed dollars at DTB3 + 1.50%/yr.",
    "FACTS.md §6a: Stoiber v. SEC: notes from thirteen lenders funding one person's trading account were held to be securities. Counsel review: none on record.",
    "FACTS.md §5 and §7: Auctus 'Zero paying clients'; Kenneth's own and lenders' capital UNKNOWN.",
    "FACTS.md §1: DBMF managed-futures ETF fee 0.85%.",
    "prototype: Capital station shows Live capital $0, Outside capital $0, and 'No tranche bigger than Kenneth could repay from other income if the kill switch trips'.",
    "prototype: chart headline 'Buy-and-hold made more. The paper book fell far less.'",
    "https://www.ssga.com/us/en/individual/etfs/funds/spdr-sp-500-etf-spy: SPY gross expense ratio 0.0945%.",
    "https://seekingalpha.com/symbol/UUP/expenses: UUP expense ratio 0.75% (other snapshots 0.77-0.78%), the 41.4% position in S1-U's current book."
  ],
  "falsifier": "Two things together would flip this: (1) a GO-PAPER trial on point-in-time data whose post-publication Sharpe beats both SPY and 60/40 on its own window, net of 10 bps (today none beats SPY, and S5 beats 60/40 only on revised data while failing DSR), and (2) lawful capital, own or counsel-cleared, large enough that the expected edge over the passive alternative tops about $10k/yr. Edge without capital is a habit. Capital without edge is beta plus legal risk.",
  "kill_condition": "Dead as a firm if by 2026-10-23 Kenneth can't write down a capital figure (own, or borrowed on a counsel-cleared structure) at which the expected annual spread on the lab's own numbers exceeds $5,000 (about $172k borrowed at the 2.9 pp S1-U spread). Dead as a strategy line too if on 2027-04-09 the GO-PAPER book's six-month forward return trails 60/40 over the same sessions.",
  "test": "A 14-day cost-per-unit log, ending 2026-10-23. Kenneth writes down his own investable capital C, times every minute spent on the lab, ledger, deck and news collector, and runs one S1-U monthly rebalance on paper by hand and times it. Expected edge per hour = C x 4.4% (S1-U post-publication excess over T-bills, the most generous benchmark; against 60/40 it is negative) / annualized hours. Pass, meaning this vote is wrong: at least $50 per hour, i.e. C of about $13.6k at 1 h/month or about $27k at 2 h/month, with the hand rebalance taking 60 minutes or less. Below that, the firm costs more in hours than it can earn.",
  "changed": false,
  "new_evidence": ""
}
```
