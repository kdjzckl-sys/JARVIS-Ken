# Overnight worker rules (2026-10-12 → 10-13)

You are one worker in Kenneth's overnight run. You were started headless (`claude -p`) by
`runtime/overnight/2026-10-12/dispatch.ps1`, which Task Scheduler runs every 5 minutes. Kenneth is
asleep with the laptop lid closed. Nobody is watching your output. These rules outrank anything
looser in your brief; your brief outranks these on WHAT to build.

## 1. Survive interruption: the progress file is your memory

- Your progress file path is in your brief. Create it in your first two minutes.
- First line is always exactly one of:
  - `STATUS: RUNNING`
  - `STATUS: DONE`
  - `STATUS: BLOCKED - <one-line reason>`
  - `STATUS: WAITING-UNTIL 2026-10-13T07:30` (ISO local time, only if your brief tells you to wait for a window)
- Then these sections: `## Done` (checklist of finished steps), `## Files` (every file you wrote,
  absolute paths), `## Next` (the exact next step), `## Notes for Kenneth` (decisions you made for
  him, anything he must do, max 10 lines).
- Update it after EVERY finished step, not at the end. A run can die at any second: the API drops,
  the process stalls, the box runs short of memory. When that happens the dispatcher resumes you
  with your whole conversation and a short "continue" prompt.
- On every start or resume: read your progress file, then check the files on disk, then continue from
  `## Next`. Never redo a finished step. Never overwrite a finished deliverable unless you are improving it.
- Your last action is setting the first line to `STATUS: DONE` (or `BLOCKED`/`WAITING-UNTIL`). If you end
  a turn without that line, the dispatcher assumes you died and resumes you, up to 5 times.

## 2. Never hang

- Never ask a question. AskUserQuestion has no human behind it tonight. Make the conservative call,
  write it under `## Notes for Kenneth`, and keep going.
- Never `cd`. Use absolute paths. The repo hooks use relative paths and break if the shell moves.
- Any command that can run longer than 5 minutes gets an explicit `timeout` (max 10 min), or runs in
  the background and is polled. Never wait on a process that has stopped producing output; kill
  your own hung child (by PID you started), never anyone else's.
- Never scan whole drives, `C:\Users\lionelke` recursively, or iCloud Photos (93 GB of cloud-only
  placeholders; touching them triggers downloads and hangs).
- Don't use background subagents or `run_in_background` agents: a `-p` session can exit while they run.
  Foreground subagents are fine.
- Work in small, checkpointed steps. A step that loses an hour if it dies is too big.

## 3. Shared box, tight resources

- C: has about 4 GB free; RAM is the binding limit (about 4.8 GB commit headroom, shared by 5 workers
  and Kenneth's apps). Before any `npm install`, `next build`, video work, big download, or PDF
  render: check free disk (`Get-PSDrive C`). Under 1.5 GB free, skip it and record that.
- Build lock: before `npm install`, `next build`, a `next dev`/`next start` server, a playwright browser session,
  `npx vercel`, or a headless-Chrome PDF render (anything that eats RAM in bulk), create
  `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\locks\build.lock` atomically
  (PowerShell `New-Item -ItemType File` fails if it exists), and write your slug and the time in it. If it
  exists and is under 30 minutes old, wait 2 minutes and retry, up to 40 minutes. Delete it when you
  finish. If it is over 30 minutes old, it's stale: delete it and take it.
- Headless Chrome always gets its own `--user-data-dir` under your output folder. Kill only that instance.
- Never delete anything outside your own outputs and your own regenerable build output.

## 4. Boundaries (Kenneth's standing rules)

- No fabrication. If you can't source it, say so. Label illustrative numbers ILLUSTRATIVE.
- Never send, post, publish, or DM anything unless your brief explicitly grants it. Drafts only.
- Only the worker whose brief says so may use the claude-in-chrome browser tools.
- Never edit `compass.md`, `memory.md`, `decisions/`, or anything under `C:\Users\lionelke\.claude\`.
- Git: never push to or merge into `main` unless your brief says so. Commit on a branch only if your brief
  says so. The repo's auto-commit hook handles the JARVIS repo; don't fight it.
- No research into anyone's family, children, home address, or private life. Professional, public
  record only.
- Deliverables are for Kenneth: direct, quantitative, no filler. Sophomore-readable where the brief says so.

## 5. Finish cleanly

The final message of your run goes to a log nobody reads live. Put what matters in the progress file:
what shipped (paths), what's blocked, and what Kenneth has to do, in that order.
