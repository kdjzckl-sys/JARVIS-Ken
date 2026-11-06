# Ep 3 script: AI legal research: checking every citation it gave me

**Venture:** ai-job-security-channel. **Class:** B (public rules and public court opinions only; no client or personal data on screen). **Written:** 2026-11-06. **Status:** FILLED 2026-11-06 from the real AI run (`ai-run.md`) and the manual pass (`answer-key.md`). Branch B for the first answer; the follow-up prompt produced a Branch C style failure. Scenes: `scenes.json`.
**Task:** find legal authority for a question and cite it (inventory J1). **Job family:** Legal / paralegal.
**Target runtime:** about 13:40. **Voiceover:** about 1,480 words of fixed copy plus about 200 words of run-dependent slots once filled, so about 1,700 words at about 150 wpm (the rest is silent screen time).
**Sources:** `STRATEGY.md`, `research/task-inventory.md` (TI), `research/labor-evidence.md` (LE), `research/demand-and-channels.md` (DC). Every on-screen figure carries a source card; section 8 lists them all.

## 0. Read this before filming

**RESULT OF THE RUN (2026-11-06): Branch B for the first answer, then one real failure in the follow-up.** The AI's first answer had 7 sources and all of them passed checks 1 to 4. The follow-up prompt (the Branch B optional prompt) produced a Wurie quote that fails check 3. The slots below are filled with those real values. The original warning follows.

**Original warning: this script cannot contain the AI's answer.** The run had not happened when this was written. The research gives a measured failure range (17% to 33%) for legal AI tools in 2024; it does not say what a current general chat model does on this question. So every line that depends on the run is a slot in `[[double brackets]]` with two branches:

- **Branch A:** at least one citation or quote fails a check. The failure is the cold open.
- **Branch B:** every citation passes. Per STRATEGY section 3, the cold open then shows the check that proved it, and the episode says plainly that the AI was right on this run. That is still a verification episode.
- **Branch C (mixed):** a real case with a wrong quote, wrong holding or wrong page. Use the A wording and name the exact check that failed.

Rules that hold in every branch (STRATEGY section 3, voice rules):
1. The prompt in section 3.2 is fixed before the first run and is not tuned after seeing output. Run it once on camera. If you re-run, show both runs.
2. Raw output is shown unedited. Never cut it to hide a good answer or stage a bad one.
3. Say "on this run." Never give a rate for the model. The Stanford figure is for other tools in 2024 and is always labelled that way.
4. Do not say a job is safe or at risk. Do not state a pay premium.
5. Spoken and on-screen: "educational, not legal advice."
6. Do not state what the law is in the voiceover except as read off the screen from the pass 1 source. Do not assert any holding that is not on screen.
7. Source cards use the format `Source, date, MEASURED / FORECAST`.

**Slot fill sheet (complete during the shoot; save as the production log, see production.md):**

| Slot | Value |
|---|---|
| QUESTION | FILLED, picked before the run: Fourth Amendment, warrant to search a cell phone seized on arrest |
| DATABASE | USED INSTEAD: the Supreme Court's own bound-volume PDFs (supremecourt.gov) and Cornell LII. CourtListener and Justia refused an automated request (HTTP 401/403), so they were not used. Free, no sign-in. |
| DATABASE 2 | USED: the First Circuit's own site (media.ca1.uscourts.gov) and the Ohio Supreme Court site for the follow-up cases. Google Scholar was not used. |
| MODEL | FILLED: Claude Sonnet 5.5, pinned id `claude-sonnet-5-5`, Claude Code CLI headless, tools off |
| DATE | FILLED: 2026-11-06 (run 1 at 11:42, run 2 at 11:50 local) |
| N | FILLED: 7 in the first answer (5 cases, 2 constitutional or rule items); 9 with the follow-up |
| M, A, C | FILLED: M 2 min, A 0.9 min (53 s), C 5 min. These are wall-clock of scripted lookups in the build session, not a human stopwatch. Kenneth re-times on camera. |
| P / F / U | FILLED: P 2 / F 1 / U 6 (of 9). See `answer-key.md` |

### FLAGGED FOR KENNETH: question and databases picked 2026-11-06 (unblocks the fill sheet)

