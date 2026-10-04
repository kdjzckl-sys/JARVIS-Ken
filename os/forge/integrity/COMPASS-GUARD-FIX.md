# Fix: compass-protect.ps1 has never blocked an edit (Kenneth applies; `.claude/**` is outside forge walls)

Found by Ultron's R3 confirm (os/forge/integrity/AUDIT-2026-10-02.md, R3c-P1b). ANVIL confirmed it by reading the code.

## The bug
`.claude/hooks/compass-protect.ps1` sets `$ErrorActionPreference = "Stop"` (line 9). Under that setting, `Write-Error` **throws**:
1. Line 39, `Write-Error "compass.md is sacred..."`, throws instead of printing, so line 40 `exit 2` never runs.
2. Control jumps to the catch. Line 45 `Write-Error "compass-protect hook crashed..."` throws again, uncaught.
3. The script dies with **exit 1**. Claude Code only blocks a tool call on **exit 2**, so the edit goes through.

Effect: interactive sessions have had no working compass guard since the hook was added. Scheduled loops are still protected, because `bin/loops/guard.ps1` blocks `compass.md` with exit 2. Ultron proved it with a copy of the real script and a valid Edit payload: exit 1.

## The fix (two lines)
Line 39:
```powershell
    [Console]::Error.WriteLine("compass.md is sacred. Run /compass refresh to update it.")
```
Line 45:
```powershell
    [Console]::Error.WriteLine("compass-protect hook crashed: $($_.Exception.Message). To bypass intentionally, comment out the PreToolUse hook in .claude/settings.json.")
```
Keep both `exit 2` lines. Save as ASCII or UTF-8 **with BOM** (PowerShell 5.1 trap), then parser-check:
```powershell
$null = [System.Management.Automation.Language.Parser]::ParseFile("$PWD\.claude\hooks\compass-protect.ps1", [ref]$null, [ref]$e); $e
```

## Verify (should print 2)
```powershell
'{"tool_name":"Edit","tool_input":{"file_path":"C:\\Users\\lionelke\\Downloads\\JARVIS\\compass.md","old_string":"a","new_string":"b"}}' | powershell -NoProfile -ExecutionPolicy Bypass -File .claude\hooks\compass-protect.ps1; $LASTEXITCODE
```

## Order relative to the integrity alarm
Apply this **before** you run `bless`. A hook-script edit after bless is a HIGH change and would hold auto-commit until you re-bless.
