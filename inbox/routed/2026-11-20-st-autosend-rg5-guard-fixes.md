# Routed to ANVIL: RG5-P1-1 guard hardening + _runner wiring + two P3s (then regate 6)

**From:** JARVIS, 2026-11-20, on Kenneth's instruction to finish arming the career autopilot's email path (decisions/2026-11-18-career-autopilot-autonomous.md; Kenneth: "go", "DO IT", "continue").
**Source of truth:** ultron's audit `os/forge/audits/2026-11-20-st-autosend-regate5.md`. Verdict SHIP on 4b316163, but the unattended arm (registering the transport task) stays blocked on RG5-P1-1. The audit gives the exact fix for each finding, so read it first. Your regate-4 batch (4992e1d5, 09656dc9) passed: 125/125 tests, and nothing weakened.

## Do (one batch, with tests, inside ANVIL's walls)

1. **RG5-P1-1 step 1, `bin/loops/guard.ps1`:**
   - (a) Deny any Bash/PowerShell token that, after normalization, names a fenced directory: `bin/loops`, `bin/agents`, `os/forge/st-autosend`, `os/forge/audits`, `os/career/outreach`, `jarvis-voice/jarvis_voice`, `.claude`, `~/.claude`. The only exception is the whole-command run forms (`$roOk`, `$spawnOk`).
   - (b) For tree-writing git, deny `-C`, `--git-dir`, `--work-tree`, and any earlier `cd`/`pushd`/`Set-Location`/`sl`. Add `archive` to the verb list.
   - (c) Deny `patch`, `tar` with `x`, `Expand-Archive`, `unzip` and `7z x` in the repo.
   - Add ultron's 13 probe rows to the suite as must-deny.
2. **RG5-P1-1 step 2:**
   - Wire the same `--settings` guard JSON into `bin/agents/_runner.ps1`, which launches extro, hunter and pirate daily with skip-permissions and no guard. Do the same for the other unguarded launchers the audit lists: `_autoresearch.ps1`, `reel-nightly.ps1`, `wow-nightly.ps1`, `bin/loops/reflect.ps1`, `optimize.ps1` and `bin/career/common-ground-run.ps1`.
   - Fence `_runner.ps1` in the guard's write list.
   - Write the probe Kenneth runs to show the PreToolUse hook still blocks under skip-permissions. Ultron's session couldn't run that probe.
3. **RG5-P3-1, writethrough:**
   - In the child, decode stdin as UTF-8, normalize CRLF to LF, and run `stdout.reconfigure(encoding="utf-8")`.
   - In the parent, use `errors="replace"` and `(p.stdout or "") + (p.stderr or "")`.
4. **RG5-P3-2:** add the three 0-FP relationship shapes exactly as the audit gives them. Do NOT add reported speech.
5. Run the st-autosend suite plus the new tests. Print `run.py manifest` (don't write it) and ask ultron for regate 6.

## State when this was written

- MANIFEST.json is still 8c58eb43. Kenneth writes it himself, and only after `run.py manifest` prints 4b316163. The permission classifier refused JARVIS's own `manifest --write`.
- Stage-2 settings denies: JARVIS applies the brief-approved list after Kenneth's manifest write. If they are in place when you start, Kenneth lifts the relevant deny for your session. Ultron's extra denies (spawn.py, fleet.py, _runner.ps1, subagent_client.py, AppData st-autosend, `.claude/**`, `*os/forge/audits*`, `*disableAllHooks*`) wait on Kenneth's yes.
- Use repo-relative paths. An absolute `...\JARVIS\...` path that names st-autosend matches the `*jarvis*st-autosend*` deny.

## Not yours

- The settings denies, the manifest write, the supervised send and every task registration.
- The M fix (a separate low-privilege Windows user for unattended agents) is Kenneth's call.

Nothing gets sent, armed or registered by this work.
