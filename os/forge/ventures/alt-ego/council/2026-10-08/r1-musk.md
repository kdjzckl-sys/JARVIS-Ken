# Elon Musk lens: round 1

**Restatement:** Alt. Ego is a free web app for ambitious 18-24-year-olds. An 8-prompt, 20-dilemma intake produces an archetype read and a shareable Origin Card (Astra). The read is meant to become a 90-day plan (Higher-Self) and peer accountability in Houses matched on archetype (Brotherhood). The ask: does it keep the biggest-bet seat and get Kenneth's next 14 days, spent on the card loop plus program applications?

## Through this lens

The seat's function is first principles and cost structure. It draws on the battery-pack reasoning from his public interviews (TED 2013), and on "the algorithm" and the idiot index as described in Isaacson's *Elon Musk* (2023). Everything below is paraphrase; no quotes.

**1. What the incumbent costs, what the floor is, and the idiot index.** The product holds two units, and their idiot indexes are very different.
- **The read.** The incumbent already sits at the floor. 16Personalities gives its read away free and reports 1.58B+ tests (FACTS §1). Alt. Ego's model read costs about $0.005 per run and is switched off, so the beta runs at $0 (FACTS §4). Both price at $0 and cost about $0, so the index is about 1 and there's nothing to collapse.
- **Accountability.** Here the index is high. A human coach charges roughly $75-300 a session (pricing guides, not a primary survey: noomii). The raw material is a check-in message and a proof photo, which cost under a cent. That ratio runs into the thousands, and it's the real opening in this market. Tomo (10,000+ paying in about 3.5 months, $5M seed in June 2026) and Rosebud ($12.99/mo, 7,500+ paying) are already collapsing it with AI, and both charge from day one (FACTS §1). Alt. Ego's version uses peers as free accountability labor. On paper that's a cheaper structure than AI, but it isn't built. Every user sees the same hardcoded "47 active members. House standing: rising." (`alt-ego-app.html` line 12111), and `server/routes/` has no House, feed or multi-user route (FACTS §6).

**2. Which requirements are assumed rather than true, and who owns each.**
- *"Most tools stop at the insight. That is where people get stuck."* Owner: Kenneth's landing copy. No user has confirmed it: 0 feedback notes and 0 fit-check submits (`latest.json` d7).
- *Peers will post proof to a House.* Owner: nobody. It can't be tested, because Brotherhood doesn't work yet.
- *The card will spread the way Instafest and Wrapped did.* Owner: ferrari's GOLDEN-GTM. This is reasoning by analogy, with 0 share events so far because the card isn't live (FACTS §6-7).
- *1.5-3% will pay for cosmetics or gachapon.* Owner: a May research brief, "not confirmed by Kenneth" (PITCH). `UNSOURCED` (FACTS §2).
- *The birth chart improves the read.* Alt. Ego's own benchmark says it doesn't: chart-off top-1 is 54.2% against 51.7% chart-on (FACTS §5).
- *Users sign in with Google before the reveal.* 20 gate views led to 15 intake starts, a 25% loss at the gate (`latest.json` d7, before P2). Instafest, the analogy the pitch cites, put no form between the visitor and the poster.

**3. What v1 can delete.**
- **The scope.** The landing page markets 12 features across three worlds: archetype engine, shadow map, pattern read, AI mentor, pathways, Power Hexagon, body and skill systems, 30/90-day trajectory, Houses and Inner Circle, proof feed, standing and score, Council and mentorship (`index.html` lines 1242-1323). The product behind them has 6 completes, test sessions included (FACTS §5).
- **What to cut.** The algorithm says to delete before optimizing. Cut the chart: its own benchmark says it adds nothing, so delete it rather than move it to an opt-in "Origin Report." Cut the Hexagon, the body and skill systems, the Council, the mentor, the gachapon and the sign-in before the reveal. Then measure how much accuracy is lost when the 20 dilemmas are cut.
- **What the plan does instead.** The 14-day plan optimizes the share step at the end of the funnel: three card themes and a referral landing. That funnel was measured at about 25 minutes, against "about 10" on the page (FACTS §5). Optimizing before deleting is step 3 ahead of step 2.
- **Credit where due.** P2 took birth data off the path to the card, which is a real deletion. Time-to-card after P2 hasn't been measured.

**4. Unit economics at 100 and at 10,000 customers.** There's no price, so revenue per user is $0 today (PITCH). The only numbers on file are $120 per subscriber per year, implied by the deck (FACTS §2), and the `UNSOURCED` 1.5-3% conversion. On those:
- 100 payers is $12k ARR and needs 3,333-6,667 active users. 10,000 payers is $1.2M ARR and needs 333k-667k active users.
- **Delivery cost isn't the constraint.** At $0.005 per read, 667k reads cost about $3.3k, so COGS is close to zero. Acquisition is the whole equation.
- **The engine on offer is the card loop.** Its viral coefficient is k = share rate × landing visits per sharer × visit-to-complete rate. Take the measured visit-to-complete of 6/42 = 14% (test sessions inflate it) and GOLDEN-GTM's own 15% share bar. Then k = 1 needs about 47 landing visits per sharer. Story link stickers get tapped by roughly 1-5% of viewers (blog estimates, not authoritative), so each sharer would need about 900-4,700 Story viewers. And the card itself carries no URL, so every sharer has to paste a link sticker by hand (FACTS §6; `card-ink.png`).
- **The proposed bar doesn't solve it.** GOLDEN-GTM's proposed pass bar is k ≥ 0.1, and that multiplies seed traffic by 1/(1-0.1) = 1.11×. At k = 0.1, reaching 333k active users still takes about 300k seed completes. The named seed channel, Instagram, has 0 posts and null reach (`latest.json`). At today's 6 completes a week, 300k would take about 50,000 weeks.
- **Paid seed doesn't help.** At $0 ARPU, every paid user loses money. Finch, the cosmetics comp, is reported as growing through paid ads (FACTS §1, `UNSOURCED`).
- **Verdict on the math.** The economics only work at a scale the pitch has no path to. That's an instant-PASS pattern for this seat.