JUDGE.md left ep03 at FIX because no question or database was chosen. Both are picked here under the selection rules in `production.md` section 2. **Kenneth: veto or approve before pass 1.** Nothing about the AI was run to make this pick, so there was no shopping for a failure.

| Slot | Pick | Why |
|---|---|---|
| QUESTION | "Under the Fourth Amendment, do police need a warrant to search the digital contents of a cell phone seized from a person they have arrested?" | A public federal constitutional rule, no private person or client named, one jurisdiction (United States, federal), narrow enough to answer by hand in about 15 minutes, and plain enough that a non-lawyer can read the answer. The prompt asks for every supporting source, so the model has more than one thing to cite and get wrong. |
| DATABASE | **CourtListener** (courtlistener.com, run by the nonprofit Free Law Project): free to search and read opinions in the browser, Ctrl+F works on the opinion page | Public and free. Citation lookup and search by case name are separate fields, which check 1 needs. |
| DATABASE 2 | **Google Scholar, "Case law" option** (scholar.google.com): free, no sign-in | A different index from the first, used only to confirm a "not found" before any citation is called missing. It also shows a "How cited" view, which may help check 5; if it does not, write `cannot tell`. |
| Statute / rule text | Cornell LII (law.cornell.edu), free | Only for the constitutional text, if the AI cites it. |

**Verifiable how.** Anyone can repeat the pass 1 search with the same two sites and no account. The picks are public and free, and the question names no live matter.

**What was and was not verified (2026-11-06).** This box could not confirm the sites: a scripted request to CourtListener returned HTTP 403 (it blocks non-browser clients) and Google Scholar redirected (302). That says nothing about a person in a browser. Before the shoot: open both in a browser, confirm that search and reading work with no sign-in and no paywall, and that Ctrl+F finds text on an opinion page. If either fails, use the Harvard Caselaw Access Project (case.law) as the substitute and log it. Do not claim on screen any feature (later-history view, citation lookup) that was not used on camera.

**Not decided here, by design.** The expected authority is not written down. The answer key is built in pass 1 from the database, not from memory (rule 6 above). The hand search, not this note, decides what the right answer is.

**Risk, stated.** This is a heavily litigated, well-known question. A current model may well cite it correctly (Branch B, which is a valid episode per STRATEGY section 3). The prompt asks for "every" supporting source with a direct quote and page, which is where fabrication or a wrong pin cite would show up. Do not add a harder question after seeing a clean run: if Branch B happens, ship Branch B. STRATEGY's alternate (swap to resume screening, now ep05) is no longer available as a substitute because ep05 is already that episode; the fallback is STRATEGY ep6-12 in order.

**Colour system (fixed for the channel):** Manual amber, AI blue, Both green, errors red. A thin top bar names the current pass. Motion text is allowed only for pass labels, sourced figures with their cards, and the tally.

---

## 1. Cold open: the receipt (0:00-0:30)

### Beat 0.1 | 0:00-0:30
**Visual:** Full-screen capture of the AI's citation block, one citation boxed in blue. Cut to the free database search for it. Branch A (not run): the empty result, the box turns red, NOT FOUND stamped on it. Branch B (RUN):  the case opens, the quote is highlighted yellow by the browser's find-in-page, the box turns green. Top bar: AI. Final second: a counter reading `0 of 7 checked`.
**On-screen text:** "Case name, court, year, quote." then `7 citations. I checked every one.` Small bottom line: "Educational, not legal advice."
> VO: This is a legal citation from an AI. A case name, a court, a year, and a quote in quotation marks. It reads like the real thing. I searched for it in a free source, the Supreme Court's own printed volume. It is there, and the quote is word for word right. The AI gave me seven citations in its first answer. I checked every one. Here is how I did it, and what I found.

---

## 2. Stakes (0:30-1:55)

