# Ep 4 clips: I attacked the AI's code. It held.

**Cut from:** `script.md` (same folder). **Written:** 2026-11-06. **Status:** slots filled from the recorded run (Branch B, `ai-run.md`). Clips C1 and C2 are defined in `scenes.json` (`--clip 1`, `--clip 2`) and are not rendered yet.
**Format:** vertical 9:16, 20-45 s each, burned-in captions, pass-colour top bar (Manual amber, AI blue, Both green, errors red).

## Volume rule

STRATEGY sections 3 and 6 cap shorts at 3 per long-form. This file cuts 4 so the choice can be made after the run. **Post 3: C1, C2, C4.** C3 is dropped: no scanner is installed, so there is no scanner result (script beat 4.4). That is the case this file's C3 risk note planned for, and C4 takes its place. Two are defined for rendering now: C1 and C2. A short that only makes sense with the long-form is not posted.

## Rules that apply to every clip

1. Every clip that shows AI output shows `Model: claude-sonnet-5-5 | Run: 2026-11-06` for at least 3 s.
2. Say "on this run." Never a rate for the model. The Veracode figure always carries "vendor-produced, test cases not real code" and its source card.
3. Hooks are the first 2 s of spoken audio and appear as large on-screen text in the same 2 s.
4. Slots are filled from the recorded run (Branch B). No open slots remain.
5. Timecodes are long-form timecodes from `script.md`. Re-time after the final edit.
6. The hostile input is shown only as text returned by a function in a terminal. No browser, no real site.
7. Description line for every clip: full prompt in the long-form description, model, run date, and "Pass 1 and the checks are human-directed. Narration: AI voice."

---

## C1 | The receipt | post

**Source:** beat 0.1 plus the failing line of beat 4.2, long-form 0:00-0:35. **Length:** 32 s. **Shape:** (a) the error reveal.
**Hook (first 2 s):**
- Branch B (this run): "I tried to break the AI's code. I couldn't."
(A and C hooks are ruled out by the recorded run; do not use.)
**Cut:** the AI's function (blue) beside its green test run, a hard cut to my hostile-input test, the returned string with the script tag escaped as `&lt;script&gt;` and boxed green.
**Voiceover:** the cold-open lines from "I asked an AI to write one small function."
**On-screen text:** `Its own tests: 6 of 6 pass.` then `My hostile test: PASS.`
**Caption:** "One small function from an AI. Its own tests: all green. Then one input a stranger could type into a comment box. It was handled correctly, and here is how I checked. On this run, with claude-sonnet-5-5. Full video on the channel."
**Payoff:** the result stamp, green PASS. **Does not need the long-form:** it states the task, the test and the result.

## C2 | Why the tests passed | post

**Source:** beat 2.1 and beat 2.2 (3:05-3:50, 45 s) trimmed. **Length:** 40 s. **Shape:** (c) the one check that catches it.
**Hook (first 2 s):** "A function with no protection at all passes this test."
**Cut:** the spec example in the editor, the function without escape, the match in the terminal; then the ampersand and less-than test showing raw characters; then the script tag, boxed amber.
**Voiceover:** adapt beats 2.1-2.2 in the narrator's own words: the example passes, a function that does nothing passes, so I try an input the spec never mentioned.
**On-screen text:** `Spec example: matches.` `Who types the comment? Anyone.` `Raw <script> tag in the output`.
**Caption:** "Your tests pass. That tells you the function does what the example says. It does not tell you what happens to input the example never mentioned. One extra test caught it. Full video on the channel."
**Payoff:** the raw tag in the output. **Note:** this clip is the human's own work (pass 1), so it does not depend on the AI branch and is safe to post even if the AI run goes well.

## C3 | What the scanner said | DROPPED (no scanner run)

**Source:** beat 4.4, long-form 9:15-10:10. **Length:** 40 s. **Shape:** (b) a result with its caveat.
**Hook (first 2 s):**
- Scanner silent: "A free security scanner said this code was fine."
- Scanner flagged: "A free security scanner flagged it. Here is what it said."
Use only the line that matches the run.
**Cut:** the terminal running the scanner on the AI's file, the summary line zoomed, the same scan on the hand version beside it.
**Voiceover:** beat 4.4, from "Check four, the scanner."
**Not filmed.** No scanner result exists, so no on-screen text or caption is written. Reinstate only after a real scanner run is logged.
**Payoff:** the two counts side by side. **Risk:** if the scanner flags the bug cleanly, the clip loses its tension; then post C4 in its place.

## C4 | Four checks for code you did not write | post (replaces C3)

**Source:** beats 4.1 and 9b. **Length:** 28 s. **Shape:** the checklist.
**Hook (first 2 s):** "Four checks for code you didn't write."
**Cut:** the four-check card built line by line, each line with a 2 s example from the episode.
**Caption:** "1. Run the spec example. 2. Run your own tests, including inputs the spec never listed. 3. Find every place outside text goes in. 4. Run a scanner and note what it did not say. From a task I did by hand first."
**Risk:** a list with no payoff; the most template-looking of the four. Posted now because C3 is dropped. Not yet defined in scenes.json.
