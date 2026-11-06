# Ep 1 production: asset list and free-stack build plan

**Episode:** "I let AI write my Excel formulas. Here's the one it got wrong". **Inputs:** `script.md`, `clips.md` (this folder). **Written:** 2026-11-06. **Status:** plan only. Nothing here has been recorded, rendered, downloaded or installed.

## 0. Blockers on this box (measured 2026-11-06)

| Blocker | Number | Consequence |
|---|---|---|
| C: free space | about 143 MB at the last check this session (it was 152 MB at the first, so it is moving) | Cannot hold a screen recording, a render or an audio file. Every capture and render step below is deferred until space is freed |
| Space the sibling venture asked for before any render | at least 5 GB (`ai-baby-reels/research/R4-stack.md`, Day 0 prerequisites) | Use the same figure here as a planning floor. It is not measured for this episode |
| RAM commit | about 91% | Run one tool at a time. No recording while a render or an editor is open |
| No other drive found | `/d` does not exist from the shell | Output has to go to external or cloud storage, or C: has to be cleared first. The user decides where |

Hard rules for this task (honored): no installs, no builds, no renders, no downloads, no git, only small text files. Stop and report if C: free falls under 50 MB.

## 1. Pre-flight (text only, do these first)

1. **Free the space** (user action). Nothing below runs without it.
2. **Type the sheet by hand** from the table in `script.md`. Do not import a CSV: an import will convert the text date in row 15 to a real date and may trim the space in row 13, and the whole episode depends on those two cells staying messy. Check: B13 ends in a space (click the cell, the cursor sits after a gap), A15 is left-aligned with an apostrophe in the bar, `=SUMIFS(F2:F25,B2:B25,"North",A2:A25,">="&DATE(2026,3,1),A2:A25,"<"&DATE(2026,4,1))` returns `2,447.50`, and `COUNTIFS` with the same tests returns `9`. If either differs, stop: the script numbers are wrong for that Excel build. (Not yet tested here; the expected values were computed, not run in Excel.)
3. **Dress-rehearse pass 2 in text** (no recording): paste prompt 1 into a fresh chat with the model you will film, and save the raw reply as text. This is the STRATEGY "Next" item 1. Decide the branch (A, B or C) from it. If the reply is Branch B, the title and cold open change before anything is filmed. A rehearsal reply is a log entry only; the filmed run is a separate fresh chat and may differ. Film whatever the filmed run returns.
4. **Create the production log** (section 6) and fill it as you go.
5. **Record the human narration last**, after the branch is known, so the voiceover matches the real result.

## 2. Asset list

### 2a. Screen captures to record (the spine, target 60%+ of runtime)

Record the screen at 1920x1080, 30 fps, system audio off, microphone off (narration is added later). One take per file; keep every take.

| ID | Capture | Script section | Approx. length of raw | Notes |
|---|---|---|---|---|
| S01 | Excel: slow scroll of the finished sheet, row 1 to 25 | 1:30-1:50 | 30 s | No highlights on rows 13, 15 |
| S02 | Manual tally: read down the sheet, type each row into a text window | 2:30-4:00 | 3-4 min raw, sped 2x in the edit | Keep real hesitation. Do not edit out a real mistake |
| S03 | Calculator adding the 11 values | 4:00-4:30 | 1 min | Running total visible |
| S04 | Typing the SUMIFS by hand, Enter, result `2,447.50` | 4:30-5:25 | 1.5 min | Zoomable, font size 16+ in the bar |
| S05 | Chat window: prompt 1 typed or pasted, table pasted | 5:45-6:30 | 1 min | Fresh chat. Model name and date visible on screen |
| S06 | Chat window: raw reply scrolls, formula pasted into the sheet, result | 6:30-7:15 | 2 min | Never cut the output |
| S07 | Chat window: prompt 2 and reply | 7:15-7:50 | 1 min | Same chat as S05 |
| S08 | Check 1: `COUNTA`, `ROWS`, range borders | 8:10-8:50 | 1 min | |
| S09 | Check 2: clear a revenue cell, watch the total, undo, x3 | 8:50-9:35 | 2 min | Rows 6, 12, 22 |
| S10 | Check 3: `COUNTIFS` returns 9; total vs key | 9:35-10:20 | 1 min | |
| S11 | Check 4: helper column G, click B13 and A15 | 10:20-10:50 | 1.5 min | |
| S12 | Check 5: prompt 3, reply, new result `3,002.50`, variance | 10:50-11:15 | 2 min | Shown whatever the reply is |
| S13 | Variance formulas in H1:H4 | 7:50 and 10:50 | 1 min | `-752.50 / -23.5%` then `-197.50 / -6.2%` |