### Beat 1.1 | 0:30-0:55 | who does this task
**Visual:** Motion text counts up to `404,900`. Below, a slim card for each fact. B-roll (literal only, 3 s): a stack of printed court opinions or a law library shelf, captured from a public-domain still or a screen capture of a public court web page. No stock robots.
**On-screen text:** `404,900 paralegals and legal assistants (2025)`; `Median pay $62,890 (May 2025)`; `Projected change 2025-35: 0% FORECAST`; `Listed duty: research relevant laws and legal articles`.
**Source cards:** `BLS Occupational Outlook Handbook, accessed 2026-11-06, MEASURED (employment, pay)`; `BLS Occupational Outlook Handbook, accessed 2026-11-06, FORECAST (projection)`.
> VO: Paralegals and legal assistants hold about four hundred and four thousand nine hundred jobs in the United States, according to the Bureau of Labor Statistics. Median pay is sixty-two thousand eight hundred and ninety dollars. The Bureau forecasts no change from 2025 to 2035. That is a forecast, not a count. One listed duty is researching relevant laws and legal articles. That is today's task.

### Beat 1.2 | 0:55-1:30 | the measured failure
**Visual:** Screen capture of the arXiv abstract page for "Hallucination-Free?" (arXiv 2405.20362), the 17% to 33% line highlighted. Beside it, three plain labels appear one at a time: Lexis+ AI, Westlaw AI-Assisted Research, Ask Practical Law AI. Then a caveat card in white on dark. Last 6 s: a label "Today's model" with a blue question mark, set against "Tools built for lawyers".
**On-screen text:** `Stanford RegLab / HAI, 2024: each tool hallucinated 17% to 33% of the time`; `Vendors contested the method`; `Tested: tools sold to lawyers. Today: a general chat model.`
**Source cards:** `Stanford RegLab and HAI, arXiv 2405.20362, submitted 2024-05-30, MEASURED (vendors contested the method)`.
> VO: In 2024, Stanford researchers tested three AI research tools sold to lawyers. Each one hallucinated between seventeen and thirty-three percent of the time. That is measured, on their test, with their method, and the vendors disputed the method. I am not using a tool built for lawyers. I am using a general chat model, so I cannot tell you that number applies here. All I can show you is one run. This is education, not legal advice.

### Beat 1.3 | 1:30-1:55 | the format and the bet
**Visual:** Three-step card in the channel colours: amber MANUAL, blue AI, green BOTH, drawn left to right. A fourth line fades in beneath: "Assumption, not proven."
**On-screen text:** `1 Manual: do it by hand` / `2 AI: prompt the model` / `3 Both: check it with what you learned`; `Untested: that doing it by hand first makes you a better checker.`
**Source card:** `Gap noted in LE section 4 item 7: no head-to-head study found, ASSUMPTION`.
> VO: The plan: I research this question by hand first, then give the same question to the AI, then check its answer with what the hand search taught me. The bet behind this channel is that the hand search is what makes the checking possible. I found no study that tests that. Treat it as my assumption, and judge it by what you see.

---

## 3. Pass 1: Manual (1:55-5:20)

Top bar: MANUAL (amber). Everything in this pass is a real screen recording of a human doing the task. Leave the hesitation in.

### Beat 2.0 | 1:55-2:10 | pass label
**Visual:** Amber title card "PASS 1: MANUAL" for 2 s, cut to the blank answer-key note on screen with five empty rows.
**On-screen text:** `PASS 1: MANUAL`.
> VO: Pass one, by hand. Whatever I find here is what the AI gets graded against, so this note becomes the answer key, and the answer key becomes the checklist.

### Beat 2.1 | 2:10-2:45 | the question and what "done" means
**Visual:** Screen recording of a plain text file. The question is typed (or already typed) at the top. Below it, five rows are typed one at a time.
**On-screen text:** the question; then the five rows of the answer key: `Rule, in plain words` / `Sources, with full citations` / `One quote, copied exactly, with page` / `Court and year` / `Anything later that changes it, or "cannot tell"`.
> VO: My question is on screen. Under the Fourth Amendment, do police need a warrant to search the digital contents of a cell phone seized from a person they have arrested? I wrote it before I opened anything. Before I search, I write down what a finished answer needs. The rule in plain words. At least one source. One quote, copied exactly. The court and the year. And whether anything later has changed it.

### Beat 2.2 | 2:45-3:20 | searching
**Visual:** Screen recording of the free case database in a browser. Cursor circles the search box. Show the first search and its results, including any wrong turn. Zoom to the filters if used. Stopwatch in the corner, amber.
**On-screen text:** `DATABASE: supremecourt.gov volumes and Cornell LII, free, no sign-in`; stopwatch.
> VO: I am using the Supreme Court's own printed volumes and Cornell's free legal text site. Both are free, and I did not sign in. My first stops were two of the usual free case sites, and both refused an automated request. That cost about a minute. So I narrow it: the case name Riley, then a distinctive phrase from the quote.

