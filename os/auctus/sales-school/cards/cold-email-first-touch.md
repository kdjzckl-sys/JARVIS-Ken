# The first cold email that gets a reply
Topic: cold-email-first-touch · built 2026-11-21 · sources read: 6

## The answer
1. Keep the first email at or under 90 words, in 3-4 short sentences. Woodpecker's 20M-email study found 50-125 word emails got up to 50% more replies than longer ones [4].
2. Write at a 3rd-5th grade reading level: short words, short sentences, no jargon.
3. Open on one real, dated thing found about them, not a compliment. Say what was found doing the work, not just that the work was done.
4. Ask one real question and stop. Nothing that explains Auctus, promises an outcome, or pushes.
5. No link, no price, no meeting ask. The only thing a first email asks for is a reply.

## Why it matters for Auctus
18 cold emails sent, 5 bounced (13 delivered), 0 replies; the 7 Auctus emails sent 10-20 got 0 replies. Kenneth, 2026-11-21: outreach "should sound like a conversation rather than a pitch every time I email them." At Instantly's own 3.43% average reply rate [2], 13 delivered emails would be expected to produce fewer than one reply, and zero replies is the single most likely outcome even for an average email (P(0 replies) ≈ 0.64) — this tape is too small to diagnose whether these specific emails have a problem. The case for the five rules above comes from the evidence below, not from this 0-of-18 count. Every first email that goes out from here forward still gets checked against the five rules above before it leaves the drafts folder.

