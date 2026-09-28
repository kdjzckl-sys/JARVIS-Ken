# Goal: Every opportunity worth having is tracked, and the application is finished before Kenneth sits down
owner: hunter
artifact: areas\career\apply-queue.md
verify: extro
gate: cmd `powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/career-pipeline.ps1 -MinRoles 5 -MinLivePackets 1 -MaxStaleDays 3` exits 0
status: active
review: daily

Kenneth's directive (2026-08-01): **keep up with potential jobs and internships** across
AI, PE, S&T, Sales, Corp Dev/BizDev and anything he's suited for — and **run the
applications autonomously, because he doesn't have the time.**

## Why this goal exists

The internship monitor at `areas/network/internship-monitor.md` was stood up 2026-07-13
and **never ran again.** By 2026-08-01 it was three weeks stale, four open questions
unanswered, and first-party retrieval showed two of its **Tier-1** entries were
eligibility-blocked — Jane Street FOCUS is first-year-only, not the "freshman/sophomore
pipeline program" it listed. Meanwhile a VC fellowship Kenneth is a strong fit for
(Pear, fit 88) was **8 days from closing** and nothing in the system was watching it.

Three root causes, all now fixed:

1. **No trigger of its own.** The monitor was a section inside extro's daily networking
   pass, which is already saturated with two mandatory halves. It lost every scheduling
   race. (Fixed: `JARVIS-Agent-Hunter`, its own 08:00 trigger + 24-7 autoresearch.)
2. **A second `extro` task would have been silently broken.** The per-agent mutex at
   `bin/agents/_runner.ps1:235` **skips** a duplicate trigger for an already-running agent
   rather than queuing it, logging `status=skipped`. extro holds 10:00 daily *plus* 24-7
   re-fires, so an "extro-roles" task would have lost most of its triggers and failed
   quietly — the same shape as the original bug. (Fixed: separate agent identity, `hunter`.)
3. **No tools.** `hunter` had no entry in `_NETWORKING_AGENTS`
   (`jarvis-voice/jarvis_voice/subagent_client.py`), so it would have fallen through to
   `_CLAUDE_READONLY_TOOLS` — **no WebSearch, no Write.** It could not have seen a deadline
   or recorded one. This is the exact bug behind extro's six empty passes. (Fixed.)

## The constraint that shapes the whole design

Extro sits at **23 drafted messages and 0 sent** across four passes — it builds inventory
~3x faster than Kenneth consumes it, and the diagnosis was ~80% Kenneth / 20% presentation.

Kenneth's stated bottleneck is **time, not information.** So this lane optimizes for
*submitted applications*, not tracked postings:

- **Apply queue capped at 5.** A sixth means something is deferred or killed, and the pass
  says which.
- **Packets complete and inline** in `apply-queue.md` — bullets, letter, short answers,
  finished. If he has to open a second file, the queue has failed the same way extro did.
- **Honest time-to-submit** on every item. That number is what makes him start.
- **A short queue is a correct pass.** Padding to five means sending him at roles he can't
  get or shouldn't want.

## The two lanes, and how they connect

| Lane | Agent | Owns |
|---|---|---|
| **Openings** | `hunter` | What exists, what closes when, the finished packet. `areas/career/` |
| **People** | `extro` | The 1:1 relationship layer, incl. referral asks. `areas/network/contacts/` |

The highest-value output either produces is the **join**: a posting at a firm where the CRM
already holds a contact. Hunter flags it and names the contact file; extro drafts the intro
ask. **Nothing in the system did this before.** Hunter never drafts outreach itself, and
never enters people into the CRM — that is extro's file to own. `belfort` takes over once
something converts to an interview.

## The gate (what "working" means)

`bin/loops/gates/career-pipeline.ps1` counts **artifacts and freshness**, never self-report:

- **>= 5 tracked roles** carrying the gate fields under `areas/career/roles/`.
- **>= 1 live packet** — `packet: drafted` on a role still `status: open`. A packet on a
  closed role is archive, not pipeline.
- **state.md written within 3 days.** Unique to this gate: the original failure was
  *silence*, not error. A monitor nobody notices has stopped is worse than none, because
  it's trusted.

**Deliberately not gated on submissions.** Kenneth submits by hand; gating an agent loop on
a human's click would wedge it shut through one busy week. Submissions are tracked in
`state.md` and reviewed, not gated.

## Hard rules (these do not bend for a 24-7 cadence)

- **Nothing is ever submitted by an agent.** No auto-apply, no portal form-filling, no
  account creation, no headless browser against a careers site, no Easy Apply. An
  application is a claim made under Kenneth's name; a signature he has not read is a
  misrepresentation, and unlike a draft message it cannot be retracted. Hunter writes the
  packet; the click is his.
- **LinkedIn is never automated** — standing rule, `CLAUDE.md` §6. Account loss ends his
  network access.
- **Five-field gate, first-party only.** Employer · verbatim title · stated eligibility ·
  stated dates · a retrieved first-party URL. Aggregators are leads, never sources. A
  confident wrong deadline costs a full cycle.
- **Class-year discipline.** Kenneth is **class of 2029**. Summer 2027 SA seats are class of
  2028 — `watch`, never `apply`. His flagship is **Summer 2028**, opening ~early-mid 2027.
