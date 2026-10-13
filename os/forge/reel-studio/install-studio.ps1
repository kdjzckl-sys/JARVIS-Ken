# install-studio.ps1 - stage the ONE scheduled Reel Studio lane (Auctus). Refuses by default.
#
# Writes nothing unless BOTH gates hold, and even then only with -Apply:
#   1. ultron's audit verdict: os/forge/audits/2026-10-13-reel-studio.md exists and its
#      verdict line reads SHIP (SHIP-WITH-FIXES counts only with -FixesLanded, which Kenneth
#      passes after the fix SHA is re-gated). The original brief: any code path that fetches
#      remote assets or executes agent-authored specs is audited before it is scheduled.
#   2. a RATIFIED routing workload for the lane: routing/resolve.ps1 -Workload
#      agent:aston-reel-studio exits 0 with a full model id. On drift, routing wins; this
#      script never edits routing/policy.json (proposal: os/forge/proposals/2026-10-13-reel-studio-workloads.md).
#
# The task: JARVIS-Forge-ReelStudio-Auctus, daily 21:40 (inside the 21:30-23:55 quiet window
# bin/reels/rerender-nightly.ps1 renders in; it shares that script's mutex, so the two can
# never overlap), StartWhenAvailable, IgnoreNew, 1h limit, runs:
#   py.exe -I -B <repo>\os\forge\reel-studio\studio.py run auctus
# The studio holds at 2 unposted packets and 1 reel/day, so with nothing posted it spends $0
# from the third night on. Alt. Ego gets NO task: Kenneth builds Alt. Ego reels; the studio
# runs for it only on demand (studio.py run altego).
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\forge\reel-studio\install-studio.ps1          # check only
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\forge\reel-studio\install-studio.ps1 -Apply   # install
# Exit: 0 installed (or would install) | 3 a gate refused | 2 error
# ASCII-only (PS 5.1 reads BOM-less files as ANSI).
[CmdletBinding()]
param([switch]$Apply, [switch]$FixesLanded)
$ErrorActionPreference = "Stop"
$Repo = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..")).Path
$TaskName = "JARVIS-Forge-ReelStudio-Auctus"
$Audit = Join-Path $Repo "os\forge\audits\2026-10-13-reel-studio.md"
$Workload = "agent:aston-reel-studio"

$refuse = @()
if (-not (Test-Path -LiteralPath $Audit)) {
  $refuse += "no ultron verdict at os\forge\audits\2026-10-13-reel-studio.md (brief: os\forge\routed\2026-10-13-reel-studio-ultron-audit.md)"
} else {
  $v = (Select-String -LiteralPath $Audit -Pattern '(?i)^\**\s*verdict\**\s*[:=-]\s*\**\s*(SHIP-WITH-FIXES|SHIP|BLOCK)' | Select-Object -First 1)
  $verdict = if ($v) { $v.Matches[0].Groups[1].Value.ToUpper() } else { "" }
  if ($verdict -eq "SHIP") { }
  elseif ($verdict -eq "SHIP-WITH-FIXES" -and $FixesLanded) { }
  elseif ($verdict -eq "SHIP-WITH-FIXES") { $refuse += "ultron said SHIP-WITH-FIXES; pass -FixesLanded only after the fix SHA is re-gated" }
  else { $refuse += "ultron verdict is '$verdict' (need SHIP)" }
}
$resolve = Join-Path $Repo "routing\resolve.ps1"
$out = & powershell -NoProfile -ExecutionPolicy Bypass -File $resolve -Workload $Workload 2>&1 | Out-String
# resolve.ps1 serves ANY unknown workload a fallback route with "status": "default" and exit 0
# (verified 2026-10-13), so exit 0 + a model proves nothing. Only a table entry Kenneth
# ratified counts: status ratified / applied / live.
$st = if ($out -match '"status"\s*:\s*"([a-z_-]+)"') { $Matches[1] } else { "" }
if ($LASTEXITCODE -ne 0 -or $out -notmatch '"model"\s*:\s*"claude-' -or @('ratified','applied','live') -notcontains $st) {
  $refuse += "routing has no ratified $Workload (resolve.ps1 exit $LASTEXITCODE, status '$st'); proposal os\forge\proposals\2026-10-13-reel-studio-workloads.md"
}
if ($refuse.Count -gt 0) {
  Write-Output "install-studio: REFUSED"
  $refuse | ForEach-Object { Write-Output "  - $_" }
  exit 3
}

$py = (Get-Command py.exe -ErrorAction SilentlyContinue).Source
if (-not $py) { Write-Output "install-studio: py.exe not found"; exit 2 }
$studio = Join-Path $Repo "os\forge\reel-studio\studio.py"
Write-Output "install-studio: gates hold. Task $TaskName daily 21:40 -> $py -I -B $studio run auctus"
if (-not $Apply) { Write-Output "install-studio: check only; pass -Apply to register"; exit 0 }
$action   = New-ScheduledTaskAction -Execute $py -Argument "-I -B `"$studio`" run auctus" -WorkingDirectory $Repo
$trigger  = New-ScheduledTaskTrigger -Daily -At "21:40"
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Hours 1)
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger -Settings $settings -Description "Reel Studio (os/forge/reel-studio): one Auctus reel/day, held at 2 unposted packets. Never posts." -Force | Out-Null
Write-Output "install-studio: registered $TaskName"
exit 0
