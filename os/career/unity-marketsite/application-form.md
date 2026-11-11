# Nasdaq MarketSite visit: student application form (Microsoft Forms)

Built 2026-11-05 at Kenneth's request. This is the source of truth for the live form's wording. If the form changes, change this too.

**Event (from Erica Bartsch, Nasdaq, 2026-11-04):** Wed Dec 2 2026, 2:30-5:00 p.m. ET, Nasdaq MarketSite, 4 Times Square. Up to 20 people. Program: remarks from John Gaiters plus Nasdaq execs, a MarketSite tour, the live closing bell and podium photos. It replaces the cancelled Nov 9 campus Journey.

**Live form:** built 2026-11-05 in Kenneth's SHU Microsoft Forms (`lionelke@shu.edu`), titled "Nasdaq MarketSite Visit: Student Application". Form id `InzwUbdT30S5fKEyYdcQdR2ePvdN5_pAivxt8WG-2ZFUMVZNNVc5RkQ5OU5TNlhYQjREREwxUjRIWC4u`. All 18 questions, the settings and the end time (`2026-11-11T04:59Z` = Nov 10, 11:59 p.m. ET) were verified by reading them back from the form API. Resumes go to the OneDrive folder Forms created for it.

**Build method (reusable):** the designer saves through `forms.cloud.microsoft/formapi/api/<tenant>/users/<user>/forms('<id>')/questions`. A same-origin `fetch` from the designer tab works with header `__RequestVerificationToken: OfficeFormServerInfo.antiForgeryToken`. POST creates a question; PATCH edits one. Create one question of each type in the UI first to capture its `questionInfo` (the FileUpload type also makes the OneDrive folder). Reload the designer afterwards so its stale copy can't overwrite the API writes.

**Do not distribute the link until Dean Schild has confirmed Dec 2 with Erica.** As of 11-05 he had only said he'd "coordinate with the club leaders and get back to you."

## Kenneth's calls (2026-11-05)
- No logistics checks on the form: the availability, photo-consent and attendance-commitment questions were cut. Handle them with selected students after selection.
- A limited-seats disclaimer goes in the description.
- More get-to-know questions, because there are no interviews.

## Kenneth's calls (2026-11-05, afternoon)
- **Résumés are for selection only.** No opt-in to share them with the co-sponsors, even though the 11-03 "Next Steps" email to Jabarin/Stanway/Boateng floated one. Never pass a résumé to a club.
- **Entrepreneurship Club** is added to Q5.
- **Unity banner on.** Style = layout "Centered Box with Minimal Text" (API `SmallCard`), custom image `areas/unity/form-header-1600x400.png`, so the wordmark sits as a header on the card and the title is beneath. Forms set the accent to #131313 (black buttons). "Paper" stretched the banner across the whole background and hid it behind the card; "Stacked Card" covered it with a grey title box. Both were rejected.
- Pre-send checks closed: "Black Men of Standard" is the club's own spelling (Brown-Height's 11-03 thread, plus SHU's Campus Belonging & Community Committee mailing of 11-04). Nov 10 / Nov 13 conflict with nothing Kenneth told Schild (his 09:32 reply names no date). STILL OPEN: Schild confirming Dec 2 with Erica (his last word was 11-05 07:32, "Let me coordinate with the club leaders and get back to you").
- Held distribution email: `distribution-draft.md`.

## Rules the copy follows
- **No location, and never the word "MarketSite"** (Kenneth, 11-05 PM). Applied to the live form (title + description, plain and rich-text fields, API-verified: 0 matches across the form and all 18 questions) and to `distribution-draft.md`. The OneDrive résumé folder Forms created still carries the old title; applicants never see it.
- The form names no Nasdaq executive. Erica's email carries a Nasdaq internal-use footer, so the public copy says "senior Nasdaq executives."
- No Nasdaq logo, wordmark or colour (Unity rule).
- The resume upload forces the form to "Only people in my organization can respond." That's fine, because every partner club is SHU. Files land in Kenneth's SHU OneDrive under `Apps/Microsoft Forms/<form title>/`.

## Deadline change #2 (Kenneth 11-11, in JARVIS): LIVE, API-verified 2026-11-11 ~16:10 ET
Kenneth: "move it to Next Tuesday". The deadline is now **Tue Nov 17, 11:59 p.m. ET** (`settings.EndTime` `2026-11-14T04:59Z` -> `2026-11-18T04:59Z`). Decisions are by **Fri Nov 20** (Kenneth picked it, since the old Mon 11-16 fell before the close). Same three fields as 11-09. The write was guarded: each old string had to appear exactly once, and the old EndTime had to match. It returned 204. A fresh read-back showed EndTime as the only changed setting, no other top-level field changed, the questions were untouched, and status is Active. The designer tab was closed right after. It matches the r11 flyers ("APPLY BY TUE 11.17").
**API lesson (11-11):** the designer now loads the form from `.../users/<user>/light/forms('<id>')`, and `prefetchFormUrl` carries that `/light/` path. **PATCH to `/light/` returns 405 and changes nothing.** PATCH the plain `.../users/<user>/forms('<id>')` path, which GETs the same form.

