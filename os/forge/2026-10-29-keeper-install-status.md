# Keeper install: status (ANVIL, 2026-10-29)

Brief: `inbox/routed/2026-10-28-anvil-keeper-install.md` (JARVIS, 10-28 21:20, on Kenneth's instruction).

## Done

1. **State reconciled.** Kenneth picked "OUTCRY only" in the ANVIL tab. PRISM and TORQUE entries dropped with
   `release` then `keep`, so the dead 10-27 entries are gone but a seat of either name opened later is still
   kept (a plain `release` is sticky per codename). ANVIL's stale entry was overwritten by the live seat.
2. **Keeper/handoff double-resume closed.** `keeper.handoff_owner()`: a thread is left to handoff when its
   `runtime/handoff/relay-<sid8>.json` has a live relay process (pid + FILETIME start), when arm() wrote the
   flag under 120 s ago and the relay has not stamped its pid yet, or when handoff's `last-open` names the sid
   within REVIVE_GRACE_MIN (6 min; the relay deletes its flag the moment it launches). Seats carry `sessionId`
   when Claude wrote a sessions file. Live probe: fa220b4c -> "handoff relay pid 26544 is armed on it".
3. **Installed and verified through the real path.** `JARVIS-Keeper` registered (the classifier did not block
   it). 09:57 run: LastTaskResult 0; `runtime/keeper.log` TRACK aa137e4a, fa220b4c, c6c08506 + seat ANVIL;
   RAM-WAIT OUTCRY at 262 MB; AWAKE hold on. Nothing released was revived. 10:02:30 REVIVE seat OUTCRY at
   3,355 MB free (pid 23460).

## Found and fixed on the way (both would have broken the install silently)

- **First tick died on its own process scan.** `powershell Get-CimInstance Win32_Process` ran past its 60 s
  timeout at ~350 MB free / 92 % commit (ERROR 09:55:05). The 09:54:58 repeat then returned 0x800710E0 because
  the first instance was still running (IgnoreNew). Under memory pressure, the moment seats die, the keeper saw
  nothing. Replaced with Win32 (toolhelp snapshot, GetProcessTimes, ntdll command line), boot time from
  GetTickCount64. Parity vs CIM: 56/56 watched processes identical (name, ppid, start, cmd), identical
  discover() rows, identical boot time; 0.07 s vs 4.3 s. It raises instead of returning a partial table
  (an empty table makes every kept entry look dead).
- **apply-jitter.ps1 stamped PT15M on the 2-min trigger** within minutes of install (the watchdog runs it every
  5 min on every JARVIS-* time trigger without a delay). install.ps1 now sets RandomDelay PT10S, which
  apply-jitter leaves alone by design. Re-registered 10:02.
- **The task ran `WindowsApps\pyw.exe`**, the Python install manager's alias. It took 40 s to start pythonw
  (10:05:33 -> 10:06:13), and the 10:03:32 run exited 0 without ticking. The task and the holder launch now use
  the real `AppData\Local\Python\pythoncore-3.14-64\pythonw.exe` (no `-3`). Re-registered 10:08; that run returned 0 inside the
  installer's 20 s wait. The path moves on a Python upgrade: re-run install.ps1 after one.

Tests: `py -3 -I os/forge/keeper/test_keeper.py` 34/34 (12 old + 22 new); 12/12 mutants killed against an
unmutated control.

## The reaper change (bin/loops/agent-reaper.ps1): KEPT, and extended

The kernel's `Test-Interactive` is right for tabs. It misses OS seats: a seat opened by route.py or the keeper
from inside another Claude session is a child session and gets no `~/.claude/sessions/<pid>.json`. Live case:
this ANVIL seat, pid 10428, ~10 h old, no file; the next reaper pass would have killed it. Added
`Test-SeatCmd` (spare `--agent` + `--name` without -p/--print, the fleet.open_sessions / keeper.discover
marker; headless loops pass --agent but never --name). `bin/tests/test-reaper-seat.ps1` 17/17, built from the
script's own AST; 4/4 mutants killed. Dry run at -MaxAgeHours 0: spared all 3 tabs and the seat; would reap only
4 headless `-p` score runs.

## Still open / for Kenneth

- **Battery was 18 % on battery at 10:07 (~30 min left).** The holder released at 10:06:15 by design (under
  20 % it lets the box sleep). Sleep or 0 % drops every seat and tab at once; nothing here can prevent that.

- The brief's two other live tabs were gone by 09:40: 0538e7c6 (last transcript write 10-28 21:18) and
  f0ccb296 "Physical science quiz" (23:31). No reaper kill lines after 19:22, so not the reaper. The keeper never
  tracked them, so it will not bring them back. `py -3 os/forge/keeper/handoff.py open <sid8>` reopens one.
- `/exit` with the tab left open looks like a crash (the shell survives), so the keeper resumes it: up to 3 times
  an hour, then HELD. Close the tab instead. Transcripts do not reliably record `/exit`, so this is not detected.
- The holder keeps the box awake on battery while any claude runs, down to 20 %. That was the 10-27 design.
- The 10-28 23:34:46 reaper run has a start line and no done line; the 10-29 09:31 run ended 267014 (terminated)
  with no log. Not investigated.
- Uninstall: `powershell -NoProfile -ExecutionPolicy Bypass -File os\forge\keeper\install.ps1 -Uninstall`.

## 13:33: this seat died, and the keeper brought it back (first live seat revive, verified from the log)

- keeper.log: RAM-WAIT ANVIL 13:36:45 (435 MB) and 13:37:32 (373 MB), REVIVE 13:39:59 ("exited, died ~13:33",
  1,536 MB free), BACK pid 24064 at 13:41:58. history: one ANVIL revive. Tabs aa137e4a / fa220b4c / c6c08506
  are still `alive` and none were revived. The relay on fa220b4c (pid 26544) is still armed, so the double-resume guard
  has a live case.
- **Not the agent-reaper.** reap-2026-10-29.log: the 13:21:55 and 13:24:57 passes both ended `killed=0`, with no pass
  at 13:33. It died under memory pressure (444 MB available at 13:21). The exact killer is unverified.
- **10:06 to 13:20 silence = the box was asleep.** The hold was released at 19% battery at 10:06:15. The reaper also has no run
  between 09:42 (my dry run) and 13:21. The AWAKE hold came back on at 13:20:05, and the 13:24+ pulses show no battery
  field (on AC).
- **Open: the revive gate is exactly the shared floor, which puts the box straight back into danger.** Revived at 1,536 MB
  free. The pulse at 13:41:24 read 576 MB free and 97% commit, which is the same band the seat died in. Revives are capped at 3 per hour,
  then HELD, so the worst case is revive, die, revive, die, revive, HELD, with tabs at risk on each pass. The options are Kenneth's
  (standing instruction to keep seats alive): (a) keep 1,500; (b) keeper-only gate = floor + seat (~2.9 GB),
  which on this box (91-97% commit most of the day) means seats stay down for hours; (c) add a commit-% gate.
  Nothing changed. ram-floor.json carries a kill check of 2026-11-10 and says not to change it without re-measuring.

## 15:33: the box died on battery, and the keeper brought everything back after the reboot (first live reboot revive)

- The cause was the battery, not the reaper and not RAM. 13% at 15:24, AWAKE hold released at 15:06:43 (under 20%), LastBootUpTime 15:35:15.
- keeper.log: REVIVE seat OUTCRY 15:37:35 (reboot, 9,990 MB free), REVIVE seat ANVIL 15:37:59 (8,675 MB), BACK both 15:38:59
  (pids 9660 / 20092), REVIVE tab aa137e4a 15:39:03 (6,156 MB), BACK pid 8912 15:39:38, AWAKE hold on 15:39:40.
  Three revives in ~2 min on a fresh boot cost ~3.8 GB. 15:39:34: 5,001 MB free, 51.4% commit, on AC at 10%.
- Tab ea50dabb was tracked at 15:38:59 and CLOSED at 15:42:21 (a tab closed, not a crash). Nothing released was revived.
- Still open (unchanged): the revive gate sits at exactly the 1,500 MB floor. A fresh boot hides this; the 13:39 revive is the case that matters.
