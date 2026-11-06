# The 2 clips: picked across episodes 1-5

**Picked:** 2026-11-06, for Kenneth's review before anything moves forward. **Status:** draft render jobs queued (see the update below). Nothing posted.
**Inputs:** `episodes/ep0{1..5}/clips.md` and `script.md`. Format per STRATEGY section 3: vertical 9:16, 20-45 s, burned-in captions, pass-colour top bar (Manual amber, AI blue, Both green, errors red).

## Update 2026-11-06 PM (Kenneth's review): both picks replaced by standalone clips

Kenneth watched the first renders of ep01 C3 and ep04 C1 and said: "I don't understand the reel at all." The diagnosis:
- **ep01 C3 starts in the middle of check 3.** It never says what the task was, what the AI said, or what was at stake. A cold viewer gets a dashboard with no story.
- **ep04 C1 is about HTML escaping.** That's opaque to anyone who isn't a developer, and Branch B ("I couldn't break it") has no payoff for them.

Both picks are now **clip 4** in their episode's `scenes.json`, built to a standalone template: stakes with a number, then the task in plain words, then what the AI did, then the check that caught it, then a one-line lesson.
- `ajs-clip1-ep01c4`: "AI said $3,002.50, its formula gave $2,627.50" (about 43 s).
- `ajs-clip2-ep02c4`: the customer reply that added a rule the policy doesn't have, opening on Moffatt v. Air Canada (about 45 s).

Every number and quote comes from that episode's own run record. The v2 jobs for C3 and C1 are parked in the queue's `jobs-hold/`, not deleted.

**Rule for every future clip:** someone who has never seen the channel must know the task and the stakes within 5 seconds. A clip cut from the middle of a long-form fails that by default.

## Update 2026-11-06 (judging pass): the AI runs now exist, and both picks changed shape

Everything below this section was written before the pass 2 runs. The runs are now recorded verbatim in `episodes/ep0N/ai-run.md`, so the two picks render from `scenes.json` as motion-graphics drafts, not as cuts from screen recordings.

