# Ep 3 production: AI legal research: checking every citation it gave me

**Written:** 2026-11-06. **Status:** plan only. Nothing recorded, installed, rendered or downloaded. **Cost:** $0, free tools only.

## 0. Box constraints (measured 2026-11-06) and what they mean

- C: has about 0.14 to 0.16 GB free and RAM commit is about 91%. A 13-minute 1080p screen recording alone will not fit on C:. **Do not record or edit until the working folder is on another drive** (external disk, or a drive with room). Check free space first; stop if the target has under 5 GB free (our margin, not a measured need).
- The text files for this episode (script, clips, production, production log) are a few tens of KB and are safe on C:.
- No npm or pnpm install, no builds, no renders and no downloads were done to write this plan. Every tool below is a plan, not a tested setup, and its availability, licence and quality are unverified until someone checks at build time.
- Never post, send, buy, sign in or create accounts. Filming needs no account: the case database must be one usable without sign-in; the chat app is one the operator is already logged into, with no new account created for the channel.

## 1. Pre-production checklist (do in this order)

1. Read the current YouTube help page for synthetic-content disclosure before any upload. The research does not cover it (STRATEGY section 3, AI disclosure). Not needed to film.
2. Choose the working folder on a drive with room. Create `ep03-work/` with `capture/`, `audio/`, `edit/`, `log/`.
3. Choose the question (section 2).
4. Decide narration: human recording or AI voice (section 6). STRATEGY recommends human for the pilots.
5. Open the production log file (section 8) and start the stopwatch template.
6. `/greenlight` has not run for this channel (BRIEF). Filming a pilot costs hours only; it spends no money, but it competes for Alt. Ego and Auctus time. That is Kenneth's call, not this plan's.

## 2. The question and the free database

The research names no database and no question. These are production choices, made by the operator before pass 1 and logged.

**Selection rules for the question (all must hold):**
- About a public rule, not a live matter. No private person or client named in the question or the sources.
- Narrow, in one jurisdiction, answerable by hand in about 15 minutes.
- At least two authorities support it, so the AI has more than one thing to cite and get wrong.
- The operator can read the answer themselves. If the operator does not understand the rule they find, pick a simpler one.
- The question is written down and timestamped before the AI is opened.
- Do not choose a question because the AI got it wrong earlier. If a pre-test was run, say so in the video and the log, and film the run on a fresh prompt.

**Database (suggestion, unverified):** a free case-law database usable without sign-in, whose opinions are readable in the browser with Control F. Candidates the operator should check at the time: CourtListener, Google Scholar case law, Cornell LII (statutes and rules). Whether any of them can show a case's later history is unchecked; the script handles this by allowing "cannot tell." Do not claim a feature on screen that you did not use on camera.

**Re-run rule (STRATEGY, Next item 1):** the Stanford figure is for 2024 tools. Run the prompt once on a current model, log it, then film. If the model gets everything right, shoot Branch B. Do not shop for a failing question or a failing model.

## 3. Asset list

| # | Asset | Type | Source | Notes |
|---|---|---|---|---|
| A1 | Script | text | `script.md` | with slots filled after the run |
| A2 | Production log | text | section 8 | prompt, model, date, raw output, check results, times |
| A3 | Answer-key note | text file on screen | made live in pass 1 | five rows, shown in beats 2.1 and 2.5 |
| A4 | Screen capture: pass 1 search and reading | video | real recording | beats 2.1-2.5, about 3.5 min |
| A5 | Screen capture: chat prompt and output | video | real recording | beats 3.1-3.5, scrolling output at readable speed |
| A6 | Screen capture: checks on citation 1 | video | real recording | beats 4.2-4.4, split-screen layout |
| A7 | Screen capture: checks on citations 2 to N | video | real recording | beat 4.5, sped up in the edit |
| A8 | Screen capture: fix prompt and re-check | video | real recording | beat 4.7 |
| A9 | Source cards (5) | motion text / image | built in the edit | BLS (2: measured, forecast), Stanford arXiv 2405.20362, the assumption card, the disclosure card |
| A10 | arXiv abstract capture | screen capture | public page | beat 1.2; capture the page itself, do not re-type the abstract |
| A11 | BLS page capture | screen capture | public page | beat 1.1; for the duty line and figures |
| A12 | Pass title cards | motion text | edit | amber, blue, green; errors red |
| A13 | Top pass bar | overlay | edit | thin bar, changes colour per pass |
| A14 | Tally table | overlay | edit or a spreadsheet capture | five columns; live fill in beat 4.5 |
| A15 | Stopwatch overlay | overlay | edit or on-screen timer app | three timers: manual, AI, checking |
| A16 | Literal B-roll (3 s) | still or capture | a public court web page or a printed opinion on a desk | cap B-roll at 10% of runtime; no stock robots or generated humans |
| A17 | Voiceover audio | audio | section 6 | recorded in sections, one file per beat |
| A18 | Music bed | optional | none needed | if used, only a licence-clean track; unverified source, so default is silence |
| A19 | End card | motion text | edit | next-episode text, disclosure line |