- **No inflation in a packet, ever.** Rising sophomore. No invented metric, no claimed
  fluency, no title he doesn't hold.
- **Killed stays killed**, with the reason recorded, so no future pass re-sources it.

## Checklist

- [x] Root-cause the stale monitor (no trigger / mutex collision / no tools)
- [x] `hunter` agent defined (`.claude/agents/hunter.md`)
- [x] `hunter` granted web + write tools (`_NETWORKING_AGENTS`)
- [x] `areas/career/` scaffolded — `ROLE-SPEC.md`, `roles/`, `state.md`, `apply-queue.md`
- [x] `hunter-daily.md` prompt — re-verify deadlines BEFORE sourcing
- [x] Registry: hunter daily 08:00 + 24-7 autoresearch
- [x] Gate written and **verified green** (roles=8, livePackets=1, staleDays=0)
- [x] First pass seeded the board: 8 roles, 1 complete packet, 2 Tier-1 corrections
- [x] `/roles` front door
- [x] Task registered in Task Scheduler and observed firing (see §Activation) — REGISTERED: `JARVIS-Agent-Hunter` confirmed in Task Scheduler (State: Ready, daily 08:00 + up to 15 min jitter, StartWhenAvailable: true). FIRES: LastRunTime 2026-08-16 13:36 confirms the trigger works. CAVEAT: scheduled runs exit 0xC0000142 (DLL-init cluster crash — same fleet-wide issue in `project_overnight_loops_wake_fix.md`) before writing state.md, causing staleness gate failures. Hunter runs correctly when triggered directly (confirmed this pass). **Kenneth must fix the 0xC0000142 cluster crash** for the scheduled runs to complete — staggering task start times or adding a `sleep` delay in `_runner.ps1` before spawning are the candidate fixes.
- [x] Morgan Stanley Early Insights verified first-party (**P0** — his live S&T window)
- [x] `ai`, `sales`, `founder-edge` lanes swept at least once (currently zero coverage) — VERIFIED 2026-09-28: no longer zero coverage. `ai` 15 roles tracked (5 packets drafted: auctor, junior-swe, quadrillion-labs, verisk-ai, plus killed/watch entries), `sales` 6 roles (3 packets drafted: newform-bd [since closed], revise-robotics, simular-gtm), `founder-edge` 10 roles (3 packets drafted: anthropic-claude-builder-club, cursor-ambassadors, emergent-ventures). Confirmed via `grep lane:` across `areas/career/roles/*.md` — this item predates the 13 subsequent passes that filled it in; closing it now that the evidence is unambiguous.
- [ ] First application actually submitted — **BLOCKED ON KENNETH, re-confirmed 2026-09-28 (fresh
  sweep, pass 14).** Hard rule (line 83 above): hunter never submits, ever — no auto-apply, no
  portal form-filling, no account creation. Gate now **PASSES**: `roles=118/5 livePackets=33/1
  openRoles=35 staleDays=0/3`, exit 0 — the staleness failure flagged by the prior note is fixed.
  `applied:` is still non-empty on exactly one role file, `jane-street-bridge.md` (2026-08-28), and
  that is still a notification-list signup, not an application — **0 real submissions.** The queue
  moved: **Churchill expired unsubmitted on 2026-09-22 with the packet finished** (the eighth
  unactioned expiry — confirmed dead with controls, not just a 403: TIAA's own board index returns
  11 live Portfolio Analytics matches and this requisition isn't among them) and is now `closed`,
  dropped from the queue. **Bain & Company — Consulting Kickstart** (sophomore-only, closes
  2026-10-05) took its slot. Current 5-item live queue, all fully-finished packets, all blocked on
  one click each: **NY Fed (closes TONIGHT 2026-09-28 11:59PM ET — would be the ninth unactioned
  expiry), Amex (09-30), Point72 (10-01), Goldman (10-04), Bain (10-05).** This is the only
  remaining checklist item and it cannot be closed by any agent pass — it needs Kenneth to open
  Workday/Eightfold/Greenhouse/Avature and click submit, starting with NY Fed before midnight
  tonight.

## Activation

```
powershell -NoProfile -ExecutionPolicy Bypass -File bin\agents\install-cron.ps1
```

Registers `JARVIS-Agent-Hunter` and its autoresearch sibling alongside the existing fleet.
Verify with `Get-ScheduledTask -TaskName 'JARVIS-Agent-Hunter'`.

**The daemon must be restarted** for the `_NETWORKING_AGENTS` tool grant to load. Without
it hunter runs read-only and reproduces extro's six empty passes exactly.

## Kenneth's hands (not loop-blockers)

- **Submitting** every application. The loop finishes the packet; the click is his.
- **Downloading the CV.** `Kenneth Lionel CV FINAL.pdf` is an un-hydrated iCloud stub, open
  since 2026-07-13. Every packet is built from `compass.md` + `memory.md` instead of his
  actual resume — this degrades every application on the board and only he can fix it.
- **Three one-word answers** that close questions open since 2026-07-13: was "Loki"
  Houlihan Lokey? was "Haiku" HYCU? what/where was "Unlocked"?
