---
name: "Loop Capital Markets recruiting (HR inbox)"
network: s-and-t
crm: st
entry: sourced
tier: recruiter
role: "Recruiting / HR inbox named on Loop Capital's internships page"
firm: "Loop Capital Markets LLC"
how_kenneth_knows: ""
how_met: cold
status: cold
sourced: 2026-10-16
first_touch: 2026-10-27
planned_first_touch: 2026-10-20
last_touch: 2026-10-27
next_touch: 2026-11-03
priority: high
pirate_overlap: false
email: ""
email_pattern: ""
linkedin: ""
phone: ""
inbox: "hr@loopcapital.com"
channel: inbox
channel_source: "https://www.loopcapital.com/careers/internships/"
channel_verified: routed
channel_checked: 2026-10-16
email_source: "https://www.loopcapital.com/careers/internships/"
email_verified: ""
blocked_by: ""
campaign: shu-2026-10-16
first_touch_mailbox: outlook
source_urls:
  - https://www.loopcapital.com/careers/internships/
  - https://recruitingbypaycor.com/career/JobIntroduction.action?clientId=8a7883d05ebffe4f015ec51feda94112&id=8a7887a19fd3ba9001a01ae5c98413e5&source=&lang=en
verified_on: "2026-10-22"
verify_note: "loopcapital.com/careers/internships re-fetched: mailto hr@loopcapital.com still prints under 'Get in touch'. Paycor posting not re-checked this pass (pre-send check in file still applies)"
---

# Loop Capital Markets recruiting (HR inbox)

## Gate fields

| Field | Value |
|---|---|
| Full name | Loop Capital Markets recruiting (HR inbox) |
| Current firm | Loop Capital Markets LLC |
| Current seat | Recruiting / HR inbox named on Loop Capital's internships page |
| Why them | Loop's Taxable S&T 2027 seat is the one live Summer 2027 New York S&T desk seat on the board that names Kenneth's class year. One opening, no close date: timing is the whole risk, and only recruiting can answer it. |
| Source URL | https://www.loopcapital.com/careers/internships/ |

## Why them

Retrieved facts the draft is built on (quoted from https://recruitingbypaycor.com/career/JobIntroduction.action?clientId=8a7883d05ebffe4f015ec51feda94112&id=8a7887a19fd3ba9001a01ae5c98413e5&source=&lang=en): "Enrollment as a rising college Junior or Senior in Summer of 2027"; "# of Openings: 1"; program June 7 - August 13, 2027; no close date printed (areas/career/roles/loop-capital-taxable-sales-trading-intern-2027.md, hunter re-verified 2026-10-16 15:30 ET)

## Why this person matters

Loop's Taxable S&T 2027 seat is the one live Summer 2027 New York S&T desk seat on the board that names Kenneth's class year. One opening, no close date: timing is the whole risk, and only recruiting can answer it.

**Channel evidence.** hr@loopcapital.com is printed at https://www.loopcapital.com/careers/internships/: Interested in joining the Loop Capital team? [Get in touch](mailto:hr@loopcapital.com) Checked: 2026-10-16 (raw HTML re-fetched, mailto present). No address was guessed.

**Hook source.** https://recruitingbypaycor.com/career/JobIntroduction.action?clientId=8a7883d05ebffe4f015ec51feda94112&id=8a7887a19fd3ba9001a01ae5c98413e5&source=&lang=en -- "Enrollment as a rising college Junior or Senior in Summer of 2027"; "# of Openings: 1"; program June 7 - August 13, 2027; no close date printed (areas/career/roles/loop-capital-taxable-sales-trading-intern-2027.md, hunter re-verified 2026-10-16 15:30 ET)

## Proposed draft (for Kenneth's review: NOT queued)

Rewritten 2026-10-20 in Kenneth's short, about-them style. The 10-16 original is kept at `areas/network/outbox/2026-10-16-shu/loop-capital-recruiting.md.bak`.

Mailbox: **SHU** (kenneth.lionel@student.shu.edu), channel: email. Subject: `Taxable S&T 2027 intern, Class of 2029`. Batch copy: `areas/network/outbox/2026-10-16-shu/loop-capital-recruiting.md`. Nothing sends; this heading is deliberately not `## Draft`, so `st_line.py queue` (whose output the SHU auto-send path reads) cannot pick it up.

```
Hello,

Loop's Taxable Sales & Trading 2027 Summer Intern posting is for "a rising college Junior or Senior in Summer of 2027," running June 7 to August 13. I'm a Mathematical Finance sophomore at Seton Hall, Class of 2029, so I'm in that window.

The posting gives no close date. Do you review applications on a rolling basis, or is there a date the desk starts interviewing? Could we cover it on a short call next Wednesday or Thursday? If not, one line by email is plenty.

Best regards,
Kenneth Lionel

Seton Hall University | Stillman School of Business
B.S. Mathematical Finance, Class of 2029
```

**Follow-up** (5 business days after the first note goes out, once; then stop):

```
Hello,

Following up once on the Taxable S&T 2027 posting. A one-line answer on whether it's rolling would be plenty.

Best regards,
Kenneth Lionel
```

**Pre-send checks:**
- Ideally submit the Paycor application first (packet drafted in areas/career/roles/loop-capital-taxable-sales-trading-intern-2027.md). The note does not claim you applied, so it is honest either way.
- Re-open the Paycor posting the day you send; if it is gone or shows a close date, cut the 'no close date' sentence.

## Touchpoints
- 2026-11-09 — **Fixed stale `next_touch:`.** Frontmatter still carried `2026-10-20` (the old pre-send `planned_first_touch` value), unchanged since before the first touch actually went out 2026-10-27 — it predated its own `first_touch`/`last_touch` dates, which can't happen for a correct scheduling field. `connect/queue.json` (generated 2026-11-08T09:55:47) independently computes this contact's follow-up as due 2026-11-03 (its own already-drafted "5 business days after the first note" follow-up text, counted from the 10-27 send) and lists it in `followups` as overdue — but the same queue run's `moves` array separately proposed a fresh `exchange_feature` ask ("ask to feature their path in the Stillman Exchange") for this HR inbox, which doesn't fit a generic recruiting mailbox and ignores that this contact is mid-cycle on an already-sent first touch. Root cause: the stale `next_touch` (predating the send) likely made the move-generator treat this contact as never-touched, assigning it a fresh-ask template instead of routing it through the followups path. Corrected `next_touch` to `2026-11-03` to match the queue's own independently-computed due date and the file's own drafted follow-up. Not acted on — no follow-up was sent; this is a data fix only, flagged for Kenneth: the already-drafted 5-business-day follow-up text above is what's actually due (6 days overdue as of today), not a new "exchange_feature" pitch.
- 2026-10-27 - **First touch SENT** by Kenneth (email). Logged via `bin/network/mark_sent.py`.
- 2026-10-20 — 10-16 SHU draft rewritten in the short, about-them style (original kept as .bak). Still unsent (SHU Sent Items checked 2026-10-20). Nothing sent.
- 2026-10-22 — Verify pass (OUTCRY): loopcapital.com/careers/internships re-fetched: mailto hr@loopcapital.com still prints under 'Get in touch'. Paycor posting not re-checked this pass (pre-send check in file still applies) Nothing sent.

## Notes

- 2026-10-16 -- sourced and drafted by extro (OUTCRY delegation, SHU-mailbox batch). 
