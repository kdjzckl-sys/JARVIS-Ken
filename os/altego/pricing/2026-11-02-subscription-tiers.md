# Alt. Ego subscription tiers (PRISM, 2026-11-02)

**Status: PROPOSED, untested.** Kenneth set the two anchor prices ($19.99 and $49.99 a month, "not set in stone") and asked PRISM to define what $49.99 buys and to design the other subscriptions. No payment path exists yet: there's no entity (a Delaware C-corp comes before any money), no Stripe, no App Store build. The first test is a no-charge price tap after the reveal, read as "X of Y".

## The rule behind the ladder
- **The reveal is free, always.** The test, the full reveal (archetype, secondary, shadow, your own words quoted back) and the shareable card are the growth loop: the `?c=` link only works if a friend can take the test free.
- **Charge for what recurs.** The read is a one-time moment; the plan, the mentor and the group are what people come back to. Bill those.
- **People cost more than AI, and people are worth more.** The group is the one piece no competitor has (Tomo and Purpose are 1:1; test apps stop at the label), and it needs matching and moderation. So it sits at the top tier.
- **AI time is the usage lever.** Rosebud tiers the same way (higher tiers raise a weekly AI budget). Alt. Ego already has per-user and site-wide mentor limits (live since 10-22), so each tier's mentor allowance is a config value, not new code.

## The tiers

| Tier | Price (Kenneth's anchors) | What you get | Built today? |
|---|---|---|---|
| **Free: Reveal** | $0 | The test; the full reveal and the card; compare cards with friends; the Origin Report; Daily Insight; the first week of your plan; a small daily mentor allowance once the model is on | Yes, except the mentor (no model key) and a "first week" limit (no paywall exists) |
| **Core** | $19.99/mo | The full Higher-Self plan (Pathway, Weekly plan, Trajectory), courses, gym, hobbies and routines matched to your archetype, Astra's deeper tabs (Field Map, Reflection, Life Phase), progress history, the AI mentor at a standard daily allowance | Plan, catalogs and Astra tabs are live. Mentor: limits live, model key off |
| **Circle** | $49.99/mo | Everything in Core, plus: a small matched group (by archetype and goal) with weekly check-ins and proof posts; about 3x the mentor allowance; the AI deep read of your own written answers; a monthly re-read showing how you've moved | **Not yet.** Brotherhood invites and matching aren't wired; the deep read is built but off |

## Other plans

| Plan | Price | Why |
|---|---|---|
| **Core annual** | test around $119.99/yr (half the monthly total) | Annual is where consumer subscriptions keep people: Rosebud sells Bloom at $107.99/yr against $12.99/mo. Lock in the year once the plan proves sticky. |
| **Circle annual** | test around $399.99/yr | Same logic. Only after a group has run for a full month. |
| **Student Core** | test around $9.99/mo with a .edu check | The first market is US undergraduates. $19.99 is at the top of the comparable range, and students feel it. |
| **Team / campus** (later) | per seat, quoted per team | A club, team or campus program buys seats; Brotherhood groups *are* the team. Fits the Seton Hall send kit. Needs Circle working first. |

**One-time add-ons (not subscriptions, but early revenue):** a compatibility report comparing your card with a friend's (rides the compare loop), and a full printable Origin Report. 16Personalities sells its premium profile as a one-time purchase, so a one-time report is a proven shape. Neither is built.

## Order to ship
1. **Now (no money):** price tap after the reveal: "Core $19.99/mo" and "Circle $49.99/mo", each with a "not ready yet, want in?" note. Read taps as "X of Y". Needs the deploy, nothing else.
2. **Before any charge:** form the C-corp; Stripe on the web (lower fees than App Store purchases); turn the mentor key on with per-tier limits.
3. **Core first.** Most of it is live today.
4. **Circle after Brotherhood ships** (invites and matching), and the deep read gets its key and spend cap. Don't sell a group that doesn't exist.

## Comparables (third-party sources, some conflicting; re-check before quoting)
- Rosebud (AI journal), Bloom: $12.99/mo or $107.99/yr; higher tiers raise the weekly AI budget. [mylifenote review](https://blog.mylifenote.ai/rosebud-review/), [makerstack review](https://makerstack.co/reviews/rosebud-review/)
- Finch Plus: most often $9.99/mo or $69.99/yr; sources disagree. [Headway review](https://makeheadway.com/blog/finch-app-review/)
- Purpose (Mark Manson's AI mentor): reportedly $19.99/mo, one source only. [builtbyfoundry case study](https://www.builtbyfoundry.io/blog/mark-manson-20-million-books-999-library-1999-mentor-same-page-test)
- 16Personalities: premium profile is a one-time payment; price varies by region and package. [16personalities.com](https://www.16personalities.com/academy/architect)

## Risks
- **$19.99 is the top of the band.** It matches Purpose's reported mentor price and sits above Rosebud and Finch. Without the live mentor, Core is a plan and catalogs, so the price test may say lower.
- **$49.99 for a group needs groups that work.** A group of strangers that goes quiet in week two churns the whole tier. Run one free pilot group before charging.
- **Every number in this file is a proposal.** No price has been shown to a user.
