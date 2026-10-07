# LinkedIn (personal profile): The Bottleneck 01-06 as standalone posts
# Drafted 2026-10-06 by aston (TORQUE dispatch). DRAFT ONLY. Kenneth posts each by hand from his personal profile. Nothing schedules or publishes.

> **Post order:** 01 Thu 10-08 -> 02 Sat 10-10 -> 03 Tue 10-13 -> 04 Thu 10-15 -> 05 Sat 10-17 -> 06 Tue 10-20 (Tue/Thu/Sat; 10-07 is a Wednesday, so the run starts Thu 10-08).
> **Right after posting:** paste the first comment, pin it, then run that post's `inbound.py asset` command below.
> **When anyone DMs, replies or books:** ask "what made you reach out?", then run `python os/auctus/inbound/inbound.py log --channel linkedin-personal --firm "<firm>" --asset <asset id> --how "<their words>"`.

CTA pattern: odd issues -> read the issue; 02 and 06 -> free 20-minute call (was the $2,500 Diagnostic until 2026-10-07; the Diagnostic is now sold on the call); 04 -> DM keyword. **Booking link is the old `strategy-call` slug until the new "Where AI fits: 20 min" Calendly event exists; swap the slug in both first comments then.** One CTA per post, link only in the first comment. No hashtags, no emoji, no em-dashes.
Gates run 2026-10-06: slop `bin/slop/score.py` = 0.0 [clean] on all six. `bin/outbound/human_voice.py` = no AI tells on any of the six; its only flag is the 120-word cold-email length cap, which doesn't apply to a LinkedIn post.

---

## 01 - the-46-percent

- **Asset id:** `li-bottleneck-01-the-46-percent`
- **Post day:** Thu 2026-10-08
- **CTA:** newsletter (read the issue)
- **Words:** 212

### POST (paste this)

82% of real estate agents now use AI.
46% say it made no noticeable difference to their business.

The first number is RPR's survey. The second is NAR's 2025 Technology Survey, 1,241 responses, where only 17% reported a significant positive impact.

Look at what the industry pointed it at. Listing descriptions: 82% of agents, up from 58% two years ago. Blogs, social posts, email: 74%. All content. The cheapest work to automate, and the work with the least effect on whether a file closes on time.

One industry over, property management pointed it at operations. Adoption there went from 20% to 58% in a single year. 77% of operators using it cut operating expenses. 85% improved lead-to-lease conversion.

Same eighteen months, opposite results. The variable was never the model. It was whether the tool was aimed at copy or at work with a deadline attached.

The test I'd run this week is two columns. Left: what AI actually finished faster for you in the last 30 days. Right: the recurring work that still runs on one person's memory and a phone call to an office that stops answering at three.

The right column is your bottleneck.

Issue 01 of The Bottleneck: Real Estate has the full comparison, every source linked. First comment.

### FIRST COMMENT (post immediately, then pin)

Issue 01, the full comparison with every source linked (NAR 2025 Technology Survey, RPR, EliseAI, AppFolio):
https://auctussystemsops.com/newsletter/the-46-percent?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-01-the-46-percent

### LOG RIGHT AFTER POSTING

```
python os/auctus/inbound/inbound.py asset --id li-bottleneck-01-the-46-percent --channel linkedin-personal --kind post --topic real-estate --posted 2026-10-08 --hook "82% of real estate agents now use AI." --url "https://auctussystemsops.com/newsletter/the-46-percent?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-01-the-46-percent"
```

---

## 02 - the-179

- **Asset id:** `li-bottleneck-02-the-179`
- **Post day:** Sat 2026-10-10
- **CTA:** free 20-min call (Calendly link in first comment; changed 2026-10-07 per `decisions/2026-10-07-auctus-free-call-and-reminders.md`)
- **Words:** 220

### POST (paste this)

NAR's list of everything an agent may do on a home sale has 179 numbered items.

