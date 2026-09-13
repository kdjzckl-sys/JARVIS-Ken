# Appointment setting — Kenneth's method, as measured

**Owner:** Kenneth
**Created:** 2026-09-06
**Source:** 234 outbound LinkedIn messages, 8 Aug – 17 Aug 2026, and the 41 threads they produced.
**Status:** v0. Extracted from what he actually did. Not yet corrected by him, not yet informed by the recordings he is supplying.

---

## 0. Why this is extracted, not researched

Kenneth asked to be taught appointment setting. The generic literature was not the place to start, because he already runs the motion at numbers most people do not reach:

| | | |
|---|---:|---|
| Sent | 99 | |
| Replied | **41** | **41%** of sends |
| He answered | 41 of 41 | median **18 minutes** |
| Reached a named time | **27** | **66%** of replies |
| Reads as a call happening | 7 | |
| Not interested | **0** | |
| Opt-outs | **0** | |

Zero rejections in 99 messages to a warm network. The method below is his own, reconstructed from the transcripts. Where the count is low, that is stated — several of these moves appear in a minority of threads, and whether they *caused* the good threads is not established by frequency alone.

---

## 1. The opener

> Hey {{first_name}}, I started something new with a company, and I'm pretty excited about it. I thought of you. You may or may not be interested in it, but you'd definitely know some people who would be. Could you jump on a Zoom call with my trainer and me so we can explain what we do? Could you help me out?

Used 75 times verbatim. Four things it does:

1. **Names no product, no firm, no claim.** It survives the compliance gate with zero findings — the unlicensed-solicitation checks have nothing to bite on.
2. **Releases the recipient from the ask.** "You may or may not be interested" removes the thing a warm contact braces for.
3. **Redirects the ask to their network.** They are not the prospect, they are the connector. Lower stakes, and it is true.
4. **Closes on a favour, not an offer.** "Could you help me out?" is the whole close.

**The open compliance question:** it never names Primerica. Raised 2026-09-06; Kenneth elected to proceed. See `primerica-sop.md` §7.2.

---

## 2. Speed is the second-biggest lever

Median response to a reply: **18 minutes.** 90th percentile: 4.4 hours. Slowest: 14.9 hours. He answered **41 of 41** — not one reply went unanswered.

This is the least glamorous number in the file and probably the most causal. A warm contact who replies in ten minutes and hears back in fifteen is still in the conversation. The same person at 48 hours is not.

---

## 3. The second message — where the appointment is actually set

This is the load-bearing message. Six moves, with how often each appears across the 41 threads:

| # | Move | Count |
|---|---|---:|
| 1 | Answer their small talk first, briefly and for real | 3 explicit, more implicit |
| 2 | Pivot with the same line: "I started something new" | — |
| 3 | **Frame the ask as help with HIS TRAINING** | 7 |
| 4 | **Name a short, specific duration** — 40 or 45 minutes | 8 |
| 5 | **Offer exactly two slots** | 10 |
| 6 | **Ask for their email** | 13 |

Ask for a phone number: **0 of 41.** Name the trainer in this message: **0 of 41** — Aaron comes up later, once the meeting is real.

### 3.1 The training reframe is the move

> "I need your help with my training; I just need 40 mins"
> "so I started something new & I need your help with training, just 40 mins for a zoom call"
> "I just need 45 mins to hop on a Zoom call either Thursday/Friday 2-3:30 pm to help with my training"

The opener asks them to *consider something*. The second message asks them to *help him pass a milestone*. Those are different asks and the second is far easier to say yes to — nobody has to evaluate an opportunity to spend 40 minutes helping a friend with training.

It is also the reason the compliance surface stays clean. A person helping with someone's training is not being sold to.

### 3.2 Two slots, never one and never "when are you free"

> "How's Monday 2pm or Tuesday 3pm"
> "I can do Wednesday 4 pm or Thursday 3:30 pm"
> "we can either do tomorrow 3pm, Friday noon or Monday 2pm"

"When works for you?" makes the other person do the scheduling. Two named slots makes it a binary. When a slot dies he re-offers two more rather than reverting to open-ended:

> "I just spoke with my trainer, he's busy later today. Could we do 7:30 wednesday instead"
> "No worries, we can move to Thursday 2-3:30pm or Friday 2-4pm which works best"

### 3.2a Two slots is a promise, and the calendar is finite

