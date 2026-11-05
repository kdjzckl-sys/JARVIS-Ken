# Elon Musk lens — round 1

**Restatement:** A dating app for autistic adults. It matches people on structured profile answers and location and shows the two answers side by side, marked same, close or different. It has in-app messaging and call requests, and it earns money from tokens that unlock matches in another city or state.

Lens sources: first-principles reasoning, as he describes it in public interviews (e.g. TED 2013): reduce a problem to the costs you know and reason up from there. Also "the algorithm" and the idiot index, as Walter Isaacson reports them in *Elon Musk* (2023). Everything here is paraphrase. Nothing is quoted.

## Through this lens

**1. What does the incumbent cost, what does it cost at the floor, and what is the idiot index?**
The software incumbents already charge close to this market's real floor. Hiki charges $34–$44 a month and Atypikoo €6–12 a month (FACTS.md §1). Matching compute costs almost nothing per match, but compute isn't this product's raw material. The raw material is a verified user who lives within 25 miles of another one. At benchmark rates that costs about $3.55–$3.92 per install plus about $1.50 per ID check (sources under Q4). So the ratio of price to true input cost is low, and AI only shrinks a cost line that was already near zero. The high idiot index in this market is human neurodivergent matchmaking, priced at "$5k to well over $75k" (FACTS.md §1). The floor under that service is a questionnaire, a structured comparison and an introduction, a few hours of work. The pitch doesn't target it.

**2. Which requirements are assumed, and who owns each one?**
- "AI matchmaking" has no owner and isn't needed. The prototype's reasons are hand-written ("No AI runs here," FACTS.md §6), and the side-by-side ledger works without a model.
- "Calls" is assumed. The prototype schedules a call but never places one.
- "Tokens" has no price ("Price: UNKNOWN," PITCH.md).
- Some requirements the pitch never names will come back for a population FACTS.md describes as facing safety concerns (§1, Aspect 2025): ID and age verification, reporting and blocking. The prototype has none of these (FACTS.md §6), and nobody owns them. Kenneth's hours are UNKNOWN (PITCH.md).

**3. What can v1 delete?**
Per the algorithm (Isaacson, 2023), delete before you optimize.
- Delete: the AI, the call infrastructure, and the app itself. The core unit is one explained, mutual introduction between two people in the same metro, and that can be delivered by hand with the prototype's 9 questions and its ledger format.
- Add back: verification and a block/report path. Those are the roughly 10% that have to return.
- The pitch is optimizing the wrong part. "AI matchmaking" polishes the matching step, which incumbents already do cheaply, while acquiring and verifying users, the cost that decides the business, isn't addressed at all.

**4. What are the unit economics at 100 customers and at 10,000?**
Inputs:
- US dating cost per install (CPI) is $3.55 for North America (Liftoff 2022, search summary) to $3.92 for US Android (AppsFlyer, 2023 data, search summary).
- The median freemium download-to-paid rate is 2.1% (RevenueCat 2026, cited on the DatingPro page).
- An ID check costs $1.50 (Stripe Identity, search summary).
- A token unlocks a place once, returning is free, and no token is spent if a place has no matches. The prototype offers 4 places (FACTS.md §6).
- I priced a token at roughly $7.99, Bumble Travel Mode's reported price (FACTS.md §1, `UNSOURCED`), because the pitch gives none. That caps lifetime token revenue at about $32 per payer, before any app-store cut. Infrastructure costs aren't priced here; they're assumed small next to acquisition (`UNSOURCED`).

| | 100 registrants | 10,000 registrants |
|---|---|---|
| Acquisition (× $3.55–$3.92) | $355–$392 | $35,500–$39,200 |
| ID checks if everyone is verified (× $1.50) | up to $150 | up to $15,000 |
| Payers at 2.1% | ~2 | ~210 |
| Lifetime token revenue (payers × ~$32) | ≤ ~$64 | ≤ ~$6,720 |
| Cost per payer | $169–$258 | $169–$258 |

Two ways to break even:
- **Raise the token price** to $42–$65 per token across 4 unlocks. That's more than a full month of Hiki Premium, which already includes "view profiles in other cities" (FACTS.md §1).
- **Raise the pay rate** to 11–17% of registrants buying all 4 unlocks, which is 5–8 times the freemium benchmark.

