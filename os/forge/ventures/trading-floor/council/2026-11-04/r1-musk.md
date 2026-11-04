# Musk lens — round 1

**Restatement:** Trading Floor is a browser paper-trading sim on one synthetic limit order book. S&T and markets candidates practise market making and order execution on it, and the debrief scores the decision rather than the P&L. Derivatives desks have been added on top. No price, payer or outside user exists yet.

## Through this lens

Sources: the first-principles method from his public interviews (TED 2013), and "the algorithm" and the idiot index as Walter Isaacson describes them in *Elon Musk* (2023).

**1. Incumbent cost, floor cost, idiot index.** The incumbents charge $44.95/mo (Tradermath), £39.95/mo (TradingInterview) or $7.50 to $19.99 per student seat (StockTrak), and RIT doesn't publish its price (FACTS §1). This product is already at the floor. The engine is pure TypeScript and runs in the user's browser (README "Layout"). The only server calls, `/api/market` and `/api/rates`, are CDN-cached for 5 s and 600 s (stark Vercel report), so a session costs a fraction of a cent. The fixed cost is Vercel Pro at $20/month once it's commercial, since Hobby is non-commercial only (FACTS §6; https://vercel.com/pricing). The price-to-compute ratio is huge, but that's an ordinary software margin, not an idiot index Kenneth can collapse. The incumbents sit on the same floor, and their price pays for content libraries and campus tournaments (49 societies), not compute. The $0 end is already taken by Figgie, Forage, IBKR's lab and RIT's free demo (FACTS §1).

**2. Assumed requirements and who owns them.** The load-bearing claim, "trading desks interview on market microstructure", is sourced to Kenneth's own project file (PITCH.md), and nobody outside owns it. What incumbents sell to this buyer shows what the buyer actually wants: question banks, mental math, online-assessment practice and simple market-making games (FACTS §1). The 59/60 realism score is owned by Kenneth alone, and PITCH.md says whether it transfers to a market is UNKNOWN. The user, the price and the payer are all UNKNOWN in PITCH.md, so the requirements that would define a business have no owner at all.

**3. What v1 deletes.** Delete nearly everything built since 2026-09-05:
- the `/desks` derivatives mode (rates, exotics, convertibles and XVA, with named banks and no legal review, FACTS §7)
- live and replay modes (Yahoo's terms bar redistribution, and ultron's P2-4 on this is still open, FACTS §4)
- the closing auction, four of the six names and most of the campaign

What survives questioning is about one screen: the 45-second "Read the flow" drill, plus the debrief that splits P&L into spread capture and adverse selection behind the |t| = 2 luck gate (README "Drills"; prototype Debrief). The build ran the algorithm backwards. It optimised and automated (383 tests, 59/60 realism) before steps 1 and 2 were tried on a single outside user, and the deployed app can't count its users (FACTS §5, no analytics).

**4. Unit economics, from FACTS.md.** PITCH.md names no price, so I borrow Tradermath's $129.95 per 6 months (FACTS §1).
- *At 100 buyers:* $12,995/yr. Costs: Vercel Pro $240/yr, card fees about 3% ≈ $400 (rate `UNSOURCED`), and $0 for data if it's simulated-only. Contribution is about $12.3k, roughly 95% before acquisition. Acquisition cost is unpriced. The site went public with no login on 10-20 and still has no outside user on record, and the one channel drafted (a LinkedIn post) was never posted (FACTS §5).
- *At 10,000 buyers:* $1.3M/yr at the same near-zero cost. But 10,000 buyers is 69% to 174% of the whole paying pool in FACTS §2 (5,756 to 14,391 buyers, on `UNSOURCED` 10-25% shares). The largest engaged pool on record, 1,461 students, belongs to an incumbent (FACTS §1).
- *Lifetime:* plans run from 2 weeks to 6 months (FACTS §1), so a buyer lasts one recruiting season and has to be won again every year.