Item 120 is the accepted offer. Items 121 through 179 are 59 steps that happen after somebody already said yes. Ordering the septic inspection. Reviewing the report. Sending it to the lender. Requesting final closing figures. Changing the MLS status.

The typical Realtor closed nine sides last year, down from ten (NAR 2026 Member Profile).

Sides fall. The list doesn't. Item 133 is still "order septic system inspection, if applicable" whether you closed fifteen files or eight.

Nine sides is 531 post-contract steps. Not one of them earns a commission on its own. They protect one you already earned. So the admin share of the job rises in a slow year, right when there's the least margin to carry it.

Honest caveat: the list is what an agent may do, not what every file needs. Your file is shorter than 179. The question is how much shorter, and who's holding the difference in their head.

If this is your closing desk, I do free 20-minute calls on where AI actually fits. Link in the comments.

### FIRST COMMENT (post immediately, then pin)

Free 20-minute call: https://calendly.com/kenneth-lionel73/strategy-call?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-02-the-179

Issue 02 has NAR's full 179-item list linked, so you can count your own post-contract steps:
https://auctussystemsops.com/newsletter/the-179?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-02-the-179

### LOG RIGHT AFTER POSTING

```
python os/auctus/inbound/inbound.py asset --id li-bottleneck-02-the-179 --channel linkedin-personal --kind post --topic real-estate --posted 2026-10-10 --hook "NAR's list of everything an agent may do on a home sale has 179 numbered items." --url "https://auctussystemsops.com/newsletter/the-179?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-02-the-179"
```

---

## 03 - the-filing-clock

- **Asset id:** `li-bottleneck-03-the-filing-clock`
- **Post day:** Tue 2026-10-13
- **CTA:** newsletter (read the issue)
- **Words:** 215

### POST (paste this)

Hoboken's rent-control registration deadline is June 30.
New Brunswick's is April 1.

Two towns, twelve miles apart, same state, almost three months between the dates.

More than 100 New Jersey municipalities run their own rent-control ordinance. Each writes its own deadline, its own covered-unit definition, its own cap. Jersey City caps most covered units at the lesser of CPI or 4%.

Miss the Hoboken filing and the city says you "may forfeit eligibility for future rent increases." Not a fine. The increase itself.

Resale works the same way. The state standardizes one certificate. Whether a town also wants a full certificate of continued occupancy, on which form, for what fee: the town decides.

Bergen County is 70 municipalities. Morris is 39. Essex is 22. An office working all three is running more than a hundred rulebooks.

Ask where that lives and you won't get a document. You'll get a name.

Everyone is pointing AI at listing copy, which has no deadline and no penalty. This work has both, it's entirely rule-shaped, and almost nobody has touched it, because no national vendor will maintain town-level rules for one state.

You don't need the whole state. You need your footprint.

Issue 03 of The Bottleneck: Real Estate has the full deadline picture, every source linked. First comment.

### FIRST COMMENT (post immediately, then pin)

Issue 03, with Hoboken's and New Brunswick's own rent-control pages and the county counts linked:
https://auctussystemsops.com/newsletter/the-filing-clock?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-03-the-filing-clock

### LOG RIGHT AFTER POSTING

```
python os/auctus/inbound/inbound.py asset --id li-bottleneck-03-the-filing-clock --channel linkedin-personal --kind post --topic real-estate --posted 2026-10-13 --hook "Hoboken's rent-control registration deadline is June 30." --url "https://auctussystemsops.com/newsletter/the-filing-clock?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-03-the-filing-clock"
```

---

## 04 - the-fare-act-year

- **Asset id:** `li-bottleneck-04-the-fare-act-year`
- **Post day:** Thu 2026-10-15
- **CTA:** DM keyword ("WEEKS")
- **Words:** 221

### POST (paste this)

Fifteen months ago, everyone knew what the FARE Act would do to New York rentals. Rents would spike and brokers would get squeezed out.

Signed leases were up 22% year over year that November. The strongest November since 2020.

