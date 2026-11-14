# Auctus Reels Lab

Kenneth, 2026-11-13: "I want the marketing agents to study, reverse engineer, test, create saas videos on instragram reels its suppose to draw them in, create a workflow around this".

**What it's for.** Instagram Reels that make the owner of a small professional firm stop, watch, and book the free 20-minute call. Views alone aren't the goal; booked calls are.

**Workflow.** `os/auctus/workflows/auctus-reels-lab.js`, run with the Workflow tool, Kenneth's opt-in. It uses 6 to 8 agents. Agents can't launch below 1.5 GB free RAM.

## The loop

| Step | Who | What comes out |
|---|---|---|
| Study | spotter (competitor AI agencies) and aston twice (B2B SaaS outliers; what owners watch) | `runs/<date>/study-*.json` plus `.md`: 12-25 reels each, with hook, beats, CTA, visible numbers, URL and date |
| Reverse-engineer | aston | `patterns.json`, the pattern library (merged, never wiped), and `runs/<date>/patterns-update.md` |
| Create | aston | `runs/<date>/reels/<id>.md` (script, VO, shot list, caption, claim sheet) and `render-queue.json` |
| QA | rolls, then one fix round | `runs/<date>/qa.md`. Anything that fails twice is held. |
| Render | TORQUE, deterministic (not an agent) | 9:16 MP4 per passing reel. See "Not built yet" below. |
| Post | **Kenneth, by hand** | Run `python os/auctus/inbound/inbound.py posted <reel-id>` after posting |
| Learn | aston (`args: { mode: 'learn' }`) | Updated pattern scores and `learn-<date>.md` with the next batch |

Modes:
- `full`: study, reverse-engineer, create, QA.
- `create`: reuse the library and write the next batch.
- `learn`: score the posted reels and plan the next batch.

`count`: reels per batch, default 3.

## Rules every agent follows

- **Draft-only.** Nothing posts, schedules or DMs. Kenneth posts every reel himself.
- **Study is logged-out public reading only.**
  - No Instagram login, nothing behind a login wall, no automated Instagram actions (account risk, same rule as LinkedIn).
  - A 403/429 means skip it, never route around it.
- **No invented numbers.** View counts and stats are quoted exactly as displayed, with URL and date, or marked "not visible".
- **Real product UI only.**
  - Use only what's in `assets.md`.
  - Demo data is labeled as demo.
  - No mock screens, no made-up dashboards.
- **Voice.**
  - Real people talking: the house "host" AI voice in talk style, contractions, short lines (Kenneth 11-07).
  - Nothing reads like AI.
  - Faceless by default; Kenneth on camera is his call.
- **CTA.**
  - The free 20-minute call, with the link in bio or the first comment and `utm_source=instagram&utm_medium=reel&utm_campaign=<reel-id>`.
  - No pricing in reels.
  - Call hours, if said: weekday afternoons and Saturdays.

## How a reel is tested

1. **One change at a time.** Each batch is the champion pattern plus challengers that each change one thing, usually the hook. That way a difference has a cause.
2. **Read at 72 hours.** Kenneth copies the numbers from Instagram Insights into `results.csv`, one row per reel. When the Instagram connector gets an access token (it has none as of 11-13), the learn step can read them itself.
3. **Measure per 1,000 reach, down the funnel:**
   - 3-second holds or average watch time
   - shares
   - saves
   - profile visits
   - link taps
   - DMs
   - **calls booked**
4. **No winner on one reel.** A challenger takes over only if it beats the champion on its target metric in two batches.

## Kill condition

**Kill condition:** if 12 posted reels (about 4 weekly batches of 3) produce **0 booked calls and fewer than 20 profile visits in total**, stop the lab. Move the hours back to outbound and calls.

This also answers the open question from TORQUE's 11-08 Instagram board: does Instagram reach this buyer at all? Nobody could show that it does.

**Kill check:** 2026-12-18

## Not built yet (honest list)

- **The 9:16 renderer.** The agents produce scripts, shot lists and a render queue, not MP4s. Yesterday's 16:9 product video was assembled with one-off ffmpeg scripts that weren't saved anywhere reusable. Next build: a deterministic 9:16 assembler under `bin/auctus/reels/`, using the house host voice (ai-baby-reels TTS vendor), burned-in captions and real-UI frames. It needs the box mostly idle; Remotion needs more RAM than ffmpeg.
- **The Instagram connector token.** Until it's set, results come in by hand through `results.csv`.
- **Which Instagram account.** Kenneth's founder account or a new Auctus account. That's Kenneth's call.

## Files

- `patterns.json`: the pattern library. It starts empty, and the first `full` run fills it.
- `assets.md`: the only visuals reels may use.
- `results.csv`: the 72-hour numbers per posted reel, which Kenneth fills.
- `runs/<date>/`: each run's study, update, reel scripts, render queue and QA.
