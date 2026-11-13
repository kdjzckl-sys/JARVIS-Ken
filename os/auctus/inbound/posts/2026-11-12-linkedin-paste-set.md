# LinkedIn paste set: every Auctus post that never went up (personal profile)

Built by TORQUE 2026-11-12, from OUTCRY's routed brief (os/career/routed/2026-11-12-auctus-linkedin-posts-saas-video.md).

DRAFT ONLY. Kenneth posts each one by hand from his personal profile. Nothing posts through the LinkedIn connector, a browser or a schedule.

**What actually went up (ground truth, checked 11-12):** os/auctus/inbound/assets.jsonl + areas/content/auctus/performance.jsonl. Personal profile: ONE Auctus post ever, `li-op-free-calls-fri-sat` on 10-22. Company page: Bottleneck 01-06 on 10-07. Everything below has no posted record. If you posted any of these by hand and never logged it, skip it and run its log line with `--date`.

**How to post each one:** paste the POST, publish, paste the FIRST COMMENT right away and pin it, then run the LOG line. One link per post, and it goes in the comment, never in the body.

**Cadence:** Tue/Thu/Sat, skipping Thanksgiving week's Thu/Sat. At 3 a week this runs to 12-15. Post daily and it's done by 11-25. Six posts land before the 12-01 inbound kill check.

