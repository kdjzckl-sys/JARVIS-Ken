# The Journey exit survey — the 10 questions as a Google Form
## Runbook. Five minutes, once, before Monday.

> Written 2026-09-08. Script: `areas/unity/journey-exit-survey.gs` (295 lines, syntax-verified).
>
> **STATUS 2026-09-09 — staged, one click from done.** The Apps Script project now exists in
> **kenneth.lionel73@gmail.com**, named *The Journey - Exit Survey*, with all 13,185 characters
> of the builder loaded and saved. `buildJourneyExitSurvey` has been triggered and the
> **"Authorization required"** dialog is open and waiting.
>
> **Project:** https://script.google.com/home/projects/1Mz-EpG2VBGWSBpZ2xbJEcIjkfLiMREa6YkaToK2BiPwpWT8opPhjklOG/edit
>
> **What's left is the OAuth consent, and it has to be Kenneth's click** — granting a script
> access to Drive, Forms and Sheets is a permission decision, not an automation step. Jump to
> **"Finish it"** below. Everything above that is already done.

---

## What already exists, so nothing gets rebuilt

`journey-exit-survey.gs` builds the entire instrument in one function call. All ten questions
from `The-Journey-Questions.pdf` are already written into it, with the right field types:

| Q | Question | Type in the script |
|---|---|---|
| 1 | How worth your time was The Journey? | Multiple choice, 5-point, required |
| 2 | Which ONE part was most worth your time? | Multiple choice |
| 3 | How much of the paired conversation was actually yours? | Multiple choice, 5-point |
| 4 | Name one person you're going to contact | Short answer + **4b: what day** |
| 5 | How many people did you exchange contact info with? | Multiple choice, 0–5+ |
| 6 | What tangible next step did you name? | Multiple choice |
| 7 | One thing we should do differently | Paragraph |
| 8 | Which of these will you actually do? | Checkboxes, multi-select |
| 9 | Confidence starting a conversation with a professional | Multiple choice, 5-point |
| 10 | Email · school · class year | Short answer + **10b** |

It also builds three things the PDF does not: a linked **Responses** sheet, a **Dashboard** tab
with live formulas (next-step rate, airtime distribution, rating and confidence spreads,
verbatim feedback), and a **Follow-ups** tab that pulls Q4 into a chase list sorted by the day
each attendee said they'd reach out. That last tab is the whole point of Q4 — a promise nobody
checks is not an outcome.

**Design note carried in the script, worth not undoing:** `setCollectEmail(false)`. Q10 collects
the email as a normal field instead, so respondents don't need to be signed into a Google
account to submit. In a room where half the phones are on a guest network, forcing a Google
login costs responses.

---

## Finish it — four clicks

A Chrome window is already open on this machine, signed in as kenneth.lionel73@gmail.com, on the
project above, with the dialog up. If it's been closed, reopen the project URL and press **Run**.

1. **Review permissions**
2. Pick **kenneth.lionel73@gmail.com**
3. **Advanced** → **Go to The Journey - Exit Survey (unsafe)**
4. **Allow**

That warning is not about this script specifically — it appears for every unpublished personal
Apps Script, and it is asking whether you trust code you pasted yourself. The scopes it wants are
Forms, Sheets and Drive, because the function creates a form, creates a spreadsheet, and links
them.

Then read the dialog it throws at the end. It prints four URLs — the live form, a short link, the
edit URL, and the responses spreadsheet. **Paste all four into
`areas/learning/club-events/state.md`.** They exist nowhere else once you close that box.

**Why the account matters:** whichever account is signed in becomes the permanent owner of the
form and the response sheet. This one is running under `kenneth.lionel73@`, not `astanwa@` — the
identity several JARVIS connectors still authenticate as, and the reason this had to be driven
through a logged-in browser profile rather than the Google connector.

---

## Then, before Monday

**Make the QR.** The script's short link goes straight into the QR generator that already exists:

```
cd areas/unity
uv run --with segno python make-qr.py <short-url>
```

Produces `the-journey-survey-qr.png` and `.svg` next to the script.

**Print it.** `journey-exit-survey-print.html` in `areas/learning/club-events/` is the paper
fallback. Bring both. The survey is administered **in the room**, per
`journey-instruments.md` — a survey emailed afterward gets a 20% response rate and a survey
handed to someone sitting in a chair gets 90%. The QR is the primary; paper is what you use
when the members'-club wifi does what members'-club wifi does.

**Assign it to a person.** The exit survey is Director of Membership's deliverable — one named
person walking the room at 12:45 with the QR card, not "we'll send it out after." Nothing in
this runbook survives contact with an unassigned task.

---

## Test it before it matters

Submit one fake response yourself after building it. Check that the **Dashboard** tab moves and
that the **Follow-ups** tab picks up your Q4 answer. Then delete the test row from the
Responses sheet. Two minutes, and it is the difference between finding a broken formula on a
Tuesday morning and finding one at 12:45 on Monday.