Capture tool, free: the Windows 11 Snipping Tool's built-in screen recorder or Xbox Game Bar (Win+G), both ship with Windows. OBS Studio is the free alternative but needs a download, so it is out until space and the no-download rule are lifted. Which Windows tool is installed and its output format were not checked here.

### 2b. Motion text, cards and overlays (built in the editor or in Remotion)

| ID | Item | Text source |
|---|---|---|
| M01 | Pass cards: PASS 1 MANUAL (amber), PASS 2 AI (blue), PASS 3 BOTH (green); 2 s each | `script.md` |
| M02 | Thin top bar, 3 colors, shows the current pass | fixed |
| M03 | Source cards x5: BLS clerks (1,532,400; -6% FORECAST), BLS accountants (1,595,200; +5% FORECAST), Stanford (about 19% below trend, descriptive), Gallup (SEARCH-ONLY), Thorne and FLARE takeaway card | `script.md` stakes and takeaway |
| M04 | Split-screen layout, left amber / right blue, with the red gap label | fixed |
| M05 | Q1 / Q2 question text, amber then blue | `script.md` |
| M06 | Five-check checklist card (tick animation, green) | `script.md` verification checklist |
| M07 | Scorecard table | stopwatch log |
| M08 | Disclosure strip for pass 2 and the end-card disclosure | model name, date, narration type |
| M09 | End card with next-episode teaser | `script.md` |
| M10 | Clip end card "Manual. AI. Both." (2-3 s) | `clips.md` |

Colors: Manual amber, AI blue, Both green, errors red. Do not reuse Alt. Ego's violet / cyan / gold. Exact hex values are not set in the research; pick them once in the editor and write them in the production log so later episodes match.

### 2c. B-roll (literal, 10% or less of runtime)

Only two shots, about 10 s total: a ledger page and a spreadsheet grid (0:35-0:55). Source: a free-license photo or a screen grab of an empty sheet. A screen grab is preferred (no download, no license question). By the section map this is about 1% of runtime. No stock robots, no glowing brains, no generated people.

### 2d. Audio

| ID | Item | Plan |
|---|---|---|
| A01 | Narration, about 1,630 words (see `script.md`) | Human-recorded is recommended (`STRATEGY.md` section 6). Record with the free Windows Voice Recorder or the editor's built-in recorder, mono, quiet room |
| A02 | Hook lines for the clips (6 short lines) | Record in the same session as A01 |
| A03 | Music bed | None for the pilot. Leave it out rather than introduce a license question |
| A04 | Optional AI voice, if human narration is not possible | See section 4 |

### 2e. Text deliverables for upload (write when the cut is final)

Description with the full three prompts, model name, run date, a line saying what a human did (pass 1, the checks, the script), and the sheet table. Captions for each clip are drafted in `clips.md`. Thumbnail: split screen of `2,447.50` and `3,002.50`, red gap label, no face, no stock art. Thumbnail text is limited to the two numbers and "$555 off"; check the final wording against the recording.

## 3. Edit plan

Two free paths. Pick one per episode and keep it for the season.

### Path A: CapCut (desktop, free tier) or the Windows Clipchamp that ships with Windows 11