On cost it works at 100 buyers, but that's about $13k a year. There's no path to 10,000.

**5. Is it worth his hours?** This isn't an importance-over-odds bet. It's a small niche (a B2C ceiling around $0.75M to $1.87M a year on `UNSOURCED` shares) with poor odds: incumbents have had campus distribution since 2020, and employers give away free tools (FACTS §1-2). The outcome that matters to Kenneth, a stronger S&T interview, is already captured at no extra hours. Trading Floor is his practice tool and a talking point in his prep pack (FACTS §5). Productising it spends his scarcest input against a hobby-sized ceiling, while Auctus "comes first" and he answered "commit exclusively" on the YC form (FACTS §5).

## The deciding reason

The cost of delivering one unit is already at the floor, and that's exactly why first principles has nothing to collapse here. The incumbents are on the same floor, and Jane Street, Forage, IBKR and RIT give substitutes away free. The costs that matter are winning a seasonal buyer and Kenneth's hours to do it, and the pitch prices neither: no price, no payer, and zero outside users after two weeks live. A v1 carrying four derivatives desks and a realism harness that no outside user asked for fails delete-first. Trading Floor is worth more as Kenneth's own tool than as a product.

```vote
{
  "seat": "musk",
  "round": 1,
  "restatement": "A browser paper-trading simulator on one synthetic limit order book where S&T and markets candidates practise market making and order execution and get a debrief that scores the decision rather than the P&L, with derivatives desks added; no price, payer or outside user yet.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md: 'How it makes money. UNKNOWN. No price or payer has been named.' and 'Who outside Kenneth would use it: UNKNOWN.'",
    "FACTS.md §1: Tradermath $44.95/mo (2-week to 6-month plans); TradingInterview £39.95/mo with 49 societies and 1,461 students in its campus qualifiers; Jane Street Figgie, Forage, IBKR Student Trading Lab and RIT's demo server are free",
    "FACTS.md §2: B2C pool 5,756 to 14,391 buyers (UNSOURCED 10-25% share) x $129.95 = $0.75M to $1.87M/yr; StockTrak site licence $15,000 for 2,000 accounts",
    "FACTS.md §5: no outside users on record after the 2026-10-20 public deploy; no analytics, auth or database; LinkedIn feedback post drafted, no record it was posted",
    "FACTS.md §4: Yahoo terms bar automated access and redistribution; ultron P2-4 open",
    "FACTS.md §6: Vercel Hobby is licensed for non-commercial use",
    "prototype: README 'Layout' says the engine is pure TypeScript with no React dependency and runs headless in the browser; stark Vercel report says /api/market and /api/rates are CDN-cached (5 s, 600 s), so the marginal cost per session is near $0",
    "prototype: /desks adds rates, exotics, convertibles and XVA desks with named dealers and clients; app/page.tsx replaces the desk with a narrow-screen notice below 1024 px",
    "https://vercel.com/pricing: Pro is $20 per member per month; Hobby is non-commercial"
  ],
  "falsifier": "Three or more outside candidates paying at least $30 each, or one university finance lab or trading club committing at least $500 a semester to a browser-based alternative to the RIT or StockTrak site licence ($15,000 per 2,000 accounts), would show a payer whose cost Kenneth undercuts and flip this vote.",
  "kill_condition": "By 2026-12-05, no outside person or institution has paid or pre-ordered, and Kenneth's own count is under the 10 sessions his project file sets: the product idea is dead, Trading Floor stays a personal prep tool, and nothing more is built for outside users.",
  "test": "Within 14 days Kenneth hands the live URL in person to 10 markets candidates from his own clubs (HSF, Stillman Exchange, High Finance Club) and asks each for $30 for a season pass by payment link or pre-order, logging his hours per person. Pass: at least 3 of 10 pay, at no more than 1 hour of Kenneth's time per paying user. Fewer than 3 confirms the PASS.",
  "changed": false,
  "new_evidence": ""
}
```
