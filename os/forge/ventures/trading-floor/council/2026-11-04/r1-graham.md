# Paul Graham lens — round 1

**Restatement:** A browser-based paper-trading simulator where one user takes both the market-making and the execution seat on a single synthetic, real-calibrated limit order book, then gets a luck-gated P&L attribution debrief. It is aimed at S&T and markets candidates who are learning how a desk works.

## Through this lens

**1. Organic or sitcom?** It's organic. "How to Get Startup Ideas" (2012) says the best ideas are ones the founder noticed in his own life, and projects/trading-floor.md line 11 shows exactly that: desks interview on microstructure, "getting picked off" teaches it, so he built the thing for his own prep. The essay's real test, though, is whether the founder actually wants it, and that is unproven. His own session count is `UNKNOWN` (FACTS §5, localStorage only). His self-set kill check is literally whether *he* will run 10 sessions by 12-05 (projects/trading-floor.md line 141). The one benefit on record is that it works as a credential: it is a talking point in the S&T prep pack (os/career/prep/2026-10-14-st-prep-pack.md line 309) and appears under "things built" in the YC application (FACTS §5). That benefit came from *building* it, and someone else's user doesn't get it.

**2. Who is the user, exactly, and how urgent?** PITCH.md line 7 says: "Who outside Kenneth would use it: UNKNOWN." "Candidates for S&T and markets seats" is a category, not a person. The app has been public since 2026-10-20, and the repo records no outside user, session or feedback email (FACTS §5). Whether anyone wants it badly enough to put up with a rough v1 can't be shown from the record.

**3. What do they use today, and why switch?** Real pull exists, and people pay for it. TradingInterview charges £39.95/mo, and its society market-making games put 1,461 students from 49 societies into campus qualifiers. Tradermath charges $44.95/mo, and Figgie is free (FACTS §1). The pull is for *interview-format* practice. Prop-shop screening is reported as mental math, number sequences, short cognitive games, and dice, card or verbal market-making games, which the prep sites already drill firm by firm (techinterview.org IMC guide; tradermath.org IMC OA lobby; tradinginterview.com Flow Traders OA). Trading Floor practises a lit equity book with Hawkes flow and a closing auction, which is not the format candidates are screened on. The pitch gives no reason to switch (PITCH.md line 9: "What they do today. UNKNOWN"). Whether bank S&T interviews (his compass target, JPM/JPMAM) test this skill is not established in FACTS.

**4. A schlep that scares others off?** There is a real schlep, and it's done: 59/60 realism checks against a LOBSTER NASDAQ tape, the honest split between real price and modelled book, and the luck gate (README "Is the tape realistic?"). "Schlep Blindness" (2012) counts a schlep for the idea when it stands between users and something they urgently want. No named user has asked for realism. The schlep competitors actually did was distribution: signing up 49 student societies (FACTS §1). That one belongs to TradingInterview.

**5. First 10 users by hand in two weeks: the route?** A route exists and it hasn't been used. He is HSF Co-VP and a member of Hall Street Fund, High Finance Club and Stillman Exchange (FACTS §5), and his alumni outreach got 31% replies (29/94). But the app has been live 15 days with no outreach on record. The one channel drafted is a LinkedIn post, never recorded as posted, that asks *desk traders* to critique it rather than recruiting *candidates* as users (os/career/posts/2026-10-20-trading-floor.md lines 10, 20). Feedback runs only through a mailto link. "Do Things That Don't Scale" (2013) makes the hand route the cheap part, and it is the part that hasn't happened. One constraint: below 1024 px the desk is blocked (FACTS §6), so delivery means laptops at a club meeting, not a group-chat link.

**6. Weekly growth metric?** The right one is outside users who come back for a third session within a week. Today it can't be measured because there are no analytics and persistence is localStorage only (FACTS §6). "Startup = Growth" (2012) treats the weekly number as the compass, and this product has none yet. The lobby's own session counter (projects/trading-floor.md line 143) is the only instrument, and it lives on each user's machine.

**Instant-PASS patterns.** It is not a sitcom idea, because the origin is real. It does hit "can't name the first 10 users" (PITCH.md line 7). It is partly a tarpit: student paper-trading products StockLinkU and TD Ameritrade U shut down, and employers hand out trading sims free (Figgie, Forage) (FACTS §1, §3). No failed limit-order-book training startup was found.

## The deciding reason

The idea has the right origin, Kenneth's own S&T prep, but the person it was built for has no recorded usage, and its one measurable payoff so far is a résumé line for its builder, which no user can inherit. The demand FACTS does show, paid prep at $30–45/mo and 1,461 students in society market-making games, is for interview-format drills. That is a different product, and it's already served. After 15 days in public, the pitch names no user, no current alternative and no payer, and no one has been handed the product. The burden of proof isn't met.

```vote
{
  "seat": "graham",
  "round": 1,
  "restatement": "A browser-based paper-trading simulator where one user takes both the market-making and execution seats on a single synthetic, real-calibrated limit order book and gets a luck-gated P&L attribution debrief, aimed at S&T and markets candidates learning how a desk works.",
  "vote": "PASS",
  "confidence": "MEDIUM",
  "evidence": [
    "PITCH.md line 7: 'Who outside Kenneth would use it: UNKNOWN.'; line 9: 'What they do today. UNKNOWN'; line 15: no price or payer named",
    "FACTS.md §5: public since 2026-10-20, no outside user, session or feedback email on record; no analytics, localStorage only; Kenneth's own session count UNKNOWN",
    "FACTS.md §1: TradingInterview £39.95/mo with 1,461 students from 49 societies in market-making qualifiers; Tradermath $44.95/mo; Figgie free: pull exists for interview-format prep, not for an LOB desk sim",
    "FACTS.md §5 / os/career/prep/2026-10-14-st-prep-pack.md line 309: Trading Floor's recorded value to Kenneth is as an interview talking point",
    "os/career/posts/2026-10-20-trading-floor.md: the only drafted channel asks desk traders for critique, not candidates for use, and is not recorded as posted",
    "prototype: lobby offers campaign, 45 s drills and free play, a mailto 'Send feedback', and a desk blocked below 1024 px; the debrief scores decisions, not P&L",
    "https://www.techinterview.org/companies/imc-trading-interview-guide/?format=md",
    "https://www.tradermath.org/online-assessments/imc-trading/lobby",
    "https://www.tradinginterview.com/flow-traders-online-assessment/"
  ],
  "falsifier": "At least 3 of 10 hand-delivered S&T or trading candidates (not close friends doing a favour) run 3 or more sessions on their own within 14 days, or one candidate offers to pay, or Kenneth's own ledger shows 10 or more sessions, showing the builder actually uses it.",
  "kill_condition": "By 2026-11-18, fewer than 3 of 10 hand-delivered Seton Hall S&T/trading candidates show 3 or more self-started sessions on their lobby ledger: dead as a product, shelved as a personal tool and credential. Separately, if Kenneth's own ledger is under 10 sessions on 2026-12-05, the founder isn't the user either.",
  "test": "2026-11-05 to 2026-11-18: at one HSF / High Finance Club / Stillman Exchange meeting, put Trading Floor on the laptops of 10 named members who are recruiting for S&T or trading, 10 minutes each, then send no reminders. On day 14, ask each for a screenshot of the lobby's session ledger (sessions traded, last 30 days). Pass: at least 3 of 10 show 3 or more sessions started on their own, or ask to keep using it. Kill: 1 or fewer. No new build required.",
  "changed": false,
  "new_evidence": ""
}
```
