# Bezos lens — round 1

**Restatement:** MUSTER is a subscription data feed that resolves DoD contract obligations (from USAspending) to the public company that receives them, shown as a ticker-level tape, for buy-side A&D analysts and PMs, A&D sell-side and S&T desks, and defense-tech investors.

Lens sources: the PR/FAQ process as documented in *Working Backwards* (Bryar and Carr, 2021); the 1997 shareholder letter (long term, customer obsession); the 2016 letter (customer over competitor, resist proxies); the 2015 letter (one-way vs two-way doors); the 2012 re:Invent "what won't change" framing; the Amazon flywheel. All paraphrased.

## Through this lens

**1. The press release, in the customer's words.** The PR/FAQ method in *Working Backwards* has you write the launch release first and stop if it doesn't excite a customer. Here's the honest version this evidence supports:

> *Headline:* MUSTER shows A&D analysts which public companies the Pentagon actually paid, by ticker, with every dollar linked to its award.
> *First paragraph:* An analyst covering RTX or Kratos opens one page and sees what DoD obligated to that company over 7, 30 and 90 days, net of deobligations, each line linked to usaspending.gov. The tape is current to about 90 days ago.
> *Customer quote:* none available. MUSTER has had 0 conversations (FACTS.md §5).

That paragraph describes a feature the company is proud of: a mapping, an audit trail, coverage. The customer's benefit would be an edge on the stock or on the estimate, or hours saved. The release can't claim either. The prototype's banner reads "As of 2026-07-10, not today." Its four headline cards ($58.0B mapped, 42% of DoD dollars, 52 unmapped) measure MUSTER's coverage, not anything that happened to a customer. Many of the cards an analyst would have to interpret are funding or admin mods, such as NOC $438.3M "admin modification to change dcma name" (prototype). The FAQ fails on the first three questions a buyer would ask:
- *"Why not ForcedAlpha?"* ForcedAlpha already maps DoD's daily announcements to tickers for 40+ firms, same day, at $299/mo (FACTS.md §1).
- *"Do these awards move the stock?"* Berkshire's event study of 423 awards of $100M+ found a mean 2-day abnormal return of -11bp, t -1.06 (FACTS.md §4).
- *"Does it improve my revenue estimate?"* Unknown. The consensus test hasn't run (FACTS.md §5).

