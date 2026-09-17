# Officer application — runbook

Written 2026-09-17. Script: `areas/unity/officer-application.gs` (~430 lines, syntax-verified,
dry-run against stubbed Google services — dashboard row math confirmed).

Builds the Google Form for the 2026–27 board, a linked response sheet, a live Dashboard, and a
Shortlist tab with manual scoring columns. Question set is §3 of `Unity-Trendsetters-Package.pdf`
unchanged in intent: eight questions, none of which ask an applicant to describe themselves.

---

## The board, as combined 2026-09-17

Eight seats became six. Secretary + Treasurer merged; Guest Relations + Membership merged;
Marketing + Media merged; Head of Communications added.

| SEAT | OWNS | MEASURED BY | HRS/WK | WHO THIS IS FOR |
|---|---|---|---|---|
| **President** | The relationship with Unity national and with the University. Sets the calendar; does not execute it. | Events chartered and approved; the national relationship intact | 6–8 | Someone comfortable being the counterparty to adults who outrank them |
| **Executive Vice President** | Internal execution. Runs the eboard meeting, owns the master calendar and every run-of-show. | Every event has a written run-of-show 7 days out | 6–8 | An operator. The person whose group projects somehow finish |
| **Secretary & Treasurer** | Records and money. Minutes, roster, charter compliance, room bookings, SGA paperwork — and the budget request, sponsorship invoicing, reimbursements, vendors. | Charter in good standing and roster current; budget submitted on time, zero unreimbursed members | 3–5 | Someone precise, who answers email and will chase a $40 receipt for three weeks |
| **Director of Guest Relations & Membership** | Both sides of the room. Outbound: sources, pitches, confirms and briefs every guest. Inbound: applications, seat count, check-in, no-show chasing, the follow-up list. | Confirmed guests 14 days out · check-ins ÷ tickets issued | 7–9 | The strongest person available. This seat decides whether events happen at all |
| **Director of Marketing & Media** | The feed, the flyer and the camera. Posting calendar across Instagram and LinkedIn; photo and video on event day, edited assets within 24 hours. | Reach and saves against the ~2% higher-ed benchmark · recap assets by 9 a.m. the next morning | 5–7 + full event days | A writer with taste who can also shoot |
| **Head of Communications** | Distribution off-feed. The group-chat push, the faculty asks, the member email list, SGA and Unity national correspondence, every reply to an inbound question. | Every event's distribution push executed in full — assigned chats and faculty emails sent — 5 days out | 4–5 | Someone who writes like a person, not a flyer, and who actually sends the message |

**Opening in spring** — Director of Alumni Relations · Director of Corporate Partnerships ·
Director of Programming · Chapter Development Lead. Say this out loud now; it costs nothing and
makes the club look like it has a plan rather than empty chairs.

This table is embedded inside the form as section headers, so the form is self-sufficient — §9 of
the package leaves "where the role sheet lives" open and nobody has to leave the form to read it.

### Two things the merges changed, stated plainly

The package argued both of these pairs should stay separate, so the merge is a real trade, not a
cleanup:

- **Marketing & Media is one person doing two jobs that collide on event day** — you cannot run
  the camera and write the caption at the same time. The form pushes this at the applicant in Q8
  rather than hiding it; read those answers closely, and expect this to be the seat you split
  first if the club grows.
- **Guest Relations & Membership is now the largest seat on the board at 7–9 hrs/wk**, and it is
  two opposite funnels: outbound to executives, inbound from students. It was already the seat
  that decided whether events happen. It now also owns the entire student side. If one seat
  quietly ends the club, it is this one — interview it hardest, and have a fallback name.

---

## STATUS 2026-09-17 — BUILT AND LIVE

Ran at 1:16:08 PM, completed 1:16:28 PM, no exceptions. Verified by loading the published form.

- **FORM:** https://docs.google.com/forms/d/e/1FAIpQLSdB66Rh6wklL_LbEbGE9wrnBUdvEirB9uFPxJ9L9Kxmzvba7w/viewform
- **SHORT LINK:** https://forms.gle/44bX4S6dSUKa7hM79
- **EDIT:** https://docs.google.com/forms/d/1xsqdBy1U-oRNpvg9_MiHoRq5VIBZNaejz4RrSFnh3zQ/edit
- **RESPONSES + DASHBOARD + SHORTLIST:** https://docs.google.com/spreadsheets/d/1y3yvNLls0BrWSkNPJ_n0hkK8HgJ_6-QR4elbLqeiJCA/edit

Also recorded in `areas/learning/club-events/state.md`.