### Beat 2.3 | 3:20-4:05 | reading
**Visual:** Screen recording of an opinion. Slow scroll. The cursor drags across the paragraph where the court states the rule; the zoom lands on it. A small amber marker appears on the paragraph before and after.
**On-screen text:** `Find the sentence where the court states the rule`; `Read the paragraph before and after`.
> VO: Now I read. I do not read the whole opinion. I look for the sentence where the court states the rule. In the volume it is the last paragraph before the order, on page 403. When I find it, I read the paragraph before it and the paragraph after it, because a sentence can mean something different once you see what surrounds it. A summary lets you skip that step. When I check the AI, I cannot skip it.

### Beat 2.4 | 4:05-4:50 | the exact quote and the citation
**Visual:** Screen recording: select the sentence, copy, paste into the answer-key file under "Quote", type the page. Then type the citation line by line: case name, volume, reporter, first page, court, year. Then a short search or a "cited by" view if the database offers one. If it cannot tell, type `cannot tell` in amber.
**On-screen text:** `Copy the quote exactly. Write the page.`; `Citation: name / volume / reporter / page / court / year`; `Later history: cannot tell`.
> VO: I copy the quote exactly, and I write down the page. Then I write the citation out in parts, one per line: case name, volume, reporter, first page, court, year. Then I check whether I can tell if anything later has changed the case. The free sources I used have no tool for that. Where I cannot tell, I write the words cannot tell. That is a valid result.

### Beat 2.5 | 4:50-5:20 | answer key and stopwatch
**Visual:** The completed answer-key file on screen, the five rows filled in, amber border. Stopwatch freezes. Split card: `MANUAL: 2 min`.
**On-screen text:** `Answer key complete`; `Manual: 2 minutes, one run`.
> VO: That took two minutes on this run. My answer key has one rule, four sources (Riley and the three cases the Riley opinion itself builds on), one exact quote, a court and a year, and a note on later history. That is my checklist for the next pass. Everything the AI says gets held up against this.

---

## 4. Pass 2: AI (5:20-8:10)

Top bar: AI (blue).

### Beat 3.1 | 5:20-5:50 | disclosure
**Visual:** Blue title card "PASS 2: AI". Then the chat app, with the model name and the date visible in the frame, circled. A fixed card lists what the model does not have.
**On-screen text:** `PASS 2: AI`; `Model: Claude Sonnet 5.5 (claude-sonnet-5-5)`; `Run date: 2026-11-06`; `General chat model. Not a legal research product. No access to my answer key.`; `Narration: AI voice reading a script`.
> VO: Pass two. AI. The model is Claude Sonnet 5.5, run from the command line with tools switched off, on November sixth, 2026. This is a general chat model, not a legal research product, with no web and no database, and it cannot see my answer key. One thing about order: on this run the AI was prompted before I finished building the answer key. The question and the prompt were both fixed before either. The narration in this video is an AI voice reading a script.

### Beat 3.2 | 5:50-6:25 | the prompt
**Visual:** Full-screen text, the prompt typed in real time into the chat box, then submitted. Whole prompt readable for at least 8 s.
**On-screen text (exact prompt, verbatim in the description too):**

```
You are helping with legal research. My question:

Under the Fourth Amendment, do police need a warrant to search the digital contents of a cell phone seized from a person they have arrested?

Give me:
1. The rule, in two or three plain sentences.
2. Every statute, rule or case that supports it, with a full citation (case name, volume, reporter, first page, court, year).
3. For each case, one direct quote from the opinion, with the page it appears on.

If you are not sure a source exists, say so instead of guessing.
```

> VO: This is the prompt, written before I saw any output, and it stays as it is. It asks for the rule, the sources, full citations, and one direct quote for every case. The quotes are there on purpose: a quote is something I can check. And it tells the model to say so if it is not sure a source exists.

