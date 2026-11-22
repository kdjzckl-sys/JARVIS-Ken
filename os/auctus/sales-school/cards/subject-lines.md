# Subject lines that get opened and don't look like marketing
Topic: subject-lines · built 2026-11-21 · sources read: 6

## The answer
1. Keep the subject to 2-4 words. Belkins' 5.5M-email study found that band pulled the highest open rate it tested, 46%, falling at both ends (38% at one word, 34% at ten) [3].
2. State the one true thing plainly. A real, honest question can work too, but treat it as a test, not a settled rule: Gong advises against putting a question in the subject line at all, while Belkins found question-format subjects at 46% open (the same page also cites 44% for questions elsewhere, and the two don't reconcile) [1][3]. Never dress a pitch up as a rhetorical question. Gong found buzzwords and numbers in a subject line cut opens by up to 17.9% [1].
3. Write it lowercase or plain sentence case, no colon, never Title Case. This is house style plus a hard gate, not an evidence finding: a person typing a note doesn't format the subject like a headline, and `bin/outbound/human_voice.py` blocks a colon (line 153) and Title Case (line 156) outright. The capitalization evidence itself is mixed, see below.
4. Name the specific real thing, a hire, a location, a pattern in their reviews, not a bare {company} merge. A subject with exactly one generic variable pulled a 6.6% lower reply rate than the 3.02% study average in Reply.io's own data [2].
5. Never use "Re:" or "Fwd:" on a cold send, and never manufacture urgency. GigRadar calls a fake "Re:" a trust and deliverability problem on its own; LeadHaste calls Re:/Fwd: and manufactured urgency a pattern that reads as an agency pitch and backfires. OFFER.md already bars pretending a conversation that didn't happen [5][6].

## Why it matters for Auctus
No subject-line test has ever been run on Auctus email; open data doesn't exist yet. Auctus sends plain text with no tracking pixel, so opens stay unmeasurable even once sending resumes, the number that will actually move is reply rate. Every subject line already written for the cold-email-first-touch card happens to be 3-4 words, lowercase, and signal-led, and already clears the human_voice.py gate (7 words max, no colon, no Title Case). The five rules above don't change what's being sent, they tie what's already being done to evidence and give the next subject-line change something to measure against instead of a guess.

## What the evidence says
- Reply.io's own platform data, drawn from 712,000 first-step emails with unique subject lines (baseline 31.69% open, 3.02% reply): subject lines of 1-4 words got the highest open rate, 3-word lines ran 3% above average, reply rate declines once a subject passes 5 words, and open rate stays flat from 5 words through 11+ words; 8+ words most likely lowers both (Reply.io / Vlad Oleksiienko, data, n=712,000, published 2022-05-26, read 2026-11-21) [2].
- Belkins analyzed 5.5 million B2B cold emails sent to its own clients across 2024: subject lines of 2-4 words hit a 46% open rate, the highest length tested, against 38% at one word and 34% at ten words; the same study found personalized subject lines opened at 46% versus 35% generic, and nearly doubled reply rate, 7% versus 3% (Belkins, data, n=5.5M, published 2025-08-06, read 2026-11-21) [3].
- The same Belkins study found question-format subject lines also hit 46% open, the highest format it tested (the page separately cites 44% for questions elsewhere, and the two figures don't reconcile), while subject lines carrying a number performed slightly worse than those without one, 27% versus 28%. Its capitalization test ran close (ALL CAPS 30%, Title case or lowercase 29%, random mixed case 28%, sentence case alone lowest at 25%) (Belkins, data, 2025-08-06) [3]. Reply.io's own capitalization test, by contrast, found a real gap: an all-lowercase subject got 3.46% fewer opens and an 11% lower reply rate than its mostly-capitalized variant (+2.46% opens, +10.93% replies), and Reply.io recommends capitalizing all or most words — the opposite of this card's house style (Reply.io, data, n=712,000, published 2022-05-26) [2]. The two studies conflict; this card's lowercase rule rests on house style and the send gate, not on settled evidence.
- Gong Labs' review of 28M+ cold emails found buzzwords and numbers in a subject line cut open rates by up to 17.9%, and advises avoiding numbers and questions in the subject line (its own flagged example: "What if you could 10x your pipeline?"). The same piece flags, as a surprising finding, that social proof helps in the body but hurts in the subject line (Gong Labs / Jason Bay, data, n=28M+, published 2025-07-24, updated 2026-05-27, read 2026-11-21) [1].
- Reply.io's test of merge-variable count found a subject with exactly one variable (its own example, "sales development process at {{Company}}") pulled a reply rate 6.6% lower than the 3.02% study average, while two or three variables lifted open rates 4.04% and 12.15% over average, respectively. Reply.io gives no reply rate for zero variables; it reports only that 0 and 1 variables had almost the same open rates (Reply.io, data, n=712,000, published 2022-05-26) [2].
- Instantly's vertical benchmark report puts subject lines of 6-10 words at more than double the open rate of 21-25-word lines, and cites a third-party figure of 46% open for personalized lines versus 35% generic (a 31% relative lift). The same piece, citing HubSpot's benchmark analysis, says Apple Mail Privacy Protection inflated measured open rates industry-wide by about 18 percentage points after MPP rolled out; Instantly gives no years and no sample for that figure, so every open-rate figure in this card, including the ones above, is directional, not exact (Instantly, data, published 2026-03-23, read 2026-11-21) [4].
- LeadHaste's Dimitar Petkov, co-founder of a B2B outbound agency, calls "Quick question" "the most burned line in cold email history" and recommends naming something specific and real instead, a hiring post, a verified problem, a trigger event, with his own examples mostly short (about 2-7 words) and in conversational case, not a fixed lowercase rule (e.g. "noticed {Company} is hiring a PPC lead," "{Competitor} outranks you for \"{keyword}\"") (LeadHaste, practitioner, published 2026-06-12, updated 2026-09-21, read 2026-11-21) [5].
- GigRadar's Vadym Ovcharenko, whose company sells outbound tools and done-for-you work to small agencies, frames the whole approach as "internal camouflage," the principle of making a subject line look like something a colleague would send. His own testing floor is 100-200 sends per variant with a 72-hour wait before calling a winner, judged on reply rate, not opens (GigRadar, practitioner, published 2026-01-05, read 2026-11-21) [6].

## Talk tracks
Each is a full first-touch or early-follow-up email, under 90 words, built around one real signal and one honest question, no link, no price, no meeting ask (OFFER.md; `os/auctus/outreach/sequence.json` `_rules`). The same text is held in `cards/subject-lines.emails.json`.

**A firm just opened a second location.** Subject: second location this fall.
Hi {first_name}, saw {company} opened a second location this fall. Growth like that usually outruns the back office before the systems catch up. Is intake across both still mostly manual, or has that already been sorted?
Kenneth

**No hire or location signal, but a real pattern in their public reviews.** Subject: something in your reviews.
Hi {first_name}, read through a chunk of {company}'s recent reviews. A few mention {review_pattern}. Is that something you've noticed too, or does it read differently from where you sit?
Kenneth

**A first email got no reply after a few days.** Subject: still curious about the hire.
Hi {first_name}, still curious how {company} is handling the handoff since the new ops hire. No worries if it's already sorted. Is that part of what they took on, or still sitting with the same team?
Kenneth

**A firm just made an acquisition.** Subject: the acquisition news.
Hi {first_name}, saw {company} picked up {other_company} last month. Deals like that usually mean two different ways of doing things for a while. Has that side settled yet, or is it still being worked out?
Kenneth

The move in all four: the subject names the one real thing, the body asks about it like it's actually unclear, and nothing explains or pitches Auctus. A subject line's only job is to get the one honest sentence under it read.

## Traps
- Title Case or a colon in the subject ("New Office: A Quick Question"). Reads like a template and fails the send gate outright.
- A rhetorical, pitchy question standing in for a real one ("What if you could stop losing callbacks?"). Gong flags this exact shape as a sign a subject is selling, not asking [1].
- A bare {company} or {first_name} merge with no real detail behind it. Reply.io's own numbers show one generic variable pulls a reply rate 6.6% below the study average [2].
- "Re:" or "Fwd:" on a first send, or any phrasing that implies a conversation that hasn't happened. Barred by OFFER.md; GigRadar calls a fake "Re:" a trust and deliverability problem, LeadHaste calls the pattern agency-pitch-coded and says it backfires [5][6].
- Recycling the same subject louder on a follow-up (exclamation points, "important," "last chance") instead of naming a different true thing, or just stopping.
- Treating the subject line as the fix for zero replies. Every figure above describes an open or reply rate measured elsewhere; Auctus has sent 18 cold emails total and never once tested a subject line against another, so none of this is evidence about Auctus's own mail yet, it's the hypothesis worth testing next.

## Drill for maverick
1. Prospect's line (right after opening): "who's this?" Scores: names who Kenneth is in one line, ties the answer back to the exact thing the subject named, doesn't pivot into a pitch.
2. Prospect's line, after a subject that leaned too clever: "lol no." Scores: the next message drops the clever angle entirely and goes back to something plainly true and specific, not a louder version of the same trick.
3. Prospect's line: no reply at all after two emails with two different signal-led subjects. Scores: the third touch names a different real, specific detail rather than recycling the same subject with urgency words added, or it stops.
4. Prospect's line: "is this a mass email?" Scores: answers straight that it's one person writing one note, points to the specific detail that's only true of their firm, doesn't claim personalization that wasn't done.
5. Prospect's line: "this looked like spam at first." Scores: takes it at face value, doesn't argue the point, and the next subject gets more specific rather than compensating with urgency or caps.

## Measure it
Log every send's subject line text, word count, case style, and the signal it names in `desk.py log` or `log.csv`, tagged against outcome (sent, bounced, replied). Auctus sends plain text with no open-tracking pixel, so the number that counts is reply rate, not opens. The number that says this card worked: the first logged, actually-compared subject-line test against the current baseline of zero, 18 cold emails sent and not one subject line ever tested against another.

## Sources
1. Gong Labs (Jason Bay), "Does cold email even work any more? Here's what the data says," https://www.gong.io/resources/labs/does-cold-email-even-work-any-more-heres-what-the-data-says/. Kind: data. Read: webfetch, 2026-11-21.
2. Reply.io (Vlad Oleksiienko), "[Reply Research] How to Write Better Subject Lines, According to Data," https://reply.io/reply-research-subject-lines/. Kind: data. Read: fetch.py (http), 2026-11-21.
3. Belkins, "How different B2B cold email subject lines perform: Belkins' 2025 study," https://belkins.io/blog/b2b-cold-email-subject-line-statistics. Kind: data. Read: webfetch, 2026-11-21.
4. Instantly, "Subject line performance by industry: Benchmarks & winning formulas for 8+ verticals," https://instantly.ai/blog/subject-line-performance-by-industry-benchmarks-winning-formulas-for-8-verticals/. Kind: data. Read: webfetch, 2026-11-21.
5. LeadHaste (Dimitar Petkov), "Cold Email Subject Lines for Marketing Agencies," https://leadhaste.com/blog/cold-email-subject-lines-for-marketing-agencies. Kind: practitioner. Read: webfetch, 2026-11-21.
6. GigRadar (Vadym Ovcharenko), "Cold Email Subject Line," https://gigradar.io/blog/cold-email-subject-line. Kind: practitioner. Read: webfetch, 2026-11-21.
