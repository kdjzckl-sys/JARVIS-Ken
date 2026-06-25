# shutdown-when-idle.ps1
# Arms a deferred full shutdown that fires only once JARVIS is fully idle AND
# every Claude session has closed. Standalone/detached: survives the Claude
# Code session that launched it. Fail-safe: if anything stays busy, never fires.
#
# Abort:  create  runtime\shutdown-when-idle.cancel   (stops the poller)
#   or:   shutdown /a                                  (during the 60s window)

$ErrorActionPreference = 'SilentlyContinue'
$repo       = 'C:\Users\lionelke\Downloads\JARVIS'
$statusPath = Join-Path $repo 'jarvis-voice\runtime\status.json'
$log        = Join-Path $repo 'runtime\shutdown-when-idle.log'
$cancel     = Join-Path $repo 'runtime\shutdown-when-idle.cancel'

$interval   = 60     # seconds between checks
$needed     = 3      # consecutive idle checks required (debounce ~3 min)
$idleStreak = 0

function Log($m) { "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')  $m" | Add-Content -Path $log }

Log "ARMED (pid $PID): interval=${interval}s needed=$needed. Cancel via $cancel or shutdown /a."

while ($true) {
  Start-Sleep -Seconds $interval

  if (Test-Path $cancel) { Log "CANCELLED (sentinel found). Exiting, no shutdown."; Remove-Item $cancel -Force; break }

  # 1. daemon + agent idle state from status.json
  $mainIdle = $false; $agentsIdle = $true; $busyAgents = @()
  try {
    $s = Get-Content $statusPath -Raw -ErrorAction Stop | ConvertFrom-Json
    $mainIdle = ($s.main -eq 'idle')
    foreach ($p in $s.agents.PSObject.Properties) {
      if ($p.Value.state -ne 'idle') { $agentsIdle = $false; $busyAgents += $p.Name }
    }
  } catch { Log "status.json unreadable; treating as busy"; $idleStreak = 0; continue }

  # 2. every Claude session closed (this one included)
  $claudeCount = @(Get-Process claude -ErrorAction SilentlyContinue).Count

  # 3. no Playwright MCP node process mid-task
  $pwActive = @(Get-CimInstance Win32_Process -Filter "Name='node.exe'" -ErrorAction SilentlyContinue |
                Where-Object { $_.CommandLine -match 'playwright' }).Count

  $idle = $mainIdle -and $agentsIdle -and ($claudeCount -eq 0) -and ($pwActive -eq 0)
  if ($idle) { $idleStreak++ } else { $idleStreak = 0 }

  $busyStr = if ($busyAgents) { $busyAgents -join ',' } else { 'none' }
  Log "main=$($s.main) agentsIdle=$agentsIdle(busy:$busyStr) claude=$claudeCount pw=$pwActive -> streak=$idleStreak/$needed"

  if ($idleStreak -ge $needed) {
    Log "ALL IDLE for $needed checks. Firing shutdown (/t 60). Abort: shutdown /a"
    shutdown /s /t 60 /c "JARVIS: all sessions done and agents idle. Shutting down in 60s. Run 'shutdown /a' to cancel."
    break
  }
}