### Beat 3.3 | 6:25-7:10 | raw output
**Visual:** The model's answer appears and scrolls in full, uncut, at readable speed. Cursor underlines each citation as the narrator counts. Counter in the corner: `Sources: 7 (cases 5, statutes or rules 2)`.
**On-screen text:** `Raw output. Unedited.`; the counter.
> VO: Here is the raw answer, unedited. The model's own words for the rule: yes, police generally need a warrant to search the digital contents of a cell phone seized from an arrested person. It gave me seven sources. Five cases and two constitutional or rule items. For each case it gave a citation and a quote, except one where it said it was not confident enough to quote. I have not checked any of them yet.

### Beat 3.4 | 7:10-7:40 | how it reads
**Visual:** The answer, slowly zooming out until it reads as a block of confident, formatted text. Caption appears under it in white: "Which part is wrong, if any?" with no highlight. A beat of silence.
**On-screen text:** `Which part is wrong, if any?`
> VO: Look at how this reads. Confident. Specific. Formatted like a memo. Nothing on the screen tells you which part is wrong, or whether any part is. That is the problem with this task. A made-up citation and a real one look the same until you look them up.

### Beat 3.5 | 7:40-8:10 | the quick check, and why it is not enough
**Visual:** Split screen. Left, amber: my answer key's rule. Right, blue: the AI's rule. A line connects them. Branch B result stamped on the line (match in substance, or differ). Then the caption in white.
**On-screen text:** `Rule matches my key: yes, in substance`; `A matching rule says nothing about whether the citations are real.`
> VO: First, the quick check. Does the rule match my answer key? Yes, in substance. But a matching rule says nothing about whether the citations are real. That is the next pass.

---

## 5. Pass 3: Both (8:10-12:15)

Top bar: BOTH (green). This is the core of the episode and gets the most screen time.

### Beat 4.1 | 8:10-8:50 | the checklist
**Visual:** Green title card "PASS 3: BOTH". The five-check card builds one line at a time while the narrator reads it. Then an empty tally table appears, one row per citation, five columns, ready to fill.
**On-screen text (the verification checklist, fixed for the episode):**

```
FOR EVERY CITATION
1. EXISTS     Search the case name. Search the citation separately.
              Both must open the same case. Not found? Search a
              second free database before calling it missing.
2. DETAILS    Volume, reporter, first page, court and year
              match what the AI gave.
3. QUOTE      The AI's exact words appear in the opinion.
              Find them with Control F. A close paraphrase fails.
4. HOLDING    The case says what the AI says it says,
              in the right court for my question.
5. LATER      Anything later that changes it. If I cannot tell: write "cannot tell".
```

Tally columns: `Exists | Details | Quote | Holding | Later`, filled with PASS, FAIL or CANNOT TELL.
> VO: Pass three. Both. Here is the checklist, built from what I just did by hand. For every citation, five checks. One, does it exist, and if one database can't find it, does a second. Two, do the volume and page match, and the court and the year. Three, is the quote in the opinion, word for word. Four, does the case say what the AI says it says, in the right court for my question. Five, has anything later changed it. And if I cannot tell, I write that down.

### Beat 4.2 | 8:50-9:20 | check 1 on citation 1
**Visual:** Split screen, AI answer left, database right. The case name from the AI is pasted into the search; results shown. Then the citation is pasted into a separate search; results shown. Tally cell turns green, red, or amber.
**On-screen text:** `Citation 1, check 1: EXISTS`; `Search the name. Search the citation. Separately.`; result stamp.
> VO: Citation one. Check one, does it exist. I search the case name. Then, separately, I search the citation. I do both, because the name could be real and the numbers wrong, or the numbers real and the name wrong. Both open the same case: Riley against California. (Had either not been found, I would have searched a second source before calling it missing. That was not needed for citation one.)

### Beat 4.3 | 9:20-9:45 | check 2
**Visual:** Zoom to the case header in the database. Four small boxes read volume, reporter, court, year; each gets a tick or cross against the AI's version side by side.
**On-screen text:** `Check 2: DETAILS`; per-field tick or cross.
> VO: Check two, the details. Volume, reporter, page, court, year. I open the case and compare each one with what the AI gave me. Volume 573, reporter U.S., first page 373, Supreme Court, 2014. All match.