His own method rotates — when a slot dies he offers two *different* ones. A tool that
re-offers the same two forever does not reproduce the method, it breaks it: on
2026-09-12 every one of 33 drafts named "Monday 2pm or Tuesday 3pm" against 6 slots in
`areas/primerica/availability.json`. Three yeses and two people get bumped, and the
bump lands on the one stage that counts. `bin/sop/setter_queue.py` now rotates offers
through the whole slot list and prints its own capacity, but the arithmetic is still
the operator's: **never name a time to more people than the calendar can hold.** A
no-show you caused costs more than a thread you left alone one more day.

**2026-09-12: the six reconstructed slots were discarded on Kenneth's instruction — the
lane is starting fresh.** `availability.json` now ships empty, and empty is a valid
state that means *no draft may name a time*. The tool no longer regenerates a default,
because a default that regenerates a time is the tool committing him to an appointment
he never agreed to. Times come from `--slots "Mon 2pm,Tue 7:30pm,…"` for one run, or
from the file for a standing week. With neither set, the queue says so loudly and every
time-naming draft renders visibly incomplete rather than plausibly wrong.

### 3.2b What his voice does NOT contain

Searched across every message he sent in the export: **there is no gap-acknowledging
phrasing for a long silence.** §3.2's "no worries if that week got away from you" is him
excusing *the other person's* delay, not his own. His only "I'm following up" lines are
two-day nudges on an unrelated M&A thread, in a stiffer register than anything here.

So for the threads now 15-33 days cold, the honest tooling choice was to flag the gap and
leave the sentence to him. `setter_queue.py` prints the day count and says plainly that
there is nothing in his history to draw on. An invented apology would be the one thing the
playbook exists to prevent: copy that sounds like him to a machine and not to him.

Two related refusals, same principle. The phone number is a parameter (`--my-number`) and
never a guess — the export holds several different numbers he has used. And the handoff
states are split: `gave_phone` hands back a number, `gave_email` acknowledges the address.
They were one state until 2026-09-12, and an email-giver was answered with "here is my
number, I'll text you" — a reply to a message he never sent.

### 3.3 The email ask is the booking mechanism

He does not send scheduling links — 1 link in 41 threads. He collects an email and sends the invite himself. **This is why "no link in the thread" is not evidence of a failed booking**, and it is why LinkedIn transcripts cannot measure the bottom of this funnel at all.

> "I can do Monday at 7:30 pm, what's your best email"
> "does Monday or Tuesday 2pm work for you?"

---

## 4. Answering "what is it?"

Nine of the 41 replies were questions. His answer stays at the category level:

> "It's a financial literacy seminar"
> "To clear any questions you have, it's about financial education/literacy"
> "I'm working with an organization running seminars"

Short, no product, no claim, no defensiveness. The detail is what the meeting is for.

---

## 5. What the numbers do NOT show

Stated plainly so this file is not read as more than it is.

- **Booked, held, and handed-to-licensed are not in this data.** LinkedIn records sends and replies. It does not record whether a call happened. Three separate conclusions were drawn from these transcripts on 2026-09-06 and two of them were wrong, both times by inferring the funnel's bottom half from data containing only its top half. `conversations.jsonl` exists because that inference cannot be made.
- **Frequency is not causation.** The two-slot offer appears in 10 of 41 threads. That is a description of what he did, not proof it is what worked.
- **The sample is one week and one operator**, against a warm network that will not renew.

---

## 6. One live-thread compliance note

In one thread he wrote *"I would love to help you do the FNA."* Running a Financial Needs Analysis is a licensed activity and `check_template.py` blocks the string outright. The gate reads templates; it cannot read what gets typed in the moment. If the meaning is that the trainer runs it while Kenneth observes, that is a different thing — but the phrase itself is the exact category the lane is built to avoid.

---

## 7. What comes next

Kenneth is supplying recordings of how this is done properly. This file is v0 so that those recordings correct a real draft rather than filling a blank page. Open questions the recordings should settle:

1. Does the training reframe get used deliberately, or did it emerge?
2. What is said in the first 60 seconds of the Zoom, and who says it — him or the trainer?
3. How is a "maybe" handled? None of the 41 threads contains a clean objection, so there is no data on it here.
4. What does the hand-off to a licensed upline sound like when someone wants a product?
5. What is the actual follow-up cadence for a slot that was offered and never confirmed? 31 of 41 threads end with him speaking last.

---

## Related

`docs/primerica-sop.md` · `areas/primerica/templates/first-touch-linkedin.md` · `bin/sop/capture_replies.py` · `bin/sop/setter_queue.py` · `bin/sop/log_conversation.py`

_Every figure here is reproducible from the LinkedIn export and `areas/primerica/replies.jsonl`. Nothing is estimated._
