# Elon Musk lens — round 1

**Restatement:** MUSTER is a subscription data feed that resolves US DoD contract obligations from the public USAspending API (about 90 days late) to the listed companies that receive them, sold to buy-side and sell-side A&D analysts and defense-tech investors.

Lens sources: first-principles reasoning as he has described it in public interviews (e.g. TED 2013: reason up from the raw-material cost, not by analogy); "the algorithm" and the idiot index as set out in Walter Isaacson, *Elon Musk* (2023); and his stated rule of pursuing things important enough to justify poor odds. Paraphrased, not quoted.

## Through this lens

**1. What does the incumbent cost, what's the floor, and what's the idiot index?**

The raw material costs $0. Every input on the tape came from api.usaspending.gov, with no key, in 124 calls (FACTS §6; `prototype/data/meta.json`), and DoD's daily $7.5M+ announcements are free on defense.gov (FACTS §1, S1).

The finished part sells at:
- $2,868–3,588/yr for ForcedAlpha Pro
- $500–2,500/yr for HigherGov
- about $120–300/yr for Quiver (unverified)
- an estimated $5,000–10,000/seat for BGOV

(FACTS §2, price anchors.)

So the idiot index is very high on paper. The gap has already been collapsed, though. ForcedAlpha sells a ticker-mapped daily DoD tracker covering 40+ names at $299/mo (FACTS §1, S1–S2). The only inputs in the chain that aren't free are:
- labor: the hand-built `ticker_map.py`, which still leaves 52 of the top-100 recipients unmapped (prototype KPI card)
- consensus data for the kill test, whose price is UNKNOWN (FACTS §7).

**2. Which requirements are assumed rather than true, and who owns each one?**

- **"Daily" is assumed, and v1 can't deliver it.** DFARS PGI 204.604 holds DoD contract action reports for 90 days (FACTS §4, S24). The tape's own banner says "a daily one needs DoD's own announcements as a second source", and that source is ForcedAlpha's input. Owner: nobody.
- **"Every DoD obligation" is assumed.**
  - The prototype maps 42% of $137.4B (KPI card) and leaves OTAs out of the pull (fine print).
  - The FY26 push toward OTAs and non-FAR buys (FACTS §4, Hegseth memo / FY26 NDAA) moves money into the excluded bucket.
  - That bucket is where the SMID defense-tech names sit, which is where TEST-PLAN says a signal would live.
- **"Revenue follows obligations, and the market hasn't priced it" is assumed.** This is the one requirement that would hold a price above commodity. The only measurement is null: 423 awards of $100M+, mean 2-day CAR -11bp, t -1.06 (PITCH; FACTS §4). P1 is "NOT RUN TO COMPLETION" (FACTS §5). Owner: nobody.
- **"$300–900/mo per seat" is assumed.** Every MUSTER price is ASSUMPTION, and no customer has seen one (FACTS §2).

**3. What can v1 delete? Is the pitch optimizing something that shouldn't exist?**

- **Delete "daily".** The chosen source can't produce it, and the source that can is already inside a competitor's product.
- **Delete the tape UI.** Its "Newest large actions" are mostly funding and admin mods ("inc 5 funding mod with admin updates", "fund overrun on clin 0502", and a $438.3M NOC row described as "admin modification to change dcma name") (prototype). The buyer has to filter that noise by hand.
- **Delete the big primes.** For the primes, 30-day obligations come to 1.0–7.3% of last-FY revenue, and the page itself labels that column "context, not a signal".

What survives deletion is a parent-resolved recipient-to-ticker table for a few SMID names. Parent resolution is the one real piece of work: GD shows $8.7B over 90 days with parent resolution against $2.8B name-only. That's a research artifact, not a daily feed. The pitch is polishing a delivery surface for a stream whose value hasn't been shown to exist.

**4. Unit economics at 100 customers and at 10,000. Show the math.**

Cost isn't the problem: the marginal cost per seat is near $0 (free API, static page). Price and volume are.

- **At 100 seats:**
  - At rung 2's low price ($3,600/yr), that's $360k ARR. At ForcedAlpha's annual price ($2,868), it's $286.8k (FACTS §2).
  - Either figure needs 100 paying seats from a buyer pool FACTS can't count. Sell-side is "a few dozen" (UNSOURCED), 23 analysts cover LMT, and the buy-side count is UNSOURCED (FACTS §2).
