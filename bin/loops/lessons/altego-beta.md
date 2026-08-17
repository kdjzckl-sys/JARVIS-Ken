# Lessons: altego-beta goal loop

## Get-NetTCPConnection hangs in this environment
**Date:** 2026-07-10

`Get-NetTCPConnection` silently hangs forever on this Windows build when called from
the JARVIS shell / Bash-wrapped PowerShell invocation. Any gate script that uses it
will timeout the entire outer process without producing output.

**Fix:** Replace every `Get-NetTCPConnection -LocalPort $Port` call with:
```powershell
$line = netstat -ano 2>$null | Select-String ":$Port\s.*LISTENING"
if ($line) {
  $pid_ = ($line -split '\s+' | Select-Object -Last 1).Trim()
  if ($pid_ -match '^\d+$') { Stop-Process -Id ([int]$pid_) -Force -ErrorAction SilentlyContinue }
}
```

This fix was applied to `bin/loops/gates/altego-smoke.ps1` (2026-07-10).
Any new gate scripts should use `netstat` from the start.

## Server boots cleanly in dev mode
The Alt.Ego server (C:\Users\lionelke\Downloads\Alt.-Ego-\server\server.js) boots
with `PORT=3097 NODE_ENV=development SERVE_STATIC=0 node server.js` and `/api/health`
responds in < 5 seconds. The smoke gate checks three endpoints:
  /api/health, /api/courses/health, /api/native-courses/all
All three were green as of 2026-07-10 (catalog=54, native-courses count=6).

## Lessons (newest first)
- [les-00001] helpful=0 harmful=0 seen=2026-08-16 [2026-08-16] Date:** 2026-07-10 Get-NetTCPConnection silently hangs forever on this Windows build when called from the JARVIS shell / Bash-wrapped PowerShell invocation. Any gate script that uses it will timeout the entire outer process without producing output. (full note: section 'Get-NetTCPConnection hangs in this environment' below)
- [les-00002] helpful=0 harmful=0 seen=2026-08-16 [2026-08-16] Server boots cleanly in dev mode. (full note: section 'Server boots cleanly in dev mode' below)
