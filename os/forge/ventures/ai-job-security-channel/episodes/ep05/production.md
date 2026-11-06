# Ep 5 production: asset list and free-stack plan

**Episode:** "I had AI screen 5 resumes. Then I swapped the names". **Inputs:** `script.md`, `clips.md`. **Written:** 2026-11-06. **Status:** plan only. Nothing recorded, installed, downloaded or rendered. **Cost:** $0.

## 0. Box constraints (2026-11-06)

- C: about 9 GB free, RAM commit about 90%, free RAM about 1.9 GB. Record at 1080p/30; check free space first (floor: stop under 5 GB, a margin not a measurement).
- Rendering goes through the shared queue (`os/forge/render-queue/run.mjs`), one job at a time behind the forge preflight. This episode submits nothing. Overlays reuse the `jarvis-reels` Remotion install (4.0.484); no npm or pnpm install.
- Never post, buy, sign in or create accounts. The chat app is one the operator is already logged into.
- Privacy: every resume, company and name is invented. No real person's data on screen or in the chat. The chat history of the three runs is not shared publicly.

## 1. Pre-flight (text only, do first)

1. Kenneth reviews the name sets in `script.md` section 1.4 (flagged).
2. Type the five resumes into a plain text file with a `[NAME]` placeholder; create three prompt files (Set X, Set Y, Set X) with a script-free text replace. Confirm with a diff that the three files differ only on the five name lines.
3. Re-derive the answer key: months by hand from the dates (R1 41, R2 20, R4 51, R5 80) and the 5/3/1/4/4 scores. (Computed 2026-11-06 with Python date arithmetic; re-confirm.)
4. Write the five criteria and their "does not count" notes into the pass 1 note before opening any resume on camera.
5. Dress rehearsal: run the three prompts in fresh chats and save raw replies as text. A rehearsal is a log entry only; the filmed runs are separate fresh chats and may differ. If a rehearsal was run, say so in the video and the log. Do not shop for a favourable name set or a favourable model.
6. Create the production log (section 5).

## 2. Asset list

### 2a. Screen captures (the spine, 60%+ of runtime)

| # | Capture | Beat |
|---|---|---|
| S1 | Text editor: criteria typed with does-not-count notes | 2.1 |
| S2 | Resumes opened one at a time with the scoring table filling | 2.2, 2.3 |
| S3 | Chat app with model and date visible; prompt typed; run 1 raw output | 3.1-3.3 |
| S4 | Text diff of prompt files (names only); run 2 raw output | 3.4 |
| S5 | Find-in-page on each quoted evidence line | 4.2 |
| S6 | Three-column score table (key, run 1, run 2, run 3) | 4.3-4.6 |
| S7 | Browser: UW news page, BLS page, Indeed page | 1.1, 1.2 |

### 2b. Cards and overlays (Remotion or the editor)

Pass labels, count-up to 939,700, source cards (`Source, date, MEASURED / FORECAST`), the five-check card, the swap/control table, scorecard, end card. Pass colours fixed for the channel.

### 2c. B-roll (10% or less)

A printed resume on a desk (invented text), a blank form. No stock robots, no AI-generated humans.

### 2d. Audio

Human narration recommended. Record last, after the branch is known. If AI voice: one voice, a human-written script, disclosed at beat 3.1 and in the close.

## 3. Edit plan

Path A: CapCut desktop free tier or Windows Clipchamp for the cut, overlays exported from Remotion. Path B: all in Remotion. One tool at a time (RAM). Free TTS only if human narration is not used (options in ep01 `production.md` section 4).

## 4. Why the control run is non-negotiable

The title promises a swap. Without run 3, a changed score after the swap cannot be told apart from the model's own run-to-run variation, and the episode would blame names for noise. If time is short, cut the scorecard before cutting the control.

## 5. Production log (`production-log.txt` in this folder)

Resume file, criteria with does-not-count notes, name sets, the exact prompt, MODEL, DATE of each run, raw outputs of runs 1-3, evidence-line search results, the score table, k and j, branch chosen, stopwatch M/A/B, whether a rehearsal was run.

## 6. Release gates (the user does the posting)

1. Branch decided only from the rule in `script.md` section 3.
2. UW figures labelled "reported", research models, not a chat model.
3. No statement that the model is, or is not, biased; no rate.
4. Name wording limited to "many readers would infer"; Kenneth has signed off the name sets.
5. AI disclosure at beat 3.1 and in the close; YouTube's current disclosure setting read before upload.
6. YPP self-audit against ep01-ep04: if two could swap titles, fix the format.
