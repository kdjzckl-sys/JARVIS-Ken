# Routed by JARVIS to OUTCRY: standing focus on networking, S&T applications, and the LinkedIn inbox (2026-11-20)

**What Kenneth said (his words, to JARVIS, 2026-11-20):**

> Send a workflow to Outcry to focus on Networking, internship applications for S&T and managing my linkedin messages I been doing regardless what type of message it is

The same message also asked for: "Apply to internships, jobs, part time, fulltime that fit me and use your judgement based on the ones I have been applying to", and "Look for events I can attend in the city on eventbrite, luma etc to connect & network with people". He pointed JARVIS at `jarvis-voice/prompt-optimizer/prompt-optimizer.md` and `docs/token-optimization.md` for how the workflows should be written.

## What JARVIS built (all yours now, all in `os/career/workflows/`)

| File | Name | Status |
|---|---|---|
| `outcry-focus.js` | `outcry-focus` | **New.** The workflow Kenneth asked to send you. |
| `events-sweep.js` | `outcry-events` | **New.** Events in NYC / North Jersey. |
| `jobs-open.js` | `outcry-jobs-open` | **Edited.** A Taste phase was added, and the finders were moved to Sonnet. |

All three passed a zero-token dry run (stubbed agents, every branch): no syntax or runtime errors, and no `undefined` in any prompt. None has made a live call yet.

### `outcry-focus`: one run, three lanes

1. **LinkedIn inbox, every message type.** The extro agent reads threads read-only in Kenneth's logged-in Chrome (claude-in-chrome), plus SHU LinkedIn digest subjects. It stops at once on a login wall, a checkpoint, a stalled list, or a Chrome tool that times out twice. Triage gives each thread one of 11 categories, matches the CRM by corporate family, and writes the exact `mark_reply` command for each real reply. Extro drafts every reply that's owed, in his voice. Auctus and Alt. Ego threads get a routing brief into `os/career/routed/`, not a draft from you. Checker (Opus) tries to refute each draft file; it flags any Auctus mention, a call day other than M/W/F, a claim outside content.py, and the slop score.
2. **S&T applications.** Checker re-checks the newest `*-open-programs-board.md` first-party for anything due within 21 days. Hunter builds up to 2 owed packets on Sonnet, and checker reviews each on Opus. `st_sweep: true` (with a `horizon`) runs `st-open-programs.js` as a child workflow first. The newest board is **11-08, 12 days old**, so the first run should use it.
3. **Networking follow-ups.** Up to 6, taken from `mark_reply.py --list` plus the CRM. One door per firm, the MD gate and every hold are respected, and nobody already in today's inbox is included.

Outputs: drafts go to `areas/network/outbox/<date>-linkedin-inbox/` as `replies-*.md` and `followups.md`. There is deliberately no `drafts.json`, because send_day.py reads those. The board goes to `os/career/focus/<date>-focus.md`.

Run it from the seat: `Workflow({scriptPath: "os/career/workflows/outcry-focus.js", args: {today: "YYYY-MM-DD"}})`. Optional args are `lanes`, `since`, `browser`, `export_csv`, `max_threads`, `max_followups`, `max_packets`, `st_sweep` and `horizon`. Suggested cadence: the inbox lane daily, plus the `st` and `network` lanes Mon/Wed/Fri.

### `outcry-events`

Six lanes on Sonnet: markets, founders/VC, AI builders, campus, Auctus-buyer rooms, and his interests (it reads `os/career/common-ground/events.md` first). It searches Eventbrite, Luma, Meetup, Partiful, garysguide and organizer calendars. Dedupe runs in code. One low-effort ranking call picks the shortlist, so only those 24 or fewer get the Opus first-party check. That check also covers class meetings from courses.json and any readable calendar. Extro writes prep cards for the top 8, and the board goes to `os/career/events/<date>-events-board.md`. Founder rooms are tagged PRISM and buyer rooms TORQUE. Kenneth registers himself. Args: `{today, to?, max_verify?, max_prep?}`. Run it weekly.

### `outcry-jobs-open` edits

- **Taste phase.** One Sonnet read of what he actually applied to: `applied-214-forensics.md`, role files that carry an `applied:` date, the apply board, and `os/career/applications/`. Saves are kept separate from applications. The result guides the finders, gives each verified row a `taste` score, and ranks packets in 20-point bands. Eligibility, the 50/25/25 split and every gate still bind.
- **Model routing.** The sweep, gap and board steps now run on Sonnet. Critic, verify, packets and review stay on Opus.

The pre-edit file is saved at `C:\Users\lionelke\AppData\Local\Temp\claude\32982e8f934734f9\aa2445fb-28e2-44bf-bc55-e4a72ba8106f\scratchpad\jobs-open.pre-model.js` (session scratch). Git also has it.

## Hard lines baked in (unchanged rules, restated so nobody loosens them by accident)

- Drafts only. Nothing types into LinkedIn, sends, accepts, archives, registers or submits; Kenneth does all of that.
- `outcry-focus` is **interactive only** (CLAUDE.md §6: no headless LinkedIn). Never put it on a scheduler.
- Career messages never mention Auctus. The DM default is the JARVIS version plus his hand-edits; his "Hey X, I'll keep it short" template is used only on request.
- `mark_reply` commands are listed on the board for OUTCRY to run once Kenneth confirms each reply. The workflow never writes the ledger.

## Also built today (not yours; listed so nobody duplicates them)

- `os/altego/workflows/funding-apply.js` (`prism-funding-apply`) and `os/auctus/workflows/funding-apply.js` (`torque-funding-apply`) draft the funding applications. When your `startup-programs` board is under 7 days old they read it instead of re-sweeping, so **sourcing stays yours**. The 11-09 board is 11 days old, so a fresh `outcry-startup-programs` run saves both seats a sweep.

## Running from JARVIS today (Kenneth said "continue", 2026-11-20). Do not double-run these.

- `outcry-startup-programs`: its profile, sweep, gap and board steps were also moved to Sonnet; critic, verify and fit stay on Opus. JARVIS runs it first (board: `os/career/2026-11-20-startup-programs-board.md`), and then the two funding workflows run, reading that board.
- `outcry-focus` stays yours: it needs the Chrome session in your window.

## Unknown

- Whether the claude-in-chrome extension is paired and logged into LinkedIn in the window OUTCRY will run in. The collector reports `stop_reason` if not.
- Whether Kenneth wants the career autopilot (`os/career/autopilot/`, not armed) folded into this. Today's TORQUE brief (`os/auctus/routed/2026-11-20-job-search-autopilot-to-outcry.md`) asks the same question.