**5. Is the outcome important enough for Kenneth's hours?** This lens accepts poor odds only when the outcome is important enough to justify them. The pitch makes no importance case ("Why now. UNKNOWN," PITCH), so the odds have to be priced as they are. On the record in FACTS §5 they're poor:
- solo founder;
- slipped ship dates and an August halt;
- 41 reels rendered, 0 posted;
- Kenneth's hours aren't logged, so the 14 days have no measured cost.

The program applications in the ask would go out with 6 completes, $0 revenue, no deck and no entity (FACTS §5). The only number that would change an application is the one a test produces, so applying before the test spends the hours twice.

## The deciding reason

The only part of this market with a high idiot index is accountability: a human charges $75-300 a session for something whose raw material costs under a cent. Alt. Ego hasn't built that part. Brotherhood is a hardcoded member count with no multi-user backend, while Tomo and Rosebud are already collapsing that cost and charging from day one. What is built, and what the 14 days would fund, is the archetype read. There the incumbent already gives the product away at the floor (free, 1.58B tests), and Alt. Ego charges $0 with no price test. Even if the card loop clears its own bar of k ≥ 0.1, seed traffic grows only 1.11×, on a channel with 0 posts. The unit economics still need a scale the pitch has no path to.

```vote
{
  "seat": "musk",
  "round": 1,
  "restatement": "Alt. Ego is a free web app for ambitious 18-24-year-olds: an 8-prompt, 20-dilemma intake produces an archetype read and a shareable Origin Card, meant to become a 90-day plan and peer accountability in archetype-matched Houses. The ask is whether it keeps the biggest-bet seat and gets Kenneth's next 14 days on the card loop plus program applications.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "FACTS.md §1: 16Personalities gives its read away free with 1.58B+ tests; Tomo reports 10,000+ paying customers in about 3.5 months; Rosebud charges $12.99/mo with 7,500+ paying",
    "FACTS.md §6 / prototype alt-ego-app.html line 12111: every user sees a hardcoded '47 active members. House standing: rising.'; server/routes has no House, feed or multi-user route",
    "PITCH.md: 'Free during beta, and no paid tier exists'; price UNKNOWN; the cosmetics/gachapon plan is not confirmed by Kenneth",
    "FACTS.md §2: the deck implies $120 per subscriber per year; the 1.5-3% conversion is UNSOURCED. So 10,000 payers needs 333k-667k active users",
    "os/altego/dashboard/latest.json d7: 42 landing views, 20 gate views -> 15 intake starts, 6 completes, 0 waitlist, 0 fit-check submits, 0 feedback notes, reels_posted 0, ig_reach null",
    "FACTS.md §5: chart-off top-1 is 54.2% vs 51.7% chart-on; the intake was measured at about 25 min against 'About 10 minutes' advertised",
    "prototype: index.html lines 1242-1323 market 12 features across three worlds; card-ink.png carries no URL, only '@altdotego'",
    "https://orgs.noomii.com/how-much-does-life-coaching-cost (life coaching about $75-300 per session; a marketing guide, not a primary survey)",
    "https://influencerfee.com/blog/instagram-story-swipe-up-rates/ (Story link-sticker taps about 1-5% of viewers; a blog estimate, not authoritative)"
  ],
  "falsifier": "Either of these flips the vote: a measured card k of at least 0.5 on 40 or more completes that aren't Kenneth, friends or test sessions; or at least 5 strangers paying $10 or more for the plan/accountability unit while Kenneth spends under 5 minutes per member per day delivering it. The first shows a path to scale; the second shows a price above a near-zero cost floor.",
  "kill_condition": "By 2026-11-21, no stranger has paid any amount for the accountability unit and measured card k is under 0.3 on 40 or more non-test completes. Then Alt. Ego as pitched (a free three-world app growing on the card loop) is dead: strip it to one paid unit or give up the biggest-bet seat.",
  "test": "Day 1: deploy the card that is already built and has WEB SHIP (1 hour at most; the only build work allowed). Days 1-14: deliver the core unit by hand. Offer 10 strangers aged 18-24 who complete the reveal a 14-day House at $10, run it by hand in a group chat with daily proof posts, and log Kenneth's minutes per member per day. Measure card k on every non-test complete in parallel. Pass: at least 5 of 10 pay, at least 3 post proof on 10 or more of the 14 days, and Kenneth spends 5 minutes or less per member per day. Failing any one means the unit has no price or no cost advantage.",
  "changed": false,
  "new_evidence": ""
}
```