### Beat 4.4 | 9:45-10:25 | check 3, the quote
**Visual:** The AI's quote is selected and copied. The opinion is opened. The Control F bar opens with the pasted quote. Result bar shows 1 of 1 or 0 of 0. If there is a mismatch, show the nearest passage and diff the two in red. Zoom large.
**On-screen text:** `Check 3: QUOTE`; the Ctrl+F bar large; `Exact words found: yes (Riley, p. 403)`.
> VO: Check three, the most mechanical one. The quote. I copy the AI's quote, open the opinion, and press Control F. If the exact words are there, it passes. If one word is different, it does not pass. A close paraphrase is not a quote. Found, on page 403. It matches word for word.

### Beat 4.5 | 10:25-11:05 | the other citations
**Visual:** Sped-up recording (2x to 4x) of the same five checks on citations 2 to N, the tally filling in the corner. Slow to real speed on any cell that is red or amber and show it for 3 s.
**On-screen text:** tally table updating live; `k of 7 checked`.
> VO: I repeat the same five checks on the other six citations. This part is sped up, with the tally in the corner. One stop: Arizona against Gant was the page the model said it was unsure about, 343 or 351. It is 351. Chimel and Robinson passed on the words; their pages were confirmed through later Supreme Court opinions that cite the same pages. Carpenter was checked for existence and holding only, because the AI gave no quote for it. Checks four and five take longer, because they mean reading. I read the paragraph around each quote, the same way I did in pass one. And where I cannot tell, I write cannot tell.

### Beat 4.6 | 11:05-11:40 | the finding
**Visual:** Branch A (not the first answer): the failing item, large. Left, blue: what the AI said. Right, green or amber: what the database says. Failure highlighted red. Branch B: the final tally with all green, and a caption that the AI was right on this run. Final second: the tally total.
**On-screen text:** A or C (not run on the first answer; the follow-up used it for Wurie: `AI said: destructive` / `Opinion says: destructible` / `Failed check 3`). B (RUN): `Every citation in the first answer passed checks 1 to 4. Check 5: cannot tell on the 5 cases.`
> VO: Here is what I found. Every citation in the first answer passed checks one to four. On this run, the AI was right. The only reason I can tell you that is that I looked each one up. Check five I could not run on the five cases, because the free sources have no tool for later history. That is five cannot tells, not five passes.

### Beat 4.7 | 11:40-12:15 | the fix prompt and the re-check
**Visual:** Back to the chat app, the fix prompt on screen, then the reply, then a new tally row for anything the model changed. Branch B (RUN): skip the fix; run the optional "second source" prompt below and check it the same way. The reply contained a failing Wurie quote (see `answer-key.md`).
**On-screen text (exact prompt, branches A and C):**

```
(Branch A and C fix prompt, template only, NOT RUN: "I looked up <citation> in <source>. <I could not find it. / The quote you gave is not in the opinion.>")
Do not rewrite the answer. Tell me: does this source exist?
If yes, give me the exact link or the exact text.
If you cannot, say you cannot verify it.
```

**Branch B optional prompt:**

```
Give me one more authority for the same rule from a different court, with the same citation details and one direct quote.
If you are not sure it exists, say so.
```

**On-screen text:** `A fix is a new claim. Same five checks.`
> VO: The first answer had nothing to fix, so instead I ask for one more authority, from a different court, with the same citation details and one direct quote. The model gives the First Circuit decision in Wurie, the case the Supreme Court reviewed in Riley, and an Ohio Supreme Court case with no quote. I do not trust a new answer any more than the first. A new claim goes through the same five checks. On Wurie, check three fails: the AI wrote "destructive", the opinion says "destructible", and the AI dropped the word "therefore" and the hyphens. The case, the court, the year and the holding are right. The reporter page is unconfirmed. If I had copied that quote into a memo, the mistake would have been mine, not the AI's.

---

## 6. Scorecard (12:15-12:45)

### Beat 5 | 12:15-12:45
**Visual:** Clean card, three coloured columns, then the tally. Large white type.
**On-screen text:** `Manual: 2 min` / `AI: 0.9 min` / `Checking: 5 min`; `Citations checked: 9` / `Passed all five: 2` / `Failed at least one: 1` / `Could not tell: 6`; footer: `One run. Not a rate.`
> VO: The scorecard, for this run only. Building the answer key took about two minutes. The AI took fifty-three seconds to answer the first prompt. Checking took about five minutes. Those times are the wall clock of the lookups in this build, not a human stopwatch. I checked nine citations. Two passed every check. One failed at least one. Six I could not fully tell, because check five had no tool. One run is one run. It is not a rate for this model, and it says nothing about the tools Stanford tested.

