---
agent: aston
query: Vendasta's move to metered AI pricing, landed in NJ/NY residential property management, where the AI budget line is contested by the PMS (Buildium / AppFolio) and by agencies reselling Vendasta "AI employees"
date: 2026-09-22
platform: LinkedIn (2 posts) + Email / LinkedIn DM (2 outreach variants)
audience: Principal, corporate broker or COO at a NYC or Hudson-Essex-Bergen fee manager running 10-99 buildings, 45-60, reading at 9:40pm after the super called about a boiler
offer: Auctus $2,500 fixed Diagnostic (the live price card; no retainer quoted, no other price)
cta: Lead post, reply "leak" for an itemized pricing sheet. Alternate post, reply "HPD" plus firm name for a registration pull from the public file. Outreach, answer one question (which PMS, which tier)
angle_picked: Angle 1, the 11pm leak thread priced three ways
angle_alternates: Angle 2 = week-2 organic post or pinned post; Angle 3 = default cold email to the 306 in-band HPD firms; Angle 4 = assertive DM/email only where the firm's own HPD pull shows at least one building expired more than a year
revision: autoresearch-iter-1
source_briefs:
  - JARVIS/wiki/raw/agents/spotter/2026-09-21-sureflow-diff-vendasta.md
  - JARVIS/wiki/raw/agents/mercedes/2026-09-21-njny-pm-beachhead.md
---

# Vendasta's metered AI pricing, seen from a property manager's desk

Platform: LinkedIn (lead + alternate), cold email and LinkedIn DM (two outreach variants)
CTA: One-word reply to an itemized deliverable (posts); one question about PMS tier (outreach)
Offer: $2,500 fixed Diagnostic

## Audience

The principal or COO of a managing agent of record with 10 to 99 buildings, mostly in Brooklyn, Queens or Staten Island, some with a Hudson County book on the side. Usually also the corporate broker on the DOS license. Somewhere between 45 and 60. Reading LinkedIn at 9:40pm on a weeknight, because the super just called about a boiler and he's waiting to hear whether the plumber can come before 7am. He's on Buildium or AppFolio, and he has heard the word "AI" from three directions this year: his PMS put it on the pricing page, his marketing agency pitched him an "AI receptionist," and a vendor at a trade breakfast said something about tenant chat. He hasn't bought any of it on purpose. What's already on his mind is the leak in 4C, the work order that went out twice, and a vague sense that HPD paperwork is behind somewhere.

Dominant emotion: tired, and wary of another line item he can't forecast. Avoidance game. Frame: the next AI bill he gets could move with the number of bad nights his buildings have, and the costliest failure in his week sits in a city file that none of these products look at.

## Angle 1: The 11pm leak thread, priced three ways

A tenant texts about a ceiling leak at 11:04pm. Here's what that one thread costs a New York property manager under each of the three ways AI is being priced to them going into 2027.

On Buildium's Essential plan, the AI Assistant is included in the $62 a month, so the leak thread costs nothing extra and neither does the fortieth thread that month. The catch sits two tiers up. The full automation suite, the "AI Workforce" and the open API all live on Premium at $400, which means on Essential nothing outside Buildium can pull that conversation out and act on it. AppFolio draws the line in a similar place: Realm-X Flows start at Plus, and Core has no API at all.

If your marketing agency resells Vendasta, the math changes on January 1. Vendasta's September 4 changelog says its AI products move to monthly credit packs in 2027, starting with Conversations AI, which is the product that would answer that text. Vendasta hasn't published what a credit costs. So the most anyone can honestly write down today is a formula: threads that month, times credits per thread, times a price per credit nobody has printed yet. Whatever that price turns out to be, a January week where the boiler goes in three buildings and triples your thread count also triples the bill, and a pack that resets monthly means a quiet July doesn't pay down a loud January. Whether your agency passes any of that through to you is a question worth asking them before the renewal.

The third option is mine, and I'll be upfront that Auctus is early. It's a $2,500 fixed Diagnostic. I go through where your after-hours messages, work orders and HPD filings actually move today, check what your PMS tier already covers so you don't pay for it twice, and hand back a written map of what's left. The price stays at $2,500 whether the boiler holds that week or dies.

If you run 10 to 99 buildings, reply "leak" and I'll send the formula laid out for your building count, the three questions to put to your agency before January 1, and the specific rows on the Buildium and AppFolio pricing pages that decide whether your own data is readable at your tier.

## Angle 2: 49,561 lapsed registrations beside a tenant-chat price war

According to HPD's own open data, 49,561 multiple dwellings in New York City have carried an expired registration for more than a year (as of September 21). Under Multiple Dwelling Law §325, an owner can't recover rent on an unregistered building until the filing is fixed, and in the meantime HPD won't let that building bring a nonpayment case or certify a violation.