1. New 16:9 project, 1080p, 30 fps. Import S01-S13 and A01.
2. Lay narration on the audio track first. Cut screen takes to the narration, not the other way around.
3. Apply the section map from `script.md` as markers (9 sections).
4. Speed S02 to 2x. Add zoom keyframes on the cell or line being discussed.
5. Add the top bar (M02) as one long shape layer with three color segments timed to the passes.
6. Build cards M01, M03, M05-M09 as text and shape layers. Keep each source card on screen for at least 4 s.
7. Split screen (M04): two clips side by side with a red text label.
8. Burn captions from the script text (the editor's auto-caption is optional; check them word for word against the script, since the numbers must be right).
9. Export 1080p H.264 to a drive with space. Watch it once at normal speed with sound before anything else.
10. Clips: duplicate the project, cut each clip from `clips.md` by script timecode, reframe to 9:16, add the hook text and the end card, export one at a time.

What was not verified: current CapCut free-tier limits (export length, watermark, which effects are paid). Check on first use; if a paid-only feature is needed, drop the feature, not the rule.

### Path B: Remotion (`jarvis-reels`, already on the box per the sibling venture's pipeline)

1. A new composition is build work and is not done here. It would take a JSON spec of beats (screen clip file, in and out seconds, overlay text, source card, pass color) and render with `OffthreadVideo` for the screen takes and React components for cards and the top bar.
2. Existing `jarvis-reels` compositions are Ken-Burns stills and a captioned reel (`NapReel`); they do not play screen recordings with overlays. Reusing the spec idea (one JSON in, one master out) is reasonable; reusing the compositions as they are is not.
3. Render at most one video at a time (RAM floor of 1.5 GB free, per the sibling pipeline's gate). A 12-minute 1080p render is a heavy job on this box; Path A in a desktop editor may be the lighter option once space exists. This comparison was not measured.
4. If chosen: write the spec for ep01 as text first (small file), dry-run it, then render only after the space and RAM conditions in section 0 hold.

## 4. Free TTS options (only if human narration is not used)

Every option below is unverified on this box. Whichever is used, the script is still written by a human for this episode, and the narration is disclosed on screen and in the description (`STRATEGY.md` section 3, AI disclosure).

| Option | Cost | Notes |
|---|---|---|
| Record your own voice | free | Recommended for the pilots. Fits the YPP mitigation (`STRATEGY.md` section 6, item 4) |
| Windows built-in speech (System.Speech / "Narrator" voices) | free, ships with Windows | Lowest effort, no download. Quality is robotic; judge by ear before using on a 12-minute piece |
| Piper (open-source local TTS) | free | Named as the free option in the sibling venture's stack research (voices are adult). Whether it is installed on this box was not checked; install and voice download are out of scope until the rules lift |
| Gemini TTS via the sibling pipeline | free tier per that pipeline's README | Needs an API key already on the box; not used here, because it is a network call to a third party and this task forbids calls that are not needed. Class B text only if ever used |

Do not use a paid voice. Do not clone anyone's voice.

## 5. Build timeline (for planning, not measured)

This is a sequence, not a time estimate; no timings for this work have been measured.

1. Free space and RAM. 2. Type the sheet and run the pre-flight checks. 3. Dress rehearsal in text; decide the branch. 4. Record S01-S13 in order (the order is the script order; one session if possible so the sheet state is consistent). 5. Fill the production log while recording. 6. Update `script.md` voiceover for the real result, then record narration. 7. Edit the long-form. 8. Watch the full cut once. 9. Cut clips C1, C2, C3 first. 10. Self-audit (section 7). 11. Upload is a manual step by the user. This task posts nothing.

## 6. Production log (one small text file per episode: `production-log.txt` in this folder)

Create it at step 3 of section 1. Fields, filled during recording:

```
EPISODE: ep01
INPUT FILE: March sheet, typed by hand, A1:F25 (see script.md)
EXCEL VERSION: [fill]
PLAIN SUMIFS RESULT ON THE SHEET: [expected 2447.50, fill actual]
COUNTIFS RESULT: [expected 9, fill actual]
HAND TALLY: [expected 3002.50, 11 rows, fill actual]
MODEL: [name]   RUN DATE: [YYYY-MM-DD]   FRESH CHAT: [yes/no]
PROMPT 1 (exact): [paste]
RAW REPLY 1: [paste]
RESULT OF AI FORMULA IN SHEET: [number]
BRANCH: [A / B / C]
PROMPT 2 (exact): [paste]   RAW REPLY 2: [paste]
CHECK 1 range coverage: [pass/fail + note]
CHECK 2 three rows (6, 12, 22): [pass/fail + totals]
CHECK 3 count and total: [formula count vs 11; total vs 3002.50]
CHECK 4 rows found: [13, 15 expected]
PROMPT 3 (exact): [paste]   RAW REPLY 3: [paste]
FINAL RESULT: [number, matches key? yes/no]
STOPWATCH: manual [mm:ss]  AI [mm:ss]  both [mm:ss]
NARRATION: [human / AI voice, name of tool]
HEX COLORS USED: amber [ ] blue [ ] green [ ] red [ ]
```

This file is also the originality evidence if monetization is ever reviewed (`STRATEGY.md` section 3).

## 7. Release gates before anything is posted (the user does the posting)

- [ ] Every number on screen has a source card or is on the synthetic sheet. FORECAST and MEASURED labels are right.
- [ ] Voiceover contains "on this run" wording wherever it describes the AI result, and no pay, safe-job or mass-loss claim.
- [ ] The cold open matches the filmed result (Branch A, or the Branch B/C rewrite).
- [ ] Disclosure strip and end-card line show the real model name and date, and the real narration type.
- [ ] Read the current YouTube help page on altered or synthetic content before the first upload; `STRATEGY.md` says the research does not cover its current rules.
- [ ] Self-audit from `STRATEGY.md` section 6, item 8, once there are 10 uploads. With one episode, the check is that the video would not be mistaken for a template.
- [ ] Name, handle and any account: not created. `/greenlight` runs first. Nothing here signs in, creates an account, posts or buys.

## 8. Stack summary

Screen capture: Windows built-in recorder (free). Edit: CapCut free tier or Windows Clipchamp (Path A), or Remotion in `jarvis-reels` after a build step (Path B). Voice: your own recording, with Windows built-in speech or Piper as unverified fallbacks. Captions: burned in from the script text. Storage: a drive with space, to be chosen by the user. Total spend: $0. No paid tool is required by this plan.
