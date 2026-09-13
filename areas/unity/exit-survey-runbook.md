# The Journey exit survey — the 10 questions as a Google Form
## Runbook. Five minutes, once, before Monday.

> Written 2026-09-08. Script: `areas/unity/journey-exit-survey.gs` (295 lines, syntax-verified).
>
> **STATUS 2026-09-13 — LIVE. Nothing left to build.**
>
> **Survey (share this / QR target):** https://forms.gle/mVt7omKbMY6zZqh26
> **Public form:** https://docs.google.com/forms/d/e/1FAIpQLSf0aV7kdyzQUNzrEpmZnjP4LDLY1WLuMoczLJn_8TuQcZlzaA/viewform
> **QR:** `areas/unity/the-journey-survey-qr.png` + `.svg` — decoded back and string-matched, not eyeballed.
> **Owner:** kenneth.lionel73@gmail.com (correct — not astanwa@).
>
> The build run threw `shortenFormUrl` at line 288 and looked like a failure. It was not: 288 is
> the second-to-last line, and the form, sheet, Dashboard and Follow-ups were all already
> created. **Do not re-run the builder for this event** — `FormApp.create` is unconditional, so a
> re-run duplicates rather than retries. The bug is fixed in the script for event #2.
>
> **Still open:** the form's edit URL and the responses spreadsheet URL are not written down
> anywhere — recover both from Drive. And open the sheet to confirm it carries three tabs
> (Responses / Dashboard / Follow-ups) before Monday.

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

## ~~Finish it — four clicks~~ — DONE 2026-09-13

**Do not follow this section again for this event.** The consent was granted and the builder ran.
Kept only as the record of what was done and why.

`buildJourneyExitSurvey` is **not idempotent** — `FormApp.create` runs unconditionally on line 18.
Pressing **Run** again produces a second form and a second response sheet, and the QR already
printed points at the first one. For event #2 that is exactly what you want; today it is how you
end up collecting Monday's responses into a sheet nobody is reading.

What was done: Run → Review permissions → kenneth.lionel73@gmail.com → Advanced → Go to The
Journey - Exit Survey (unsafe) → Allow. The "unverified app" warning appears for every
unpublished personal Apps Script; the scopes are Forms, Sheets and Drive because the function
creates a form, creates a spreadsheet, and links them.

**Why the account matters:** whichever account is signed in becomes the permanent owner of the
form and the response sheet. This ran under `kenneth.lionel73@`, not `astanwa@` — the identity
several JARVIS connectors still authenticate as, and the reason this had to be driven through a
logged-in browser profile rather than the Google connector.

**Correction to the original instruction:** it said to read four URLs out of a dialog at the end.
Run from the editor there is no dialog — line 293 wraps the alert in a try/catch precisely
because the editor has no UI, and the URLs go to `Logger.log`. Read the **Execution log** panel.
In this run neither fired, because the throw landed one line above the log call.

---

## Then, before Monday

**~~Make the QR.~~ DONE 2026-09-13.** `the-journey-survey-qr.png` (688×688, version 5, error
correction H) and `.svg` sit next to this file, encoding https://forms.gle/mVt7omKbMY6zZqh26.
Verified by decoding the raster back with OpenCV and string-matching the result — a QR that
renders is not a QR that scans. Regenerate only if the form URL changes:

```
cd areas/unity
uv run --with segno python make-qr.py <short-url>
```

**Brand the form — 4 clicks, UI only.** `FormApp` has **no theme API** (neither does the Forms
REST API), so this cannot be scripted. Open the form → the **palette icon** (top right) →

1. **Header** → *Choose image* → **Upload** → `areas/unity/the-journey-form-header.png` (1600×400).
2. **Theme colour** — Forms has no hex field. Once the header is uploaded it offers a strip of
   colours *sampled from that image*; pick the near-black. That is the only route to the real
   `#101014`, which is why the header goes first.
3. **Background colour** → the lightest tint (nearest `#FAF7F0`).
4. **Font style** → *Basic*. Anton/Kaushan aren't available in Forms; don't fake them.

Palette, from the logo files and not invented: ink `#101014` · paper `#FAF7F0` · accent `#FFD300`.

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