## Deadline change (Kenneth 11-09): SUPERSEDED 11-11, was LIVE, API-verified 2026-11-09 ~17:25 ET
To match the r10 flyers ("Apply by Fri 11.13") and the Mon 11-16 decision date, one PATCH to `formapi/api/<tenant>/users/<user>/forms('<id>')` changed three fields: `settings.EndTime` (`2026-11-11T04:59Z` -> `2026-11-14T04:59Z`), `description` + `formsProRTDescription` (last paragraph) and `thankYouMessage`. It returned 204. The read-back matched on all three, every other setting stayed identical, and status is Active. The designer tab was closed after the write so its stale copy couldn't autosave over it.

## Settings
- Who can fill it out: only people in my organization (Seton Hall)
- Record name: on. One response per person: on.
- End date: Tue Nov 17 2026, 11:59 p.m. ET (API `2026-11-18T04:59Z`)
- Thank-you message: "Thanks for applying. We'll email everyone by Friday, November 20."

## Title
Nasdaq Visit: Student Application

## Description
Unity Trendsetters is bringing a group of Seton Hall students to Nasdaq on Wednesday, December 2, 2026, from 2:30 to 5:00 p.m. The afternoon includes a conversation with Unity founder John Gaiters and senior Nasdaq executives, a guided tour, and the live closing bell.

Please note: there is a select number of seats for this visit. Applying does not guarantee a spot. We'll choose a small group from everyone who applies.

There are no interviews, so your resume and answers are how we'll get to know you. Plan on about 15 minutes.

Applications close Tuesday, November 17 at 11:59 p.m. We'll email everyone by Friday, November 20.

## Questions (R = required)

### About you
1. **Full name, as it appears on your photo ID** (R, text). Subtitle: "We share the guest list with Nasdaq before the visit."
2. **Cell phone number** (R, text)
3. **Class year** (R, choice): Freshman / Sophomore / Junior / Senior / Graduate student
4. **Major(s) and minor(s)** (R, text)
5. **Which of these organizations are you part of? Select all that apply.** (R, multi-select): Unity Trendsetters / High Finance Club / Hall Street Fund / ALPFA / Black Men of Standard / Entrepreneurship Club / None of these, plus an Other option. (Entrepreneurship Club added 11-05 PM, Kenneth: it co-sponsored the original Nov 9 plan.)
6. **Do you hold an officer or leadership role in any student organization? If so, which one and what role?** (optional, text)
7. **Upload your resume** (R, file upload, 1 file, 10 MB, Word or PDF). Subtitle: "PDF preferred."
8. **LinkedIn profile URL** (optional, text)
9. **Which career paths interest you most right now? Select all that apply.** (R, multi-select): Sales & Trading / Investment Banking / Asset or Wealth Management / Equity Research / Private Equity or Venture Capital / Fintech / Entrepreneurship / Consulting / Accounting / Still exploring, plus an Other option

### Get to know you
10. **Tell us about yourself. Who are you outside of your resume?** (R, long text). Subtitle: "150 words max."
11. **What's something you've built, started or led that you're proud of? What was your part in it?** (R, long text). Subtitle: "150 words max."
12. **Where do you see yourself after Seton Hall, and what's pulling you in that direction?** (R, long text). Subtitle: "150 words max."
13. **What's one book, podcast, class or person that changed how you think about business or markets? What did you take from it?** (R, long text). Subtitle: "100 words max."
14. **Why do you want to go on this visit, and what do you want to walk away with?** (R, long text). Subtitle: "150 words max."
15. **Nasdaq's listings team works with companies deciding where and when to go public. What's one question you'd ask a Nasdaq executive, and why that one?** (R, long text). Subtitle: "100 words max."
16. **Pick a company that went public in the last two years, or a market story you've followed closely. What happened, and why does it matter?** (R, long text). Subtitle: "150 words max."
17. **How did you hear about this visit?** (optional, choice): A club I'm in / A friend / Email / Instagram or social media / A professor or dean / Other
18. **Anything else we should know about you?** (optional, long text)

## Selection (for Kenneth, not on the form)
- Score the resume plus Q10-Q16 1-3 each (24 max). On Q15, a specific question that only Nasdaq could answer beats a generic one. Q16 rewards a real point of view over a summary. Q11 is the best single signal of initiative.
- Then balance across clubs (Q5) so no partner club is shut out. Seats: 20 total. Ask Schild whether that includes him and John.
- After selection, collect from selected students only: confirmation they can make the full 2:30-5:00 window, photo consent, the dress code, and a 48-hour drop notice.
- Responses export to Excel from the form's Responses tab. Resumes sit in OneDrive.
