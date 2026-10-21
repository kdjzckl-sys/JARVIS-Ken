---
date: 2026-10-21
agent: hunter
mode: scan
triggered_by: chairman/2026-10-21-executive-brief.md
---

# Hunter Brief — 2026-10-21: Citi 2 Days / TD 7 Days / NEA+Bracebridge Outcome

## What this pass did

Three tasks from the chairman dispatch, in order of urgency:

1. **Citi EI closes 10-23 (2 days)** — provided complete submission steps inline below. Packet was already complete in the apply queue; this pass distills the exact sequence so Kenneth opens it once and submits.
2. **TD Securities closes 10-28 (7 days)** — confirmed packet status (complete, essay PDF pre-built at the path below) and provided submission steps.
3. **Bracebridge + NEA 10-16 outcomes** — logged in role files. See below.

No new sourcing this pass. No new packets. The turn budget went entirely to deadline-urgent work.

---

## 1. Citi EI — 2 days remaining

**Status:** Packet complete. ATS PASS (2026-10-12). Reviewer: clean (last reviewed 2026-10-12, revised once). All four short answers are paste-ready in `apply-queue.md`, section 1.

**Closes:** 2026-10-23 11:59 PM ET (re-verified first-party 2026-10-20: Workday CXS req 261000166, `canApply: true`).

**Time:** ~20 min total (Workday account setup included).

**Submission sequence:**
1. Open: https://citi.wd5.myworkdayjobs.com/Citi_Early_Careers_Events_Site/job/New-York-New-York-United-States/Early-ID-Program---Markets--Sales---Trading---Fall-2026---New-York-City_261000166
2. Confirm the req is still `canApply: true`. If it 404s, the window closed early — stop.
3. Create or log in to a Citi Workday account (hunter never creates accounts).
4. Upload `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf`.
5. Paste the four short answers from `apply-queue.md` §1. They are verbatim-ready; trim if a field caps length.
6. GPA: **3.9 / 4.0**. Expected graduation: **May 2029**. Major: **BS Mathematical Finance, Stillman School of Business, Seton Hall University**.
7. EEO and work-auth fields: answer yourself.
8. **Do not use a second Early ID slot on a Banking-track req.** The other seven live Early ID reqs are all IB-track and fail the S&T-only rule (2026-10-11). Markets only.
9. After submit: set `applied: 2026-10-23` on `areas/career/roles/citi-early-identification.md`.

**Referral angle:** `dirk-willer.md` (MD, Global Head of Macro Strategy, Citi). Cold, never touched. Extro's queue is saturated — if one ask goes out this month, flag this to extro and it goes out *after* the application is in. A note saying "I just submitted" is a stronger opener than a cold ask before submission.

---

## 2. TD Securities — 7 days remaining

**Status:** Packet complete. ATS PASS (2026-10-14). Reviewer pass recorded. Essay PDF pre-built and confirmed at path below.

**Closes:** 2026-10-28 11:59 PM ET (re-verified first-party 2026-10-20: Workday CXS R_1515362, `canApply: true`). **Last safe evening: 10-27.**

**Time:** ~12 min.

**Submission sequence:**
1. Locate the pre-built essay PDF: `C:\Users\lionelke\Downloads\applications-2026-10\Lionel, Kenneth - TD Invest in Success Essay.pdf` (287–294 words, slop score 0.0). Confirm it opens and the text layer reads. If you changed any word, edit the `.docx` beside it, re-export, keep under 300.
2. Open: https://td.wd3.myworkdayjobs.com/TD_Bank_Careers/job/New-York-New-York/XMLNAME-2027-Invest-in-Success-Program--New-York-_R_1515362
3. Create or log in to a TD Workday account.
4. Upload `C:\Users\lionelke\Downloads\resume-2026-08\Lionel, Kenneth Resume - S&T.pdf` as the primary file.
5. **Attach the essay PDF as a SECOND file in the Resume/CV slot.** This is a hard posting requirement (verbatim: "please attach as secondary document under 'Resume/CV' to application"). Do not paste it in a text box — it goes as an attached file.
6. Short answers from `apply-queue.md` §2: auth, sponsorship, graduation (May 2029), class year (Sophomore, Class of 2029), GPA (3.9), area of interest (Global Markets / Sales & Trading).
7. Optional adversity sentence: Hunter has no facts and will not write it. If it applies to you, two honest sentences, cut from the "Both projects taught me" paragraph. If not, leave it out.
8. After submit: set `applied: 2026-10-28` on `areas/career/roles/td-securities-first-look-invest-in-success.md`.

**Referral angle:** `reid-noch.md` (VP, Sales & Trading, TD Securities). Same firm, same division. Send the intro ask *after* the application is in — extro drafts it, not hunter. One ask only (extro's queue is saturated).

---

## 3. Bracebridge Capital + NEA — 10-16 outcomes logged

### Bracebridge Capital — 2027 Sophomore Winternship

**Outcome: NOT APPLIED. Clean kill.**

- Kenneth's decision 2026-10-12 ("no bracebridge"), before the deadline.
- Role was at `status: killed` from 10-12 onward.
- Greenhouse API confirmed the posting came down on 10-16 after the 12PM ET close.
- No packet was ever submitted. This is not a missed window — it was a deliberate firm-level call.
- Role file updated 2026-10-21; no further action needed.

### NEA Undergraduate Fellowship

**Outcome: SUBMISSION STATUS UNKNOWN.**

- Deadline: 2026-10-16 11:59pm PT. Role status: `closed`. `applied:` field: **empty**.
- No `applied:` timestamp exists. Hunter does not read the inbox — this is the same blind spot that let PGIM and Blackstone BXPE sit unmarked for 22 days after they were submitted.
- The Airtable form questions were never readable without a browser (JS-rendered), which adds ambiguity: the packet was built against NEA's stated criteria, not the actual form questions.
- **Kenneth must confirm:** did the NEA application go in on 10-16?
  - If **yes** → set `applied: 2026-10-16` on `areas/career/roles/nea-undergraduate-fellowship.md` and update `state.md` applied count.
  - If **no** → outcome is missed. Record `closed_reason: missed, no submission` in the role file.
- Role file updated 2026-10-21 with this note.

---

## Board state (unchanged from 10-20)

**Queue:** 5 live (Citi 2d / TD 7d / MS EI ~10d / Evercore ISI 26d / Evercore SA 26d). Cap: 5 / 5.

**Applied count (excluding NEA pending confirmation):** 3 (PGIM 09-21, BXPE 09-21, plus 45 LinkedIn). The "0 submitted through the review folder" line from 10-09 is still technically true — those three were direct applications Kenneth made, not packets the queue produced.

**The board's north star:** Citi tonight. Every other deadline is a luxury compared to a 2-day clock.