I bring this up because of how the AI budget at a mid-size management company is getting carved up this fall. Buildium includes an AI assistant in its $62 Essential plan and sells an "AI Workforce" at $400. AppFolio keeps Realm-X Flows for Plus customers. Any agency on Vendasta's $499 Professional plan can white-label an AI receptionist and sell it to you under its own logo, and from January 1 Vendasta bills its AI products by the credit. Every one of those products is built and priced around the tenant conversation: the text, the call, the review.

Registration lives somewhere else entirely. It's a city dataset that lists your firm as managing agent next to each building, with the registration end date one column over. I haven't found a vendor watching that column for a 40-building portfolio, and it's the one lapse on this list that freezes rent.

Checking it yourself takes a few minutes on data.cityofnewyork.us if you know which two datasets to join. If you'd rather I do it, reply "HPD" with your firm name exactly as it reads on your registrations, and I'll send back every building where you're listed as agent, the registration end date on each, and which ones are more than a year expired. It comes straight from the public file, and there's no call attached to it.

## Angle 3: Cold outreach, conservative (email)

**Subject:** {{firm}}, AI pricing, and which Buildium or AppFolio tier you're on

{{first_name}},

A quick one. Vendasta, the platform many marketing agencies resell as an "AI receptionist," starts billing those products by the credit on January 1 and hasn't published the credit price yet. Buildium and AppFolio, meanwhile, put their AI features and their API on different tiers.

Which PMS and tier is {{firm}} on today? Depending on the answer, you may already be paying for part of what an agency would pitch you. I run a fixed $2,500 Diagnostic that sorts this out across your {{n_buildings}} buildings. Open to 15 minutes next week?

Kenneth
Auctus Systems & Ops

## Angle 4: Cold outreach, assertive (LinkedIn DM or email)

**Subject (email version):** {{n_lapsed}} of {{firm}}'s HPD registrations

{{first_name}}, HPD's registration file lists {{firm}} as managing agent on {{n_buildings}} buildings. On {{n_lapsed}} of them, including {{example_address}}, the registration end date is more than a year back. Under MDL §325 that stays rent recovery on those buildings until they're re-registered, and HPD won't accept a nonpayment case on them while they're lapsed.

If you've already filed and the public file is behind, tell me and I'll drop it. If it's accurate, it's what I'd put at the top of a $2,500 Diagnostic, ahead of any AI tool anyone pitches you for January. Which PMS are you on, and at what tier, so I know what you're already paying for?

Kenneth

## Why these work

- **Angle 1: cost made concrete on one named thread, then shown as algebra.** Specificity over category: the reader prices a single 11:04pm text across three models instead of evaluating "AI." Loss aversion and uncertainty aversion (Kahneman) do the work in the Vendasta paragraph, because the bill scales with the worst week of the year and the unit price is unknown; writing the unknown as a variable reads as audited and lets the reader run the numbers himself. The Buildium $62/$400 gap names the physical row where his data access already sits (les-00015). The CTA itemizes three contents (les-00008) and the reply token echoes the post's own scene (les-00009), so a "leak" reply pre-qualifies.
- **Angle 2: authority from a .gov number, plus a gap everyone's product skips.** The 49,561 figure and the §325 consequence are primary-source and checkable in minutes, which buys credibility for a sender with no case studies. Reciprocity (Cialdini) runs through the free registration pull; the itemized contents keep the ask small. The Vendasta and PMS pricing appears as context, so the post stays on topic while moving the reader's attention to a failure with a statutory consequence.
- **Angle 3: consistency via one easy question.** Asking which tier he's on is a low-cost commitment (Cialdini) that he can answer from memory, and the answer tells Kenneth whether Buildium Essential already covers tenant messaging. Under 90 words, one ask.
- **Angle 4: his own buildings, named, with an exit.** Uses a single counterparty (his firm, one address) so the lapse reads as a specific gap in his portfolio (les-00016), and the repetition count lives in {{n_lapsed}} (les-00013). The "tell me and I'll drop it" line addresses the most likely objection (the file is stale) before he raises it, and keeps the tone factual.

## Recommended pick

**Lead: Angle 1** (the 11pm leak thread). It's the only piece that answers the brief's actual question, how Auctus prices against metered AI, inside a scene every PM principal has lived, and it ages well until Vendasta publishes a credit price.

**Alternate-use:**
- **Angle 2** runs as the week-2 organic post, and again in December as the pinned post, when the HPD bed-bug filing window puts registration back on his mind. It also doubles as the landing copy for a future registration-pull page.
- **Angle 3** is the default first-touch email to the 306 currently-filing 10-99 building firms from the Mercedes HPD join, after bosch finds a mailbox.
- **Angle 4** goes only to firms whose own HPD pull shows at least one building expired more than a year, after the servicer exclusion (Shellpoint, Fay, Selene, Mr. Cooper) and a staleness check on the named agent. With {{n_lapsed}} = 0, send Angle 3 instead.

