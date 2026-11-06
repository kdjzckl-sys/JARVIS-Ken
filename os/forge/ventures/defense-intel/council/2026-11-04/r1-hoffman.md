# Hoffman lens — round 1

**Restatement:** MUSTER is a ticker-mapped tape of DoD contract obligations, built from USAspending and running about 90 days late, sold as a subscription feed to buy-side and sell-side A&D analysts and to defense-tech investors.

This seat covers distribution and scale only. The frame is *Blitzscaling* (Hoffman and Yeh, 2018), which names four growth factors (market size, distribution, gross margin, network effects) and two growth limiters (product/market fit, operational scalability). It also uses the recurring *Masters of Scale* theme that you design distribution before launch rather than discover it after. Whether the signal exists, how good the product is and whether the market is big enough belong to other seats. I only use those facts where they set the price, because price decides which channels the business can afford.

## Through this lens

**1. What exact channel gets the first 100 users, and has Kenneth shown he can work it?**
The pitch names one channel: the founder account posting one tape row a day. That's 10 LinkedIn and 6 Instagram pieces (calendar.md; decision 2026-10-13 §2). The channel got a dated 14-day window (10-14 to 10-27). Nothing was posted in it: "no account was created, nothing was posted", posts.csv holds only a header row, and the result was 0 impressions and NO-READ (FACTS §3, §5). The other channels on his record show zero conversion: Auctus outbound reached 250 contacts and got 0 meetings, and Alt. Ego's Instagram has "0 posts ever". No A&D desk or fund contact is on file (FACTS §5, UNKNOWN). The pitch doesn't say what will be different this time, and the `/decide` entry the 10-13 decision requires before a second window doesn't exist (FACTS §5). That is the instant-PASS pattern "post content and do outreach", applied to a channel that hasn't been run once.

**2. Does it spread itself, or does every user cost a sale?**
Every user costs a sale. In `tape.html` every row links out to usaspending.gov, not back to MUSTER. `site/index.html` ends "Request the feed" with "[CONTACT TBD]" and has no form, share card, embed, alert or attribution line (prototype). Network effects are the strongest moat in *Blitzscaling*, and this product has the opposite. A trading input is rival: one more fund on the feed makes it worth less to the others, so buyers don't invite peers. The competitors, meanwhile, already sit inside the channels this buyer uses:
- **Quiver** sells a contracts dataset built from the same USAspending API in QuantConnect's dataset marketplace. It covers 748 US equities, daily, since 2019-10-15 ([QuantConnect](https://www.quantconnect.com/docs/v2/writing-algorithms/datasets/quiver-quantitative/us-government-contracts)). It covers new contracts only, not modifications, which is a product difference but not a distribution one.
- **ForcedAlpha** ships a free tier, an API and an MCP endpoint (FACTS §1).
- **HighGround** integrates with Claude and ChatGPT (FACTS §1, §4).

**3. What's the gross margin at scale, and can it pay for distribution if organic stalls?**
The input data costs $0 (TEST-PLAN §2), so the margin percentage is high. The problem is the price it applies to. Berkshire's event study found no reaction when awards are announced: mean -11bp, t -1.06 across 423 awards (FACTS §4). With no alpha story, the comparable prices are ForcedAlpha's $2,868/yr and HigherGov's $500–2,500/yr (FACTS §2). The $300–900 per seat per month in the pitch is an ASSUMPTION. Selling to a fund means vendor onboarding, and POSITIONING risk 3 says rung 2 needs a securities-counsel read first and that a student founder has a credibility problem. A sale that high-touch can't be funded at roughly $3k a year, which is instant-PASS pattern 2. No CAC has been measured, so paid acquisition can't even be priced.

**4. Is the market winner-take-most, and is speed possible on Kenneth's hours?**
Public-data feeds don't win through network effects. They win by already being in the buyer's workflow, and the competitors in Q2 are already there. HighGround also raised a $6.5M seed in June 2026 (FACTS §1). Kenneth's hours for MUSTER are UNKNOWN, and MUSTER isn't named in compass. Against it he has the Auctus kill check on 12-01, recruiting packets due 11-15, school and the WOW Brand internship (FACTS §5). Speed isn't available. Per *Blitzscaling*, a market that isn't winner-take-most gives no reason to blitz anyway, which leaves a slow niche utility that still has to build its own channel from zero.