One more point for the FAQ: CRS cautions that obligation data gets revised, back years included, which complicates period-over-period comparisons ([CRS R44010](https://www.everycrsreport.com/reports/R44010.html)).

**2. Which need won't change in 10 years?** Investors will still want to know, ten years from now, which contractors' revenue the defense budget is about to lift. That need is durable. But the incumbent answer to it is also durable and free: primes report backlog and book-to-bill every quarter, and big awards get announced (FACTS.md §1, POSITIONING risk 2). MUSTER has to beat that baseline, and nothing on file shows it does.

**3. Customer-obsessed or competitor-obsessed?** The 2016 letter warns against competitor obsession and against managing to proxies. Mostly, this pitch defines itself against others. The core line is "not press-release ceilings." The ICP is defined by exclusion ("not GovWin/GovDash buyers"). And "what they do today" is UNKNOWN (PITCH.md). The one customer-insight claim, that "an analyst rebuilds the entity-to-ticker mapping by hand every quarter", is UNSOURCED (FACTS.md §1). What the venture has measured is all proxies: 5/5 spot-checks, 3/3 recomputes, $58.0B mapped. No customer has seen it.

**4. The flywheel.** I can't find one. The inputs are a public, keyless API plus SEC filings (FACTS.md §1). The only built asset is a hand-made `ticker_map.py` covering 20 tickers. ForcedAlpha (40+ firms) and a hobby Apify actor already do the same mapping (FACTS.md §1). Customers contribute no data. Each fund is a high-touch sale. Nothing gets cheaper or better as customers are added. The one candidate loop, the tape as content bringing in an audience that requests the feed, never turned once: 0 posts, 0 impressions, NO-READ (FACTS.md §3, §5). That is this seat's instant-PASS pattern: "no compounding loop."

**5. Two-way door?** Yes. A one-page PR/FAQ in front of ten buyers costs days and locks in nothing, so the bar to *try* is low. But the door has already been opened once. The ratified 14-day window (10-14 to 10-27) reached no customers, and the 10-13 decision requires a `/decide` entry naming what changes in the channel before a second window (FACTS.md §5). A two-way door lowers the bar to test. It can't make up for a release that fails the first question.

## The deciding reason

I can't write a launch release that a buy-side A&D analyst would forward. The honest one says "90 days late." The release then faces a live substitute that is same-day and ticker-mapped at $299/mo. The only customer benefit anyone has measured, the stock reaction to an award, came back at -11bp, t -1.06. The revenue-forecast benefit is untested, and the quote slot is empty because no customer has been asked. Under the release there's no flywheel either: the data is public, the map is replicable, and every customer costs the same to win. PASS.

```vote
{
  "seat": "bezos",
  "round": 1,
  "restatement": "MUSTER is a subscription data feed that resolves DoD contract obligations from USAspending to the receiving public company as a ticker-level tape, for buy-side A&D analysts/PMs, A&D desks and defense-tech investors.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §4: berkshire event study, 423 DoD awards of $100M+, mean 2-day abnormal return -11bp, t -1.06, placebo p 0.14",
    "FACTS.md §1: ForcedAlpha maps DoD's daily 5 PM announcements ($7.5M+) to tickers for 40+ firms, labels new award/mod/IDIQ ceiling, Pro $299/mo",
    "prototype: tape.html banner 'As of 2026-07-10, not today'; USAspending DoD data ~90 days late",
    "prototype: the four KPI cards are coverage stats ($58.0B mapped, 42% of $137.4B, 52 unmapped), not a customer outcome; many action cards are funding/admin mods, e.g. NOC $438.3M 'admin modification to change dcma name'",
    "FACTS.md §5: 0 buyer conversations; distribution window 10-14 to 10-27 read NO-READ, posts.csv header only",
    "FACTS.md §1: 'an analyst rebuilds the entity-to-ticker mapping by hand every quarter' is UNSOURCED; USAspending API is public and keyless; an Apify hobby actor maps recipients to tickers",
    "PITCH.md: 'What they do today' UNKNOWN; 'Why now' UNKNOWN; prices UNKNOWN",
    "https://www.everycrsreport.com/reports/R44010.html: CRS cautions FPDS obligation data is revised including back years, complicating period comparisons"
  ],
  "falsifier": "At least 4 of 10 buy-side A&D analysts/PMs or defense-tech investors, shown a one-page PR/FAQ that discloses the 90-day lag and names ForcedAlpha, say unprompted they would pay at least $300/mo and name the tool or manual process they'd drop; or the pre-registered consensus (H1) test shows obligations lead estimate revisions out of sample.",
  "kill_condition": "By 2026-11-20, either the one-page PR/FAQ has not reached 10 named buy-side A&D analysts/PMs or defense-tech investors, or fewer than 2 of those reached say they'd pay and name what they'd stop using. Then MUSTER is dead and the 2026-10-28 NO-READ stands as the ratified kill.",
  "test": "After the /decide entry the 10-13 decision requires, Kenneth puts a one-page PR/FAQ in front of 10 buy-side A&D analysts/PMs or defense-tech investors within 14 days. The PR/FAQ states the 90-day lag, compares ForcedAlpha's same-day $299/mo tracker in the FAQ, and discloses the -11bp event study. Pass: at least 4 of 10 say unprompted they'd pay at least $300/mo and name what they'd stop using. Kill: 1 or fewer.",
  "changed": false,
  "new_evidence": ""
}
```
