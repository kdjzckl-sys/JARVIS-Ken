# The Journey — exit survey & year-planning measurement

**Event:** Ludlow House · Monday 14 September 2026
**Instrument:** `journey-exit-survey.gs` (Apps Script — builds form, response sheet, dashboard, follow-up ledger)
**Owner account:** kenneth.lionel73@gmail.com
**Source of questions:** `Downloads/The-Journey-Questions.pdf` (10 questions, verbatim)

---

## What each question is actually for

Not every question is feedback. Three of them are instrumentation, and one is a sales list.

| Q | Type | What it measures | What it decides |
|---|---|---|---|
| Q1 | Ordinal 1–5 | Overall value | Whether to run the format again at all |
| Q2 | Single choice | Which component carried the value | Where to spend the budget next time |
| Q3 | Ordinal 1–5 | **Airtime** — how much of the paired conversation was theirs | Pairing ratio, session length, guest briefing |
| Q4 | Free text ×2 | Named person + named day | Follow-through; feeds the ledger |
| Q5 | Count 0–5+ | Contacts exchanged | Whether the room actually networked |
| Q6 | Single choice | The next step they landed on | What programming the year needs |
| Q7 | Paragraph | Open criticism | The change list for event #2 |
| Q8 | Multi-select | Apply / bring a friend / help run | **Growth + volunteer pipeline** |
| Q9 | Ordinal 1–5 | Confidence with professionals | The outcome claim for sponsors |
| Q10 | Email + school/year | Identity | Invites, cohort tracking |

---

## The three numbers that matter

Everything else is context.

**1. Airtime (Q3).** A paired-conversation event lives or dies on whether the student spoke. Q1 can score "Outstanding" purely on access and star power while Q3 reveals the students sat silent. If **% at "A real back-and-forth" or better is below ~60%**, the format is broken regardless of how well Q1 scored — fix pairing ratio and guest briefing before scaling.

**2. Commitment (Q8).** "Bring a friend" and "Help run the next one" are the only questions on the form that cost the respondent something. They are the growth loop and the volunteer bench. These names are the *first* invite list for every speaker event and trip this year.

**3. Activation (Q4 + Q5).** A named person plus a named day is the difference between an inspiring morning and a functioning network. Low Q5 with high Q1 means the room enjoyed itself and networked with nobody — that is a room-design problem (seating, breakfast length, forced intros), not a content problem.

---

## Known limits — read before drawing conclusions

- **One event is a baseline, not a verdict.** With a single cohort you get directional signal on format (Q2/Q3) and a real volunteer list (Q8). Q6 and Q9 mean little until there is a second event to compare against.
- **Q9 has no control.** Confidence measured only at exit is a self-report taken at a peak emotional moment. It is not an outcome number until it is measured before *and* after. Fix: a one-question pre-event form on the morning of. Until then, do not put a confidence delta in a sponsor deck.
- **Q7 is suppressed by the required email.** Respondents are identified, so expect the criticism to be softer than the truth. Weight a single sharp Q7 answer heavily — under attribution, people who complain anyway mean it.
- **Non-response is not neutral.** The people who leave early and skip the form are disproportionately the ones who had a bad time. A 90% score from 40% of the room is not a 90% score.

---

## Design decisions made in the instrument

- **Email required, Q7 optional.** Chosen so the cohort can be tracked and re-invited. Trades candour for reachability — reversible in the form editor.
- **No Google sign-in required.** Anyone can submit from their phone at the table; maximises completion. Accepts a theoretical duplicate-submission risk that is negligible at an invite-only breakfast.
- **Q4 and Q7 optional.** A required open-text field is where exit surveys go to die.
- **Q1/Q3/Q9 kept as worded labels, not stars.** They map to 1–5 in the dashboard, so they stay comparable across events while reading as plain English to the respondent.

---

## Sheet structure

- **Responses** — raw capture. Column order is fixed (A Timestamp, B Q1 … M Q10b) and the dashboard formulas depend on it. *Adding or reordering form questions later breaks the dashboard* — re-run the builder or fix the column letters.
- **Dashboard** — live headline block, year-planning tallies, per-question distributions, all Q7 verbatims.
- **Follow-ups** — who each attendee committed to contact, by when, joined to their email.

## Re-running for the next event

`journey-exit-survey.gs` is idempotent only in the sense that it creates a *new* form + sheet each run. For event #2, run it again and keep both sheets — comparability across events is the entire point of the ordinal scales.
