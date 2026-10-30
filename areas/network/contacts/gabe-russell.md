---
name: Gabe Russell
network: s-and-t
tier: analyst
entry: sourced
role: Analyst (Research) — Roberts & Ryan, Inc.
firm: Roberts & Ryan, Inc. (New York, NY; offices also in Red Bank, NJ, Los Angeles, Rockville Centre)
how_kenneth_knows: ""
how_met: cold
status: cold
sourced: 2026-09-04
first_touch: ""
planned_first_touch: 2026-10-26
last_touch: ""
next_touch: 2026-10-26
priority: high
pirate_overlap: false
email: grussell@roberts-ryan.com
email_pattern: ""
email_pattern_basis: ""
linkedin: ""
phone: 646-542-0005 x10043
inbox: ""
channel: email
channel_source: "https://roberts-ryan.com/gabe-russell/"
channel_verified: verified
channel_checked: 2026-09-10
email_source: ""
email_verified: ""
blocked_by: ""
source_urls:
  - https://roberts-ryan.com/gabe-russell/
  - https://roberts-ryan.com/roberts-ryan-team/
headline: "Sociology into equity research"
queued_at: "2026-09-22"
gmail_draft_at: "2026-09-28"
crm: st
verified_on: "2026-10-22"
verify_note: "roberts-ryan.com/gabe-russell re-fetched: 'Analyst', Expertise: Research, grussell@ prints; BrokerCheck current = Roberts & Ryan (reg. 2026-01-27). Body said 'equity research seat', page says only Research: fixed to 'research seat' (body + subject)"
hold_claim_cleared: "I covered 10 names on Seton Hall's student fund this year"
hold_claim_note: "Cleared 2026-10-30 by OUTCRY: the held claim lived in the OLD draft. The v2 draft in outbox/2026-11-04-gmail-eclub-format carries no claim about Kenneth (send_day claim detector: None). The claim itself is still unconfirmed, so never reuse it."
---

# Gabe Russell

## Gate fields — all five PASS. Channel is SOLVED.

| Field | Value |
|---|---|
| Full name | Gabe Russell |
| Current firm | Roberts & Ryan, Inc. — service-disabled-veteran-owned institutional broker-dealer, New York (team page lists offices in New York, Red Bank, Los Angeles, Rockville Centre; his own office is **not** stated — do not assert one) |
| Current seat | **"Analyst"**, expertise **"Research"** — verbatim from the firm's team page and his own bio page (both retrieved 2026-09-04) |
| Why-them | **He came in through the firm's own internship program and is now an analyst** — his page: *"He began his career in the internship program at Roberts & Ryan."* That is the exact door a sophomore uses, at a NY broker-dealer that runs equity and fixed-income S&T desks. He is the junior band `will-gildea.md` named as the category gap, and his page **publishes his own email**, so the channel is clean. Background printed on the page: U.S. Marine Corps (Amphibious Assault Vehicle Crewmember, Camp Pendleton; deployments to Japan and Thailand), then a bachelor's in Sociology from Columbia. |
| Source URL | `https://roberts-ryan.com/gabe-russell/` (retrieved 2026-09-04) |

## Channel — SOLVED

His own bio page prints **`grussell@roberts-ryan.com`** and a direct line
(646-542-0005 x10043). Published, not constructed. **Channel is email**, from
Kenneth's Seton Hall address. The phone is recorded, not used — a cold call to a
junior analyst is a worse trade than a two-line email.

## Why this person matters

Roberts & Ryan is a small institutional broker-dealer with NYSE sales & trading
and fixed-income S&T desks — the sell-side half of Kenneth's target, at a size
where an intern actually sits on the floor. Russell's path (internship → analyst)
is the one Kenneth can copy. The junior band replies; the junior band gets asked
"do you know anyone good?" when the next internship class is filled.

**The trade.** One question about his own path, answerable in a line. He is paid
in the recognition that someone studied how he got in. No meeting, no resume, no
referral asked.

## Cadence

`s-and-t` — 4–8 weeks, never faster. One follow-up maximum. If he replies,
convert to a coffee — Red Bank is 50 minutes from campus, New York is a train.

## Draft (retired 2026-10-15, superseded by the call-ask draft below) - first touch (personalized batch, 2026-09-22)

**Subject:** Sociology into equity research

**Personal hook:** Firm bio: 'He earned a bachelor's degree in Sociology from Columbia University.' Began career in the firm's internship programme. USMC veteran (do not lead with service).

**Hook source:** https://roberts-ryan.com/gabe-russell/

```
Gabe -

A Columbia sociology degree under an equity research seat at Roberts & Ryan is not a combination I have run into before, and I am a Math Finance student who keeps being told the quantitative training is the whole job.

So: did the sociology change how you read a management team, or is that a story people tell afterwards?

I am a sophomore at Seton Hall and I covered 10 names on our student fund. One line is plenty. 15 minutes if the answer is longer than that.
```

