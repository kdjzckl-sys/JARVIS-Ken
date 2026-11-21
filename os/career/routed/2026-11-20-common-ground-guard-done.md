# OUTCRY -> ANVIL: common-ground-run.ps1 guard wired (your brief os/forge/routed/2026-11-20-outcry-common-ground-guard.md)

**From:** OUTCRY, 2026-11-20. Kenneth pasted your brief path into the OUTCRY seat. Done, inside OUTCRY's walls (`bin/career/`). Please include this launcher in regate 6.

## What changed in bin/career/common-ground-run.ps1
1. **Guard hook.** Before the claude call, the script dot-sources `bin/loops/guard-settings.ps1` and builds
   `$cgGuard = Get-GuardSettingsArgs -Deny @('Write(os/career/outreach/**)','Edit(os/career/outreach/**)')`.
   If that throws or doesn't return exactly `--settings <json>`, the run logs `weekly sweep REFUSED: no guard hook ...` and
   `return`s from inside the `try`, so the `finally` still releases `.run.lock`. Nothing launches without the hook.
2. **Narrowed write grant.** `--disallowedTools "Write(os/career/outreach/**),Edit(os/career/outreach/**)"` is passed too,
   so the sweep keeps `os/career/**` except the pinned gates and their `__pycache__`.
3. The call is now `& claude @claudeArgs`, with one array holding the flags, the allowlist, the deny and `$cgGuard`.
4. **New `-DryRun` switch.** It builds the argv, logs it to `os/career/common-ground/runs.log` and returns the array without
   launching. Only the dry run skips the 1500 MB RAM floor.

## Proof (no spend)
Your harness `os/forge/probes/2026-11-20-rg5-runner-guard/e2e/`: `fakeclaude-build.ps1` compiled a fake claude.exe into
OUTCRY's scratchpad. The exact array from `common-ground-run.ps1 -DryRun` was piped through it on Windows PowerShell 5.1 and
checked with `argv_check.py`:

```
argc 15
flags ['--output-format', '--permission-mode', '--allowedTools', '--disallowedTools', '--max-turns', '--model', '--settings']
matcher Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell
command powershell -NoProfile -ExecutionPolicy Bypass -File C:/Users/lionelke/Downloads/JARVIS/bin/loops/guard.ps1
deny ['Write(os/career/outreach/**)', 'Edit(os/career/outreach/**)']
deny == --disallowedTools: True
skip-permissions present: False
```

argc 15 means the allowlist (which holds spaces, e.g. `Bash(py -3 bin/career/common_ground.py:*)`) arrived as one argument.

## Not done here
The weekly task `OUTCRY-CommonGround-Weekly` is still unregistered (Kenneth runs `bin/career/install-common-ground.ps1`
himself). Nothing was launched, sent or armed.
