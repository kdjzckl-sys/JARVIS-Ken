# Ep 3 clips: AI legal research: checking every citation it gave me

**Cut from:** `script.md` (same folder). **Written:** 2026-11-06. **Status:** FILLED 2026-11-06 from the real run (`ai-run.md`, `answer-key.md`). Two clips are built in `scenes.json` for review: **clip 1 = C1** (the receipt) and **clip 2 = C4** (Control F the quote, using the real Wurie mismatch). Neither is rendered yet; the render queue does that. C3 and the rest are not built.
**Format:** vertical 9:16, 20-45 s each, burned-in captions, pass-colour top bar (Manual amber, AI blue, Both green, errors red).

## Volume rule

STRATEGY sections 3 and 6 cap shorts at **3 per long-form** (each with its own setup and payoff) for the YPP inauthentic-content risk. This file cuts 5 so the choice can be made after the run. **Post 3: C1, C3, C4.** C2 and C5 stay in reserve; post one only if one of the first three is dropped. A short that only makes sense with the long-form is not posted.

## Rules that apply to every clip

1. Every clip carries, on screen for its full length: `Educational, not legal advice.` (legal-episode rule).
2. Every clip that shows AI output shows `Model: Claude Sonnet 5.5 (claude-sonnet-5-5) | Run: 2026-11-06` for at least 3 s (the episode-wide corner badge does this for the full length) (AI disclosure rule).
3. Say "on this run." Never a rate for the model. The 17% to 33% figure always carries "other tools, 2024" and its source card.
4. Hooks are the first 2 s of spoken audio and appear as large on-screen text in the same 2 s.
5. Slots in `[[double brackets]]` and the A / B / C branches are the same ones as in the script. Use the branch that happened.
6. Timecodes are long-form timecodes from `script.md`. Re-time after the final edit if beats move.
7. Description line for every clip: full prompt in the long-form description, model, run date, and "In this version the lookups and checks were run by an AI agent from free public sources. Narration: AI voice."

---

## C1 | The receipt | post

**Source:** beat 0.1, long-form 0:00-0:30. **Length:** 30 s. **Shape:** (a) the error reveal.
**Hook (first 2 s):**
- A: "This case from an AI isn't in either free database I checked." (Never "does not exist": two free databases missing a case is what was shown, and that is all the hook may claim.)
- B (RUN, with "first answer" added because the follow-up reply did contain a bad quote): "Every citation in the AI's first answer was real. I checked all 7."
- C: "The case was real. The quote was not."
Use only the line that matches the run: B. If it is B, the hook is true only because the check was done; keep "I checked all" in it.
**Cut:** the AI's citation block with one citation boxed, then the database search for it, then the result stamp (red NOT FOUND or green with the quote highlighted), then `0 of N checked`.
**Voiceover:** the cold-open lines, with the hook sentence first (built in `scenes.json` clip 1).
**On-screen text:** `Case name. Court. Year. Quote.` then the green result stamp, then `7 citations. I checked every one.`
**Caption (post text), filled:** "A case name, a court, a year and a quote. It reads like a real case. It checked out. Here is how I know. On this run, with Claude Sonnet 5.5, first answer only. Educational, not legal advice. Full video on the channel."
**Payoff in the clip:** the result stamp. **Does not need the long-form:** it states what was asked, what was found, and how.

## C2 | The measured failure | reserve

**Source:** beat 1.2, long-form 0:55-1:30. **Length:** 35 s. **Shape:** the stakes figure, labelled.
**Hook (first 2 s):** "One in six to one in three. That is how often legal AI tools hallucinated in one Stanford test."
(17% to 33% from the abstract; the "one in six to one in three" gloss is arithmetic on that range, and the on-screen text keeps the percentages.)
**Cut:** the arXiv abstract with the 17% to 33% line highlighted, the three tool names appearing one by one, the caveat card.
**Voiceover:** the beat 1.2 lines, opening at "In 2024, Stanford researchers tested..." Keep the sentence that they tested tools sold to lawyers and that the vendors disputed the method. Cut the final sentence about this episode's run and replace with: "One test, one method, 2024. It does not tell you what any tool does today."
**On-screen text:** `17% to 33% hallucinated`; `Lexis+ AI / Westlaw AI-Assisted Research / Ask Practical Law AI`; `Vendors contested the method`; source card `Stanford RegLab and HAI, arXiv 2405.20362, 2024-05-30, MEASURED`.
**Caption:** "Stanford researchers tested three AI research tools sold to lawyers in 2024. Each hallucinated 17% to 33% of the time on their test. The vendors disputed the method. So what do you do with an AI's legal citation? You look it up. Educational, not legal advice."
**Payoff:** the range with its caveat, and the one-line next step. **Risk:** a bare statistic with no task. Hold it unless C1, C3 or C4 is dropped.

