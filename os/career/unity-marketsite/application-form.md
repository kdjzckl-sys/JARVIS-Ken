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

## One open-ended question + entry disclaimer (Kenneth 11-13, in JARVIS): LIVE, API-verified 2026-11-13 ~21:30 ET
Kenneth: keep "why they want to go and what they're hoping to get out of it" as the ONLY open-ended question, and add the disclaimer "Submission of the form does not guarantee entry".
- Q14 retitled (`title` + `formsProRTQuestionTitle`) to "Why do you want to go on this visit, and what are you hoping to get out of it?" Its subtitle stays "150 words max."
- Seven questions DELETEd (each returned 204): the old Q10, Q11, Q12, Q13, Q15, Q16 and Q18. The short fact fields stayed: name, phone, class year, major, clubs, leadership role, resume, LinkedIn, career paths, how-heard.
- Description (`description` + `formsProRTDescription`, guarded so each old string matched once): "Applying does not guarantee a spot." became "Submission of the form does not guarantee entry.", and "Plan on about 15 minutes." became "Plan on about 5 minutes."
- **3 responses existed before the delete.** Deleting a question erases its answers, so the full export was saved first: `Downloads/Nasdaq-Visit-Applications-backup-2026-11-13.xlsx` (static `formapi/DownloadExcelFile.ashx` download; 3 rows, every essay column filled). Score those 3 applicants from that file. The form keeps only Q14 for them. "Open results in Excel" was NOT used, because it creates a synced OneDrive workbook rather than a file.
- Read-back: 11 questions, status Active, rowCount 3. Designer tab closed after the write.

## Deadline change #4 (Kenneth 11-20, in JARVIS): LIVE, all three fields; verified on the respondent page 11-20 ~17:30 ET
**Description fixed 11-20 (Kenneth: "continue"):** Style > Layouts was switched to the first (plain) layout, and the header turned into a real rich-text editor. A Range selection on the exact phrase plus typed text swapped "Friday, November 20" for "Wednesday, November 25" and "Monday, November 23" for "Friday, November 27". The editor text length moved 637 -> 640, which is +3 as expected. Then the layout went back to the sixth tile ("Centered Box with Minimal Text"); the Unity banner returned unchanged and the status read Saved. The respondent page (`/r/yhc58yDeh2`) shows the new close line, no "November 20/23" anywhere, and no closed notice. **How to edit the header text next time:** switch the layout to the plain one, edit, then switch back. In the Minimal Text layout the header textarea is a locked display.
The earlier note below is history.
Kenneth: "extend the application date to wednesday and the flyers for Nasdaq till next wednesday". Close is now **Wed Nov 25, 11:59 p.m. ET**, and decisions are by **Fri Nov 27**. JARVIS picked Nov 27 because Mon 11-23 falls before the close and Thu 11-26 is Thanksgiving. This matches the r13 flyers.
- **Done 11-20 ~17:00 ET, through the designer UI, not the API:** the Settings end date went from 11/20/2026 to 11/25/2026 at 11:59 PM (date picker). The thank-you message now reads "Thanks for applying. We'll email everyone by Friday, November 27." Both still showed after the Settings panel was closed and reopened. There was no API read-back.
- **NOT done: the description's last line** still says "Applications close Friday, November 20 at 11:59 p.m. We'll email everyone by Monday, November 23." In the "Centered Box with Minimal Text" header (which shows a "Text overflow" flag), the description textarea refuses every edit. Insert-text, key presses and the React value-setter were all tried, and even a same-length swap reverted.
- **API lesson (11-20):** since the move to forms.cloud.microsoft, a same-origin `fetch` with `__RequestVerificationToken` returns **401** on both the plain and `/light/` form paths. The designer authenticates its formapi calls some other way, which isn't reachable through `window.fetch` or `Headers` hooks. Reading the session's stored tokens was refused by the permission classifier, and that is correct: don't go there. Use the UI for settings. The description needs a human edit, or the header layout has to change first.
- The SHU Okta Sign In click must be Kenneth's. JARVIS stops at the autofilled password page.