| Clip | Render job | What the real run changed |
|---|---|---|
| 1 | `ajs-clip1-ep01c3`, order 11: `render/make.mjs ep01 --clip 3 --draft` -> `renders/ep01-clip3/master.mp4`, 23 s | ep01 went **Branch C**, not A. The AI's TRIM caught the trailing space but its formula skipped the text-date row: Excel (16.0, COM) returns **2,627.50 over 10 rows**, against the hand key of 3,002.50 over 11, while the reply claimed 3,002.50. The clip's numbers are now 10 vs 11 and $375.00, not 9 vs 11 and $555.00 (those are the human's own SUMIFS in pass 1). Hook unchanged: three spot-checked rows pass, the count catches it. |
| 2 | `ajs-clip2-ep04c1`, order 13: `render/make.mjs ep04 --clip 1 --draft` -> `renders/ep04-clip1/master.mp4`, 28 s | ep04 went **Branch B**. The model escaped both fields with `html.escape` unprompted; 5 of 5 on the hostile-input key and 6 of 6 on its own tests (re-run 2026-11-06, Python 3.14.3). The clip is the Branch B version the original plan allowed for: "I tried to break the AI's code. I couldn't." The Branch A hook and caption below must not be used. |

Captions in the rows below that say `[MODEL]`, `[DATE]` or Branch A numbers are superseded: the model is `claude-sonnet-5-5`, the run date 2026-11-06, and the on-screen numbers are the ones in each `scenes.json`.

## Read this first (original, pre-run): what can and cannot be shown yet

These clips are built around the moment a human catches the AI. **No AI run has been recorded for any of the five episodes**, so no real catch exists yet, and none has been simulated or staged (STRATEGY: never stage the error). Both clips are written so the numbers are already computed from the synthetic inputs; what is missing is the filmed pass 2. The moment pass 2 is on screen, each clip is a cut from existing footage.

The two clips need these before they can be rendered: the pass 1 and pass 3 screen recordings of the episode, the pass 2 recording of the chat, and a branch decision. Until then, a render would be a title card over nothing.

## How the 2 were picked

Selection rules, in order: (1) the moment is a human catching an AI error with a mechanical check on screen; (2) the key numbers are computed in advance, so the clip does not depend on a judgement call; (3) the clip stands alone without the long-form; (4) the two come from different job families, so they could not swap titles; (5) 20-45 s.

| Candidate | Family | Catch moment? | Numbers computed? | Stands alone? | Result |
|---|---|---|---|---|---|
| ep01 C3, "three rows passed, formula still wrong" | Finance | yes, count 9 vs 11, $2,447.50 vs $3,002.50 | yes (ep01 script, recomputed in JUDGE) | yes | **PICK 1** |
| ep04 C1, "its tests passed, mine didn't" | Software | yes, hostile-input test | yes (5 inputs, exact strings, run 2026-11-06) | yes | **PICK 2** |
| ep04 C2, "a function with no protection passes this test" | Software | the human catches his own first draft, not the AI | yes | yes | Fallback for pick 2: needs no AI run |
| ep02 C3, "the policy never said it" | Support | check from pass 1, not a catch | partly | yes | Fallback (works on both branches) |
| ep05 C1, "same resume, different name" | HR | only if the swap exceeds the control | no, depends on 3 runs | yes | Not picked: result is a judgement against noise, weakest for a 30 s clip |
| ep03 C1, "this case isn't in either free database" | Legal | yes if Branch A | no, depends on the run | yes | Not picked: the failure is not guaranteed on a famous question (script flags Branch B as likely) |

## Clip 1 | ep01 | "Three rows passed. The formula was still wrong."

| Field | Value |
|---|---|
| Episode | ep01, "I let AI write my Excel formulas. Here's the one it got wrong" (clip C3 in `ep01/clips.md`) |
| In / out | **9:22 - 10:07** of the long-form, the end of check 2 into check 3 (pass 3, green bar). 45 s |
| Section | Pass 3: Both |
| Hook (first 2 s, spoken and on screen) | "I checked three rows by hand. All three passed. The formula was still wrong." Three green ticks, then a red X. |
| What happens | Three spot-checked rows match. Then `COUNTIFS` returns 9 against 11 rows by hand, and the totals `2,447.50` vs `3,002.50` appear, red box. Last line: "The full hand tally is what caught it." |
| On-screen text | `3 rows by hand: 3 pass` (green). `Count: formula 9 / by hand 11`. `Total: 2,447.50 vs 3,002.50`. `Do the whole task by hand once.` Corner, whole clip: `Model: [MODEL] / [DATE]`. `Synthetic data.` |
| Caption | "Spot-checking three rows said the formula was fine. Counting the rows said it skipped two (typed messy on purpose). Do the task by hand once, then you have a number to check against. Model: [MODEL], [DATE]. Synthetic data. Full prompts and sheet in the long-form description." |
| Why it is strong | The catch is a count and a total, not an opinion. It teaches the whole thesis in one move: the hand tally is the only check that found it. The $555.00 gap and 9 vs 11 were computed from the typed sheet. |
| Honest limits | Branch A only. The two rows are planted and disclosed in the long-form, and the caption says "typed messy on purpose". The AI could not see the text date in row 15 when pasted (ep01 check 4 note), so the clip does not blame the model for it. If the filmed run returns a different formula, re-cut as ep01 Branch B ("the count matched, here is how I knew") and do not post this version. **Computed, not run in Excel yet:** confirm SUMIFS = 2,447.50 and COUNTIFS = 9 in Excel before filming. |

## Clip 2 | ep04 | "The AI's tests all passed. Mine didn't."

| Field | Value |
|---|---|
| Episode | ep04, "AI wrote my function and my tests passed. Then I attacked it" (clip C1 in `ep04/clips.md`) |
| In / out | **0:00 - 0:35** of the long-form (cold open), cut to 32 s, plus the failing line from beat 4.2 (7:55-8:30) as the proof shot |
| Section | Cold open, with the pass 3 check as the receipt |
| Hook (first 2 s, spoken and on screen) | Branch A: "The AI's tests all passed. Mine didn't." |
| What happens | The AI's function (blue) beside its green test run. Hard cut to my hostile-input test: the returned string with `<script>alert(1)</script>` unchanged and boxed red, against the expected `&lt;script&gt;...` Then `Its own tests: X of X pass. My hostile test: FAIL.` |
| On-screen text | `Its own tests: [X] of [X] pass.` `My hostile test: FAIL.` `Model: [MODEL] / [DATE]`. Only text in a terminal; nothing is run against a site. |
| Caption | "One small function from an AI. Its own tests: all green. Then one input a stranger could type into a comment box. It came back unchanged, inside the page. On this run, with [MODEL]. Full video on the channel." |
| Why it is strong | It is the exact receipt the channel promises: the AI's work passing its own check and failing the human's. The exact expected strings are computed (`ep04/script.md` section 2), and the measured context (Veracode: XSS defense failed in 86% of relevant samples, vendor-produced) sits one tap away in the long-form. |
| Honest limits | Branch A only. The model may escape correctly; then the clip is Branch B ("I tried to break the AI's code. I couldn't."), also postable, and the title changes. The scanner step is not in this clip, so nothing about scanners is claimed. If no AI run is available, post `ep04/clips.md` C2 instead (the human's own first draft passes the spec example and fails the hostile input; it needs no AI run). |

## What Kenneth needs to do for these to exist

1. Approve or veto the ep03 question and databases (flagged in `episodes/ep03/script.md`) and the ep05 name sets (flagged in `episodes/ep05/script.md` section 1.4).
2. Decide narration (human vs AI voice). Not decided in any script.
3. Record pass 1 and pass 2 for ep01 and ep04 (the two clip sources). Those recordings are the footage; the render queue cuts them after that.
4. Nothing was posted, bought, or signed in. No account was created. No render was run (the queue is the only renderer; a smoke render was not needed to write these files).