- **At 10,000 seats:** no sourced number puts 10,000 A&D seats in the ICP. The only path to that volume is retail at Quiver's ~$25/mo, about $3M ARR, a tier Quiver already serves (FACTS §1).
- **CAC can't be computed, because every channel worked so far logged zero.** MUSTER posted nothing and its 10-14 to 10-27 window read NO-READ. Auctus outbound went 250 contacted, 0 meetings (FACTS §5).
- **Fixed costs nobody has priced:**
  - consensus data (UNKNOWN)
  - securities counsel before rung 2 (POSITIONING risk 3, via FACTS §5)
  - a defense.gov parser, just to reach ForcedAlpha's spec.

The economics only work if the price clears ForcedAlpha's. The only thing that would justify that price, an information edge, is the requirement measured as null.

**5. Is the outcome important enough to justify Kenneth's hours?**

The outcome is a niche convenience feed over public data. It isn't the kind of problem whose importance excuses poor odds, and these odds are measured, not guessed:
- a null event study
- a funded direct competitor (HighGround, $6.5M seed, FACTS §1)
- a cheaper incumbent with a better spec
- 0 buyer conversations.

Compass doesn't name MUSTER. On the other side of the ledger sit Auctus (0 qualified calls, 13th straight miss), Alt. Ego (0 posts ever) and S&T packets that close 11-15 (FACTS §5). MUSTER is neither important enough to take the odds nor likely enough to need no importance.

## The deciding reason

The raw material is free, so a product built on it holds a price only through (a) a cost or spec advantage nobody else has, or (b) information the market hasn't priced.

- **On (a),** ForcedAlpha already sells a daily, ticker-mapped tracker covering 40+ names at $299/mo. MUSTER's v1 runs 90 days late on 20 tickers with OTAs excluded. That's a worse spec at a higher assumed price ($300–900/mo).
- **On (b),** the requirement has no owner, and the one measurement on file is null (-11bp, t -1.06).

With no cost structure that beats the incumbent and no proof of an information edge, there's no idiot index left for Kenneth to collapse.

```vote
{
  "seat": "musk",
  "round": 1,
  "restatement": "MUSTER is a subscription data feed that resolves US DoD contract obligations from the public USAspending API (about 90 days late) to the listed companies that receive them, sold to buy-side and sell-side A&D analysts and defense-tech investors.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §1: ForcedAlpha already maps DoD daily awards ($7.5M+) to 40+ tickers, Pro $299/mo or $2,868/yr annual (S1, S2)",
    "FACTS.md §6 / prototype meta.json: every input is api.usaspending.gov, no key, 124 calls, so the raw material costs $0 and the gap above it is already priced down",
    "FACTS.md §4: DFARS PGI 204.604 holds DoD contract action reports 90 days (S24); prototype banner: 'As of 2026-07-10, not today' and 'a daily one needs DoD's own announcements as a second source'",
    "PITCH.md / FACTS.md §4: berkshire event study, 423 awards of $100M+, mean 2-day CAR -11bp, t -1.06; P1 proxy not run to completion",
    "prototype tape.html: maps 42% of $137.4B, 52 of the top-100 recipients unmapped, OTAs excluded; the large-action cards are dominated by funding and admin mods (NOC $438.3M 'admin modification to change dcma name')",
    "FACTS.md §2: every MUSTER price is ASSUMPTION; no buy-side A&D buyer count is sourced; $1M ARR = 349 accounts at ForcedAlpha's annual Pro price",
    "FACTS.md §5: compass does not name MUSTER; Auctus 0 qualified calls (13th straight miss), Alt. Ego 0 posts ever, S&T packets close 11-15"
  ],
  "falsifier": "Either (1) one buy-side A&D analyst, PM or defense-tech investor commits money (paid pilot, invoice or signed LOI) at $300/mo or more for something ForcedAlpha's $299 tracker does not give them, such as net obligations resolved through the parent-recipient field, or (2) the pre-registered P1 proxy passes (rho(+1) >= 0.20, permutation p < 0.05, beating the placebo by >= 0.10) AND berkshire's out-of-sample H-SMID test passes, which would show the information edge that justifies a price above commodity.",
  "kill_condition": "By 2026-12-15 (TEST-PLAN's proposed kill check), no buy-side A&D buyer has committed money or a signed LOI at $299/mo or more for MUSTER over ForcedAlpha. If so, MUSTER is dead and the prototype stays a content source only.",
  "test": "By 2026-11-20 (14 days, $0 in data): hand-build one parent-resolved obligations CSV for the SMID names (KTOS, AVAV, PLTR, MRCY, with the parent-field gap shown) and deliver it to 3 buy-side A&D analysts or PMs, side by side with ForcedAlpha's free view. Log the hours each unit takes. Pass: at least 1 of 3 commits to paying $300/mo or more (invoice or LOI), and one weekly unit takes 2 hours or less to produce. Zero commitments, or more than 2 hours per unit, is a fail.",
  "changed": false,
  "new_evidence": ""
}
```