**Fixed in this pass:**
- Dead booking link: Bottleneck 02 and 06 still pointed at the deleted `strategy-call` event. Every call link below is the live `free-20-minute-call` event (read on Calendly's public API 11-12).
- Stale figures, checked 11-12. MBA's Q3 report isn't out (last year's came 11-18), so $10,936 is still current and goes up today. NAR's October Confidence Index isn't out (last year's came 11-20), so 08's September figures hold until about 11-19; it's slotted for 11-17. The FinCEN rule is still vacated with the Fifth Circuit appeal open (No. 26-40285). The FARE Act post is re-dated to "seventeen months".
- Claims cut: Issue 07's "almost every shop I talk to" lines (an implied sample). Issue 10's "that's the whole difference", which the newsletter fact-check flagged as the causal claim MIT disclaims; MIT's own caveat is added. Issue 09's unsourced "the second rollout usually performs worse". Every em-dash is out.

**Held, not in the set:**
- **Bottleneck 01 "The 46%".** STALE. It runs on NAR's 2025 Technology Survey ("46% say it made no noticeable difference"). NAR's 2026 Technology Report (09-22) replaces it, and NAR's release doesn't publish an equivalent figure. Needs a rewrite on the 2026 numbers. The company page already ran it on 10-07.
- **Bottleneck 12 "The 43,149" and 13 "The 59%".** Their issues aren't approved (not in build.py ISSUES). Approve the issues first.
- **14 content-loop drafts** in JARVIS/wiki/raw/agents/aston/ since 10-06 (HVAC, mortgage, business-capital). They were never on the calendar and aren't in this set. The current one (areas/content/auctus/drafts/post.md, HALFTIME, 29 CFR 778) runs about 1,100 words and promises a one-pager that doesn't exist. Don't post it as is.
- **Company page:** Bottleneck 07 IS live there. It was posted 10-15 and found by JARVIS on the page admin 11-13; logged as `li-co-bottleneck-07-the-275-million`. 08-11 never went up there and have no company copy yet. The personal-profile set below is unchanged: the company post doesn't count as a personal post.

---

## 1. Thu 11-12 (today), 07:30-08:30 ET · `li-bottleneck-11-the-10936`

### POST

$10,936. That is what lenders spent to produce each mortgage they closed in the second quarter. They kept $973.

Those are MBA's Q2 2026 numbers, 334 lenders, published in August.

Read the denominator before you quote it. MBA divides total production cost by loans that closed. Every file that withdrew after your processor spent two weeks on it is in the cost and nowhere in the count. The funded loan pays for the ones that died.

Freddie Mac puts personnel at about two-thirds of production cost. That figure is from 2024, so treat it as a rough guide. What nobody publishes is how those hours split once the application is in: conditions, document chasing, status calls, the same bank statement requested twice.

MBA's own data shows the most profitable fifth of lenders spent $2,529 less per loan in 2025 than the least profitable fifth. Same product, same market.

So count it yourself. Pull your last twenty closed files. On each, count conditions after submission, documents asked for twice, and messages asking where the file stands. Time a few. Multiply by what that person costs you per hour.

If the same documents keep coming back, the request was worded wrong the first time.

If this is your desk, I do free 20-minute calls on where AI actually fits. Link in the comments.

### FIRST COMMENT (pin it)

The full issue, with every source linked: https://auctussystemsops.com/newsletter/the-10936?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-11-the-10936

Free 20-minute call: https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-11-the-10936

### LOG

```
python os/auctus/inbound/inbound.py posted li-bottleneck-11-the-10936
```

---

## 2. Sat 11-14 · `li-op-five-star-filter`

### POST

If someone sells you a review tool, ask what happens to the unhappy customers.

A common setup texts every customer a question first, how did we do, and only sends your Google link to people who answer with four or five stars. Anyone who answers lower gets a private form instead.

Google's own policy names this exact move. Businesses may not "selectively solicit positive reviews from customers", and reviews that break the policy can be removed.

On the federal side, FTC guidance on reviews tells businesses not to take steps that distort what customers actually think. Deciding who gets the link is one of those steps.

Fixing it is boring. Send everyone the same link with the same words, then answer the bad reviews in public, quickly, like a person would.

A 4.6 with real replies reads better than a 5.0 nobody believes.

If you want to know what your setup does today, I do free 20-minute calls. Link in the comments.

### FIRST COMMENT (pin it)

Google's policy (see "Prohibited & restricted content"): https://support.google.com/contributionpolicy/answer/7400114

Free 20-minute call: https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-op-five-star-filter

### LOG

```
python os/auctus/inbound/inbound.py posted li-op-five-star-filter
```

---

## 3. Tue 11-17 · `li-bottleneck-08-the-12-percent`

Gate: NAR's October Confidence Index is due about 11-19. If it's out before you post, the three numbers in line 2 change. Check nar.realtor/research-and-statistics/research-reports/realtors-confidence-index first.

### POST

NAR asks its members the same question every month: what share of your contracts settled late?

September 2026: 16%. The month before, 14%. A year ago, 14%. One file in six.

Now read the next row of the table, because almost everyone gets it wrong.

"Percent of contracts with a delayed settlement that had appraisal issues: 5%."

That's not 5% of all contracts. It's 5% of the ones that were already late. Of every hundred files that slip, appraisals explain five. NAR doesn't publish a cause for the other ninety-five.

That ninety-five isn't the market. It's the handoff. The payoff letter requested Thursday instead of Monday. The lender condition that got read and never got assigned to anyone.

Same signature every time: two people each assumed the other had it.

It isn't only real estate. Any step that sits between two roles belongs to neither of them, in a title shop, a contractor's office or a clinic front desk.

The test: pull last year's late ones and write the actual cause next to each. Not the category. The specific thing that was missing, and who was waiting on whom. Then group them. A cause that repeats isn't luck. It's a defect, and a defect has an owner and a fix.

What are your two? If you'd rather work through them out loud, I keep 20-minute slots open most weekday afternoons. Link in the comments.

### FIRST COMMENT (pin it)

The full issue, with NAR's table and sources (written on the July reading, 12%; September moved it to 16%, and the argument held): https://auctussystemsops.com/newsletter/the-12-percent?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-08-the-12-percent

Free 20-minute call: https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-08-the-12-percent

### LOG

```
python os/auctus/inbound/inbound.py posted li-bottleneck-08-the-12-percent
```

---

## 4. Thu 11-19 · `li-op-hiring-an-ai-vendor`

### POST

Weekend courses now promise anyone an AI agency by Monday. Some of their graduates will pitch you this month.

Four questions sort them out.

Does anything it builds send on its own? Emails, texts, replies to reviews. Ask who presses send, and if the answer is "the agent", ask what happens on the day it gets one wrong.

Where do the keys live?

If your logins and API keys sit in the vendor's account, you don't own the system. You rent it, and you find that out the month you try to leave.

How is a number in your weekly report checked against the source it came from? "The AI pulls it" is not an answer.

What does it cost to run each month, and who pays when it breaks? Something that was cheap to build can still be expensive to keep alive, and that part rarely makes it into the pitch deck.

A good vendor answers all four without a pause. If you've had a pitch and want a second opinion, I do free 20-minute calls most weekday afternoons. Link in the comments.

### FIRST COMMENT (pin it)

Free 20-minute call: https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-op-hiring-an-ai-vendor

### LOG

```
python os/auctus/inbound/inbound.py posted li-op-hiring-an-ai-vendor
```

---

## 5. Sat 11-21 · `li-bottleneck-10-the-5-percent`

### POST

MIT's Project NANDA studied 300 enterprise AI deployments and found 95% produced no measurable return. That number got quoted everywhere as proof AI is oversold.

Almost nobody read the other half.

The 5% that worked had a few things in common. They bought from outside rather than building internally: strategic partnerships made up 66% of the successful deployments, internal builds 33%. They pointed it at back-office friction instead of customer-facing flash, the repeating work with a deadline on it. And they measured whether a workflow actually changed, not how many licenses went out.

None of that is a technology decision.

It's process, decided before anything is bought. One caveat, and MIT states it itself: this is correlation, not proof, since firms that buy may just be better at buying, and the study covers 52 organizations and isn't peer-reviewed.

Still, it explains why "we tried AI and it didn't do much" is such a common sentence. A lot of shops didn't try AI. They bought a subscription and hoped.

If you want to know which side of that line you're on, I do free 20-minute calls. Link in the comments.

### FIRST COMMENT (pin it)

Issue 10, with the MIT report linked: https://auctussystemsops.com/newsletter/the-5-percent?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-10-the-5-percent

Free 20-minute call: https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-10-the-5-percent

### LOG

```
python os/auctus/inbound/inbound.py posted li-bottleneck-10-the-5-percent
```

---

## 6. Tue 11-24 · `li-op-write-your-day`

### POST

Try this before you buy any AI tool.

Write down last Tuesday, step by step. Not "handled admin". The actual steps. Opened the inbox. Copied the new inquiry into the spreadsheet. Looked up whether they'd called before. Sent the same three-paragraph reply you sent on Monday.

Keep going until you can see the pattern.

Put a mark next to every step where you moved information from one place to another without deciding anything. Those are the ones software can take. The steps where you made a judgment call stay with you.

Then count the marks and multiply by how often they happen in a week. That number is what you are actually shopping for. Not "AI". Hours back, on steps you can name.

If you'd rather do it out loud, bring last Tuesday to a free 20-minute call. Link in the comments.

### FIRST COMMENT (pin it)

Free 20-minute call: https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-op-write-your-day

### LOG

```
python os/auctus/inbound/inbound.py posted li-op-write-your-day
```

---

## 7. Tue 12-01 · `li-bottleneck-07-the-275-million`

### POST

The FBI's 2025 Internet Crime Report puts real estate fraud at 12,368 complaints and $275.1 million lost.

Business email compromise, the scheme that targets closings, was second in total losses across every category of internet crime: $3.04 billion over 24,768 complaints.

86% of reported BEC transactions moved by wire transfer or ACH. Both are fast, and both are mostly unrecoverable by the time anyone notices.

One case in the report: a Missouri senior closing on a home got an email from what appeared to be the title company, with wire instructions, for more than $1.3 million.

For years the advice was "look for red flags." Bad grammar. Odd phrasing. A domain that's slightly off.

Last year the IC3 logged more than 22,000 complaints referencing AI, with losses over $893 million. The grammar is clean now, and the phrasing matches the sender's real emails, because the attacker has been reading the thread.

You can't count on spotting it.

What still works is boring: a required, out-of-band, verbal confirmation of wire instructions, against a phone number you got before the transaction started. Never a number in the email.

If your answer is "we always call," ask three things. Where is that step written down? Who owns it when the person who always calls is out? What happens when instructions change on a Friday afternoon?

"We always call" is a habit. A habit is not a control.

Take your last three closings. Ask who verified the wire instructions, by calling what number, obtained from where.

If the answer varies by file, you don't have a process. You have three people being careful.

### FIRST COMMENT (pin it)

Issue 07, with the FBI IC3 report linked: https://auctussystemsops.com/newsletter/the-275-million?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-07-the-275-million

### LOG

```
python os/auctus/inbound/inbound.py posted li-bottleneck-07-the-275-million
```

---

## 8. Thu 12-03 · `li-bottleneck-09-the-71-percent`

### POST

Inman surveyed 435 real estate professionals this spring.

71% said they use their own preferred AI tools more often than the ones their brokerage provides. 10% mainly use the brokerage's. 19% split it evenly.

That's an adoption story. The next number makes it a P&L story.

Among agents relying on brokerage-provided AI tools, 17% reported significant productivity gains. Among agents using their own tools: 33%.

Roughly double, from the free thing they picked themselves, over the thing the brokerage paid for.

To be fair about what that proves: it's self-reported, and the agents who go find their own tools are probably the more motivated ones to begin with. Some of that gap is selection, not causation.

But not all of it, and every broker reading this knows which part is real.

The instinct when you see 71% is to fix the people. More training, a mandate, an adoption push.

Your agents aren't confused. They ran a comparison you didn't run, on their own time, and yours lost.

The tool they chose is faster to open, doesn't need a second login, and does the specific thing they needed at 9pm on a Sunday.

The fix isn't a stricter policy. Find the two or three tasks your people already route around you to do, and make the sanctioned path the easier one.

Ask three of your agents what AI tool they used this week and what for.

If none of the answers is the one you're paying for, you didn't have an adoption problem. You had a fit problem, and now you have an invoice.

### FIRST COMMENT (pin it)

Issue 09, with the Inman survey linked: https://auctussystemsops.com/newsletter/the-71-percent?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-09-the-71-percent

### LOG

```
python os/auctus/inbound/inbound.py posted li-bottleneck-09-the-71-percent
```

---

## 9. Sat 12-05 · `li-bottleneck-05-shadow-ai`

### POST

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

### FIRST COMMENT (pin it)

Issue 05, with MIT Project NANDA and RPR's survey linked: https://auctussystemsops.com/newsletter/shadow-ai?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-05-shadow-ai

### LOG

```
python os/auctus/inbound/inbound.py posted li-bottleneck-05-shadow-ai
```

---

## 10. Tue 12-08 · `li-bottleneck-02-the-179`

### POST

NAR's list of everything an agent may do on a home sale has 179 numbered items.

Item 120 is the accepted offer. Items 121 through 179 are 59 steps that happen after somebody already said yes. Ordering the septic inspection. Reviewing the report. Sending it to the lender. Requesting final closing figures. Changing the MLS status.

The typical Realtor closed nine sides last year, down from ten (NAR 2026 Member Profile).

Sides fall. The list doesn't. Item 133 is still "order septic system inspection, if applicable" whether you closed fifteen files or eight.

Nine sides is 531 post-contract steps. Not one of them earns a commission on its own. They protect one you already earned. So the admin share of the job rises in a slow year, right when there's the least margin to carry it.

Honest caveat: the list is what an agent may do, not what every file needs. Your file is shorter than 179. The question is how much shorter, and who's holding the difference in their head.

If this is your closing desk, I do free 20-minute calls on where AI actually fits. Link in the comments.

### FIRST COMMENT (pin it)

Free 20-minute call: https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-02-the-179

Issue 02 has NAR's full 179-item list linked, so you can count your own post-contract steps: https://auctussystemsops.com/newsletter/the-179?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-02-the-179

### LOG

```
python os/auctus/inbound/inbound.py posted li-bottleneck-02-the-179
```

---

## 11. Thu 12-10 · `li-bottleneck-06-nineteen-days`

Gate: check the Fifth Circuit appeal (No. 26-40285) the morning you post. If it has ruled, the "today you owe nothing" paragraph changes.

### POST

March 1: a federal reporting rule for residential real estate took effect.
March 19: a federal court vacated it nationwide.

Nineteen days.

FinCEN's Residential Real Estate Rule made whoever sits in the closing agent's chair report non-financed transfers of homes to LLCs and trusts, and collect the beneficial owners behind them. Names, dates of birth, addresses, citizenship, taxpayer ID numbers. No dollar threshold.

Flowers Title v. Bessent vacated it. FinCEN appealed to the Fifth Circuit on May 11, and that appeal is still open. Two other federal courts had already upheld the same rule.

Today you owe nothing and carry no liability for not filing. But the rule isn't dead. If the Fifth Circuit reverses, it comes back, and the filing window is thirty days from closing.

Thirty days is enough to file. It isn't enough to build a way to get five fields of ownership data out of a buyer's attorney who has never been asked for them.

Cash purchases were 41.7% of home sales in the first quarter of 2026. Entity buying concentrates in Jersey City, Hoboken, Bayonne, the condo stack.

Pull your last twelve months of closings. Count the non-financed transfers to an LLC or a trust.

If that number is real and this is your closing desk, I do free 20-minute calls on where AI actually fits. Link in the comments.

### FIRST COMMENT (pin it)

Free 20-minute call: https://calendly.com/kenneth-lionel73/free-20-minute-call?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-06-nineteen-days

Issue 06, with the court record, FinCEN's FAQs and ATTOM's Q1 report linked: https://auctussystemsops.com/newsletter/nineteen-days?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-06-nineteen-days

### LOG

```
python os/auctus/inbound/inbound.py posted li-bottleneck-06-nineteen-days
```

---

## 12. Sat 12-12 · `li-bottleneck-04-the-fare-act-year`

The WEEKS close promises a range back. Send it to everyone who answers.

### POST

Seventeen months ago, everyone knew what the FARE Act would do to New York rentals. Rents would spike and brokers would get squeezed out.

Signed leases were up 22% year over year that November. The strongest November since 2020.

Six months in, StreetEasy put the law's effect on rents at about $38 a month, against an average of $5,454 renters saved at signing. Take the upfront fee away and people sign faster. Almost nobody forecast that.

So the catastrophe never came. Something else did.

For about a quarter, every rental shop in the city rebuilt the same process at once, from who pays the fee to what the agent says on the first call. How fast each shop finished is the number nobody published.

Nobody gets a vote on the rule. Everybody gets a vote on how fast their process changes.

And the rules aren't done. New Jersey rewrites rent control town by town.

One question. After the last rule change that hit your business, how many weeks went by before your actual process matched it? Not the memo. The process.

DM me "WEEKS" with your number. I'm collecting them across the market, and I'll send back what the range looks like.

### FIRST COMMENT (pin it)

Issue 04, with StreetEasy's FARE Act analyses and NYC DCWP linked: https://auctussystemsops.com/newsletter/the-fare-act-year?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-04-the-fare-act-year

### LOG

```
python os/auctus/inbound/inbound.py posted li-bottleneck-04-the-fare-act-year
```

---

## 13. Tue 12-15 · `li-bottleneck-03-the-filing-clock`

### POST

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

### FIRST COMMENT (pin it)

Issue 03, with Hoboken's and New Brunswick's own rent-control pages and the county counts linked: https://auctussystemsops.com/newsletter/the-filing-clock?utm_source=linkedin-personal&utm_medium=post&utm_campaign=li-bottleneck-03-the-filing-clock

### LOG

```
python os/auctus/inbound/inbound.py posted li-bottleneck-03-the-filing-clock
```
