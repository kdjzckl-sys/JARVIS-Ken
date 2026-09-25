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

## Brand — banner APPLIED, theme colour still off-brand

**Asset:** `areas/unity/form-header-1600x400.png` — the route-04 lockup (Kenneth's 2026-09-01 pick)
on the Ink ground it was cut for. Composed from `unity-trendsetters-brand/png/
04-current-lockup-reversed.png`, scaled proportionally only. No recolour, no stretch, no effects —
BRAND.md rule 5. The source's own ground samples as `rgb(16,16,20)` = Ink `#101014`, so the lockup
sits on the banner with no seam. Placed at 373 px wide, clear of the 180 px route-04 floor (rule 2),
clear space many times over (rule 1). 1600x400 = 4:1, which is the header ratio, so nothing crops.

**STATUS: the banner is LIVE on the form.** Verified on the published page — a 641x161 header
served from `docs.google.com/forms-images-rt/...`, and visually confirmed by screenshot: full ink
panel, white `unity.` wordmark, gold script and gold dots. It went in via `DOM.setFileInputFiles`
on the picker's `input[type=file]`; an earlier check wrongly reported failure because it looked
only for `<img>` tags and Forms renders the header as a CSS `background-image`.

**STATUS: the theme colour is WRONG and is a manual fix.** On accepting the header, Forms
auto-derived a palette *from the image* and picked orange: Submit button `#E04500`, page background
`#FFF0D9`. That is Forms sampling the gold and pushing it out of the palette — exactly what
BRAND.md rule 5 forbids. It is not the brand gold `#FFD300` and not Paper `#FAF7F0`.

**To fix (2 clicks, yours):** palette icon → **Color** → pick a swatch. The panel offers only 14
fixed presets, no hex field:

`#DB4437 #673AB7 #3F51B5 #4285F4 #03A9F4 #00BCD4 #FF5722 #FF9800 #009688 #4CAF50 #607D8B #9E9E9E
#5746E3 #EEEEEE`

Neither Unity colour is among them. **`#607D8B` (blue grey) is the darkest neutral and the closest
thing to Ink on offer** — that is the recommendation. `#9E9E9E` is the lighter alternative. Then set
**Background** to the neutral `#F6F6F6` rather than the cream it currently carries.

Do **not** pick an orange or a gold for the theme colour. Forms puts white text on it for the
Submit button, and BRAND.md's own contrast rule already says Signal is accent-only and fails on
light grounds. Ink carries the theme; the gold lives in the mark.

**Why the colour could not be automated:** theme swatch clicks register on the element and change
nothing — confirmed twice, including with the Chrome window raised to the OS foreground so
`document.hasFocus()` stayed true. The header upload worked; the swatches do not. Surface-specific,
inside the same panel.

### CDP notes worth keeping

- **The picker is in a same-origin iframe** (`docs.google.com/picker?...`), which is NOT a separate
  CDP target — it appears in neither `/json/list` nor a top-frame `innerText` read. Walk
  `document.querySelectorAll('iframe')` recursively and read each `contentDocument`. An earlier
  version of this file called the picker a dead end purely because of that detection gap.
- **Google overlays open from `element.focus()` + a real Enter keydown**, not from clicks. The
  Customize Theme button is a **toggle** — an even number of presses leaves it closed, which reads
  identically to "it never opened". Poll the state between presses.
- **Window focus matters.** `Page.bringToFront` activates the tab but does not raise the OS window;
  a CDP click into a non-foreground window made `document.hasFocus()` flip to false. Raise the
  window with Win32 `SetForegroundWindow` first.
- Clicks themselves are fine — hit-tested, listeners fire. Apps Script's Save/Run respond to plain
  synthetic clicks; Forms' theme swatches respond to nothing. Test per surface, never generalise.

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

---

## 2026-09-18 19:06 — CLOSE DATE MOVED to Wednesday 23 September 2026, 11:59 PM

Was Sunday 27 September. Changed on Kenneth's instruction. Verified on the live published form:
the description now reads `Applications close Wednesday 23 September 2026, 11:59 PM`, and the
string "27 September" appears nowhere on the page. All seven items and the availability grid
survived intact.

**Done surgically, NOT by re-running the builder.** `rebuildOfficerApplicationShort()` is what
normally writes the description and the confirmation message, but it wipes every item — running it
would have deleted the availability grid added earlier today. Instead `setCloseDate()`
(`areas/unity/close-date.gs`, prepended to Code.gs and now the first declaration, so the IDE's Run
selector defaults to it) sets `form.setDescription()` and `form.setConfirmationMessage()` directly.
FormApp only, idempotent, no new OAuth scope, no consent prompt.

Both source constants were updated in the same pass so a future rebuild produces the right date:
`SHORT_CLOSE` (used by the live short form) and `OA_CLOSE_DATE` (the old eight-question builder).
Two occurrences swapped, zero left behind.

**The confirmation message was rewritten, because the old one became wrong.** It said "we will
reach out about next steps before <close date>" — with the close on the 23rd and interviews on the
28th/30th, that promised contact before a date that now precedes the interviews. It now reads:
*"Got it. Applications close Wednesday 23 September 2026, 11:59 PM. Interviews are Monday the 28th
or Wednesday the 30th — we email you an invite."* The builder's template was updated to match.

### THE FORM DOES NOT CLOSE ITSELF

`isAcceptingResponses()` is **true** and there is no time-based trigger anywhere in the project —
`newTrigger` appears nowhere in Code.gs. The date is copy, not a mechanism. **Someone has to flip
"Accepting responses" off in the Forms UI on the night of the 23rd**, or a late applicant submits
and either gets ghosted or blows up the schedule. Automating it needs a ScriptApp trigger, which
adds a scope and therefore a consent prompt — worth doing, but it is a click Kenneth has to make.

### What this fixed for free

The earlier flag stands resolved: applications now close Wednesday the 23rd with the first
interview Monday the 28th, so there are five days to read responses and assign slots. The previous
setup closed Sunday 11:59 PM with the first interview at 8 AM Monday and no read day at all.

The cost is a shorter application window — five days from today, fewer if the post slips. That is
the trade and it was Kenneth's call.

---

## 2026-09-25 — CLOSE DATE EXTENDED to Sunday 27 September 2026, 11:59 PM

Extended from Wed 23 on Kenneth's instruction. Edited directly in the Forms editor (description +
Settings → Presentation → confirmation message), not via Apps Script. Verified on the public
`forms.gle/44bX4S6dSUKa7hM79`: every close line reads Sunday 27, and the form is accepting responses.
It had stayed open after the 23rd with nobody flipping it off. 4 responses in at the time of the change.

`close-date.gs` CLOSE constant updated to match. `SHORT_CLOSE` / `OA_CLOSE_DATE` already said Sunday 27.

**Still true: the form does not close itself.** Forms now has a native *Published → Set close date or
response limit* control. Automation could not open it; it's a 10-second manual click.
The confirmation message still promises Mon 28 / Wed 30 interviews, so Monday has no read day again
(same trade the 09-18 note flagged the other way).
The role page (`site/index.html`, artifact 3TpJ7GrE9ZeDGzqPzrnhVy) still says Wed 23 and its countdown
reads "now closed". It was NOT republished, because a republish ships the page PRIVATE and would break the shared link.
