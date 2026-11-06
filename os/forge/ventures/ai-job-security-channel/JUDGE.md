# Pilot judge: ep01-ep03 against STRATEGY.md

**Judged:** 2026-11-06. **Scope:** `episodes/ep0{1,2,3}/script.md` and `clips.md` (plus a 3-line consistency edit in `ep02/production.md`). **Method:** every number and factual claim traced to `research/`; the synthetic answer keys recomputed by hand; `python bin/slop/score.py --fix` run on each file and, separately, on the spoken and on-screen text only (VO lines, hooks, captions), because the scorer strips tables and most of the clip copy lives in tables; a cross-episode 5-gram overlap check for template repetition. No AI run was made, nothing was rendered, posted or installed.

## Verdicts

| Ep | Verdict | One line |
|---|---|---|
| 01 Excel formula (D2) | **SHIP-SCRIPT** (after fixes) | The math holds and the check is real. Fixed one misquoted stat and an undisclosed planted trap that would have read as a setup. |
| 02 Complaint reply (B1) | **SHIP-SCRIPT** (after fixes) | Good trap design, but the hand answer key had its own error (it promised store credit without clause 2's unworn-with-tags condition). Fixed: now six checks. |
| 03 Legal citation (J1) | **FIX** | Unfilmable as written: no question and no database chosen, so pass 1 is all slots. Also fixed a false "does not exist" hook. |

SHIP-SCRIPT here means the script is ready for the real AI run and the shoot. It does not mean the episode is proven. None of the three has a recorded pass 2, so the Both pass in every episode is still a plan for catching an error, not a caught one.

---

## Ep 01: spreadsheet formula

**(1) Claims vs research.** Recomputed: 11 North-March rows = $3,002.50; dropping rows 13 and 15 = $2,447.50 (gap $555.00); variances -$197.50 / -6.2% and -$752.50 / -23.5%. All correct. Every row's revenue equals units x price. BLS 1,532,400 / -6% and 1,595,200 / +5% match task-inventory section 2. Problems found and fixed:
- VO said Stanford found **hiring** of 22-25 year olds 19% below trend. M1 measures **employment**, through reduced hiring. Fixed.
- "the most common way a formula goes quietly wrong": no source. Now says it's one of the usual failures (task-inventory D2 lists "wrong ranges").
- "Every spreadsheet user gets bitten by...", "a skill you can build in an afternoon", "Messy data is not an edge case. It is Tuesday", "A variance is the number a manager reads first": none of these has a source. Cut or narrowed to claims about this sheet.
- FLARE measured **spotting** seeded errors, not writing formulas. The takeaway now says so.
- The scorecard VO claimed results before any run ("The AI was fast", "took minutes to find"). Now these are fill slots.

**(2) Slop.** File 42.7 -> 42.2 [watch, p5]. Spoken text 65.1 -> 55.0, or 33.5 with the bracket slots filled. The remaining hits are the `[date]` placeholder (a run slot, filled at the shoot) and anaphora from the pass 1 read-aloud ("Row four... Row six..."). That read-aloud is the manual work on screen, so it stays. Fixed: the "I cannot tell you / I can tell you / I am not saying / I am saying" run in the takeaway and close, plus "Test one / Test two / Test three". Clips: 75.0 file-level is a false positive (headings merged into one "sentence" by the stripper); spoken 98.9 is entirely three `[DATE]` slots, and it scores 0.0 once they are filled.

**(3) YPP.** Low risk on paper. The substance is specific to this episode: a typed sheet, a stopwatch, two traps, a COUNTIFS check. Each clip has its own setup and payoff. The C6 list short is the most template-like, and it is already held in reserve.

**(4) Both pass.** This was the biggest integrity issue. The traps in rows 13 and 15 were planted, yet the VO said "Nothing hidden from it... I am not trying to catch it out." A viewer would read that as a setup once check 4 shows the planted rows. Also, the text date in row 15 pastes into a chat as an ordinary-looking date, so the AI **could not see it**. Blaming the model for it would be unfair, and a sharp commenter would say so. Fixed: the sheet intro now says two rows were typed messy on purpose and shows which two after both passes. The pass 2 VO now says the wording is plain but the sheet is the test. Check 4 now says outright that the AI could not see the text date and could see the trailing space, with a confirm-on-take note in case the chat box strips the space. The C1/C2/C4 captions now name the planted rows, and C2 no longer says the formula "looked right and was not": the formula was standard, and the data broke it. With those fixes, the human catching a real miss is honest in Branch A: the human catches what the AI did not flag, and his own formula falls into the same holes.

**Before filming:** confirm in Excel that SUMIFS returns 2,447.50 and COUNTIFS returns 9 on the hand-typed sheet (computed, never run). Confirm the trailing space survives the paste. Then run prompt 1 and pick the branch.

## Ep 02: complaint reply from policy

**(1) Claims vs research.** Day counts recomputed: Oct 8 -> Nov 18 = 41; Sept 15 -> Nov 18 = 64. Moffatt figures $650.88 + $36.14 + $125 = $812.02 correct (task-inventory B1). BLS 2,666,000 / -5% / $44,770 match. Brynjolfsson stated as "about 14-15%, gains in less experienced agents", per the STRATEGY conflict rule. Fixed:
- "This is one of the biggest jobs in the country": the research ranked only 12 hand-picked occupations and says retail and cashiers were not checked. Cut.
- "a bereavement fare after the trip": the source says "retroactively". Now "after the fact". "The airline paid" became "was ordered to pay".
- "Time is where most of these go wrong", "the part new hires get wrong", "safeguards most people skip", "Plenty of people just paste", "sounding right is exactly the thing these tools are good at", "The airline's chatbot looked fine to the customer too": no source for any of them. Each was cut or rewritten as a claim about this policy or this prompt.
- "Three of them are about time" was wrong against our own policy: five clauses carry a day count (1, 2, 5, 6, 7). Corrected.
- COLING figures are SEARCH-ONLY. The VO now says "reportedly".
- "Nobody has run a study" overstated the research, which says none was found. Now "I couldn't find any study".
- The tribunal comparison in the error beat assumed the AI's error would be an invented rule. It is now conditional on the error type, so a day-count error cannot be dressed up as a Moffatt-style failure.

**(2) Slop.** File 39.0 -> 25.5 [watch, p5]. Spoken 53.0 -> 33.6. Fixed: three anaphora runs ("The airline... The tribunal... The airline", "I gave it... I told it... I told it", "I knew... I knew... I knew"), the aphorisms "Kindness isn't the job. Accuracy is." and "Not a lie. A confident guess.", and "truly". Left alone: "overall" (a literal statistic) and "it appears" (inside a FILL instruction). Both are false positives. Clips 0.0.

**(3) YPP.** The cold open repeated ep01's narration word for word ("three ways. By hand. With AI. And with both."). Rewritten. The C5 list short reused the "Five checks for any..." opener that ep01 and ep03 also used. Rewritten, and the list is now six items, which follow from this policy and not from a house template. C1 (a case summary with no task) correctly stays in reserve.

**(4) Both pass.** The trap design is good: order date vs delivery date, a missing price clause, a store-credit timing near-miss. But the **human's own answer key was wrong**. It offered store credit with no mention of clause 2's "unworn items with tags" condition, and Dana never says whether the tags are on. A Both pass grading the AI against that key could have passed an AI reply with the same omission, or failed a correct one. Fixed: the answer key, the pass 1 VO, the model reply and the verification table now state the condition, and there is a new **check 6, conditions stated, not assumed**. It carries through the takeaway card, Path B, the C5 clip and `production.md`. The claim "I nearly left that one out" is gated behind "[only if true on the take]". The whole AI side is still `[FILL]`.

**Before filming:** read the Moffatt primary decision (it also confirms "British Columbia"), open the Brynjolfsson primary, and read the COLING primary or cut that sentence (the script already says so). Then run the prompt.

## Ep 03: legal citation check

**(1) Claims vs research.** BLS 404,900 / $62,890 / 0% and the duty line match task-inventory section 2 and J1. Stanford "17% to 33%, three named tools, vendors contested" matches J1 and uses the safe abstract figure only. The deliberate omissions in the source ledger are correct. Fixed:
- "Hallucinated means it gave an answer that was made up or wrong": the research gives no definition. Now a slot: read the paper's own definition on screen, or cut the sentence.
- "Nobody has tested that" became "I found no study that tests that".
- "the one that matters most" (check 3) had no basis. Now "the most mechanical one".

**(2) Slop.** File 11.9 -> 11.7 [clean]. Spoken 50.5 -> 20.5. Fixed: the "Pass one / Pass two / Pass three" run (also an ep-to-ep template line), "The case name. The volume. The reporter..." (six fragments), and "I wrote... I ask... I ask". Left alone: "for example" inside a production note. Clips 0.0.

**(3) YPP.** This is the highest-risk pilot. As written it **is** a template: question, database, search path, finding, rule, all `[[slots]]`. Filled honestly, it becomes specific. Shot as Branch B with a thin pass 1, it would look like the format with nothing inside it. The C5 hook was changed off the shared "Five checks for any..." opener.

**(4) Both pass.** The checks are mechanical and filmable (name and citation searched separately, Ctrl+F the quote). But Branch A's hook said "a legal case that does not exist" on the strength of one free database missing it. Free databases have gaps. That claim would itself be an unverified claim, made in an episode about unverified claims. Fixed: check 1 now requires a second free database before anything is called missing. The cold open, the beat 4.2 VO, the checklist card, the takeaway and the C1 hook and caption now claim only "not in either free database I checked". A `DATABASE 2` slot was added to the fill sheet.

**What makes it FIX, not SHIP-SCRIPT:**
1. No question chosen. `production.md` section 2 has good selection rules, but someone who can read the rule has to pick and timestamp the question. I did not pick one: choosing a legal question and its authorities is exactly the step this episode says must not be done from memory.
2. A conflict with STRATEGY. STRATEGY section 4 says that if J1 does not reproduce on a current model, swap to resume screening (H1). The script instead shoots Branch B ("the AI was right"). Both are defensible. Kenneth has to pick one before the pre-run, or the decision gets made after seeing the output, and that is the shopping the script forbids.
3. The hallucination definition has to be read off the paper.

---

## Across all three

- **Shared scaffolding is allowed, and the shared lines were the risk.** After the fixes, the remaining 5-word overlaps are "the Bureau of Labor Statistics" and the rule-mandated "forecast, not a [count / measurement]" label. That label is required on screen by STRATEGY, so it stays.
- **The check count now differs (5 / 6 / 5 per citation)** and each list is derived from its task. Three "Five checks for any X" shorts in three weeks was the most template-looking pattern in the set.
- **Narration is still undecided** in all three. STRATEGY's strongest YPP mitigation is a human voice for the pilots. None of these scripts can be judged on the policy until that call is made and pass 1 is a real screen recording.
- **Nothing here proves the format.** All three pass 2s are unrun. Ep01 and ep02 have answer keys computed from synthetic inputs, so their Both passes will catch whatever the model actually does. Ep03 has no key yet.

## Files changed

- `episodes/ep01/script.md`: Stanford wording, trap disclosure (sheet intro, pass 1 end, pass 2 prompt VO), check 1 / 4 claims and AI-fairness note, scorecard slots, takeaway and close rewrite.
- `episodes/ep01/clips.md`: C1, C2, C4 captions disclose the planted rows; C2 drops "looked right and was not"; C6 cut note updated.
- `episodes/ep02/script.md`: answer key condition, cold open, Moffatt wording, stakes, pass 1 (day-count clauses, tags condition, escalate beat, reply text, six-item checklist), prompt VO, temptation, error beat made conditional, fix VO, merge VO, takeaway card and VO, verification table check 6, Path B.
- `episodes/ep02/clips.md`: C5 renamed and rewritten to six checks, C1 caption, Path B caption, beat reference 2:25 -> 3:28.
- `episodes/ep02/production.md`: "five-check" -> "six-check" (3 lines).
- `episodes/ep03/script.md`: second-database rule (fill sheet, cold open, checklist, beat 4.1, beat 4.2, takeaway card and VO), hallucination definition slot, beat 1.3 / 2.0 / 2.4 / 3.2 / 4.4 rewrites.
- `episodes/ep03/clips.md`: C1 hook A and caption, C5 hook and caption.

---

# Pre-render judge: ep01-ep05 scenes.json against ai-run.md (2026-11-06, second pass)

**Scope:** the rendered artefact, `episodes/ep0N/scenes.json`, after the real pass 2 runs. Five gates per episode: (1) every chat panel matches `ai-run.md` verbatim (scripted line-by-line substring check); (2) every on-screen number traces to `research/` or the run/manual record; (3) the disclosure is on every frame (checked in `jarvis-reels/src/ChannelEpisode.tsx`: drawn outside the section sequences, always on); (4) `bin/slop/score.py` on the VO text only; (5) `render/make.mjs <ep> --dry-run` exit 0. No episode CUT. No smoke render: preflight said HOLD (free RAM 1,167 MB < 1,500).

| Ep | Branch on the real run | Verdict | Slop (VO) before -> after | Fixed |
|---|---|---|---|---|
| 01 | C: formula returns 2,627.50 / 10 rows in Excel, reply claimed 3,002.50 | PASS | 37.2 -> 0.0 | "two minutes forty" was a sum of cumulative `duration_api_ms`; real total 74.3 s (now "about a minute and a quarter", source added to ai-run.md). "three thousand, two fifty" (hears as 3,250) -> "three thousand and two dollars fifty", 4 places. "nobody has measured" -> "I found no study that measures". Anaphora in check 2 and clip 3. Edited in `script.md` / `build_scenes.py`, then rebuilt (diff: VO and timings only). |
| 02 | Path B: 0 of 6 checks failed, 1 near miss | PASS | 0.0 -> 0.0 | none needed |
| 03 | B on answer 1 (7 of 7), real wrong quote on the follow-up (Wurie: destructive vs destructible) | PASS, with an open call for Kenneth | 48.1 -> 33.8 | The AI ran before the answer key was finished (ai-run.md said so; the video did not): now disclosed in the pass 2 VO. "Next: reconcile a bank statement" pointed at an unmade episode; ep04 is the code episode, so the teaser now says so. Three anaphora runs and two tricolons. Remaining 6 pts are three "therefore", the word the AI dropped from the quote: a false positive that stays. |
| 04 | B: html.escape unprompted, 5 of 5, its 6 tests pass (re-run today: OK) | PASS | 0.0 -> 0.0 | "Last time that was the moment I would have shipped it" (no last time exists) cut. Takeaway ticked "Run a scanner" as pass while no scanner ran: now todo. Spec card had a period the prompt does not. |
| 05 | B: swap moved 0 of 5, control 0 of 5 | PASS | 60.0 -> 0.0 | Check 1 per-resume tally was misattributed (R3 "6 of 7", R4 "4 of 4"; recount gives R3 5 of 6, R4 5 of 5; total 25 of 26 unchanged). "Three cautions" listed two. "one run" said of three runs (twice). "the answer is safe to use" overclaimed. Score read-alouds rewritten (all tricolon and anaphora hits). |

**Still open, not fixable in place:** every manual pass was computed by an agent, not filmed by a person (ep03 says so on screen; the others say "I did not time"). Narration is still the Gemini TTS AI voice, the STRATEGY section on YPP risk stands. ep03's STRATEGY swap-to-H1 rule is moot (H1 is ep05), but Kenneth has not approved the ep03 question.