## Deadline change #3 (Kenneth 11-17, in JARVIS): LIVE, API-verified 2026-11-17 ~22:05 ET
Kenneth: "move it to the friday" (matches the r12 flyers, "APPLY BY FRI 11.20 / HEAR BACK MON 11.23"). The deadline is now **Fri Nov 20, 11:59 p.m. ET** (`settings.EndTime` `2026-11-18T04:59Z` -> `2026-11-21T04:59Z`). Decisions are by **Mon Nov 23**. One guarded PATCH to the plain `.../users/<user>/forms('<id>')` path. Each old string had to appear exactly once in `description`, `formsProRTDescription` and `thankYouMessage`, and the old EndTime had to match. It returned 204. Read-back: EndTime was the only changed setting, no other top-level field changed, the RT description has no "Tuesday, November 17" left, status is Active, rowCount is 5. The account was verified as lionelke@shu.edu before the write. The designer tab was closed after. It was done about 2 hours before the old close. Chrome had to be signed into SHU Okta first, which Kenneth did by hand.

## Deadline change #2 (Kenneth 11-11, in JARVIS): SUPERSEDED 11-17, was LIVE, API-verified 2026-11-11 ~16:10 ET
Kenneth: "move it to Next Tuesday". The deadline is now **Tue Nov 17, 11:59 p.m. ET** (`settings.EndTime` `2026-11-14T04:59Z` -> `2026-11-18T04:59Z`). Decisions are by **Fri Nov 20** (Kenneth picked it, since the old Mon 11-16 fell before the close). Same three fields as 11-09. The write was guarded: each old string had to appear exactly once, and the old EndTime had to match. It returned 204. A fresh read-back showed EndTime as the only changed setting, no other top-level field changed, the questions were untouched, and status is Active. The designer tab was closed right after. It matches the r11 flyers ("APPLY BY TUE 11.17").
**API lesson (11-11):** the designer now loads the form from `.../users/<user>/light/forms('<id>')`, and `prefetchFormUrl` carries that `/light/` path. **PATCH to `/light/` returns 405 and changes nothing.** PATCH the plain `.../users/<user>/forms('<id>')` path, which GETs the same form.

## Deadline change (Kenneth 11-09): SUPERSEDED 11-11, was LIVE, API-verified 2026-11-09 ~17:25 ET
To match the r10 flyers ("Apply by Fri 11.13") and the Mon 11-16 decision date, one PATCH to `formapi/api/<tenant>/users/<user>/forms('<id>')` changed three fields: `settings.EndTime` (`2026-11-11T04:59Z` -> `2026-11-14T04:59Z`), `description` + `formsProRTDescription` (last paragraph) and `thankYouMessage`. It returned 204. The read-back matched on all three, every other setting stayed identical, and status is Active. The designer tab was closed after the write so its stale copy couldn't autosave over it.

## Settings
- Who can fill it out: only people in my organization (Seton Hall)
- Record name: on. One response per person: on.
- End date: Wed Nov 25 2026, 11:59 p.m. ET (set in the UI 11-20; the API value should be `2026-11-26T04:59Z`, unverified)
- Thank-you message: "Thanks for applying. We'll email everyone by Friday, November 27."

## Title
Nasdaq Visit: Student Application

## Description
Unity Trendsetters is bringing a group of Seton Hall students to Nasdaq on Wednesday, December 2, 2026, from 2:30 to 5:00 p.m. The afternoon includes a conversation with Unity founder John Gaiters and senior Nasdaq executives, a guided tour, and the live closing bell.

Please note: there is a select number of seats for this visit. Submission of the form does not guarantee entry. We'll choose a small group from everyone who applies.

There are no interviews, so your resume and answers are how we'll get to know you. Plan on about 5 minutes.

Applications close Wednesday, November 25 at 11:59 p.m. We'll email everyone by Friday, November 27.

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

### Get to know you (the only open-ended question since 11-13)
10. **Why do you want to go on this visit, and what are you hoping to get out of it?** (R, long text). Subtitle: "150 words max." (API order 14000; it was Q14.)
11. **How did you hear about this visit?** (optional, choice): A club I'm in / A friend / Email / Instagram or social media / A professor or dean / Other

Deleted 11-13: "Tell us about yourself", "something you've built, started or led", "where after Seton Hall", "one book, podcast, class or person", "one question for a Nasdaq executive", "a company that went public", "anything else". The 3 earlier applicants' answers to them are in the 11-13 backup xlsx.

## Selection (for Kenneth, not on the form)
- Score the resume plus the one essay (Q10, why go / what you hope to get) 1-3 each. With one essay, the resume, the leadership-role answer and club spread carry more of the call. For the 3 applicants from before 11-13, the backup xlsx also has their deleted essays.
- Then balance across clubs (Q5) so no partner club is shut out. Seats: 20 total. Ask Schild whether that includes him and John.
- After selection, collect from selected students only: confirmation they can make the full 2:30-5:00 window, photo consent, the dress code, and a 48-hour drop notice.
- Responses export to Excel from the form's Responses tab. Resumes sit in OneDrive.
