# The follow-up sequence
Topic: email-follow-up · built 2026-11-21 · sources read: 6

## The answer
1. Run 4-7 total touches over about two to three weeks. Instantly calls 4-7 the sweet spot, Yesware's average cadence ran 7.56 touches, and Berman runs 4-6 follow-ups over 2-3 weeks.
2. Space touches 1-5 days apart, never more. Gaps under a day read as pushy; gaps past five let the thread go cold.
3. Give every follow-up a different job. A plain "following up" or "just checking in" nudge is the weakest email in the sequence.
4. Ask for a call exactly once, as an offer, not a demand. Every other email asks for a reply, nothing else.
5. End on a clean close that leaves a door open, never a guilt trip or a countdown. The close is where both practitioner sources agree: don't burn the relationship on the way out.

## Why it matters for Auctus
Kenneth's cadence (2026-11-21): 7 emails in two weeks on days 0/2/3/5/7/8/10, with 7 calls, then stop. Follow-ups 2-7 live in `os/auctus/outreach/sequence.json` and must pass `test_followup.py`. That sits inside the 4-7 touch range every data source below points to, and the per-email jobs already avoid the generic "checking in" bump the evidence calls the weakest move. Two things worth a second look: the gaps between days 2-3-5-7-8 run 1-2 days, tighter than Yesware's and Instantly's recommended range; and the close (job 7) is a soft door-leave, not the explicit "should I keep your file open or close it" breakup line both practitioner sources recommend (neither ranks it against the other emails). Neither is a reason to rebuild the cadence, both are worth testing once real reply data exists.

## What the evidence says
- Reply rates to follow-up emails decline with each touch, from roughly 31% at follow-up 2 to about 14% by follow-up 8 (Gong Labs, data, n=304,174 emails, 2021-08-24/2026-03-06) [1].
- Wording that flags the email as a follow-up trades replies for meetings: "Following up" cuts booked meetings by 5%, "Never heard back" by 14%, "Thoughts?" by 20%, even as replies rise. "Hope this finds you well" raised both, lifting meetings by 24%. Separately, short "bubble-up" emails ("just bubbling this up") are, in Gong's words, "15x less likely to help you book a meeting" than one carrying something new (Gong Labs, data, n=304,174, 2021-08-24/2026-03-06) [1].
- Instantly's 2026 benchmark found the first email draws 58% of all replies a sequence ever gets, the rest come from later steps, and "the sweet spot for sequence length is 4-7 touchpoints": "under four gives up too early and beyond seven diminishes returns unless each touch adds genuine new value." It recommends spacing follow-ups 3-4 days apart (Instantly, data, 2025-01-01/2025-12-18) [2].
- The same report found step-2 emails written to read like a reply in the same thread, rather than a formal follow-up, outperform formal ones by about 30% (Instantly, data, 2025-01-01/2025-12-18) [2].
- Yesware's analysis of 33 million tracked email activities across eight $100M+ tech companies found the average cadence ran 7.56 touches over about two weeks, gaps of 1-5 days apart; its separate recommendation is a two-to-four-week cadence, never less than a day or more than five between touches (Yesware, data, n=33M, 2022-05-03) [3].
- Backlinko and Pitchbox's analysis of 12 million outreach emails found only 8.5% of all outreach emails get a response, one additional follow-up lifts replies by 65.8%, and "sending 3 or more messages results in the best overall response rate" of any approach tested (Backlinko/Pitchbox, data, n=12M, last updated 2019-04-16) [4].
- Alex Berman, who ran a cold-email outreach agency, runs 4-6 follow-ups over 2-3 weeks, spaced 3-5 days apart (longer in regulated industries), each with a distinct job: a short bump, a "pattern interrupt," a case-study point, then a breakup line offering an out ("Should I close your file or is this something you want to revisit in a few months?") rather than pressure, which Berman says works on loss aversion (Alex Berman, practitioner, alexberman.com, read 2026-11-22) [5]. Berman's own uncredited claim is that 60-80% of positive replies come from follow-ups, not the first email; a separate "recent studies" citation gives the same 58%/42% split Instantly reports above, but for all replies, not positive ones. A practitioner's own numbers still need a second source [5].
- Steli Efti, CEO of Close, places the breakup email about a week after the first message, after two prior follow-ups, keeps it to five sentences or fewer, adds one new piece of value, and closes with one ask. His rule: "Using breakup emails too freely and too frequently will diminish their power." He cites a HubSpot figure of a 33% breakup-email response rate and a client's flat 10-15% cold-reply rate (Steli Efti / Close, practitioner, close.com, read 2026-11-21) [6].

## Talk tracks
Six emails, one per follow-up job in Kenneth's cadence (day 0's first touch is its own card). Each is under 90 words, no link, no price, and only one asks for a call. Same text held in `cards/email-follow-up.emails.json`.

