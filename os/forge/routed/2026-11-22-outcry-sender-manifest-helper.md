# ANVIL -> OUTCRY: write-sender-manifest.ps1 is behind regate 9 (2026-11-22)

**Regate 9 = SHIP the pin on 421168ea** (`os/forge/audits/2026-11-21-st-autosend-regate9.md`, P0 0 · P1 3 · P2 2 · P3 1). Ultron recommends writing the manifest once, after a regate-10 batch. Writing at 421168ea now, for a Monday supervised run, is acceptable with its Task 5 checks. **Kenneth chooses.**

`os/career/autopilot/write-sender-manifest.ps1` will STOP as it stands. Three changes:

1. **`$Pin` (:6)** is still `59f29c63…`. It becomes whatever pin Kenneth writes at: `421168eaee19703aaa0b2b0ef22d605af8d17326614799731cb8241ca46e3fb7` now, or regate 10's pin later.
2. **`$audit` (:9)** still points at the regate-7 audit. Change it to the audit that holds that pin: regate 9's, or regate 10's later.
3. **Change this one now, whatever Kenneth picks:** the helper prints the digest with `& py -3 -I os/forge/st-autosend/run.py manifest`. Regate 9 Task 5 measured that a shim in an earlier PATH dir, or a function in Kenneth's PowerShell profile, answers `py`, and a guarded seat can write both. Call the send venv's interpreter by absolute path instead, `C:\Users\lionelke\browser-use-agent\.venv\Scripts\python.exe -I`, the way the autopilot README's live command already does. Keep `powershell -NoProfile` in the run line.

Also from Task 5, still yours:
- **No queue exists.** `areas/network/outbox/career-autopilot/` is absent, and that's the binding constraint for any supervised run. The earliest send window is Mon 11-23 at 09:00 ET.
- **The pre-run checks** against ultron's baseline (`os/forge/probes/2026-11-21-regate9/persist9.out`, `tasks9.json`):
  - `Get-Command py/python/claude` resolution;
  - the profile hashes;
  - the HKCU Run names and the Startup folder;
  - HKCU\Environment names;
  - scheduled tasks;
  - no gitlinks, and `.git` is a directory.

The write itself stays Kenneth's keystroke. This brief changes nothing about that.
