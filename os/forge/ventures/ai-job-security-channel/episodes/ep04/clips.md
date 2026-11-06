# Ep 4 clips: AI wrote my function and my tests passed. Then I attacked it

**Cut from:** `script.md` (same folder). **Written:** 2026-11-06. **Status:** shot-list only; nothing is cut or rendered.
**Format:** vertical 9:16, 20-45 s each, burned-in captions, pass-colour top bar (Manual amber, AI blue, Both green, errors red).

## Volume rule

STRATEGY sections 3 and 6 cap shorts at 3 per long-form. This file cuts 4 so the choice can be made after the run. **Post 3: C1, C2, C3.** C4 stays in reserve. A short that only makes sense with the long-form is not posted.

## Rules that apply to every clip

1. Every clip that shows AI output shows `Model: [[MODEL]] | Run: [[DATE]]` for at least 3 s.
2. Say "on this run." Never a rate for the model. The Veracode figure always carries "vendor-produced, test cases not real code" and its source card.
3. Hooks are the first 2 s of spoken audio and appear as large on-screen text in the same 2 s.
4. Slots in `[[double brackets]]` and the A / B / C branches are the same ones as in the script. Use the branch that happened.
5. Timecodes are long-form timecodes from `script.md`. Re-time after the final edit.
6. The hostile input is shown only as text returned by a function in a terminal. No browser, no real site.
7. Description line for every clip: full prompt in the long-form description, model, run date, and "Pass 1, the checks and the script are human. Narration: [[human / AI voice]]."

---

## C1 | The receipt | post

**Source:** beat 0.1 plus the failing line of beat 4.2, long-form 0:00-0:35. **Length:** 32 s. **Shape:** (a) the error reveal.
**Hook (first 2 s):**
- A: "The AI's tests all passed. Mine didn't."
- B: "I tried to break the AI's code. I couldn't."
- C: "It escaped one field. It forgot the other."
Use only the line that matches the run.
**Cut:** the AI's function (blue) beside its green test run, a hard cut to my hostile-input test, the returned string with the script tag boxed (red in A, escaped and green in B).
**Voiceover:** the cold-open lines from "I asked an AI to write one small function."
**On-screen text:** `Its own tests: [[X]] of [[X]] pass.` then `My hostile test: [[FAIL / PASS]].`
**Caption:** "One small function from an AI. Its own tests: all green. Then one input a stranger could type into a comment box. [[A: It came back unchanged, inside the page. / B: It was handled correctly, and here is how I checked. / C: One field was safe and one was not.]] On this run, with [[MODEL]]. Full video on the channel."
**Payoff:** the result stamp. **Does not need the long-form:** it states the task, the test and the result.

## C2 | Why the tests passed | post

**Source:** beat 2.1 and beat 2.2 (3:05-3:50, 45 s) trimmed. **Length:** 40 s. **Shape:** (c) the one check that catches it.
**Hook (first 2 s):** "A function with no protection at all passes this test."
**Cut:** the spec example in the editor, the function without escape, the match in the terminal; then the ampersand and less-than test showing raw characters; then the script tag, boxed amber.
**Voiceover:** adapt beats 2.1-2.2 in the narrator's own words: the example passes, a function that does nothing passes, so I try an input the spec never mentioned.
**On-screen text:** `Spec example: matches.` `Who types the comment? Anyone.` `Raw <script> tag in the output`.
**Caption:** "Your tests pass. That tells you the function does what the example says. It does not tell you what happens to input the example never mentioned. One extra test caught it. Full video on the channel."
**Payoff:** the raw tag in the output. **Note:** this clip is the human's own work (pass 1), so it does not depend on the AI branch and is safe to post even if the AI run goes well.

## C3 | What the scanner said | post

**Source:** beat 4.4, long-form 9:15-10:10. **Length:** 40 s. **Shape:** (b) a result with its caveat.
**Hook (first 2 s):**
- Scanner silent: "A free security scanner said this code was fine."
- Scanner flagged: "A free security scanner flagged it. Here is what it said."
Use only the line that matches the run.
**Cut:** the terminal running the scanner on the AI's file, the summary line zoomed, the same scan on the hand version beside it.
**Voiceover:** beat 4.4, from "Check four, the scanner."
**On-screen text:** `Scanner: [[NAME and VERSION]]`; `AI's file: [[N]] issues | my file: [[N]] issues`; if silent, `A scanner finds the patterns it knows. It is a second check.`
**Caption:** "I ran a free scanner on code an AI wrote. [[Result in one line.]] I'm not saying scanners are bad; I'm saying they are a second check, not the first. On this run only. Full video on the channel."
**Payoff:** the two counts side by side. **Risk:** if the scanner flags the bug cleanly, the clip loses its tension; then post C4 in its place.

## C4 | Four checks for code you did not write | reserve

**Source:** beats 4.1 and 9b. **Length:** 28 s. **Shape:** the checklist.
**Hook (first 2 s):** "Four checks for code you didn't write."
**Cut:** the four-check card built line by line, each line with a 2 s example from the episode.
**Caption:** "1. Run the spec example. 2. Run your own tests, including inputs the spec never listed. 3. Find every place outside text goes in. 4. Run a scanner and note what it did not say. From a task I did by hand first."
**Risk:** a list with no payoff; the most template-looking of the four. Hold unless C1, C2 or C3 is dropped.