StreetEasy puts the law's effect on rents at about 1.1%, roughly $38 a month on an average broker-listed apartment. Renters saved an average of $5,454 at signing. Take the upfront fee away and people sign faster. Almost nobody forecast that.

So the catastrophe never came. Something else did.

For about a quarter, every rental shop in the city rebuilt the same process at once, from who pays the fee to what the agent says on the first call. Some had it done in three weeks. Some were still at it the next spring. The fast ones were open for business into a rising market.

Nobody gets a vote on the rule. Everybody gets a vote on how fast their process changes.

And the rules aren't done. New Jersey rewrites rent control town by town.

One question. After the last rule change that hit your business, how many weeks went by before your actual process matched it? Not the memo. The process.

DM me "WEEKS" with your number. I'm collecting them across the market, and I'll send back what the range looks like.

### FIRST COMMENT (post immediately, then pin)

Issue 04, with StreetEasy's FARE Act analyses and NYC DCWP linked:
https://auctussystemsops.com/newsletter/the-fare-act-year?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-04-the-fare-act-year

### LOG RIGHT AFTER POSTING

```
python os/auctus/inbound/inbound.py asset --id li-bottleneck-04-the-fare-act-year --channel linkedin-personal --kind post --topic real-estate --posted 2026-10-15 --hook "Fifteen months ago, everyone knew what the FARE Act would do to New York rentals. Rents would spike and brokers would get squeezed out." --url "https://auctussystemsops.com/newsletter/the-fare-act-year?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-04-the-fare-act-year"
```

---

## 05 - shadow-ai

- **Asset id:** `li-bottleneck-05-shadow-ai`
- **Post day:** Sat 2026-10-17
- **CTA:** newsletter (read the issue)
- **Words:** 219

### POST (paste this)

40% of companies have bought an official AI subscription.
Workers at more than 90% of companies use personal AI tools for work anyway.

That's MIT's Project NANDA. A fifty-point gap between what leadership thinks is deployed and what actually is.

In real estate it looks like this. An agent pastes a client's finances into a chatbot to draft a hard email. A coordinator drops a full contract into a free tool to pull out the contingencies. Someone has a chatbot rewrite listing copy without knowing Fair Housing language is exactly what these models get subtly wrong.

RPR's agent survey: 49% name compliance and legal exposure as a top AI concern. 28% name Fair Housing.

They're worried about the right thing while doing it anyway.

A ban doesn't fix that. Ninety percent is what a ban produces, not what it prevents.

What works is boring. Pick the two or three tasks it's actually good at in your shop, give people a sanctioned way to do those, and say in one sentence what never goes into a chatbot.

The test takes one afternoon. Ask three people what they used AI for last week. Not whether. What.

The answers are your real AI deployment.

Issue 05 has the full study, plus MIT's finding on buying versus building. Link in the first comment.

### FIRST COMMENT (post immediately, then pin)

Issue 05, with MIT Project NANDA and RPR's survey linked:
https://auctussystemsops.com/newsletter/shadow-ai?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-05-shadow-ai

### LOG RIGHT AFTER POSTING

```
python os/auctus/inbound/inbound.py asset --id li-bottleneck-05-shadow-ai --channel linkedin-personal --kind post --topic real-estate --posted 2026-10-17 --hook "40% of companies have bought an official AI subscription." --url "https://auctussystemsops.com/newsletter/shadow-ai?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-05-shadow-ai"
```

---

## 06 - nineteen-days

- **Asset id:** `li-bottleneck-06-nineteen-days`
- **Post day:** Tue 2026-10-20
- **CTA:** free 20-min call (Calendly link in first comment; changed 2026-10-07 per `decisions/2026-10-07-auctus-free-call-and-reminders.md`)
- **Words:** 221

### POST (paste this)

March 1: a federal reporting rule for residential real estate took effect.
March 19: a federal court vacated it nationwide.

Nineteen days.

