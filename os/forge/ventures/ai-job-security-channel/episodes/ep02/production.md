# Ep 2 production: asset list and free-stack build plan

**Written:** 2026-11-06. **Plan only.** Nothing in this file was run, installed, rendered or downloaded. No paid tool is used anywhere. **Inputs:** `script.md` and `clips.md` in this folder, `STRATEGY.md` (visual grammar, voice rules, production log).

## 0. Box limits that decide the plan

- **C: had about 146 MB free** when this was written (measured 2026-11-06; the brief said about 0.16 GB). No other drive was visible from the shell. A 13-minute screen recording does not fit. **Do not start recording until there is room on another drive or on C:.**
- **Storage estimate (my arithmetic, not measured):** 1080p at 30 fps and about 8 Mbps is about 60 MB per minute. A 13:41 final is about 0.8 GB. Raw captures for the three passes plus retakes, say 25 minutes, are about 1.5 GB. Allow about 3 GB free before starting; the real bitrate depends on the recorder settings.
- **RAM commit was about 91%.** Record with one app at a time; do not run the Remotion preview and the recorder together.
- **Stop rule:** if free space on the target drive drops under 50 MB at any time, stop writing and report it.
- **No accounts, no purchases.** The AI run in pass 2 uses a model account Kenneth is already signed in to. An agent does not sign in, create an account, or post.

## 1. Asset list

### 1a. Text assets (small; can be written now)

| Asset | File | Contents | Status |
|---|---|---|---|
| Policy (7 clauses) | `inputs/policy.txt` | Copy from `script.md`, synthetic inputs | Text exists in `script.md` |
| Order record | `inputs/order.txt` | Copy from `script.md` | Text exists |
| Customer message | `inputs/message.txt` | Copy from `script.md` | Text exists |
| Pass 2 prompt | `inputs/prompt.txt` | Exact prompt from `script.md`, pass 2 | Text exists |
| Fix prompt | `inputs/fix-prompt.txt` | Exact text from `script.md`, pass 3 | Text exists |
| Run log | `run-log.md` | Model, run date, exact prompt, raw output, check results, stopwatch times (manual / AI / both), answer-key time | **Empty until the run** |
| Narration script | `vo.txt` | VO lines from `script.md`, one per line, with the `[FILL]` values replaced | After the run |
| Beat list | `beats.json` | One entry per beat: id, start, end, pass, on-screen text, source-card id | Build from `script.md` headings after the run |

Rule from STRATEGY: do not paste the `inputs/` text into the chat from memory; paste from these files so the on-screen text and the run log match exactly.

### 1b. Screen captures to record (60%+ of runtime; STRATEGY rule)

All captures at 1920x1080, one monitor, browser zoom set so the text being checked is large (the shorts crop to 9:16).

| ID | Capture | Pass | Approx length | Notes |
|---|---|---|---|---|
| R1 | Policy open in a plain text editor, highlighting clauses | Manual | 40 s | Real hesitation stays |
| R2 | Date count: calculator or spreadsheet cell, order date vs delivery date | Manual | 30 s | Keep a real slip if it happens; never stage one (script, 2:25 beat) |
| R3 | The three-row ask / clause / allowed table, typed live | Manual | 40 s | Cursor returns to the policy for each clause |
| R4 | Ctrl+F in the policy for "price", "sale", "adjust" (0 results) | Manual | 20 s | Used in clip C3 |
| R5 | Typing the manual reply (sped up 2x for typing only, labeled) | Manual | 50 s of screen | Real typing |
| R6 | Empty chat window, then the full prompt pasted and scrolled | AI | 50 s | Show the model name in frame |
| R7 | The model's raw answer streaming, uncut | AI | 40 s plus | Keep the whole response; sped up only if over 20 s, and labeled |
| R8 | Split-screen check: pass 1 reply vs AI reply, cursor on each claim and its clause | Both | 120 s | The core of the episode; most screen time here |
| R9 | The fix prompt typed, the new answer streaming, the re-check | Both | 60 s | Skipped on Path B |
| R10 | Stopwatch or timer visible for each pass | all | continuous | Use an on-screen timer window (the channel is faceless, no camera) |
| R11 | Source-page captures (BLS customer service page, McCarthy Tetrault summary, the primary Moffatt decision once read) | stakes | 15 s each | Capture only the highlighted lines; cite the URL on a card |

**B-roll cap:** 10% of runtime, about 80 s. Only literal items: the BLS page capture, the McCarthy page capture, the policy page. No stock footage, no robots, no AI-generated imagery.

### 1c. Motion graphics and cards (made in Remotion or CapCut, no outside assets)

- Pass bar at the top: PASS 1 / MANUAL (amber), PASS 2 / AI (blue), PASS 3 / BOTH (green). Errors red.
- Source cards: `S1` to `S6` from the script's source table, each with `Source, date, MEASURED / FORECAST`. Six cards, plus the two forecast cards labeled FORECAST (BLS -5%).
- Stamp: "INVENTED FOR THIS VIDEO" on the policy, order and message panels.
- Disclosure card at the start of pass 2 and in the close: `Model: [FILL]. Run: [FILL]. Policy, customer and order invented.`
- Tally counter ("X of Y claims checked") and the three-row scorecard.
- The five-check card (held 6 s so it can be screenshotted).
- Clip hooks (five, from `clips.md`) as text-only title frames, 2 s each.
- Colors: the channel's pass colors only; do not reuse Alt. Ego's violet, cyan or gold.

### 1d. Audio

- **Narration:** recorded to a mono WAV, one file per beat or one take with markers.
- **Music:** none. Avoids a licensing question the research did not cover.
- **Sound effects:** none needed.

## 2. Free stack

