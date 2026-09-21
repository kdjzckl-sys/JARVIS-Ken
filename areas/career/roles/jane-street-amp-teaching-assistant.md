---
employer: Jane Street Capital, LLC
role: "Teaching Assistant, Academy of Math and Programming (AMP)"
lane: fit-other
status: killed
term: Full-Time — New Grad
class_years: "stated: none"
eligible: no
location: New York, NY
opens: ""
closes: ""
date_confidence: stated
score: 5
score_note: "Eligibility 0/35 — Jane Street classifies this 'Full-Time: New Grad'. A new-grad seat is for someone finishing a degree now; he finishes in May 2029. Not an internship, and not his cycle for another three years."
apply_url: https://www.janestreet.com/join-jane-street/apply/8827422002?gh_jid=8827422002
source_urls:
  - https://www.janestreet.com/join-jane-street/apply/8827422002
lead_urls: []
crm_link: ""
packet: none
cv_variant: ""
ats: ""
reviewed: ""
sourced: 2026-09-21
applied: ""
revisit: ""
---

# Jane Street — Teaching Assistant, Academy of Math and Programming (AMP)

## Why this fits (or doesn't)

It doesn't, for the same reason as the Dean of Students requisition posted alongside it. AMP is
Jane Street's high-school outreach academy; this is the staff seat that teaches in it.

## Eligibility check

Verbatim from Jane Street's own careers page, retrieved first-party 2026-09-21 (HTTP 200):

> *"Teaching Assistant, Academy of Math and Programming (AMP) — NYC, **Full-Time: New Grad**"*

**"New Grad" is a class-year statement in disguise** and it is worth naming, because this board's
most expensive failure mode is reading a title instead of the eligibility line. A new-grad seat
wants someone graduating into it. Kenneth graduates **May 2029**. The application form's own
`education_level` field offers High School / Undergraduate / Master's / PhD and asks *"What year
did you graduate from high school?"* — a question for someone whose schooling is behind them.

Not `watch` with a `revisit:`, because this is not his cycle arriving later — it is a
teaching seat at an outreach academy, off-compass in 2029 as much as in 2026.

## Referral path

None sought — the role is ineligible.

## Log
- 2026-09-21 — Surfaced net-new by `sweep.py`. Retrieved first-party, **killed at score 5** on the
  posting's own "Full-Time: New Grad" classification. Both AMP staff requisitions killed in the
  same read; the net-new budget for this pass cost three fetches and produced zero board additions,
  which is the correct outcome when the leads are genuinely bad.