**5. What breaks first at 10x?**
Operations, which *Blitzscaling* lists as a growth limiter:
- The ticker map is hand-built (`ticker_map.py`). It covers 20 tickers, and 52 of the top-100 recipients are unmapped (prototype). Getting toward Quiver's 748 equities would take Kenneth's hours, linearly.
- The content channel scales the same way. Before every post, the award amount has to be re-checked by hand (calendar.md rules).
- Data quality needs manual cleaning. The "Largest actions" list carries a $438.3M NOC row described as "admin modification to change dcma name".
- The daily-tape promise needs defense.gov as a second source (tape.html banner). Berkshire's brief says defense.gov blocks automated fetches with a 403.

## The deciding reason

The one channel the pitch names had a dated 14-day window and wasn't run at all. Every other channel on Kenneth's record shows zero conversion, and the pitch doesn't say what changes. Nothing in the product brings in the next user: rows link out to usaspending.gov, the request form says [CONTACT TBD], and the data is rival, so customers don't recruit each other. The same USAspending-sourced, ticker-mapped data already reaches these buyers through embedded channels: Quiver on QuantConnect, ForcedAlpha's MCP and API, HighGround's assistant integrations. With no alpha story, a price near $3k a year can't pay for the high-touch fund sale MUSTER would need. Through this lens there's no evidenced plan for the first 100 users and no mechanism to reach 1,000.

```vote
{
  "seat": "hoffman",
  "round": 1,
  "restatement": "MUSTER is a ticker-mapped tape of DoD contract obligations, built from USAspending and running about 90 days late, sold as a subscription feed to buy-side and sell-side A&D analysts and to defense-tech investors.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §5: the 10-14 to 10-27 distribution window read NO-READ with 0 impressions and 0 signups; 'no account was created, nothing was posted'; posts.csv holds only a header row",
    "FACTS.md §5: Auctus outbound 250 contacted, 0 meetings; Alt. Ego Instagram '0 posts ever'; no A&D desk or fund contact on file (UNKNOWN)",
    "FACTS.md §5: no /decide entry naming what changes in the channel exists as of 2026-11-05, which the 10-13 decision requires before a second window",
    "prototype: tape.html rows link out to usaspending.gov award pages; site/index.html 'Request the feed' ends in [CONTACT TBD] with no form, share, embed or alert",
    "FACTS.md §4: berkshire event study, 423 awards of $100M+, mean 2-day CAR -11bp, t -1.06, so no alpha story is left to support the price",
    "FACTS.md §1-2: ForcedAlpha Pro $2,868/yr with API and MCP; HigherGov $500/$2,500/yr; HighGround $6.5M seed with Claude/ChatGPT integrations",
    "https://www.quantconnect.com/docs/v2/writing-algorithms/datasets/quiver-quantitative/us-government-contracts: Quiver's contracts dataset is built from the USAspending API, covers 748 US equities, daily, since 2019-10-15, and sits in QuantConnect's dataset marketplace (new contracts only, not modifications)",
    "prototype: hand-built ticker_map.py, 20 tickers, 52 of the top-100 recipients unmapped",
    "POSITIONING.md risk 3: selling to funds before a track record is a credibility problem, and rung 2 needs securities counsel"
  ],
  "falsifier": "A 14-day window that actually runs and clears berkshire's GO gate (8,000+ impressions, 100+ form views, 10+ QS, 3+ payer-role QS, 2+ QIA), or a named distribution partner such as a data-marketplace listing or an A&D analyst or newsletter with buy-side readers that produces 3+ payer-role inbound asks.",
  "kill_condition": "If by 2026-12-15 MUSTER hasn't run a readable distribution window (8,000+ impressions and 100+ form views) that produced at least 3 payer-role qualified signups, it is dead.",
  "test": "14 days, capped at 10 founder-hours and $0. After the /decide entry the 10-13 decision requires, post the 16 staged pieces in calendar.md from the founder account with a working capture form and tagged links, and log the hours. Pass: at least 14 of 16 posts made, the validity floor met (8,000+ impressions, 100+ form views) and 3+ payer-role QS, which means 3.3 founder-hours or less per payer-role signup. Anything less confirms this PASS.",
  "changed": false,
  "new_evidence": ""
}
```
