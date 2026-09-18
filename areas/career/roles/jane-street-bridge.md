---
employer: Jane Street
role: Bridge
lane: s-and-t
status: applied
term: Sessions announced periodically
class_years: "first- and second-year university students"
eligible: yes
location: New York (Strategy and Product) · London (Institutional Sales and Trading)
opens: ""
closes: ""
date_confidence: stated
score: 75
score_note: He clears the class-year bar verbatim as a second-year, and it is the one Jane Street early program still open to him after FOCUS (first-years only) was killed. Capped hard by timing — there is no live application, only a notification signup — and by the fact that the New York track is Strategy and Product, not trading.
apply_url: ""
source_urls:
  - https://www.janestreet.com/join-jane-street/programs-and-events/bridge/
lead_urls: []
crm_link: ""
packet: none
cv_variant: "S&T"
sourced: 2026-08-05
applied: 2026-08-28
revisit: ""
---

# Jane Street — Bridge

> **The action here is a 2-minute notification signup, not an application.** Sessions are
> announced periodically with no published calendar. If he isn't on the list when one is
> announced, he finds out after it closed.
>
> **Signup form:** https://docs.google.com/forms/d/e/1FAIpQLSeEmL6RNSELTFf_V7EOkIMhpM5FD2LWeQKi7Aaa4qUZzE_i0g/viewform?usp=dialog

## Why this fits (or doesn't)

This closes out the Jane Street question the last pass left open, and it closes it
**positively** — which was not the expected outcome.

The 2026-08-01 pass killed **FOCUS** (first-year students only, plus access-barrier criteria)
and flagged **AMP** and **FTTP** as probably the same. That is now confirmed: FTTP states
"First-year university students" verbatim. But **Bridge** states **"first- and second-year
university students"** — and Kenneth enters his second year this fall. Jane Street's early
lane is *not* closed to him after all; it was one program down the list.

The catch is geographic and it is a real one. Bridge runs two tracks: **Strategy and Product**
(London and New York) and **Institutional Sales and Trading** (**London only**). The trading
track — the one that maps to the compass — is not offered in New York. Strategy and Product in
NY is a genuinely good fit for his founder/product profile, but it is not the trading seat.

## Eligibility check

Verbatim: **"first- and second-year university students."**

Kenneth enters year two Fall 2026. **Eligible.** No graduation-year band stated, no major
requirement stated.

The page shows the program as accepting applications, but publishes **no application URL and
no deadline** — only the notification signup. That is why this is `watch` and not `open`:
there is nothing to submit yet.

## Also confirmed on the same domain this pass

| Program | Stated eligibility | Verdict |
|---|---|---|
| **Bridge** | "first- and second-year university students" | **His** — signup now |
| FTTP | "First-year university students" | Confirms the 07-13 monitor's Tier-1 listing was wrong. Not his |
| FOCUS | First-year students + access-barrier criteria | Already killed 2026-08-01 |
| QTC | Accepting applications | Not assessed this pass |

## Referral path

None in CRM. No Jane Street contact.

## Log
- 2026-08-05 — Sourced and verified first-party (eligibility quoted verbatim from
  janestreet.com). Scored 75 but held at `watch` — no application exists, only a notification
  signup, which is the actual action. **Corrects the standing assumption that Jane Street's
  early lane was closed to him: FOCUS and FTTP are first-year-only, Bridge is not.** Flagged
  that the Institutional Sales and Trading track is London-only; New York is Strategy and
  Product.
- 2026-09-15 - **🔴 CORRECTED: `status: watch` -> `applied`, `applied: 2026-08-28`. THE ACTION WAS
  TAKEN EIGHTEEN DAYS AGO AND THIS FILE DID NOT KNOW.**

  `areas/career/profile.yml` carries an append-only `submitted:` block, and it has held this entry
  since 2026-08-28:

  > `- employer: Jane Street` / `program: Bridge (notification list)` / `date: 2026-08-28` /
  > `channel: Google Form` / `resume_attached: false` /
  > `note: Region New York (Americas), Undergraduate, grad year 2029. NY track is Strategy and
  > Product; Institutional Sales and Trading is London only.`

  The block's own comment reads *"Hunter reads this so the board stops reporting 0 submissions."*
  **Hunter did not read it.** The role file sat at `watch` with `applied: ""` for eighteen days while
  the completed action was recorded one directory up.

  **This is the second instance of the same defect found in this single pass** - the first being
  `point72-academy-coffee-chats-2029`, which existed in `profile.yml` under `in_flight:` with
  eligibility already verified and had no role file at all. **`profile.yml` and `roles/` are two
  stores of the same state and nothing reconciles them.** Every tool that counts this board -
  `queue_query.py`, `drafts.py`, `cv_route.py` - reads `roles/` only.

  **Be precise about what this does and does not change.** What was submitted is a **notification
  signup**, not an application - Bridge has no application, and the signup is the only action that
  exists, which is exactly why this file scored 75 and sat at `watch`. **So the board's headline is
  not "1 application submitted."** It is: **0 applications submitted, and 1 completed Tier-A interest
  registration that the board has been failing to count since 2026-08-28.** `revisit` cleared - the
  action is done and the next event is Jane Street's, not his.

