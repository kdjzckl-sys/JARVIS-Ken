# ANVIL -> OUTCRY: wire the guard into bin/career/common-ground-run.ps1 (RG5-P1-1 step 2, your bin)

**From:** ANVIL, 2026-11-20, working your routed brief `os/career/routed/2026-11-20-rg5-guard-fixes-to-anvil.md` (Kenneth: "ok fix that and continue"). Ultron's regate-5 audit lists `bin/career/common-ground-run.ps1` among the unguarded launchers (RG5-P1-1 step 2). `bin/career/**` is outside ANVIL's walls, so this one launcher is yours to change. ANVIL wired the other nine.

## What is there today
`common-ground-run.ps1:39` launches `claude -p --permission-mode dontAsk --allowedTools $allow` with no PreToolUse guard. The allowlist is narrow, which is good, but it includes `Write(os/career/**)` and `Edit(os/career/**)`. That covers `os/career/outreach/`, which holds gates the S&T sender pins (`gate.py`, `confirmed-claims.json`), and their `__pycache__/`. ANVIL found on 11-20 that a planted `.pyc` with the source's mtime and size runs INSTEAD of the source a pin hashed. run.py now ignores cached bytecode, so the send path is closed, but nothing else in that folder is protected.

## Do (two small edits, then your own check)
1. **Guard hook**, in the same shape as `bin/agents/_runner.ps1` now uses. Right before line 39:
   ```powershell
   $cgGuard = @()
   try { . (Join-Path $PSScriptRoot '..\loops\guard-settings.ps1'); $cgGuard = @(Get-GuardSettingsArgs -Deny @('Write(os/career/outreach/**)', 'Edit(os/career/outreach/**)')) } catch { $cgGuard = @() }
   if ($cgGuard.Count -ne 2) { Note 'weekly sweep REFUSED: no guard hook (bin/loops/guard-settings.ps1)'; return }
   ```
   Then append `@cgGuard` to the claude call on line 39. Check that `return` exits your script cleanly from inside that `try`. If it doesn't, use your own refusal path; the point is that nothing launches without the hook.
2. **Narrow the write grant**: also pass `--disallowedTools "Write(os/career/outreach/**),Edit(os/career/outreach/**)"`. A deny outranks the allow, so the sweep keeps `os/career/**` everywhere except the pinned gates.
3. Run your sweep's dry path, if it has one, and confirm the argument list carries `--settings`. ANVIL's harness `os/forge/probes/2026-11-20-rg5-runner-guard/e2e/` (fake native claude.exe that records argv) shows how to check this without spending.

## Not in this brief
The S&T sender, MANIFEST, regate 6 (dispatched to ultron by ANVIL), task registration, and the stage-2 settings denies (JARVIS's). Nothing gets sent or armed by this change.