## What the evidence says
- Cold emails at or under 100 words, in 3-4 sentences, pull the highest reply rates; pitching inside the body cuts replies by as much as 57% (Gong Labs, data, 28M+ cold emails analyzed, published 2025-07-24, updated 2026-05-27) [1].
- The average rep needs 344 cold emails to land one meeting, and top performers get 4.2x more replies than average reps (Gong Labs, data, 28M+ emails, 2025-07-24/2026-05-27) [1].
- Across 231,818 cold emails sent to operations roles, the average reply rate was 3.4%; the emails graded A (Lavender's own grading) pulled 5.4%, a 58% lift over the average (Lavender / Will Allred, data, n=231,818, 2026-03-30) [3].
- The same piece's guidance for a first email to an individual contributor is "Keep it short. Really short," with its own example IC email running 47 words; its executive guidance says, verbatim, "Don't write more than 100 words." (Lavender, data, 2026-03-30) [3].
- Lavender's separate analysis of 28.3 million sales emails found messages written at a 3rd-5th grade reading level earned 67% more replies than those written at higher reading levels. The same analysis found more than 70% of sales emails are written at a 10th-grade reading level or above (as reported by Autobound, data, n=28.3M, article published 2025-06-11, updated 2026-02-06) [4].
- Woodpecker's analysis of 20 million cold emails found messages of 50-125 words generated up to 50% higher reply rates than longer ones (as reported by Autobound, data, n=20M, 2025-06-11/2026-02-06) [4].
- Instantly's 2026 benchmark, drawn from cold-email activity sent January 1 - December 18, 2025, puts the platform average reply rate at 3.43% and reports that the first email in a sequence draws 58% of every reply a sequence ever gets (Instantly, data, 2025-01-01 to 2025-12-18) [2].
- Josh Braun, who sells sales training built on exactly this move, frames the whole first touch as a question rather than a pitch: "Sort me, don't sell me." He argues a useful question "shines a light on a problem" the reader reaches their own conclusion about, rather than being told one (Josh Braun, practitioner, joshbraun.com, read 2026-11-21) [5].
- Across several B2C, local hospitality, and B2B service firms, the operator who logged 250+ real replies found that pure praise with no attached consequence almost always drew "Not Interested" — praise worked only when it led into a specific problem, not when it stood on its own (Colin Dorenbusch, practitioner, n=250+ logged replies across multiple senders, published 2025-12-17, IndieHackers) [6].
- The same log found "I found you" phrasing reads worse than stating what was actually searched for or tried: "the only way to build trust in seconds is to prove that you've personally experienced their customers' pain points" (Dorenbusch, practitioner, 2025-12-17) [6].

## Talk tracks
Each example is a full first-touch email, under 90 words, one real signal, one question, no link, no price, no meeting ask (OFFER.md; `os/auctus/outreach/sequence.json` `_rules`). The same text is held in `cards/cold-email-first-touch.emails.json`.

**When a firm just opened a new location or office.** Subject: noticed the new office.
Hi {first_name}, saw {company} opened a second location this fall. When a firm adds a location, the backlog usually grows before the systems catch up. Is that happening on your end too, or have you already got a way to keep client intake moving across both offices?
Kenneth

**When a firm just made an operations or leadership hire.** Subject: question on {company}'s new hire.
Hi {first_name}, noticed {company} brought on a new operations lead recently. Usually that means someone's finally untangling how work gets handed off internally. Is that part of what they're taking on, or is the backlog still sitting with the team that's been doing it by hand?
Kenneth

**When there's no hire or location signal, but a pattern worth asking about in reviews.** Subject: a pattern in your reviews.
Hi {first_name}, read through a chunk of {company}'s recent reviews. A few mention waiting on a callback or a follow up that took longer than expected. Is that something you've noticed too, or does it read differently from your side?
Kenneth

The move in all three: name the one true thing, ask about it like it's actually unclear, stop. Never explain what Auctus does in a first email. That is a second-email job at the earliest, and only if they ask.

## Traps
- Sending with no real, dated signal at all. 181 no-signal drafts were already retired for this reason: Dorenbusch's log found generic compliments with no attached detail draw "Not Interested" almost every time, and Woodpecker's data (as reported by Autobound) found specifically personalized cold emails get up to 142% more replies than generic ones [4][6].
- Opening on a compliment with no attached problem. Dorenbusch's log shows that pattern converting to "Not Interested" almost every time; praise alone gives the reader nothing to answer.
- Writing it the way most sales email gets written: over 70% of sales email sits at a 10th-grade reading level or above, which is the group that gets fewer replies, not more.
- A body over 100 words, or more than 4-5 sentences. Gong, Lavender, and Woodpecker's data on length all point the same direction: shorter beats longer on a first touch.
- Any line that tips into pitch: a link, a price, "we help," a meeting ask, or a claim about results Auctus doesn't have (OFFER.md). An email that does this reads as outreach, which is the thing that got 0 replies on 18 sends.
- Saying "I found you" or "I came across your company." Say what was actually searched for, read, or tried: the specific thing, not the fact that research happened.

## Drill for maverick
1. Prospect's line (in reply): "Who is this?" Scores: names who Kenneth is and what he does in one line, references the specific thing from the first email, no pivot to a pitch.
2. Prospect's line: no reply after the first email, three days pass. Scores: the follow-up references the original signal again rather than restating a generic nudge, and still asks a question instead of asking for a call.
3. Prospect's line: "We don't have time to deal with this right now." Scores: accepts the no, doesn't argue the point, leaves one door open without pushing for a date.
4. Prospect's line: "How did you find that out about us?" Scores: answers plainly and specifically (what was read or tried), doesn't claim a relationship or referral that didn't happen.
5. Prospect's line: a short, flat reply like "ok" or "noted" with nothing else. Scores: treats it as a real opening, asks one more specific question rather than pushing straight to a call ask.

## Measure it
Log every first-touch send and its outcome (sent, bounced, replied) in `desk.py log` or `log.csv`, tagged with word count and whether a dated signal was present. The number that says this card worked: first-touch reply rate moving off the current 0-of-18 toward Instantly's own platform average of 3.43% [2], with every logged send landing inside the 40-90 word band and carrying a named signal.

## Sources
1. Gong Labs, "Does cold email even work any more? Here's what the data says," https://www.gong.io/resources/labs/does-cold-email-even-work-any-more-heres-what-the-data-says/. Kind: data. Read: webfetch, 2026-11-21.
2. Instantly, "Cold Email Benchmark Report 2026," https://instantly.ai/cold-email-benchmark-report-2026. Kind: data. Read: webfetch, 2026-11-21.
3. Lavender (Will Allred), "Benchmark Learnings: Emailing Operations," https://www.lavender.ai/blog/benchmark-learnings-emailing-operations. Kind: data. Read: webfetch, 2026-11-21.
4. Autobound, "How Writing Style Impacts Sales Email Performance: What 85 Million Cold Emails Reveal," https://www.autobound.ai/blog/how-writing-style-impacts-sales-email-performance. Kind: data. Read: webfetch, 2026-11-21.
5. Josh Braun, joshbraun.com. Kind: practitioner. Read: webfetch, 2026-11-21.
6. Colin Dorenbusch, "250+ replies later: What I learned in cold email outbound," https://www.indiehackers.com/post/250-replies-later-what-i-learned-in-cold-email-outbound-3f8ce62a15. Kind: practitioner. Read: fetch.py (http), 2026-11-21.