**Gate:** cleared `os/career/outreach` on 2026-09-22 as part of a 35-message batch (mean boilerplate share 5.1%).

## Draft - call ask, email, 2026-10-15 (send 2026-10-26)

**Channel:** Email to grussell@roberts-ryan.com (his own bio page), from Kenneth's Seton Hall address. Kenneth sends it by hand.

**Subject:** Sociology into equity research

```
Hey Gabe,

Your Roberts & Ryan page has you coming in through the firm's internship program, with a Columbia sociology degree, and now working as a research analyst.

I'm a Math Finance sophomore at Seton Hall who covered 10 names on our student fund, and I keep hearing the quant training is the whole job.

Could I call for 10 minutes Thu 10/29 or Wed 11/4 on whether the sociology changed how you read a management team?

Best regards,
Kenneth Lionel
```

Signature block empty (st-emails.json signature would print the name twice).

*Length (len(), 2026-10-15):* 453 characters, 75 words (body, greeting and sign-off excluded).

*Gate (score.py --level analyst, 2026-10-15):* MASS 29 / SIGNAL 84 / boilerplate 0% scored alone, 18% across this pass's 27-draft batch / SEND. The COST note is the 10-minute call ask itself, which is the point of this rewrite.

Call days are tied to send date 2026-10-26. If it goes out later, swap in the next Tue/Wed/Thu pair at least 4 days out before sending.

**Before sending:** grussell@roberts-ryan.com is printed on his own bio page. Do not use the veteran-owned identity as a hook. christopher-hannon stays blocked_by this file.

**Follow-up:** The send-relative trigger already in this file stands (it counts from the actual send).

After sending: `py -3 bin/network/mark_sent.py gabe-russell`. A reply or booked call: `py -3 bin/network/mark_reply.py gabe-russell [--booked]`.

## Follow-up trigger

**If no reply 30 days after send** (the email itself promises "once in a month"),
one reply-in-thread, then stop. **54 words:**

> Gabe — following up once, then I'll leave it. Narrower, so it's answerable in a line: is there anything you did before the internship that showed up in getting it, or did none of it matter until you were in the building? If it's the second, I'd rather know and stop optimising the rest.

**If still nothing 8 weeks after send** — park. Next touch no earlier than
2027-01-11, and only with a real trigger (a Roberts & Ryan internship posting,
which is the natural second email anyway).

**If he replies:** 24-hour rule. The correct second move is coffee, not a second
question.

## Touchpoints
- 2026-09-30 — Currency check (daily pass): STILL-CURRENT. FINRA BrokerCheck public API: Gabriel Russell CRD 8132503, Active, Roberts & Ryan. Draft sends as written; still the R&R door ahead of john-panin.

- 2026-09-04 — Sourced by extro from the firm's team page and his own bio page (both first-party, retrieved today). All five gate fields pass; channel solved by a published email, nothing guessed. Email drafted, 128 words, staged 2026-09-11, `Prerequisites: NONE`, `Hook expiry: NONE`. No contact made.
- 2026-10-15 — Call-push rewrite (OUTCRY dispatch): first touch now ends in a 10-minute call ask (Thu 10/29 or Wed 11/4). Old draft retired, not deleted. Send 2026-09-11 -> 2026-10-26. Gate: SEND. Nothing sent.
- 2026-10-22 — Verify pass (OUTCRY): roberts-ryan.com/gabe-russell re-fetched: 'Analyst', Expertise: Research, grussell@ prints; BrokerCheck current = Roberts & Ryan (reg. 2026-01-27). Body said 'equity research seat', page says only Research: fixed to 'research seat' (body + subject) HOLD: I covered 10 names on Seton Hall's student fund this year. Nothing sent.

## Notes

- ⛔ **One door per house — Roberts & Ryan.** `christopher-hannon.md` (Managing Director, Fixed Income Sales and Trading — published email) was sourced from the same surface and is **`blocked_by` this file** until this thread resolves. Others on the roster, recorded not entered: James McDevitt (MD, Head of Equity Sales & Trading), Joe Pecoraro (Senior Director, taxable fixed income / ABS-MBS), Brian Scala (MD, Equity Trading & Compliance), Sang Nguyen, Ph.D. (SVP, Equity Trading, Municipals), and seven NYSE Sales & Trading Directors/Senior Directors (Brunetti, Matthews, ONeill, Panin, Rankin, Suarino, Ulikowski).
- His page does not say which office he sits in, when he joined, or what the research desk covers. **None of that may appear in a message.**
- Do not use the firm's veteran-owned status as a hook — it is the firm's identity, not his, and Kenneth has no service tie.