**Do not run `buildOfficerApplication` again.** It is not idempotent — a second run creates a
second form and a second spreadsheet.

One cosmetic defect to fix in the Forms UI, ten seconds: the Marketing & Media section header reads
*"5–7 + full event days hrs/wk"*. The source has since been corrected to put the event-day note in
the WHO line, but the live form still carries the awkward version.

### How it was built (superseded — kept because the next person will ask)

Driven in over CDP against the logged-in `kenneth-lionel73` Chrome profile
(`browser-use-agent/profiles/kenneth-lionel73`), because the Claude-in-Chrome extension was not
connected. Already done, no need to redo any of it:

- The builder is appended to **Code.gs** in the existing project *The Journey - Exit Survey*,
  saved to Drive (30,726 chars: officer builder first, exit survey below it, untouched).
- `buildOfficerApplication` is declared first **on purpose** — the IDE defaults its Run selector to
  the first function declaration in the file, and the Run selector is currently set to it.
- **Run has been clicked. Apps Script threw "Authorization required" and that dialog is open.**

**The consent is Kenneth's click, not an automation step.** Granting a script access to Drive,
Forms and Sheets is a permission decision. The dialog is waiting in that Chrome window:

1. **Review permissions**
2. Pick **kenneth.lionel73@gmail.com**
3. **Advanced → Go to The Journey - Exit Survey (unsafe)**
4. **Allow**

That warning appears for every unpublished personal Apps Script; it is asking whether you trust
code you put there yourself. The scopes are Forms, Sheets and Drive because the function creates a
form, creates a spreadsheet, and links them.

Correction to an earlier claim in this file: the project was **not** already authorized. The
consent left open on 2026-09-09 in `exit-survey-runbook.md` was never completed, so this is the
first grant on the project — the same four clicks, not a skipped step.

After Allow, it runs and throws a dialog with four URLs — live form, short link, edit URL, response
sheet. **Paste all four into `areas/learning/club-events/state.md`.** They exist nowhere else once
you close that box.

**Do not click Run a second time.** A second run duplicates the form and the sheet; it does not
update them. If the run appears to fail, check Drive for a form named
*Unity Trendsetters — Officer Application (2026–27)* before re-running anything.

### If you want to change the close date first

`OA_CLOSE_DATE` at the top of Code.gs currently reads **Sunday 27 September 2026, 11:59 PM** — the
package's "~10 days after the 09-16 post", which is my guess, not your decision. It appears in the
form description and the confirmation message. Edit it in the editor before hitting Allow, or fix
those two spots in the Forms UI afterwards. The form is private until you share the link, so
nothing is public either way.

---

## What you get

**The form** — role sheet, then Q1 (name · SHU email · class year · major), Q2 + Q2b (seat, first
and second choice, both dropdowns), Q3–Q8, and a required acknowledgment: *measured on one number,
successor named by March*. Email collection is off and Q1b collects it as a normal field, same as
the exit survey — forcing a Google login costs responses.

**Dashboard tab** — live. Applications, *seats with ZERO first-choice applicants* (red, and the
only number that matters in the first 48 hours), seats with only one, applicants offering 6+
hrs/wk, then seat demand 1st/2nd/reachable, hours distribution, class year, and every Q8 answer
verbatim.

**Shortlist tab** — every applicant with four blank 0–3 score columns (read the sheet · got a yes ·
shipped · week-one plan), an auto TOTAL, and an Interview/Offer/Hold/No dropdown. Rows are
append-only so a score never drifts — **do not delete rows in Responses.**

---

## Then

- **Score Q3 first.** "Did they read the role sheet" eliminates half the field before you read
  anything else. It is the cheapest filter on the form.
- **Interview Guest Relations & Membership and Marketing & Media in person.** Twenty minutes each.
  Neither is legible from a form — one is a phone manner, the other is a reel.
- **Submit one fake response yourself**, check the Dashboard moves and the Shortlist row appears,
  then delete the test row *before* real applications land. Two minutes.
- **QR, if you want one at a meeting:** `cd areas/unity && uv run --with segno python make-qr.py <short-url>`

## Still open

- The close date (`OA_CLOSE_DATE` is a placeholder).
- Which seats Kenneth and his co-lead are taking, and whether any are already spoken for. Anything
  spoken for should come out of the Q2 dropdown before the form goes live.
- Whether SGA's charter requires the four officer titles as originally written — merging Secretary
  and Treasurer may not survive contact with the charter. Confirm before publishing.
- The recruitment post copy in §2 of the package still lists eight seats. Rewrite it to six before
  it ships.
