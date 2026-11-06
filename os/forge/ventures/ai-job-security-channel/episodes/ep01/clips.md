# Ep 1 clips: cut from the long-form script

**Source:** `script.md` in this folder (timecodes are script timecodes, Branch A). **Format:** vertical 9:16, 20-45 s each. **Written:** 2026-11-06. **Status:** staged; nothing posted.

## Rules for these clips

- **Post at most 3 per week for this episode** (STRATEGY section 3 and section 6: at most 3 shorts per long-form; never multiple uploads a day). Post order and the three that satisfy the strategy's (a)/(b)/(c) split: **C1 (error reveal), C2 (prompt and what it got wrong), C3 (the one check that catches it).** C4-C6 are reserves and are not posted unless one of the first three is dropped. Six are listed so a bad cut has a fallback; the volume cap still applies.
- **Branch dependence.** Clips C1, C2, C4, C5 only exist if the pass 2 recording went Branch A (the AI returned `2,447.50`). If it went Branch B, only C3 (rewritten to the passing checks) and C6 survive; if Branch C, re-time everything to the real error. A clip never shows an error that did not occur on the recording.
- **Each clip stands alone**: its own setup in the first seconds and its own payoff. A clip that only makes sense after the long-form is not posted.
- **Hook** = the first 2 seconds. Each hook line is a short extra voiceover line to be recorded with the episode narration (one new line each, not in the script body), plus the text on screen. Hooks state only what is true on the recording.
- **Plain copy.** No hype words, no doom words. No pay or job-safety claims. Any external number carries a source card on screen.
- **Disclosure in every caption**, last line: `Model: [MODEL NAME], [DATE]. Synthetic data. Full prompts and sheet in the long-form description.` Add `Narration: AI voice.` if an AI voice was used.
- **Pass colors:** amber Manual, blue AI, green Both, red for errors. Top bar shows the current pass.

---

## C1. The error reveal (post slot a)

| Field | Value |
|---|---|
| Script in / out | **0:00 - 0:35** (cold open) |
| Target length | 35 s |
| First-2-seconds hook (spoken + on screen) | Spoken: "This AI answer was five hundred fifty-five dollars off." On screen, big: `$555 OFF` with the cell `2,447.50` behind it. |
| Body | Script cold open as written: AI cell `2,447.50`, hand tally `3,002.50` on split screen, red `$555.00 gap`, "Two rows." Cut the title-card line at 0:25-0:35 down to a 2 s end card. |
| On-screen text (in order) | `$555 OFF` (0-2 s). `AI: 2,447.50` blue, `By hand: 3,002.50` amber (3-14 s). `2 rows skipped` red (14-22 s). `Manual. AI. Both.` (end card, last 3 s). |
| Caption | `I asked an AI for an Excel formula on a sheet with two messy rows. The total was $555 off, and nothing in its answer said so. Here is how I knew. Model: [MODEL NAME], [DATE]. Synthetic data. Full prompts and sheet in the long-form description.` |
| Payoff | The gap, and that the hand total is what exposed it. |
| Dependency | Branch A only. |

## C2. The prompt, and what it got wrong (post slot b)

| Field | Value |
|---|---|
| Script in / out | **6:32 - 7:12** (pass 2 reply and paste), with the prompt shown as an overlay (do not include 5:45-6:30) |
| Target length | 40 s |
| First-2-seconds hook | Spoken: "Here is the exact prompt I gave the AI." On screen: the prompt 1 text, large, fills the frame for 2 s. |
| Body | Hold the prompt text for 3 s (reuse the recording from 5:45-6:30, trimmed to the sentence "Write one Excel formula that returns the total Revenue for Region North in March 2026"). Then script 6:32-7:12: raw reply scrolls, formula zoomed, pasted into the sheet, `2,447.50`. Last 5 s: the caption line "Nothing in the reply said the data looked off." |
| On-screen text (in order) | `The exact prompt` (0-4 s). `Model: [MODEL NAME] / [DATE]` (corner, whole clip). `Fresh chat. Raw output.` (4-8 s). `Result: 2,447.50` blue (30-36 s). `Reply said nothing about the data` (36-40 s). |
| Caption | `This is the whole prompt. One paragraph, data pasted in, two rows typed messy on purpose. The formula was the standard one. The total was $555 short, and the reply did not flag the rows it skipped. Model: [MODEL NAME], [DATE]. Synthetic data. Full prompts and sheet in the long-form description.` |
| Payoff | The result looks reasonable and gives no warning. |
| Dependency | Branch A only. Reply must be shown unedited. |

## C3. The check that catches it (post slot c)