**Runtime mix to hit (STRATEGY rule):** screen capture at 60% or more of runtime; B-roll at 10% or less; motion text for pass labels, source cards and the tally only. Beat map: pass 1, 2 and 3 are screen capture end to end, about 9.5 of the 13.7 minutes (about 69%) before cards. Stakes and takeaway are cards and captures.

## 4. Recording plan (screen captures to record)

**Capture setup (all free):**
- Recorder: OBS Studio, or the Windows built-in Game Bar capture (Win+G). Both are planned, not verified on this box. Use whichever is already installed; install nothing now.
- Resolution 1920x1080 at 30 fps. Record to the external or secondary drive, not C:.
- Browser at 125% to 150% zoom so text is readable on a phone. Hide bookmarks and other tabs. Use a clean browser profile with no personal data, no extensions bar and no notifications.
- Mouse cursor visible and slightly enlarged; the cursor is the narrator's finger.
- Set the system clock visible or show the date in the chat app for the AI-disclosure frame.
- Close anything that shows personal data (mail, messages). Pause notifications.

**Take order (not the video order):**

| Take | Covers | Do | Stop when |
|---|---|---|---|
| T1 | 2.1-2.5 | Pass 1 start to finish, one continuous take, stopwatch visible. Leave in the wrong turns | answer key complete |
| T2 | 3.1-3.5 | Pass 2: open chat, show model and date, type the prompt in real time, submit, let the output finish, scroll once top to bottom | rule compared to key |
| T3 | 4.1 | Build the checklist and tally on screen | table visible |
| T4 | 4.2-4.4 | Citation 1 checks. Split screen: chat left, database right | three checks recorded |
| T5 | 4.5 | Citations 2 to N, real speed, one per clip so each can be cut | all citations tallied |
| T6 | 4.6 | Clean frames of the finding: the AI's claim and the database result, framed tight | finding captured |
| T7 | 4.7 | Fix prompt (or the Branch B optional prompt), reply, re-check | re-check tallied |
| T8 | 1.1, 1.2 | Capture BLS and arXiv pages, cursor on the figures | figures framed |
| T9 | A16 | One literal still or capture for B-roll | done |

Record the stopwatch in each take. The three times (M, A, C) feed the scorecard.

**Do-not rules:** do not stage hesitation; do not cut the raw output; do not re-run the prompt after seeing the answer without showing both runs; do not edit the prompt after seeing the result; do not show any real client, party or personal record.

## 5. Edit plan

Two options. Pick one at build time. Both are free; neither is tested here.

### Option A: CapCut (desktop, free tier) or another free editor the operator already has
1. Import captures T1-T9 and the narration. Create a 1920x1080 sequence at 30 fps.
2. Lay the narration first. Cut it to the script's beats using the timecodes in `script.md`.
3. Place screen captures over the narration beat by beat. Speed up T5 to 2x-4x (beat 4.5), slow to 1x on any red or amber cell.
4. Add the top pass bar as a coloured shape layer: amber, blue, green, changing at 1:55, 5:20 and 8:10 per `script.md`.
5. Build the source cards as text layers with the exact wording in the script's source-card lines. Hold each card for at least 3 s.
6. Add zooms on the cell, line, clause or find bar named in each beat (keyframed scale).
7. Add the tally overlay: build it as a text table in the editor, one row per citation, with red, green or amber fills updated at each check.
8. Add captions (auto-caption if the editor offers it, then correct by hand against the script). Burn them into the shorts; use closed captions on the long-form.
9. Export the long-form at 1080p. Then cut the shorts (section 7) and export vertical.
10. Check: every on-screen number has its source card; "FORECAST" is on the BLS projection card; the disclosure frames are present (model, date, narration type).