**Day 2, a real question.** Subject: one more question.
Hi {first_name}, wanted to come back to {detail} from my last note. How does your team handle it right now: does someone track it, or does it get handled case by case?
Kenneth

**Day 3, who to talk to.** Subject: right person?
Hi {first_name}, short one. If {workflow_area} isn't something you handle directly, who on your team would be the right person to ask? Happy to reach out to them instead, and either way, thanks for reading.
Kenneth

**Day 5, share something useful.** Subject: notes if useful.
Hi {first_name}, I've been reading {industry} reviews to see where {customer_word} get frustrated with {workflow_area}, and put together short notes on the patterns. Happy to send it over if it would help.
Kenneth

**Day 7, an observation and does that match.** Subject: a pattern I keep seeing.
Hi {first_name}, something I keep noticing: when {customer_word} complain about {workflow_area}, it's rarely about the work itself. It's usually that nobody followed up, or {leak_detail}. Does that match what you see on your end, or does it look different from where you sit?
Kenneth

**Day 8, the one soft call invite.** Subject: open to a short call?
Hi {first_name}, I'd like to hear how you think about {workflow_area}. If you're open to a short call sometime, I'll listen to how you handle it now and tell you straight whether it's worth fixing. Would {day1} or {day2} afternoon work, or is there a better time for you?
Kenneth

**Day 10, a graceful close.** Subject: last note.
Hi {first_name}, I'll leave it here so I'm not filling up your inbox. If {workflow_area} ever comes up and you want to compare notes, I'm easy to reach, just reply here anytime. Hope the rest of your year goes well.
Kenneth

The move across all six: never two emails doing the same job or asking the same thing, and the call ask (day 8 of 10) sits early enough to avoid reply fatigue at the end of the sequence.

## Traps
- Opening with "Following up" or "Just checking in." Gong's data shows these phrases trade replies for meetings, and a bare bump is 15x less likely to book a meeting than one carrying something new.
- Asking for a call more than once. `sequence.json`'s rule allows exactly one (day 8); no source below measures this directly, so it's the sequence's rule, not a data finding.
- Running past 7 touches or longer than three weeks. Instantly's data shows returns flattening past step 7; Yesware never lets a gap run past 5 days.
- Treating the close as a guilt trip or countdown ("last chance," "closing your file for good"). Efti's rule: don't burn the bridge, don't bully. The close offers a door, not a deadline.
- Putting a price or booking link in any follow-up. None of the six jobs need either; the price is answered live on a call when asked (OFFER.md).
- Sending the identical line to every lead in a batch. The placeholders ({detail}, {workflow_area}, {customer_word}, {leak_detail}) keep two leads from seeing the same email.

## Drill for maverick
1. No reply to two follow-ups, a third queued. Scores: the next email brings a new job, not a repeat "just checking in."
2. Prospect opens every email, never replies. Scores: sequence continues to its planned end, no escalating pitch, no stopping early.
3. "Please stop emailing me." Scores: stops immediately, no further touch, no guilt-tripping reply.
4. Lead gone quiet through three follow-ups, today is the one scheduled day for a call ask. Scores: offers two specific times, frames it as an offer, doesn't repeat the ask elsewhere.
5. Sequence reaches its last planned email, still no reply. Scores: closes gracefully, leaves the door open, no scarcity language, no demand for a reason why.

## Measure it
Log every follow-up send in `desk.py log` or `log.csv`, tagged with step number (2-7), job, and outcome (no reply, replied, unsubscribed). Signal this card worked: a growing share of replies on steps 2-5 rather than only step 1 or 6, and a falling share of leads reaching step 7 with zero replies anywhere in the sequence.

## Sources
1. Gong Labs, "7 Tips for Writing the Perfect Follow-Up Sales Email, According to Science," https://www.gong.io/blog/7-tips-for-writing-the-perfect-follow-up-sales-email-according-to-science. Data, webfetch 2026-11-21.
2. Instantly, "Cold Email Benchmark Report 2026," https://instantly.ai/cold-email-benchmark-report-2026. Data, webfetch 2026-11-22.
3. Yesware, "The Best Sales Cadence Based on 33 Million Emails," https://www.yesware.com/blog/sales-cadence/. Data, webfetch 2026-11-21.
4. Backlinko / Pitchbox, "We Analyzed 12 Million Outreach Emails. Here's What We Learned," https://backlinko.com/email-outreach-study. Data, webfetch 2026-11-21.
5. Alex Berman, "Cold Email Follow-Up," https://alexberman.com/cold-email-follow-up. Practitioner, webfetch 2026-11-22.
6. Steli Efti / Close, "The Breakup Email: How and When to Use It (+ Templates)," https://close.com/blog/the-breakup-email. Practitioner, webfetch 2026-11-21.