| Field | Value |
|---|---|
| Script in / out | **9:22 - 10:07** (end of check 2 into check 3) |
| Target length | 45 s |
| First-2-seconds hook | Spoken: "I checked three rows by hand. All three passed. The formula was still wrong." On screen: three green ticks, then a red X. |
| Body | Script 9:22 ("Notice what that means... It would have shipped.") then check 3: `COUNTIFS` returns `9`, hand count `11`, the totals `3,002.50` vs `2,447.50`, red box, the line "The full hand tally is what caught it." |
| On-screen text (in order) | `3 rows by hand: 3 pass` green (0-6 s). `Count: formula 9 / by hand 11` (14-26 s). `Total: 2,447.50 vs 3,002.50` (26-36 s). `Do the whole task by hand once` (38-45 s). |
| Caption | `Spot-checking three rows said the formula was fine. Counting the rows said it skipped two. Do the task by hand once, then you have a number to check against. Synthetic data. Full prompts and sheet in the long-form description.` |
| Payoff | The one check that works (count and total against your own hand tally) and why spot checks alone are not enough. |
| Dependency | Branch A. Under Branch B, rewrite as "the count matched, here is how I knew it was right" and re-cut. |

---

## C4. Two rows that look normal (reserve)

| Field | Value |
|---|---|
| Script in / out | **10:20 - 10:50** (check 4) |
| Target length | 30 s |
| First-2-seconds hook | Spoken: "Two rows were wrong. They look completely normal." On screen: rows 13 and 15 on the sheet, no highlight. |
| Body | Helper column "in / out", rows 13 and 15 flagged "out"; click B13 (trailing space after "North"); click A15 (date left-aligned, apostrophe in the bar). Last line: "A formula does exactly what you wrote. It cannot know what you meant." |
| On-screen text (in order) | `Row 13: "North "` with the space marked in red (4-13 s). `Row 15: date stored as text` (13-24 s). `Both look normal` (24-30 s). |
| Caption | `A trailing space and a date stored as text. I typed both on purpose. Neither is obvious in the cell, and either one makes this formula skip a row. Synthetic data. Full prompts and sheet in the long-form description.` |
| Payoff | What the two hidden problems are. |
| Dependency | Needs the sheet's two traps (always true) and the formula result from pass 2 or pass 1 (own formula gives `2,447.50` regardless of the AI branch). Can be posted under any branch, with the first line adjusted. |

## C5. Minus 23.5 percent or minus 6.2 percent (reserve)

| Field | Value |
|---|---|
| Script in / out | **11:15 - 11:50** (scorecard), plus the variance line from 10:50-11:15 (the last sentence of the check 5 voiceover) |
| Target length | 40 s |
| First-2-seconds hook | Spoken: "Minus twenty-three percent, or minus six? One wrong cell decides." On screen: `-23.5%` red beside `-6.2%` green. |
| Body | Script 10:50-11:15 last two sentences (variance becomes minus 197.50, minus 6.2%), then the scorecard card and the VO about the report. |
| On-screen text (in order) | `Budget $3,200 (synthetic)` (0-6 s). `Unchecked: $2,447.50 = -23.5%` red (6-17 s). `Checked: $3,002.50 = -6.2%` green (17-28 s). `On this run, my stopwatch` (28-34 s). |
| Caption | `Same budget, same sheet. A wrong total turned a small miss into a bad month on paper. Why you check the number under the variance. Model: [MODEL NAME], [DATE]. Synthetic data. Full prompts and sheet in the long-form description.` |
| Payoff | The cost of a wrong total in the number a manager reads. |
| Dependency | Branch A. |

## C6. The five checks (reserve)

| Field | Value |
|---|---|
| Script in / out | **11:50 - 12:25** (takeaway) |
| Target length | 35 s (cut the two research sentences if over 45) |
| First-2-seconds hook | Spoken: "Five checks for any formula an AI gives you." On screen: the five-item card. |
| Body | Script takeaway: the five checks read in order, then the research sentences. Drop the homework sentence first if length demands. |
| On-screen text (in order) | The five checks as a list, one line per beat: `1 Ranges reach the last row` `2 Compute 3 rows by hand` `3 Count and total vs your hand tally` `4 Read every row that differs` `5 Give the AI the evidence, re-check`. Source card for Thorne (arXiv 2309.00095, 2023, abstract only) at the end, 4 s. |
| Caption | `A checklist for any Excel formula an AI writes. Works for formulas you wrote yourself too. Synthetic data. Full checklist in the long-form description.` |
| Payoff | The checklist itself. |
| Dependency | None on branch. The clip makes no claim about this run. |

---

## Cut notes (all clips)

- Reframe the 16:9 screen recording to 9:16 by cropping to the area being discussed (cell, formula bar, or two-column split). Do not letterbox with a blurred fill. Zoom keyframes are on the cursor, per the format bible.
- Burn captions (subtitles) from the voiceover text; the text is already in `script.md`.
- B-roll: none in clips. Screen recording only.
- Length check after the edit: `ffprobe` is not needed; the editor's timeline readout is enough. Re-time if a clip lands outside 20-45 s.
- Volume cap reminder: C1, C2, C3 are the week's three. Hold C4-C6 and do not post them in the same week.
