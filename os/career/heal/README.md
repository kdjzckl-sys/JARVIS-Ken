# Career self-healing loop (OUTCRY)

Kenneth, 2026-11-21: "can you create self healing loop automations that can fix themselves from the tasks we were
doing and I'll approve them".

`heal.py` is a Class C doctor for the career OS: no model call, no network of its own, nothing outward-facing.
Twice a day it looks for every failure class this OS actually hit, fixes the ones Kenneth has approved to fix
themselves, and puts everything else on **`HEAL.md`** with a one-line approve command.

## Approval, in three layers

1. **The loop itself.** Nothing is scheduled until Kenneth runs `install-heal-cron.ps1`, or tells OUTCRY to.
2. **Which healers run on their own.** `policy.json` ships `ratified_by_kenneth: false`, so every fix waits.
   `py -3 os/career/heal/heal.py ratify recommended --by "<his words>"` turns on the recommended set (the
   `recommended` column below). `ratify <healer> --mode auto|propose|off` sets one. A healer runs unattended
   only if the policy is ratified, its mode is `auto`, AND it is on `AUTO_ELIGIBLE` in heal.py. A policy edit
   can't widen that list.
3. **Each fix.** Anything not on auto waits on HEAL.md: `heal.py approve <id>` applies it, `reject <id>` buries it.

Every applied fix is checked by scanning again. It only counts if the problem is gone, and otherwise the ticket
goes to `failed`. A problem that disappears on its own closes as `resolved`. Each file is backed up first, under
`%LOCALAPPDATA%\jarvis\career-heal\backups\<date>\<ticket>\`.

## Healers

| healer | the failure it watches for (when we hit it) | fix | recommended |
|---|---|---|---|
| memory-lf | an os/career MEMORY file flipped to CRLF (11-20, Python `write_text`) | CRLF to LF, only when it was committed LF or is mixed | auto |
| memory-size | os/career/MEMORY.md over the ~150-line ritual cap | report: an OUTCRY session archives | report |
| stale-temp | `_fit-*.docx` / `~$` Word leftovers after a killed fit (11-04, 11-11), stale `.run.lock` | delete, only when older than 2 h and Word is closed (4 h for locks) | auto |
| tracker-missed | OUTCRY-ST-Tracker-Daily missed or killed mid-build (11-13 restart, 0xC000013A) | re-run `common-ground-run.ps1 -Tracker` (Class C) | auto |
| resume-drift | a resume PDF printing a retired fact or no current GPA (11-20: 11 pages at "Expected GPA 3.8", 15 at healthcare) | rebuild that page with `fit_one.py` / `ats_plain.py`: one per run, at 1100 MB or more free, Word closed. Frozen pages are never touched | auto |
| packet-facts | a live packet line stating an old GPA or healthcare coverage (11-20: 27 files, 12 packet pairs) | exact-line rewrite. Skips dated history lines, posting cutoffs, form bands and ranges | approve |
| stale-dates | an unsent draft offering days already past (10-30: Cila's "this Friday (10/30)") | the M/W/F call-day line moves to next week; any other past date is reported | approve |
| sent-reconcile | SHU sends the CRM never logged (10-29: 6 unlogged; 11-10: 5) | `mark_sent.py <id> --date <d> --mailbox outlook`. On its own only for addresses we drafted for | auto |
| shu-recipients | a SHU draft whose recipient never resolved, so the server copy has no address (10-29, 11-20) | `shu_draft_fix.ps1`: same address, ResolveAll, Save, sync only on an empty Outbox. Only while Outlook is already open | auto |
| sender-pin | an S&T sender pinned file whose bytes left MANIFEST.json | OUTCRY-owned: restore the exact pinned bytes from git (approve only). Forge-owned: report to ANVIL | approve / report |
| tests | a red OUTCRY suite (autopilot, seat gate, apply board, apply findings, this loop) | report. The optional model tier can draft a fix | report |

## Commands

```
py -3 os/career/heal/heal.py scan               # look only; refresh tickets.json + HEAL.md
py -3 os/career/heal/heal.py run [--dry-run]    # look, then apply what is on auto
py -3 os/career/heal/heal.py list | show <id> | approve <id> | approve --healer <name> | reject <id>
py -3 os/career/heal/heal.py policy             # set / recommended / live mode per healer
py -3 os/career/heal/heal.py ratify recommended --by "Kenneth: <words>"
powershell -NoProfile -ExecutionPolicy Bypass -File os\career\heal\install-heal-cron.ps1   # 09:10 + 15:10 daily
py -3 -m pytest -q -p no:cacheprovider os/career/heal/test_heal.py
```

## The optional model tier (off)

`heal-agent.ps1` takes one open red-test ticket and runs a guarded `claude -p` on it. It can read, write only
`patches/<ticket>.json`, and run only that ticket's test command. bin/loops/guard.ps1 is wired in as a hook;
with no guard it doesn't run. The output is a list of exact-substring edits. `heal.py ingest` turns it into an
approve-only ticket. On approve, heal.py applies the edits, re-runs the suite, and puts every file back if the
suite is still red. Model repairs can never touch os/career/heal/**, os/career/outreach/** or a pinned sender
file. It stays off (`llm_repair.enabled: false`) until Kenneth says so AND workload `career-heal-repair` has a
ratified route: see os/career/proposals/2026-11-21-career-heal-llm-repair.md. Routing is the kernel's.

## Never

No sends, posts, submits or portal or browser automation. Outlook is never opened (the loop only works while
Kenneth already has it open). It never edits a file the sender pins except to restore its pinned bytes, never
edits its own policy through a ticket, and never writes outside OUTCRY's walls. It runs no command off
`ALLOWED_CMDS` and never writes git config. A git-config watch for regate 8's RG8-P1-1 was drafted and dropped,
because reading `.git/config` is denied to this seat and fleet git safety belongs to ANVIL.

## Files

`heal.py` (the loop) · `policy.json` (modes, retired facts, frozen pages, test suites) · `tickets.json` +
`HEAL.md` + `last-scan.json` + `heal.log` (state, written by heal.py) · `shu_drafts_check.ps1` (read-only) ·
`shu_draft_fix.ps1` · `run-heal.ps1` · `install-heal-cron.ps1` · `heal-agent.ps1` + `repair-prompt.md` +
`patches/` (model tier) · `test_heal.py` (24 cases).