## Constraints that shaped the draft

- **Zero reversal constructions.** Every "X, it's Y" and "not because / because" pattern from the prior version was removed, in the drafts and in this rationale. Contrast is carried by numbers side by side ($62 vs $400, quiet July vs boiler week) instead of by negation.
- **Vendasta credit price left as a variable.** The Spotter brief says no dollar amount is published; the lead post shows the structure (threads x credits per thread x price per credit) and derives only what's true for any price: the bill scales with thread count. "Resets monthly" is Vendasta's stated mechanic; "a quiet July doesn't pay down a loud January" is the plain reading of a reset, phrased as a consequence of the announced design.
- **Refused:** 500+ deployments, Neighborly 372%, Molly Maid 55%, the $97/mo per-employee figure (all Spotter VERIFY flags). The 66,000-partner count was cut entirely, since it's Vendasta self-reported and the PM angle doesn't need it. Klint Rudolph's 200 clients stayed out of the copy because the "100% retention" attached to it is a marketing claim.
- **Quoted 49,561, never the 88%.** Mercedes flagged the 88% as inflated by the post-September-1 renewal backlog.
- **Annual notice dates (Jan 1-16 / Feb 15 / Mar 1) kept out of all copy.** Mercedes marked three of four sources as PDFs read via search summary, to verify before quoting to a buyer.
- **No prospect named, no stack asserted.** Outreach uses {{first_name}}, {{firm}}, {{n_buildings}}, {{n_lapsed}}, {{example_address}}; both variants ask which PMS and tier. {{n_lapsed}} and {{example_address}} must come from a real HPD pull, never typed by hand. HPD has no phones or emails, so these ship only after enrichment.
- **Offer priced only at $2,500.** No retainer band quoted. Social proof: none exists, so Angle 1 says outright that Auctus is early. The two reply deliverables (the "leak" pricing sheet and the "HPD" registration pull) must be ready before the post goes up; the HPD pull is generated from files Mercedes already has on disk.
- **Agency pass-through left as a question.** Whether an agency passes Vendasta credits through to the PM client is unknown, so the post tells the reader to ask.
- **Ledger notes.** les-00014 (negate the likely alternative explanation) was applied through the "tell me and I'll drop it" exit instead of a negation, to honor the no-reversal rule. les-00001, -00002, -00003 and -00012 are render notes or stray artifacts with no bearing on copy; flagging them for curate.ps1.

## Sources

Accessed via internal briefs 2026-09-22.

1. **Spotter, 2026-09-21 Sureflow diff + Vendasta.** `JARVIS/wiki/raw/agents/spotter/2026-09-21-sureflow-diff-vendasta.md`. Used: AI Credits in Vendasta's changelog Sept 4, 2026, launching Jan 1, 2027, debuting on Conversations AI, monthly-reset credit packs, no published price; Professional tier $499/mo white-labels AI Receptionist, AI Reputation Specialist, AI Social Media Manager. Not used: 66K partners, 500+ deployments, Neighborly/Molly Maid metrics, $97/mo.
2. **Mercedes, 2026-09-21 NJ/NY PM beachhead.** `JARVIS/wiki/raw/agents/mercedes/2026-09-21-njny-pm-beachhead.md`. Used: Buildium Essential $62/mo with AI Assistant, Premium $400/mo with full AI suite, Lumina AI Workforce and Open API [9]; AppFolio Realm-X Flows at Plus, Core without automation or API [8]; 49,561 NYC multiple dwellings expired more than a year as of 2026-09-21 [2]; MDL §325 rent bar and HPD blocks on nonpayment and violation certification [6][7]; HPD file names agents with no phones [1]; 306 currently-filing 10-99 building firms; servicer contamination and agent-staleness caveats.

## What changed vs. prior version

- **Vertical.** The prior brief spoke to a generic "ops-heavy SMB owner" across four industries. This one lives inside NYC/NJ property management, where the AI budget is contested by Buildium, AppFolio and Vendasta resellers at once.
- **Style.** Removed every reversal line ("Not because it is convenient. Because...", "is not an agent. It is...", "builds the layer. Not the employee.") and the "designed for everyone, optimized for no one" aphorism. The one-sentence-per-line stacks are now paragraphs of mixed length.
- **Arithmetic.** The prior version said the metered bill "climbs." This version writes out the formula with the unpublished credit price as a variable and shows the one conclusion that holds at any price.
- **Offer.** The prior version pitched an unpriced "fixed retainer." This version prices only the live $2,500 Diagnostic and says Auctus is early.
- **Deliverables.** Three generic LinkedIn posts became one lead post, one alternate post, and two outreach variants that use placeholders and ask about PMS tier.
- **Cut claims.** Removed the 66,000-agency hook, which was Vendasta self-reported.