### Option B: Remotion in `jarvis-reels/` (the stack the brief says to reuse)
Facts from the repo notes (`os/forge/MEMORY.md`): `jarvis-reels/` holds Remotion compositions and is owned by nobody, outside ANVIL's walls; new reels reuse an existing composition with `--props` whose scene seconds sum to the composition's fixed length. **Unknown:** whether any existing composition fits a 16:9 screen-recording long-form with overlays. The reels are vertical. Do not edit `jarvis-reels/` to fit this episode without an owner. Plan:
1. Use Remotion only for the overlays: pass bar, source cards, title cards, tally table, end card. Render each as a short transparent or solid-background clip, and composite them over the screen capture in a free editor.
2. If a vertical composition suits the shorts, feed it the cut captions and hook text as `--props`, with scene seconds summing to its fixed length.
3. Rendering needs RAM and disk the box does not have right now. Do not render until space and commit memory are cleared. Check the shared render mutex from the repo notes before starting a render.

**Recommendation:** Option A for the long-form (fastest, least RAM); Option B only for the reusable overlay package once, if it will serve episodes 1 to 12.

## 6. Voice

- **Recommended: human narration** (STRATEGY voice rules and mitigations; the YPP risk is highest for an AI voice over B-roll). Record in a quiet room with a phone or USB mic and a free recorder, one file per beat. A script a human wrote, read by a human.
- **If an AI voice is used (brief's default; free options, all unverified here):** Piper or Kokoro (open-source text-to-speech) or the operating system's built-in narrator voices. Check each one's licence for commercial use and its availability at build time. Use one consistent voice for the whole channel, reading the human-written script for this episode, never a template-generated script. Disclose it on screen (beat 3.1 and 7) and in the description.
- Pronunciation sheet before recording: reporter names, "Lexis+," "Westlaw," "arXiv," "hallucinated." Read the citation fields (volume, reporter, page) slowly; they are the core of pass 3.
- Pace: about 150 wpm with a half-second pause at each result stamp.
- The script contains no instruction to the voice to add emphasis words such as "insane" or "shocking" (voice rules: no hype, no doom).

## 7. Shorts build plan

Cut from the finished long-form, not from the raw takes, so the timecodes in `clips.md` stay valid. See `clips.md` for hooks, captions and text.
1. Duplicate the sequence, set 1080x1920, scale the 16:9 capture to fill width, with the zoom keyframes set tight on the line, cell or find bar being checked.
2. Place the hook text in the first 2 s as large type; burn in captions.
3. Add `Educational, not legal advice.` as a persistent lower-third and the `Model | Run date` frame for at least 3 s on any clip showing AI output.
4. Export C1, C3, C4 for posting; hold C2 and C5.
5. Do not post anything now. Posting is a separate human step and the channel has no accounts yet.

## 8. Production log (the originality evidence; STRATEGY section 3)

A small text file, `log/ep03-production-log.md`, kept on the working drive and copied into this folder when done. Fields:

```
Question (verbatim, timestamp written):
Pre-test run before filming? yes / no (if yes: model, date, result)
Database:
Model (as the app shows it):
Run date:
Prompt (verbatim):
Raw output (pasted unedited):
Sources the AI gave (list N; cases X; statutes or rules Y):
Answer key (from pass 1): rule / sources / quote / court + year / later history
Checks per citation: exists / details / quote / holding / later  -> PASS / FAIL / CANNOT TELL
Fix prompt and reply (if any):
Stopwatch: manual M / AI A / checking C
Narration: human / AI voice (which)
Edits made to the raw output: none (must be none)
```

## 9. Description template (long-form)

```
I took one legal research task through three passes: by hand, with an AI, and with the AI's answer checked using what I learned by hand.

Model: [MODEL]. Run date: [DATE]. Narration: [human / AI voice reading a script written by a human].
Done by a human: pass 1, every check, and this script.

The exact prompts are below. Sources: BLS Occupational Outlook Handbook (paralegals and legal assistants), accessed 2026-11-06; Stanford RegLab/HAI, "Hallucination-Free?", arXiv 2405.20362, 2024.

This video is educational and is not legal advice. One run is one run: this is not a measure of how often any tool is right.
[prompts pasted here]
```

## 10. Risks and open items

| Item | Status |
|---|---|
| Whether the AI fails on the chosen question on a current model | Unknown until the run. Both outcomes are scripted. |
| Whether the free database shows later history | Unchecked. "Cannot tell" is a scripted valid result. |
| YouTube synthetic-content disclosure rules | Not in the research. Read the current help page before upload. |
| YPP inauthentic-content risk for a faceless channel | Unverified; mitigations in STRATEGY section 6. Pass 1 on screen by a human is this episode's defense. |
| Whether `jarvis-reels/` has a composition for 16:9 overlays | Unknown. Do not modify it without an owner. |
| Disk and RAM | C: about 0.15 GB free, commit about 91%. Record and edit on another drive only. |
| Free TTS and recorder tools | Named, not tested. Verify licence and availability at build time. |
| Name, handle, accounts | None exist or were created. |