At 100 registrants spread across the US, the "Near me, 25 miles (Included)" search also comes back empty for most users, so the product fails on its first screen. The economics don't work at small scale and don't work at 10,000 either. The only path is a pay rate nobody has measured or an organic channel at about $0 per user, and no such channel is on record (FACTS.md §5: IG reels_posted 0; WARRANT/MUSTER 0 impressions and 0 signups).

**5. Is it important enough for Kenneth's hours?**
The need is real: Aspect 2025 finds that dating apps "take a toll on" autistic users' energy and self-esteem (FACTS.md §1). But the importance-over-odds test asks whether the outcome depends on you, and here it's already being pursued with outside capital by Hiki (since 2019, about 200k active users claimed), Wable ($1.5M, entering the US) and Atypikoo (FACTS.md §1). The venture isn't in `compass.md`. Auctus has 0 paying clients with a kill check on 2026-12-01, and five other ventures have kill checks before mid-December (FACTS.md §5). Kenneth's hours would move this outcome very little and would come out of bets the compass ranks first.

## The deciding reason

The only revenue line is a one-time token for each out-of-area place. That caps revenue at about 4 unlocks per payer. Meanwhile the product's real cost floor is the cost of acquiring and verifying users who live within 25 miles of each other, which runs $169–$258 per payer at benchmark rates. Compute isn't the floor, and compute is the only thing AI makes cheaper. Breaking even needs a token priced above a full month of the incumbent's whole subscription, or a pay rate 5–8 times the freemium median. Nothing in the pitch or the record collapses the acquisition cost. The one high idiot index in this market, $5k–$75k human matchmaking, sits outside what the pitch proposes.

```vote
{
  "seat": "musk",
  "round": 1,
  "restatement": "A dating app for autistic adults that matches on structured profile answers and location, shown side by side as same/close/different, with in-app messaging and call requests, monetized by tokens that unlock matches in another city or state.",
  "vote": "PASS",
  "confidence": "HIGH",
  "evidence": [
    "PITCH.md: 'Tokens bought to match outside your own city or state. Price: UNKNOWN.'",
    "prototype: 'What is a token?' says returning to an unlocked place is free and the token is not used if no one matches; only 4 out-of-area places offered, so lifetime token revenue per payer is capped at a few unlocks",
    "prototype: match reasons are hand-written, 'No AI runs here'; the ledger works with no model, so 'AI matchmaking' is a deletable requirement attacking a near-zero cost line",
    "FACTS.md §1: Hiki Premium $34-$44/month already includes 'view profiles in other cities'; ~200,000 active users claimed",
    "FACTS.md §1: neurodivergent human matchmaker packages 'typically range from $5k to well over $75k', the only high idiot index in the market, which the pitch does not target",
    "FACTS.md §6: no verification, reporting or blocking in the prototype; FACTS.md §7: safety and verification requirements for vulnerable adults not researched",
    "FACTS.md §5: IG reels_posted 0; WARRANT/MUSTER 0 impressions, 0 signups; no ties to the autistic community; hours UNKNOWN; venture absent from compass.md",
    "https://www.appsflyer.com/benchmarks/dating/dating/dating---overall/android/united-states/2023-01-01/overall (US Android dating CPI $3.92, via search summary)",
    "https://www.datingpro.com/blog/dating-app-industry-benchmarks/ (RevenueCat 2026: freemium median Day-35 download-to-paid 2.1%)",
    "https://www.stripe.com/identity ($1.50 per document-plus-selfie check, via search summary)"
  ],
  "falsifier": "A measured, repeatable channel that registers autistic adults in one metro at about $1 or less per registrant, combined with a stated token or subscription price at which at least 15% of registrants pay, so that cost per payer comes in under lifetime revenue per payer with margin. Or a redesign of the revenue line with measured numbers showing payback within 3 months.",
  "kill_condition": "Dead if, by 2026-11-19, Kenneth cannot state a price and show one channel that registered at least 20 autistic adults in a single metro for $100 or less total cash and 6 or fewer logged hours.",
  "test": "Delete the app for 14 days and deliver the core unit by hand in one metro (North NJ/NYC). Put the prototype's 9 questions on a one-page form, run an ID or video check before any introduction, hand-write the same/close/different ledger for each introduction, and offer a refundable out-of-area unlock at a stated price of at least $8. Log every dollar and hour. Pass: at least 20 registrants at $5 or less cash each, at least 3 mutually accepted introductions, 45 minutes or less of Kenneth's time per introduction, and at least 3 paid unlocks (15% or more of registrants). Anything less means the cost floor exceeds the price.",
  "changed": false,
  "new_evidence": ""
}
```
