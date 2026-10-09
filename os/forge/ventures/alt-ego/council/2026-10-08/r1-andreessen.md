# Marc Andreessen lens — round 1

**Restatement:** Alt. Ego is a free web app for ambitious 18-24-year-olds. It reads your personality archetype, turns the read into a 90-day plan, and is meant to put that plan in front of an archetype-matched peer "House" that scores whether you follow through. It plans to grow through a shareable Origin Card and to make money later from cosmetics.

Function on the council: market. Is there a market big and hungry enough to pull this product out of the startup? Framework: "The Only Thing That Matters" (pmarchive, 2007). Of team, product and market, market decides. A great market pulls the product out of a startup, and a bad one beats even a great team. Second source: "Why Software Is Eating the World" (*WSJ*, 2011). I ran three searches (Finch revenue, the US self-improvement category, Co-Star's status) because my vote rests on whether anyone in this space has shown a budget, and `FACTS.md` doesn't settle that.

## Through this lens

**1. How many real potential customers are there, and what do they spend on this problem today?**
Unknown, and the pitch says so itself. The only quantified input is about 31.3M US 18-24s. Even that is the clerk's own arithmetic on aggregator figures (`FACTS.md` §2). The share who are "ambitious and into self-development" is UNKNOWN. Current spend is UNKNOWN. The 1.5-3% conversion is `UNSOURCED`, and Alt. Ego has no price (`FACTS.md` §2, `PITCH.md`). The clerk's $32.9M-$101.4M/yr is a ceiling that assumes 100% reach on `UNSOURCED` inputs. That is the "x% of a big number" construction this seat treats as an automatic PASS. The nearest sourced category figure is Marketdata's US self-improvement market: $12B in 2024, against $13.4B in its 2022 edition (scopes may differ). It covers all adults across books, coaching and seminars, and it isn't this segment ([BusinessWire, Aug 2025](https://www.businesswire.com/news/home/20250825557607/en)).

**2. Is the market growing, flat or shrinking, and what drives it?**
The pitch straddles two markets that move in opposite directions.
- **The paid half is growing.** That half is AI accountability and journaling. Both seed rounds are sourced, and both companies report paying users. Tomo raised $5M in June 2026 and claims 10,000+ paying customers in about 3.5 months through word of mouth. Rosebud raised $6M in June 2025 and claims 7,500+ paying customers (`FACTS.md` §1).
- **The identity-read half has huge volume and a price near zero.** 16Personalities reports 199M+ US tests, free (`FACTS.md` §1). Co-Star is the venture-backed identity app built for this age group. Sensor Tower data cited by Bloomberg puts it at about 4.3M MAU. Midjourney bought it in spring 2026 for undisclosed terms ([Bloomberg Government](https://news.bgov.com/mergers-and-acquisitions/ai-lab-midjourney-buys-astrology-startup-co-star-plans-new-apps)). One third-party analysis estimates its revenue at about $500k/month and says growth has stalled ([pedaily](https://news.pedaily.cn/202607/566882.shtml); estimate, not company-reported).
- **The overall category is flat to soft.** Marketdata's figure went from $13.4B to $12B.

What drives the growing half is AI coaching. Alt. Ego's mentor runs keyless in production, on a scripted fallback (`FACTS.md` §4, §6).

**3. If the product were good, would the market pull it, or would it have to be pushed customer by customer forever?**
There is no evidence of pull yet. The signs this seat looks for are inbound demand, waitlists, and people paying for bad substitutes. The 7-day dashboard, test sessions included, shows 42 landing views, 0 waitlist, 0 fit-check submits, 0 feedback notes and 6 completes (`os/altego/dashboard/latest.json`). The card isn't live, so there are 0 share events (`FACTS.md` §6, §7).
- A one-week friends beta isn't expected to show pull. This is absence of evidence, not evidence of absence. But the burden sits with the pitch.
- The Origin Card is a credible pull mechanism *for the free reveal*. The precedents are Instafest's 5M+ posters and Wrapped's personality cards. But those loops monetized nothing directly. The other identity share loops on file, tbh and Gas, spiked and then disappeared; Facebook gave "low usage" for tbh (`FACTS.md` §3).
- The problem line, "Self-help grows you sideways" (`gtm/index.html` line 1178), asks the user to accept a new framing of their own problem. That leans toward the pattern where every customer has to be convinced the problem exists.

**4. What would product-market fit look like here, concretely?**
Two numbers, in order.
- **(a) The free product spreads without Kenneth pushing it.** Non-friend completes arrive on their own, and the card's k-factor reaches 0.3 or more. GOLDEN-GTM's proposed floor is a share rate under 15% or a k under 0.1, at 40+ completes (`FACTS.md` §5).
- **(b) Someone pays.** At least 3-5% of non-friend completers take a priced offer.

Neither number has been measured, and (b) can't be measured at all, because no paid tier exists (`PITCH.md`). The 2007 essay's test is that customers buy as fast as you can make the product. Here nothing is for sale.

**5. Is this a non-software industry about to be eaten by software, and is this the software that eats it?**
Self-help (books, coaching, seminars) is a real non-software industry that software is eating. The software eating it is the AI coach that texts you (Tomo) and the AI journal (Rosebud). Alt. Ego's piece that maps onto where that money flows is Brotherhood, the accountability layer, and in the build it is static:
- The app hardcodes "47 active members. House standing: rising." for every user (`alt-ego-app.html` lines 6190, 12111).
- The server has no House, feed or multi-user route (`FACTS.md` §6).

The piece that does work, the archetype reveal, is the slice software already ate and made free: 16Personalities, Co-Star, and any general-purpose LLM on request (`FACTS.md` §1). The prototype shows no price anywhere ("Free. Sign in with Google. About 10 minutes.", `gtm/index.html` line 1169).

## The deciding reason

The pitch can't name anyone already spending money on this problem. The segment's size, its current spend and Alt. Ego's price are all UNKNOWN, and the only revenue figure is a ceiling at 100% reach built on `UNSOURCED` conversion. The adjacent markets I can price split against the product. What Alt. Ego actually ships is an identity reveal, and that market's best-funded player for this age group reached about 4.3M MAU and was absorbed into Midjourney (with an estimated run rate near $6M/yr). The market growing with paying users is AI accountability, and in that market Alt. Ego's Brotherhood is hardcoded and its mentor is scripted. Under this lens market pull is the only thing that matters, and nothing on file shows it.

```vote
{
  "seat": "andreessen",
  "round": 1,
  "restatement": "A free web app for ambitious 18-24-year-olds that reads their personality archetype, turns it into a 90-day plan, and is meant to put that plan in front of an archetype-matched peer House that scores follow-through, growing through a shareable Origin Card and monetized later through cosmetics.",
  "vote": "PASS",
  "confidence": "MEDIUM",
  "evidence": [
    "FACTS.md §2: share of 18-24s 'ambitious and into self-development' is UNKNOWN; paid conversion 1.5-3% is UNSOURCED; Alt. Ego price: none (free beta, no paid tier)",
    "FACTS.md §2: the clerk's $32.9M-$101.4M/yr is a ceiling at 100% reach of US 18-24s on UNSOURCED conversion and price inputs",
    "os/altego/dashboard/latest.json (via FACTS.md §5): d7 42 landing views, 15 intake starts, 6 completes, 0 waitlist, 0 fit-check submits, 0 feedback notes, test sessions included",
    "FACTS.md §1: Tomo $5M seed June 2026 with 10,000+ paying customers in ~3.5 months (company claim); Rosebud $6M seed June 2025 with 7,500+ paying (company claim): paid demand sits in AI accountability/journaling",
    "FACTS.md §1: 16Personalities reports 199M+ US tests, free: the identity-read slice is already commoditized to zero price",
    "prototype: alt-ego-app.html lines 6190 and 12111 hardcode '47 active members. House standing: rising.' for every user; FACTS.md §6: no House, feed or multi-user server route; mentor runs keyless/scripted",
    "prototype: gtm/index.html line 1169 'Free. Sign in with Google. About 10 minutes.'; no price anywhere on the landing or in the app path",
    "https://news.bgov.com/mergers-and-acquisitions/ai-lab-midjourney-buys-astrology-startup-co-star-plans-new-apps : Co-Star ~4.3M MAU (Sensor Tower), acquired by Midjourney spring 2026, terms undisclosed",
    "https://news.pedaily.cn/202607/566882.shtml : third-party estimate of Co-Star revenue ~$500k/month with stalled growth (estimate, not company-reported)",
    "https://www.businesswire.com/news/home/20250825557607/en : Marketdata, US self-improvement market $12B in 2024 vs $13.4B in the 2022 edition (top-down, all adults)"
  ],
  "falsifier": "Evidence that this segment has a budget for this product: at least 5% of 100+ non-friend reveal completers paying or putting down a refundable deposit on a stated-price tier (House seat / 90-day plan) at $5/mo-equivalent or more; or 3 of 20 targeted 18-24 self-development users accepting a paid pilot; or a primary-sourced figure showing 18-24s spend materially on self-development apps today. Separately, organic Origin Card k of 0.3 or more with 500+ non-friend completes in 30 days would show real pull for the free product and make the cosmetics model worth pricing.",
  "kill_condition": "By 2026-11-22: with the Origin Card live and a priced tier offered on the reveal screen since 2026-11-08, fewer than 2 of the first 100 non-friend reveal completers have paid or pre-paid, and card k is below 0.1. Then neither the free side nor the paid side is pulling, and Alt. Ego should not hold the biggest-bet seat.",
  "test": "14-day demand test. Ship the Origin Card, plus a stated-price 'Founding House' offer (e.g. $8/mo or $49 for the 90-day plan with a House seat, refundable deposit via Kenneth's existing Stripe) on the reveal screen. Drive 100+ non-friend reveal completes through the card and Kenneth's own channels. Pass: 5 or more of 100 (5%) put money down at the stated price. Kill: fewer than 2 of 100. Email-at-price counts at half weight, and 'would you pay' survey answers don't count. Alternate if traffic can't reach 100: a priced pilot offer to 20 targeted 18-24 self-development users (campus clubs, training groups); pass at 3 of 20 paying.",
  "changed": false,
  "new_evidence": ""
}
```