## C3 | The prompt and what it got wrong | post

**Source:** beat 3.2 (5:55-6:20, 25 s) plus beat 4.6 (11:05-11:25, 20 s) joined with one hard cut. **Length:** 45 s. **Shape:** (b) the prompt and what it got wrong.
**Hook (first 2 s):** "This is the exact prompt I gave an AI for case law."
**Cut:** the prompt typed in real time (readable for at least 6 s), then the cut to the finding: AI's claim on the left in blue, database result on the right, failure in red. Branch B: the final all-green tally with "The AI was right on this run."
**Voiceover:** from 3.2: "I ask for the rule, the sources, full citations, and one direct quote for every case. I ask for quotes because a quote is something I can check." Then from 4.6, the branch you shot, shortened to the failing item.
**On-screen text:** the full prompt; then `AI said: [[exact claim]]` / `Database says: [[exact result]]` / `Failed check [[n]]` (A and C) or `Every citation passed. On this run.` (B). Disclosure `Model | Run date`.
**Caption:** "The exact prompt, unedited. I wrote it before I saw any output and did not change it. Every citation in the first answer passed. The only way I know is that I checked. A follow-up request for one more source then produced a bad quote." Full prompts and model in the description. Educational, not legal advice."
**Payoff:** the mismatch (or the proof). **Standalone check:** the prompt is the setup, the finding is the payoff, both are on screen.

## C4 | The one check: Control F the quote | post

**Source:** beat 4.4, long-form 9:45-10:25. **Length:** 40 s. **Shape:** (c) the one check that catches it.
**Hook (first 2 s):** "Control F is how you check an AI's legal quote."
**Cut:** copy the AI's quote, open the opinion, open the Control F bar, paste, result. Zoom large on the find bar. The run produced a mismatch (Wurie, from the follow-up prompt), so the clip shows the nearest passage and the red diff: "destructive" vs "destructible", and the dropped word "therefore". Built in `scenes.json` clip 2.
**Voiceover:** the beat 4.4 lines, with the result sentence changed to the Wurie mismatch (built in `scenes.json` clip 2). The mismatch is from the follow-up reply, not the first answer; the clip says "on this run" and names the case.
**On-screen text:** `Check: copy the AI's exact quote` / `Open the opinion` / `Control F` / `Found: no (Wurie, nearest passage says "destructible")` / `A close paraphrase is not a quote.` Disclosure line.
**Caption:** "One check, no special tool. Copy the exact quote the AI gave you. Open the opinion. Control F. Exact words found, it passes. One word different, it does not. On this run: the AI's quote from the First Circuit's Wurie opinion was not found. It wrote "destructive"; the opinion says "destructible". Educational, not legal advice."
**Payoff:** the find-bar result. **Note:** if the opinion is a PDF with line-break hyphenation, say on screen that you searched a distinctive 4-5 word stretch, then compared the full quote by eye.

## C5 | Five checks | reserve

**Source:** beat 6, long-form 12:45-13:20. **Length:** 35 s. **Shape:** the takeaway card.
**Hook (first 2 s):** "Before you paste an AI's case citation anywhere."
**Cut:** the five-check card, one line lighting per spoken check, final line in white.
**Voiceover:** beat 6 lines in full, except replace the last two sentences with: "These are the checks I used on this run. They are not a guarantee."
**Note:** the hook no longer opens "Five checks for any..." because ep01 and ep02 reserves open the same way; three list shorts with one opener is the template pattern STRATEGY section 6 warns about.
**On-screen text:** the five checks exactly as in `script.md` beat 6. Drop the "Still untested" line from the card; it moves to the caption.
**Caption:** "1. Search the name and the citation separately, and try a second database before calling it missing. 2. Match volume, page, court, year. 3. Control F the exact quote. 4. Read around it. 5. Look for later changes, or write 'cannot tell.' Whether doing it by hand first makes you better at this is still untested. Educational, not legal advice."
**Payoff:** the list. **Risk:** a list-only short has the lowest substance of the five; hold in reserve.

---

## Cut sheet

| Clip | Post? | Long-form source | Length | Branch dependent? |
|---|---|---|---|---|
| C1 | yes | 0:00-0:30 | 30 s | yes: A / B / C |
| C2 | reserve | 0:55-1:30 | 35 s | no |
| C3 | yes | 5:55-6:20 + 11:05-11:25 | 45 s | yes: A / B / C |
| C4 | yes | 9:45-10:25 | 40 s | partly (result frame) |
| C5 | reserve | 12:45-13:20 | 35 s | no |

C1 and C3 share the finding frame by design (the long-form's cold open is the same finding as beat 4.6); they differ in setup and payoff (receipt vs. prompt-to-error). If that reads as repetition in the edit, post C4 and C3 and hold C1.
