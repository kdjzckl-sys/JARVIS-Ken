# What makes an email read as a sales email
Topic: not-salesy-voice · built 2026-11-21 · sources read: 6

## The answer
1. Pass the swap test: if a "personalized" line could go to any other company with just the name changed, cut it or replace it with one fact only this company has.
2. Keep the structural tells the data actually measures off the page: no em dash, no markdown, no "three things" list, no "not just X but Y."
3. Let "you" and "your" outnumber "I" and "we" by a wide margin, and vary sentence length on purpose instead of writing four sentences the same size.
4. One honest hedge ("might be off here, but...") beats a confident claim or a compliment, and a real question beats a pitch line every time.
5. Cut anything that reads as a pitch instead of a question: no flattery with no attached detail, no stock opener, no claim Auctus can't back (OFFER.md).

## Why it matters for Auctus
Every Auctus draft already has to clear `bin/outbound/human_voice.py` and the slop score before it leaves the drafts folder, and Kenneth asked twice on 2026-11-21 for emails that sound like a person, the day 61 first emails got rewritten to drop links and pitch clauses. The two gates already check a good chunk of what the data below flags: em dashes, markdown, the stock-opener and "not just X but Y" phrasing, and the stock AI vocabulary list. They do not check two things the data says matter just as much on a short cold email: the ratio of "you" to "I"/"we," and whether every sentence in an 80-word email comes out close to the same length (the check runs at any length, but on a short email its points are spread over a 150-word floor, so an 80-word email with flat sentence lengths barely moves the score). Until that gap is closed in the tool, this card is the check for both.

## What the evidence says
- Markdown formatting shows up about 12x more often in AI-written text than human writing (90 vs. 8 instances per 10,000 words), and plain bullet lists about 9x more often (28 vs. 3 per 10,000 words) (Pangram, data, measured across millions of human and AI documents, 2026) [3].
- Em dashes are the single most-measured tell: about 10x more per 10,000 words in AI text overall (17 vs. 2), and as high as 45 per 10,000 words (9x human) in OpenAI-model output specifically. The same page notes Gemini 3 Pro actually writes fewer em dashes than humans do (Pangram, data, 2026) [3].
- The "rule of three" (three benefits, three reasons, three examples) appears about 4x as often in AI text as in human writing (19 vs. 5 per 10,000 words), and the "not just X but Y" contrast construction about 3x as often (3 vs. 1 per 10,000 words) (Pangram, data, 2026) [3].
- Across 231,818 cold emails graded A to F, A-grade (well-personalized) emails pulled a 4.3% reply rate against a 3.4% baseline (a 27% lift); the lift reached 79% for finance contacts, and A-grade operations emails reached a 5.4% reply rate (a 58% lift) (as reported by Something Inc, data, n=231,818, Lavender benchmark current as of 2026-02-04) [1].
- Something Inc's deletion test checks whether a "personalized" line is real: delete it, and if the rest of the email still reads fine unchanged, it was decoration, not personalization (Something Inc, practitioner, 2026-08-18) [1]. Both write-ups also apply a swap test: the same line should fail if it could be sent to a different company with no edits (Something Inc, practitioner, 2026-08-18; Modern Inbound, practitioner, 2026) [1][5].
- One or two em dashes in an email reads as normal. Five or six, especially stacked in consecutive sentences, is a stylistic fingerprint most large language models default to, the same tell Pangram measures, given as a usable threshold (Modern Inbound, practitioner, 2026) [5].
- Sentence rhythm is a tell on its own: if more than half the sentences in a draft land within two words of the same length, the fix is to rewrite until they don't. Uniform sentence length is what assembled text looks like (Modern Inbound, practitioner, 2026) [5].
- An r/sales practitioner's analysis of 64,562 cold emails tied to CRM outcomes over two years, as relayed by Prospeo, found top-performing emails used "you" about ten times for every "I," and recommends five sentences and 70 words or fewer for first-touch emails (practitioner, n=64,562 emails, 2026, as relayed by Prospeo) [4].
- A deliberate hedge reads as more human than a confident claim or a compliment: "I could be wrong, but are you starting to think about ramp?" is offered as the more human-sounding version, against an opener like "As you know, digital buyers are becoming..." which is flagged as the kind of line that "runs right up against your mental spam filter." The same source calls asking straight for a calendar slot "aggressively assumptive," and suggests "Worth a chat?" instead (Lavender / Will Allred, practitioner, 2023, page still live) [2].
- Josh Braun's stance is that a cold message earns the right to be answered by asking a real question instead of asserting a claim: "Sort me, don't sell me." A useful question "shines a light on a problem" the reader reaches their own conclusion about, rather than being told one (Josh Braun, practitioner, joshbraun.com, read 2026-11-21) [6].

## Talk tracks
Each is a full first-touch email, under 90 words, no link, no price, no meeting ask (OFFER.md; `os/auctus/outreach/sequence.json` `_rules`). The same text is held in `cards/not-salesy-voice.emails.json`.

