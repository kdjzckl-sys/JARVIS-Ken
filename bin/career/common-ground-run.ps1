# OUTCRY common-ground refresh, unattended. Kenneth 2026-11-12: "create a workflow that updates by itself".
#   powershell -NoProfile -File bin/career/common-ground-run.ps1            # weekly sweep (Claude, Opus)
#   powershell -NoProfile -File bin/career/common-ground-run.ps1 -Tracker  # tracker rebuild only (Class C, no model)
#   powershell -NoProfile -File bin/career/common-ground-run.ps1 -DryRun   # build and log the claude argv, launch nothing
# Guards: skips (exit 0, logged) under 1500 MB free RAM or while another run holds the lock.
# Drafts only. The prompt forbids sends, posts and any browser/LinkedIn automation, and the tool list blocks them too.
# 2026-11-20 (ultron RG5-P1-1 step 2, routed by ANVIL os/forge/routed/2026-11-20-outcry-common-ground-guard.md): the
# sweep now runs under bin/loops/guard.ps1 as an inline PreToolUse hook (--settings from bin/loops/guard-settings.ps1),
# and os/career/outreach/** (the gates the S&T sender pins, plus their __pycache__) is denied twice: in the guard JSON
# and in --disallowedTools. No guard, no run.
param([switch]$Tracker, [switch]$DryRun, [int]$MaxTurns = 120, [string]$Model = "claude-opus-5-5")
$ErrorActionPreference = "Continue"
$Repo = Resolve-Path (Join-Path $PSScriptRoot "..\..")
Set-Location $Repo
$Dir = Join-Path $Repo "os\career\common-ground"
$Log = Join-Path $Dir "runs.log"
$Lock = Join-Path $Dir ".run.lock"
function Note($m) { Add-Content -Path $Log -Value ("{0}  {1}" -f (Get-Date -Format "yyyy-MM-dd HH:mm"), $m) -Encoding utf8 }

if ($Tracker) {
  # START line first: on 2026-11-13 a Windows restart killed the 16:17 catch-up run mid-build and left no trace.
  Note "tracker rebuild START"
  $out = & py -3 os/career/st-workbook/build.py 2>&1 | Out-String
  Note ("tracker rebuild: " + (($out -split "`n" | Where-Object { $_ -match "wrote|inputs" }) -join " | ").Trim())
  exit 0
}

$free = [int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1024)
if ($free -lt 1500 -and -not $DryRun) { Note "SKIPPED weekly sweep: RAM $free MB free (floor 1500)"; exit 0 }
if (Test-Path $Lock) {
  if (((Get-Date) - (Get-Item $Lock).LastWriteTime).TotalHours -lt 4) { Note "SKIPPED weekly sweep: another run holds the lock"; exit 0 }
  Remove-Item $Lock -Force
}
Set-Content -Path $Lock -Value $PID
try {
  Note "weekly sweep START (RAM $free MB)"
  $prompt = (Get-Content (Join-Path $Dir "weekly-prompt.md") -Raw) + "`n`nToday is $(Get-Date -Format yyyy-MM-dd)."
  # ALLOWLIST, not bypass: anything not named here is auto-denied (no browser, no LinkedIn, no mail, no sends,
  # no writes outside the CRM contacts and os/career, no shell beyond the two Class C helpers and BrokerCheck reads).
  $allow = "Read,Grep,Glob,WebSearch,WebFetch,Agent," +
           "Write(areas/network/contacts/**),Edit(areas/network/contacts/**),Write(os/career/**),Edit(os/career/**)," +
           "Bash(py -3 bin/career/common_ground.py:*),Bash(py -3 bin/career/brokercheck_confirm.py:*),Bash(py -3 os/career/st-workbook/build.py:*)," +
           "Bash(curl -s https://api.brokercheck.finra.org/*),Bash(grep:*),Bash(ls:*)"
  $outreachDeny = @('Write(os/career/outreach/**)', 'Edit(os/career/outreach/**)')
  $cgGuard = @()
  $gerr = ''
  try {
    . (Join-Path $PSScriptRoot '..\loops\guard-settings.ps1')
    $cgGuard = @(Get-GuardSettingsArgs -Deny $outreachDeny)
  } catch { $cgGuard = @(); $gerr = "$_" }
  if ($cgGuard.Count -ne 2 -or $cgGuard[0] -ne '--settings') {
    Note ("weekly sweep REFUSED: no guard hook (bin/loops/guard-settings.ps1)" + $(if ($gerr) { ": $gerr" } else { "" }))
    return  # inside try: the finally below still releases the lock
  }
  $claudeArgs = @('-p', '--output-format', 'text', '--permission-mode', 'dontAsk', '--allowedTools', $allow,
                  '--disallowedTools', ($outreachDeny -join ','), '--max-turns', "$MaxTurns", '--model', $Model) + $cgGuard
  if ($DryRun) {
    Note ("weekly sweep DRY RUN: claude " + (($claudeArgs | ForEach-Object { if ("$_".Length -gt 80) { "$_".Substring(0, 80) + '...' } else { "$_" } }) -join ' '))
    $claudeArgs
    return
  }
  $out = $prompt | & claude @claudeArgs 2>&1 | Out-String
  $tail = ($out.Trim() -split "`n" | Select-Object -Last 8) -join " "
  Note ("weekly sweep DONE: " + $tail)
  $stats = & py -3 bin/career/common_ground.py stats 2>&1 | Out-String
  Note ("store: " + $stats.Trim())
} finally {
  Remove-Item $Lock -Force -ErrorAction SilentlyContinue
}
