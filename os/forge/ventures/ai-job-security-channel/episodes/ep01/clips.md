# Ep 1 clips: cut from the long-form (Branch C, recorded run)

**Source:** `script.md` and `scenes.json` in this folder. **Format:** vertical 9:16, 20-45 s each. **Updated:** 2026-11-06 after the real AI run (`ai-run.md`). **Status:** staged; nothing posted. `scenes.json` defines clips 1-3 (`node render/make.mjs ep01 --clip N`). The two requested for review are **clip 1 and clip 3**; clip 2 is defined and ready.

## Rules for these clips

- **Post at most 3 per week for this episode.** Order: C1 (error reveal), C2 (prompt and what it got wrong), C3 (the check that catches it).
- **Branch C only.** These clips show what was recorded: the reply said 3,002.50, the formula returns 2,627.50 in Excel. The pre-written Branch A clips (the 2,447.50 / $555 version) are retired. A clip never shows an error that did not occur on the recording.
- Each clip stands alone. Hook = first 2 seconds, spoken and on screen.
- Plain copy. No hype words, no pay or job-safety claims.
- **Disclosure in every caption**, last line: `Model: claude-sonnet-5-5, 2026-11-06. Synthetic data. Narration: AI voice. Full prompts and sheet in the long-form description.`
- Pass colors: amber Manual, blue AI, green Both, red for errors.

## C1. The error reveal (slot a), scenes clip 1, about 22 s

| Field | Value |
|---|---|
| Hook | Spoken: "This AI's formula was three hundred seventy-five dollars off." On screen: `$375 OFF` (red, huge). |
| Body | Compare card: `The reply said 3,002.50` vs `Excel returned 2,627.50`, red `$375.00 gap`; amber `By hand: 3,002.50`. End card `Manual. AI. Both.` |
| Caption | `An AI wrote an Excel formula and told me what it returns. Pasted into Excel, it returned a different number, $375 lower. One row was skipped: a date stored as text. The reply never said so. Model: claude-sonnet-5-5, 2026-11-06. Synthetic data. Narration: AI voice. Full prompts and sheet in the long-form description.` |
| Payoff | The gap, and that the hand total is what exposed it. |

## C2. The prompt, and what it got wrong (slot b), scenes clip 2, about 28 s

| Field | Value |
|---|---|
| Hook | Spoken: "Here is the exact prompt I gave the AI." On screen: prompt 1 (the pasted table is shown as a bracketed note). |
| Body | First lines of the raw reply (verbatim prefix: the SUMPRODUCT and `Result: 3,002.50`), then the Excel result `2,627.50` against the stated `3,002.50`. |
| Caption | `This is the whole prompt: one paragraph, the data pasted in, two rows typed messy on purpose. The formula handled one of them. It missed the other, and it stated a result the sheet does not return. Model: claude-sonnet-5-5, 2026-11-06. Synthetic data. Narration: AI voice. Full prompts and sheet in the long-form description.` |

## C3. The check that catches it (slot c), scenes clip 3, about 23 s

| Field | Value |
|---|---|
| Hook | Spoken: "I checked three rows by hand. All three passed. The formula was still wrong." On screen: three green ticks. |
| Body | Compare card: by hand `11 rows` / `3,002.50` vs formula `10 rows` / `2,627.50`, red `1 row skipped`. Line: "Do the whole task by hand once." |
| Caption | `Spot-checking three rows said the formula was fine. Counting the rows said it skipped one. Do the task by hand once, then you have a number to check against. Model: claude-sonnet-5-5, 2026-11-06. Synthetic data. Narration: AI voice. Full prompts and sheet in the long-form description.` |

## Reserves (not defined in scenes.json)

- **C4 Two rows that look normal.** Retired for Branch C: only one row (row 15, text date) was missed by the AI formula; row 13 (trailing space) was handled. Rewrite as "A date stored as text" if wanted.
- **C5 Minus 17.9 percent or minus 6.2 percent.** Valid with the Branch C numbers: `Used as is: 2,627.50 = -17.9%`, `Checked: 3,002.50 = -6.2%`, budget $3,200 (synthetic). Not defined yet.
- **C6 The five checks.** Branch-independent; the wrap section of the long-form carries it.