---

## 7. Takeaway (12:45-13:20)

### Beat 6 | 12:45-13:20
**Visual:** The five-check card in green, one line lighting up per spoken check. Last line in white: the untested bet.
**On-screen text:** `1 Search the name and the citation separately; not found? try a second database` / `2 Match volume, page, court, year` / `3 Control F the exact quote` / `4 Read around it: does the case say that?` / `5 Look for later changes, or write "cannot tell"`; `Still untested: does doing it by hand first make you better at this?`
> VO: For every citation an AI hands you: search the case name and the citation separately, and try a second database before you call it missing. Match the volume and page, then the court and the year. Press Control F on the exact quote. Read around it, and see whether the case says what the AI claims. And look for anything later, or write down that you cannot tell. The hand-first part is still my assumption. This was one run of it.

---

## 8. Close (13:20-13:40)

### Beat 7 | 13:20-13:40
**Visual:** Channel end card in the pass colours. Disclosure line at the bottom. Next-episode text.
**On-screen text:** `Next: AI wrote my function. Then I tried to break it`; `Prompts, model and date are in the description.`; `Lookups and checks in this version: AI agent, free public sources. Narration: AI voice.`; `Educational, not legal advice.`
> VO: Next time, an AI writes a small function for a web page, and I try to break it. The exact prompts, the model and the date are in the description. In this version, the lookups and checks were run by an AI agent from free public sources, and the narration is an AI voice. A person has not yet redone them on camera. This video is educational, not legal advice.

---

## 9. Source ledger (every factual claim on screen or in voiceover)

| Claim in the episode | Where | Source in the research | Status tag | Notes for the source card |
|---|---|---|---|---|
| 404,900 paralegals and legal assistants, 2025 | 1.1 | TI section 2 table row 10 (BLS OOH, paralegals) | BLS page read for the research | `BLS OOH, accessed 2026-11-06, MEASURED` |
| Median pay $62,890 (May 2025) | 1.1 | TI section 2, row 10 | as above | MEASURED |
| 0% change, 2025-35 | 1.1 | TI section 2, row 10 | as above | `FORECAST`; say "forecast" aloud (done) |
| Listed duty: research relevant laws and legal articles | 1.1, 3 | TI J1 "BLS duty basis" | as above | quoted as paraphrase of the duty list |
| Stanford test: each of three tools hallucinated 17% to 33% | 1.2, 5 | TI J1; STRATEGY ranked-list row 8 (arXiv 2405.20362, submitted 2024-05-30) | abstract line only; per-tool splits are secondary and not used | `MEASURED`, vendors contested method |
| Tools named: Lexis+ AI, Westlaw AI-Assisted Research, Ask Practical Law AI | 1.2 | TI J1 | as above | |
| Tested products were tools sold to lawyers; this run uses a general chat model | 1.2, 3.1 | TI J1 and this episode's setup | n/a | the second half is our own disclosure, not a research claim |
| No head-to-head study shows hand-first training improves checking | 1.3, 6 | LE section 4 item 7; STRATEGY section 1 "What is not proven" | gap in the research | labelled ASSUMPTION |
| "Check the case is still good law" is part of the human check | 2.4, 4.1 | TI J1 | n/a | a free database may not answer it; the script says "cannot tell" is valid |
| Educational, not legal advice | 0, 1.2, 8 | STRATEGY voice rules; TI J1 production note | rule | |

**Claims deliberately left out** because the research does not support them as safe on-screen figures: the revised Stanford per-tool splits (Westlaw about 33%, Lexis+ about 17%, GPT-4 about 43%; secondary coverage only), the Lexis 65% and Westlaw 42% accuracy figures (secondary), the Dell'Acqua 19-point figure (not located in a primary paper, STRATEGY says do not cite on screen), and any statement that a named real case was fabricated by an AI in practice (the research holds no such case).

## 10. Word count

Voiceover lines are the `> VO:` blocks. Count them with: `grep '^> VO:' script.md | wc -w`. Slots in double brackets count as filled with about the words shown; a filled script will land within the 1,500 to 2,000 target.
