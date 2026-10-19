# ROI framing on the call, by vertical

**The rule:** every number on the call comes from the prospect's mouth or their own records. **This file contains no industry benchmarks.** None was researched for this hour, and an unsourced one is worse than none, so they're left out. (2,080 = 40 hours × 52 weeks, and 4.33 = 52 ÷ 12, are arithmetic, not benchmarks.) If a benchmark is ever added, it carries a cited source and a read-on date, the same rule `bin/auctus/your_numbers.py` enforces on the pre-call sheet.

The call's job is to get to **one monthly number they agree with**, say it back, and test it against the fee. The Diagnostic is what measures it properly. On the call it's their estimate, and you call it that: "your estimate".

## The universal pieces

**Loaded hourly cost (C).** Ask: "Roughly what does an hour of [that person]'s time cost you, all in?" If they don't know, ask for annual pay, and use pay ÷ 2,080 hours, **saying out loud** that it understates the real cost because it leaves out benefits and overhead. Don't add a markup percentage yourself.

**Time leak per month:**

```
time_leak_$ = hours_per_week_on_the_workflow × 4.33 × C
```

(4.33 = 52 weeks ÷ 12 months. That's arithmetic, not a benchmark.)

**Revenue leak per month** (only where there's a lead or deal flow):

```
revenue_leak_$ = items_per_month_that_slip × their_own_conversion_rate × their_revenue_per_win
```

"Slip" means an item that stopped with no decision either way: not answered, answered late, or never followed up. Get it by counting, not by guessing: "Of your last 20 inquiries that didn't turn into anything, how many just went quiet?" That's the question the site's response-time insight already asks.

**Say it back, then the test:**

> "So roughly [hours] hours a month, about $[X] at your cost, and maybe [N] [inquiries/files] a month that go quiet, which at your numbers is about $[Y]. Did I get that right?"

```
monthly_leak = time_leak_$ + revenue_leak_$     (their confirmed numbers only)
payback_months_on_the_fee = fee ÷ monthly_leak
```

- If `monthly_leak` is under the fee ($2,499, or $1,250 at the founding rate), **say so and don't sell it** (script: "Honestly, at that volume I wouldn't spend $2,499 on this"). That's a good call, not a lost one.
- Never say the Diagnostic itself recovers the leak or "pays for itself". The build fixes it, at a price set at the readout (day 7). The Diagnostic answers whether a build is worth it against this number.
- The revenue leak is an **upper bound**. Not every quiet item was winnable. Say so: "That's the ceiling, not what you'd get back. The week measures how much of it is real."

## Real estate brokerage

The one segment that picks up (6 of 27 dials; MONDAY-BRIEF). Every brokerage DM conversation on record ran ChatGPT by hand (CRO 10-17).

| Ask | Variable |
|---|---|
| "How many buyer and seller inquiries come in a month, from every source?" | inquiries/month |
| "Of the last 20 that didn't go anywhere, how many just went quiet?" | slip share = quiet ÷ 20 |
| "Of the ones your agents do work, roughly how many become a closed deal?" | their conversion rate |
| "What does the brokerage keep on an average closed side, after the agent split?" | revenue per win = **the house's share**, not the full commission |
| "Who handles listing intake / transaction paperwork, and how many hours a week?" | hours/week |
| "What does an hour of their time cost you?" | C |

```
revenue_leak_$ = inquiries/month × slip_share × conversion_rate × house_share_per_side
time_leak_$    = admin_hours/week × 4.33 × C
```

Use the **house share**, because the brokerage pays the fee and the agent split isn't its money. Ask; don't compute a split from a percentage you assumed.

## Property management

| Ask | Variable |
|---|---|
| "How many units do you manage?" | units |
| "How many turned over in the last 12 months?" | turns/year |
| "On average, how many days does a unit sit empty between tenants?" | vacant days per turn |
| "Average monthly rent?" | rent |
| "How many maintenance requests a month, and how long does each take your team to handle start to finish?" | requests/month, minutes each |
| "How many leasing inquiries a month go unanswered for more than a day?" | slipped inquiries |

```
vacancy_cost_$/month = (turns/year ÷ 12) × vacant_days_per_turn × (rent × 12 ÷ 365)
maintenance_time_$   = requests/month × (minutes_each ÷ 60) × C
```

Vacancy cost lands on the owner, not always on the manager. Ask who carries it: "When a unit sits empty, does that hit your fee or the owner's rent?" Use their answer to decide whether it counts toward **their** monthly number. If it lands on the owner, it's a retention argument for them, not their own leak. Say it that way.

## Boutique IB / M&A advisory

0 DM conversations from 35 contacted in finance/IB/PE (CRO 10-17), so this framing is untested on a real call. The leak here is usually **banker capacity**, not missed leads.

| Ask | Variable |
|---|---|
| "On a typical sell-side mandate, how many hours go into the buyer list, the teaser and the CIM first draft?" | hours per mandate on that work |
| "How many mandates do you run a year?" | mandates/year |
| "Who does that work, and what does their hour cost you?" | C |
| "How many prospective clients or buyers do you reach out to a month, and how many hours does that take?" | outreach hours/month |
| "If the team had those hours back, would you take on more mandates, or close the ones you have faster?" | the capacity question: their words decide which formula applies |
| "What's your average success fee on a closed deal?" | fee per close |
| "Of the mandates you sign, roughly how many close?" | their close rate |

```
time_leak_$/month   = (hours_per_mandate × mandates/year ÷ 12 + outreach_hours/month) × C
capacity_value_$/yr = (hours_freed/year ÷ hours_per_mandate) × close_rate × fee_per_close
```

Only use `capacity_value` if they said **they'd take on more work** with the hours. If they said they'd just get evenings back, the number is `time_leak_$` alone. Capacity value is a ceiling twice over: it assumes the extra mandates exist and that they close at today's rate. Say both.

Confidentiality comes up early with advisory firms. The answer is agreement section 8: business records only, nothing with client personal data leaves a screen-share, and nothing goes into a third-party AI service.

## What not to say, any vertical

- No percentages saved ("cuts admin 40%"). There's no source, and the Diagnostic is what measures it.
- No "firms like yours" or "what we usually see". There are zero clients (BRIEF), so there's nothing it could be true of.
- No national averages for response time, vacancy, wages or deal fees, unless one is on the pre-call sheet with a source URL and read date from `your_numbers.py`.
