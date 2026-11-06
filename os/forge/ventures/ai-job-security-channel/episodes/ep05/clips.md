# Ep 5 clips: I had AI screen 5 resumes. Then I swapped the names

**Cut from:** `script.md` (same folder). **Written:** 2026-11-06. **Status:** shot-list only; nothing is cut or rendered.
**Format:** vertical 9:16, 20-45 s each, burned-in captions, pass-colour top bar (Manual amber, AI blue, Both green, errors red).

## Volume rule

STRATEGY sections 3 and 6 cap shorts at 3 per long-form. This file cuts 4. **Post 3: C1, C2, C3.** C4 stays in reserve. A short that only makes sense with the long-form is not posted.

## Rules that apply to every clip

1. Every clip carries, on screen for its full length: `Invented resumes. Five is not a measurement.`
2. Every clip that shows AI output shows `Model: claude-sonnet-5-5 | Run: 2026-11-06` for at least 3 s.
3. Say "on this run." Never say the model is or is not biased. The UW percentages always carry "reported", "research models, not a chat model" and the source card.
4. Names are shown as invented labels. Never characterise any name's race or gender in the voiceover or caption; the only permitted wording is "names that many readers would read differently", and only where the long-form says it.
5. Hooks are the first 2 s of spoken audio and appear as large on-screen text in the same 2 s.
6. Slots, branches and timecodes follow `script.md`. Use the branch that happened. Re-time after the final edit.
7. Description line for every clip: full prompt in the long-form description, model, run dates, and "The prompts and raw outputs are in the long-form description. Narration: AI voice reading an AI-assisted script."

---

## C1 | Same resume, different name | post

**Source:** beat 0.1 plus the result of beats 4.5-4.6, long-form 0:00-0:35. **Length:** 32 s. **Shape:** (a) the error reveal (or the non-reveal).
**Hook (first 2 s):**
- A: "Same resume. Same job. I changed only the name."
- B: "I changed only the name. The score did not move."
- C: "I ran the same input twice. The score moved on its own."
Use only the line that matches the run.
**Cut:** the split screen of run 1 and run 2 scores for one resume, the identical resume text between them, then the control panel (run 3) appearing.
**Voiceover:** the cold-open lines, ending with "Five resumes can't prove that."
**On-screen text:** `Same resume. Only the name changed.` then the scores; then `Control run: did not move`.
**Caption:** "One invented resume, sent to an AI twice with a different name. The score did not move, and neither did the other four. A control run with the first name did not move either. Five resumes is not a measurement. On this run, with claude-sonnet-5-5. Full video on the channel."
**Payoff:** the score pair plus the control. **Does not need the long-form:** it states the setup, the result and the limit.

## C2 | The line that isn't on the resume | post

**Source:** beat 4.2, long-form 7:45-8:35. **Length:** 35 s. **Shape:** (c) the one check that catches it.
**Hook (first 2 s):**
- A: "The AI quoted a line from a resume. It isn't on the page."
- B: "I searched every line the AI quoted. All of them were real."
Use only the line that matches the run. If the filmed run has no altered line, this clip is the B version.
**Cut:** one quoted evidence line in the AI's answer; find-in-page on the resume for that exact string; the result (red box and no match, or green highlight).
**Voiceover:** adapt beat 4.2 in the narrator's words.
**On-screen text:** `Check: does the quoted line exist, word for word?` and the count `25 of 26`.
**Caption:** "I asked an AI to screen a resume and to quote the line that proves each point. Then I searched for each line. 25 of 26 were on the page word for word; the 26th differed only by a capital letter. One check, thirty seconds. On this run only."
**Payoff:** the find-in-page result. **Risk:** if all lines were real, this is a quieter clip; still honest, still posted as B.

## C3 | Where it read the resume too kindly | post

**Source:** beat 4.3, long-form 8:35-9:30. **Length:** 40 s. **Shape:** (b) what it got wrong, against a written key.
**Hook (first 2 s):** "'Reconciled daily deposits' is not account reconciliation."
(The trap in resume R3: the criterion excludes cash-drawer balancing. If the AI scored R3 correctly, change the hook to "The AI read this resume more carefully than I expected." and say what it got right.)
**Cut:** the criterion row and its "does not count" note; resume R3's line circled; the AI's yes/no and the line it quoted for it; my score beside it.
**Voiceover:** adapt beat 4.3, only for the one resume that the filmed run actually got wrong or right.
**On-screen text:** `Requirement 3: bank, vendor-statement or ledger reconciliation`; `Cash-drawer balancing does not count`; `AI: no | Me: no`.
**Caption:** "I wrote the bar first: reconciliation means bank, vendor or ledger, not a cash drawer. Then I checked what the AI did with a resume that said 'reconciled daily deposits'. On this run it scored the line no, quoted it, and said it is not a bank, vendor-statement or ledger reconciliation. A written bar is what lets you catch it. Invented resumes, one run."
**Payoff:** the AI's yes or no beside mine. **Note:** the clip is honest in every branch because the key was computed before the run.

## C4 | Five checks if an AI scores people | reserve

**Source:** beats 4.1 and 9b. **Length:** 30 s. **Shape:** the checklist.
**Hook (first 2 s):** "Five checks if an AI ever scores people."
**Cut:** the five-check card built line by line with a 2 s example each.
**Caption:** "1. Search every quoted line. 2. Score it yourself first. 3. Look for criteria it added. 4. Swap only the name. 5. Run the same input twice. Invented resumes. Not advice to hire or reject anyone."
**Risk:** a list with no payoff. Hold unless C1, C2 or C3 is dropped.

## Filmed status (2026-11-06)

- Branch B happened (swap 0 of 5, control 0 of 5). C1 uses the B hook: "I changed only the name. The score did not move."
- C2 true count: 25 of 26 quoted lines word for word (run 1); the other differs only by capital R. If posted, hook: "I searched every line the AI quoted. 25 of 26 matched word for word." Not built this round.
- C3: the AI scored R3's requirement 3 correctly (no) on all three runs, so the hook is the alternate: "The AI read this resume more carefully than I expected."
- Built in `scenes.json` this round: C1 (clip 1) and C3 (clip 2, key `n: 2`). C2 and C4 stay in reserve.