FinCEN's Residential Real Estate Rule made whoever sits in the closing agent's chair report non-financed transfers of homes to LLCs and trusts, and collect the beneficial owners behind them. Names, dates of birth, addresses, citizenship, taxpayer ID numbers. No dollar threshold.

Flowers Title v. Bessent vacated it. FinCEN appealed to the Fifth Circuit on May 11. Two other federal courts had already upheld the same rule.

Today you owe nothing and carry no liability for not filing. But the rule isn't dead. If the Fifth Circuit reverses, it comes back, and the filing window is thirty days from closing.

Thirty days is enough to file. It isn't enough to build a way to get five fields of ownership data out of a buyer's attorney who has never been asked for them.

Cash purchases were 41.7% of home sales in the first quarter. Entity buying concentrates in Jersey City, Hoboken, Bayonne, the condo stack.

Pull your last twelve months of closings. Count the non-financed transfers to an LLC or a trust.

If that number is real and this is your closing desk, I do free 20-minute calls on where AI actually fits. Link in the comments.

### FIRST COMMENT (post immediately, then pin)

Free 20-minute call: https://calendly.com/kenneth-lionel73/strategy-call?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-06-nineteen-days

Issue 06, with the court record, FinCEN's FAQs and ATTOM's Q1 report linked:
https://auctussystemsops.com/newsletter/nineteen-days?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-06-nineteen-days

### LOG RIGHT AFTER POSTING

```
python os/auctus/inbound/inbound.py asset --id li-bottleneck-06-nineteen-days --channel linkedin-personal --kind post --topic real-estate --posted 2026-10-20 --hook "March 1: a federal reporting rule for residential real estate took effect." --url "https://auctussystemsops.com/newsletter/nineteen-days?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-06-nineteen-days"
```

---

## Notes per post (what was cut and why)

- **01:** Dropped "NAR surveyed 49,233 Realtors" from the issue's LinkedIn copy. 49,233 were *invited*; 1,241 responded. The post uses 1,241. It also says the 82% is RPR's survey, not NAR's. The issue's post blurs the two. Dropped 31% vs 12% and 63%/49% to stay under length.
- **02 + 06 (2026-10-07):** the $2,500 Diagnostic close was swapped for the free-call closer per `decisions/2026-10-07-auctus-free-call-and-reminders.md`; the Diagnostic is now sold on the call. In 02, merging "So the admin share..." into the paragraph before it restored paragraph-length variance (slop 70.8 back to 0.0). Gates re-run: slop 0.0 on both; human_voice flags only the 120-word cold-email cap.
- **03:** Cut "131 municipalities" and "564" from the old draft. 131 doesn't appear in the issue (it's 70+39+22, derived). The post uses the issue's own "more than a hundred". Cut "Denise knows, nine years". It's an invented archetype, and the brief bans invented anecdotes. Kept "You'll get a name." Cut the 2019-folder line for the same reason.
- **04:** Cut the Sept +10% / Oct +9% figures (FACT-CHECK flagged them unconfirmed) and the 6.4% vs 4.8% spread (length). **Still open from the old draft:** check https://streeteasy.com/blog/fare-act-six-months-market-impacts/ by hand before posting. A newer StreetEasy figure ($5,862 by May 2026) may now lead. $5,454 matches the issue, so it stays unless you swap the issue too. "Three weeks / next spring" is the issue's illustrative spread, not a measured number. The WEEKS DM promises a range back, so send it to everyone who answers.
- **05:** Dropped the 66% vs 33% and the 95% figures. MIT itself cautions that buy-vs-build is a correlation, and the post doesn't need it. The comment points to the issue for it.
- **06:** Dropped the "$40,000 transfer" example from the issue's own post. It's illustrative, and nothing in the issue's sources supports it. "No dollar threshold" carries the point. Penalty figures stay out on purpose (the issue holds them for reinstatement). "Thirty days from closing" simplifies the rule's "later of 30 days or end of the following month". That's the issue's own wording.