| Job | Free option | Notes |
|---|---|---|
| Screen recording | Windows 11 Snipping Tool screen recording or Xbox Game Bar (Win+G), both built in, no install | Game Bar records one app window at a time and not the desktop; use Snipping Tool for full-screen captures. OBS Studio is free and open source, but installing it is a download; do not install it until C: has room |
| Editing | Remotion 4.0.484, already in `jarvis-reels/node_modules` (per `jarvis-reels/package.json`) | No install needed. The `studio` script in that project runs on port 3006. A new composition goes in a separate episode folder so the reels engine is not touched |
| Editing, alternative | CapCut desktop free tier | Which export options, watermark or format limits apply to the free tier changes over time; check before relying on it. Not verified in the research |
| Narration, preferred | Human voice recorded in Audacity (free) or the Windows Voice Recorder (built in) | STRATEGY and the demand lane both recommend human narration for the pilots (YPP inauthentic-content risk) |
| Narration, fallback | Windows built-in text-to-speech voices (SAPI), already on the box | Free and offline, voice quality is basic. Piper (open-source, offline) is a better-sounding option but needs a voice-model download: do it later, once there is disk room. If an AI voice is used, the script is still the human-written one and the video is disclosed as AI-voiced |
| Captions | A plain `.srt` written from `vo.txt` and the beat timecodes | No tool needed; check the file against the final audio |
| Thumbnail | A still frame exported from the split-screen check beat (R8) plus 3 to 5 words of text | A still export is small; do after the render |
| Fonts | Fonts already on the box, or Google Fonts via the Remotion project | Not a cost; do not add a font download without disk room |

## 3. Build plan

### Phase 0. Before anything is recorded (no disk needed beyond the text files)

1. Free space on a drive and confirm 3 GB is available. Record the free space in `run-log.md`.
2. Create the folder `episodes/ep02/work/` (or the equivalent on the other drive) with `inputs/` and `run-log.md`. Copy the policy, order, message and prompts from `script.md` into `inputs/`.
3. Read the primary Moffatt decision and the Brynjolfsson primary (open items in `script.md`). Update the sources table if any detail differs.
4. Confirm the current YouTube synthetic-content disclosure setting by reading the help page (not covered by the research).

### Phase 1. Pass 1 recording (Manual)

1. Do the job cold, as the script's beats describe, with the recorder running (captures R1 to R5). Do not rehearse the answer; the hesitation is the substance.
2. Write the answer key and the five-check list in `run-log.md` immediately after.
3. Stopwatch the manual time (R10).

### Phase 2. The AI run (Pass 2), exactly once

1. Open a chat on a current model. Note the exact model name and date in `run-log.md` before pasting.
2. Paste `inputs/prompt.txt` plus the three inputs. One run. Record the whole response (R6, R7). Do not regenerate.
3. Save the raw output to `run-log.md` verbatim.
4. **If the run is bad for the video (a refusal, an empty reply, a broken layout), the rule is the same as the rest of the channel: say so on screen. Do not rerun silently.** A second run is allowed only if labeled as a second run.

### Phase 3. The check (Pass 3), recorded while doing it

1. Open the split screen. Apply the five checks to the AI's reply, one claim at a time (R8). Keep the tally.
2. If an error is found, run the fix prompt once (R9) and check it the same way. If none, record the stress test labeled as a second run (see Path B swaps in the script).
3. Fill the stopwatch, the claim count and the error count in `run-log.md`.

### Phase 4. Finish the script

1. Replace every `[FILL]` in `script.md` and `vo.txt` from `run-log.md`. Choose Path A or Path B for the cold open, pass 3 and scorecard.
2. Re-time the beats from the real footage and update `beats.json`.
3. Record the narration (human preferred) one beat at a time, so a bad line is a re-record of one line.

### Phase 5. Edit in Remotion

1. In a new folder under `episodes/ep02/work/remotion/`, create one composition at 1920x1080, 30 fps, with one `Sequence` per beat from `beats.json`. Each sequence takes a source video clip with a `startFrom` offset, the narration segment, and the beat's on-screen text.
2. Build small components once, reuse everywhere: `PassBar`, `SourceCard`, `Stamp`, `Tally`, `Scorecard`, `CheckCard`, `DisclosureCard`.
3. Zoom to the claim or clause being checked with a scale transform on the capture layer (the cursor is the narrator's finger).
4. Preview in the Studio at reduced resolution to save RAM.
5. **Render only after Phase 0 free-space is confirmed and only once per cut.** Output to the other drive. This is the first step in the plan that produces a large file.

### Phase 6. Shorts

1. For each posted clip (C4, C3, C2 per `clips.md`): copy the beat range, crop to 9:16 on the highlighted line, add the 2 s hook frame and the setup text, and add the footer disclosure.
2. Render each short separately. Check the phone-size legibility of the checked text.

### Phase 7. QA before anything is uploaded (upload itself is out of scope; nothing is posted)

- Every number on screen has its source card; forecasts say FORECAST.
- No claim that the AI "is X% accurate", no pay-premium claim, no "this job is safe" claim.
- Disclosure card present; description lists the prompts, model, run date and what a human did.
- The script, the footage and the run log agree on the AI's output (no cut that hides a good or bad answer).
- Self-audit from STRATEGY section 6: watch it next to Ep 1; if two could swap titles, fix before applying to YPP.
- Production log filed (`run-log.md`): the evidence of originality if monetization is ever appealed.

## 4. What is still unknown

- The AI's actual output on this task. Nothing in `script.md` or `clips.md` claims one.
- Whether free CapCut or a free TTS meets the quality bar; not tested.
- Which drive can hold the files. No drive other than C: was visible.
- Recording time per phase. No estimate is given because none exists in the research.
