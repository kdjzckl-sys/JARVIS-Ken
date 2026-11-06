# Ep 4 production: asset list and free-stack plan

**Episode:** "AI wrote my function and my tests passed. Then I attacked it". **Inputs:** `script.md`, `clips.md`. **Written:** 2026-11-06. **Status:** plan only. Nothing recorded, installed, downloaded or rendered. **Cost:** $0.

## 0. Box constraints (2026-11-06)

- C: about 9 GB free, RAM commit about 90%, free RAM about 1.9 GB. A 12-minute 1080p screen recording is the heavy item; record at 1080p/30 and check free space first (our floor: stop under 5 GB free, a margin not a measurement).
- The shared render queue (`os/forge/render-queue/run.mjs`) runs one job at a time behind the forge preflight. This episode submits nothing to it; the long-form is a screen recording plus overlays, cut after the shoot. Overlays (cards, tally, source cards) reuse the `jarvis-reels` Remotion install (4.0.484); no npm or pnpm install.
- Never post, buy, sign in or create accounts. The chat app is one the operator is already logged into.

## 1. Pre-flight (text only, do first)

1. Choose and log the scanner (section 3) and its exact command before the AI is opened.
2. Dress rehearsal: paste the prompt into a fresh chat, save the raw reply as text, decide the branch. A rehearsal is a log entry; the filmed run is a separate fresh chat and may differ. If a rehearsal was run, say so in the video and the log.
3. Run the five-test file from `script.md` section 2 against the hand function: expect 5 of 5. Against the naive function: expect 2 of 5. (Both were computed on 2026-11-06 in Python; re-confirm on the shoot machine.)
4. Create the production log (section 5).

## 2. Asset list

### 2a. Screen captures (the spine, 60%+ of runtime)

| # | Capture | Beat |
|---|---|---|
| S1 | Editor: hand draft, then the escaped version, then the five-test file | 2.1-2.4 |
| S2 | Terminal: each of the five inputs on the naive and hand function | 2.2, 2.3 |
| S3 | Chat app: model name and date visible, prompt typed, raw output scrolled | 3.1-3.3 |
| S4 | Terminal: AI's own tests, then my five tests on the AI's function | 3.4, 4.2 |
| S5 | Editor: AI function with the two input points circled | 4.3 |
| S6 | Terminal: scanner on the AI file and on the hand file | 4.4 |
| S7 | Chat: fix prompt and reply (Branch A) and the re-run of my tests | 4.5 |
| S8 | Browser: Veracode press release headline with the 45% and the XSS line highlighted; BLS and Anthropic pages | 1.1, 1.2 |

### 2b. Motion text and cards (Remotion or the editor)

Pass labels (amber/blue/green), the count-up to 1,905,400, source cards in the `Source, date, MEASURED / FORECAST` format, the four-check card, the five-row tally table, the scorecard bars, the end card. Pass colors fixed for the channel; no violet/cyan/gold.

### 2c. B-roll (10% or less of runtime)

Literal only: a code editor on an unrelated file. No stock robots, no AI-generated humans.

### 2d. Audio

Human narration recommended (STRATEGY section 6). Record last, after the branch is known. If AI voice: one consistent voice reading this script, disclosed at beat 3.1 and in the close.

## 3. The scanner (choose before the shoot, log the choice)

The research names no scanner. These are production choices, unverified until run:
- **Bandit** (Python security linter, free, open source). Needs a `pip` install on the shoot machine. This planning pass did not install anything. It targets specific known-risky patterns; the script does not claim it flags an f-string that builds HTML, and the episode is written to work either way.
- **Semgrep** (free open-source CLI, with community rules). Heavier. Optional second scanner, only if RAM allows.

Rules: do not edit the scanner's configuration to get a hit; run its default Python profile; record the tool, version, command and the full output in the log; show the summary line on screen. If neither scanner can be installed, drop beat 4.4 and the C3 clip and say so in the description; do not substitute a claim.

## 4. Edit plan

Path A (preferred, least RAM): CapCut desktop free tier or Windows Clipchamp for the cut; overlays exported once from Remotion as transparent clips. Path B: all in Remotion from the capture files. Do not run the editor and a render at the same time (RAM). Free TTS only if human narration is not used; use the options in ep01 `production.md` section 4.

## 5. Production log (`production-log.txt` in this folder, fill as you go)

Input files (spec text, the five-test file), hand function, the exact prompt, MODEL, DATE, raw AI output, the AI's tests, results of checks 1-4 with the scanner output, fix prompt and reply, stopwatch M/A/B, branch chosen, and whether a rehearsal was run. It is the script's fact base and the originality evidence if monetization is appealed.

## 6. Release gates (the user does the posting)

1. Branch decided from the filmed run only; title matches the branch.
2. Veracode figures labelled vendor-produced, test cases not real code.
3. No claim about scanners that the log does not contain.
4. AI disclosure on screen at beat 3.1 and in the close; YouTube's current creator disclosure setting read before upload (the research does not cover it).
5. YPP self-audit: lay this next to ep01-ep03. If two could swap titles, fix the format.