**A first email where {observed_detail} is a fact Kenneth checks on {company}'s own site before sending — never filled in as a guess.** Subject: a question on your intake
Hi {first_name}, {observed_detail}. When a lead comes in after hours, who sees it first, and how long does that usually take? No rush, just curious how you've got it set up.
Kenneth

**A first email built on a real hedge instead of a confident claim.** Subject: might be off here
Hi {first_name}, might be off here, but reading through {company}'s site, it looks like most new inquiries come in through one form rather than a phone line. Is that still how most people reach you, or has that shifted? Not fishing, just asking.
Kenneth

**A first email after cutting a triad and tightening the "you" to "I" ratio.** Subject: one question about weekends
Hi {first_name}, when a customer reaches out on a Saturday, what happens to that message until Monday? Does someone check it over the weekend, or does it sit until the office opens? Curious how you've thought about it.
Kenneth

On the phone, the same rule shows up differently: when the instinct is to list three reasons this is worth their time, cut it to one and ask instead of telling.

## Traps
- Any em dash used as a pause. Pangram measures AI text at up to 10x the human rate, and Modern Inbound treats five or six in one email, especially stacked in consecutive sentences, as an LLM fingerprint. The fix is commas and periods, the way a person actually types in Gmail.
- A triad: three benefits, three reasons, three questions in a row. The data puts this at roughly 4x the human rate, and it reads as a list even in plain prose.
- A compliment with no attached, checkable detail ("I noticed your impressive work at {company}"). That line fails the swap test and the deletion test both, and Modern Inbound's own write-up uses this exact phrasing as its example of the giveaway [5].
- Four or five sentences that all run the same length. Nobody writes that way typing fast. The fix is to vary it on purpose, including a short fragment.
- A confident, unhedged claim about the reader's business instead of a real question. "As you know, digital buyers are becoming..." is the example flagged as hitting the reader's "mental spam filter."
- Asking for a calendar slot, a link, or stating a price in the first email. That's a second-email-or-later job at the earliest (OFFER.md; `sequence.json` `_rules`), and it's also just a worse first email on the evidence above.
- Letting "I" and "we" outnumber "you" and "your." The practitioner data above puts the best-performing ratio around 10 "you" to 1 "I," a different proportion than most drafts land on without checking.

## Drill for maverick
1. Prospect's line (a drafted email reads): "We help companies like yours get back to customers faster, spend less time on busywork, and grow." Scores: cuts the triad and the "companies like yours" line, replaces it with one specific, checkable detail about the recipient.
2. Prospect's line: a draft has five em dashes across four sentences. Scores: rewrites every one as a comma or a period, and reads it back to confirm it sounds like typing, not formatting.
3. Prospect's line: a draft opens "I noticed your impressive growth at {company}." Scores: either deletes the line and checks the email still makes sense without it, or replaces it with a fact a competitor's inbox couldn't also receive.
4. Prospect's line: a draft makes a flat, unhedged claim about a problem the recipient has, in four sentences of nearly identical length. Scores: turns the claim into an honest question or a hedge ("might be off here, but...") and varies at least one sentence's length.
5. Prospect's line: a finished draft counts out roughly even on "you" versus "I"/"we." Scores: rewrites so "you"/"your" clearly outnumbers "I"/"we," without adding a compliment to pad the count.

## Measure it
Log every first-touch send in `desk.py log` or `log.csv`, tagged with word count, em-dash count, whether a triad or markdown fired, and the "you" to "I"/"we" count. The number that says this card worked: first-touch reply rate moving toward Lavender's own measured A-grade rate of 4.3% [1], with zero `human_voice.py` or slop-score denials on the first pass and no draft landing at even or worse on the "you" to "I"/"we" ratio.

## Sources
1. Something Inc, "Why Your Cold Emails Sound Like AI (According to Lavender's Data)," https://somethinginc.com/blog/cold-email-sounds-like-ai-lavender-data/. Kind: data. Read: webfetch, 2026-11-21.
2. Lavender (Will Allred), "Cold Email Tone Tips," https://www.lavender.ai/blog/cold-email-tone-tips. Kind: practitioner. Read: webfetch, 2026-11-21.
3. Pangram, "9 Signs of AI Writing, Backed by Data," https://www.pangram.com/signs-of-ai-writing. Kind: data. Read: webfetch, 2026-11-21.
4. Prospeo, "Sales Email Tone: What 64,000+ Emails Reveal," https://prospeo.io/s/sales-email-tone. Kind: practitioner. Read: webfetch, 2026-11-21.
5. Modern Inbound (Rishabh Ambasta), "How to Write a Cold Email That Doesn't Sound Like AI (2026)," https://moderninbound.com/blog/how-to-write-a-cold-email-that-doesnt-sound-like-ai-2026. Kind: practitioner. Read: webfetch, 2026-11-21.
6. Josh Braun, joshbraun.com. Kind: practitioner. Read: webfetch, 2026-11-21.
