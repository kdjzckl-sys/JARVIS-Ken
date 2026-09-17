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

---

## Brand — the banner is built, the two clicks are yours

**Asset:** `areas/unity/form-header-1600x400.png` — the route-04 lockup (Kenneth's 2026-09-01 pick)
on the Ink ground it was cut for. Composed from `unity-trendsetters-brand/png/
04-current-lockup-reversed.png`, scaled proportionally only. No recolour, no stretch, no effects —
BRAND.md rule 5. The source's own ground samples as `rgb(16,16,20)` = Ink `#101014`, so the lockup
sits on the banner with no seam. Placed at 373 px wide, clear of the 180 px route-04 floor (rule 2)
with clear space many times over (rule 1).

This is a *derived* asset, not a second definition of the lockup. If the mark ever changes, re-run
`render-04.sh` at the brand root and rebuild this banner from the new PNG — do not hand-edit it.

**To apply it (not done — this is the manual step):** in the form editor, palette icon
(*Customize Theme*) → **Header → Choose Image → Upload → Browse** → that PNG.

### The colour finding — worth knowing before you ask for it again

**Google Forms does not accept a custom theme colour.** The Customize Theme panel offers exactly
14 fixed presets and there is no hex field. Read off the live panel:

`#DB4437 #673AB7 #3F51B5 #4285F4 #03A9F4 #00BCD4 #FF5722 #FF9800 #009688 #4CAF50 #607D8B #9E9E9E
#5746E3 #EEEEEE`

Neither Unity Trendsetters colour is in there. Ink `#101014` has no near neighbour — the darkest
presets are blue-grey `#607D8B` and grey `#9E9E9E`, both mid-tone. Gold `#FFD300` is not there
either; `#FF9800` is orange, and orange is not the brand.

So the header image is the only way real brand colour gets onto this form. **Set the banner first**
— Forms then offers additional theme swatches sampled from the header image, which is the one route
to a near-Ink accent. Pick the darkest of those. (Expected behaviour — still unverified, because
the upload never completed. Treat it as a claim to check, not a fact.)

Do **not** set the theme colour to gold even if a sampled gold appears. Forms puts white text on
the theme colour for the Submit button, and BRAND.md's own contrast rule already says Signal is
accent-only and fails on light grounds. Ink carries the theme; the gold lives in the mark.

### Why this wasn't automated — corrected 2026-09-17

An earlier version of this section said the picker "never opened" and called it a dead end. **That
was wrong, and the reason matters more than the conclusion.**

**The picker opens fine.** It renders inside a *same-origin iframe* (`docs.google.com/picker?...`,
747x615, "Select Header / Themes / Photos / Google Drive / Google Images / By URL / Upload"). A
same-origin iframe is **not** a separate CDP target, so it appears in neither `/json/list` nor a
`document.body.innerText` read of the top frame. My detection checked only those two, so it
reported "no picker" while the picker was on screen. The fix is to walk
`document.querySelectorAll('iframe')` recursively and read each `contentDocument`.

Reaching into it works: the Upload tab (`role="option"`) selects, the pane switches to "Browse or
drag a file here", and `input[type=file]` resolves.

**What actually blocks it** is the last step, and it is a real browser rule, not a detection bug:

- `DOM.setFileInputFiles` by `objectId` on that input silently no-ops — `input.files.length` stays 0.
- `input.click()` from JS opens no chooser: Chrome requires a **user gesture** for a file dialog,
  and a scripted click does not carry one. `Page.setInterceptFileChooserDialog` therefore never
  fires `Page.fileChooserOpened` — there is no chooser to intercept.
- The drop-zone path did not resolve either: the Upload pane's elements report zero rects from the
  top frame, so there is no geometry to aim `Input.dispatchDragEvent` at.

**The theme colour did not apply either.** A real click on the `#607D8B` swatch registered but
changed nothing — the published form still computes the default purple `#5746E3` on 43 elements.
Clicks reach these controls (hit-tested) and Google's handlers ignore them. Note the asymmetry:
synthetic clicks *did* drive the Apps Script Save and Run buttons. It is surface-specific, so test,
don't assume, on each new Google surface.

**Net: the form is untouched.** No theme, no header image. The two clicks below are genuinely
manual.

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
