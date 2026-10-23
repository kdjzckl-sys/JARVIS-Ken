<#
  test-goal-watch.ps1 -- proves bin/loops/goal-watch.ps1 and the goal-runner per-owner
  lock against a scratch repo. Spends nothing: the watcher's runner and goal-runner's
  agent-loop are both replaced by stubs through their test seams. ASCII-only.

  Usage: powershell -NoProfile -ExecutionPolicy Bypass -File bin\tests\test-goal-watch.ps1
         [-WatcherPath <copy>] [-RunnerPath <copy>]   (mutation runs point these at mutants)
  Exit 0 = all pass, 1 = any failure.
#>
param([string]$WatcherPath, [string]$RunnerPath)
$ErrorActionPreference = 'Stop'
$Repo = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
if (-not $WatcherPath) { $WatcherPath = Join-Path $Repo 'bin\loops\goal-watch.ps1' }
if (-not $RunnerPath)  { $RunnerPath  = Join-Path $Repo 'bin\loops\goal-runner.ps1' }
$script:pass = 0; $script:fail = 0
function Check([string]$name, [bool]$ok, [string]$why = '') {
  if ($ok) { $script:pass++; Write-Output "  PASS $name" } else { $script:fail++; Write-Output "  FAIL $name $why" }
}

$Root = Join-Path $env:TEMP ("gw-test-" + [guid]::NewGuid().ToString('N').Substring(0, 8))
$enc = New-Object System.Text.UTF8Encoding($false)
function W([string]$p, [string]$t) { $d = Split-Path -Parent $p; if (-not (Test-Path $d)) { New-Item -ItemType Directory -Force -Path $d | Out-Null }; [System.IO.File]::WriteAllText($p, $t, $enc) }
function Goal([string]$slug, [string]$gate, [string]$status = 'active', [string]$extra = '', [string]$owner = 'tester') {
  W (Join-Path $Root "goals\$slug.md") ("# Goal: $slug`r`nowner: $owner`r`ngate: cmd ``$gate`` exits 0`r`nstatus: $status`r`n$extra`r`n")
}
function Cfg([bool]$ratified, $cap) {
  $c = [ordered]@{ ratified_by_kenneth = $ratified; dailyGoalLoopCapUsd = $cap; proposedDailyGoalLoopCapUsd = 20; baselineDailyLoopUsd = 6.81
                   cooldownHours = 3; maxFiresPerGoalPerDay = 4; maxUsdPerDrive = 8; minDriveUsd = 1; errorStreak = 3 }
  W (Join-Path $Root 'gw.json') ($c | ConvertTo-Json)
}
$Ledger = Join-Path $Root 'runtime\agent-usage.log'
$Calls  = Join-Path $Root 'calls.txt'
function Reset-State { foreach ($p in @($Ledger, $Calls, (Join-Path $Root 'gw.log'))) { if (Test-Path $p) { Remove-Item $p -Force } }; W $Ledger '' }
function Seed([string]$line) { [System.IO.File]::AppendAllText($Ledger, $line + "`r`n", $enc) }
function TS([double]$hoursAgo) { (Get-Date).AddHours(-$hoursAgo).ToString('yyyy-MM-ddTHH:mm:ss') }
function Watch([switch]$Live, [string]$Only) {
  $a = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', $WatcherPath, '-RepoRoot', $Root, '-GoalsDir', (Join-Path $Root 'goals'),
         '-ConfigPath', (Join-Path $Root 'gw.json'), '-UsageLog', $Ledger, '-LogPath', (Join-Path $Root 'gw.log'),
         '-RunnerPath', (Join-Path $Root 'stub-runner.ps1'))
  if ($Live) { $a += '-Live' }
  if ($Only) { $a += @('-Only', $Only) }
  $out = & powershell.exe @a 2>&1 | Out-String
  return @{ out = $out; code = $LASTEXITCODE }
}
function CallCount { if (Test-Path $Calls) { @(Get-Content $Calls | Where-Object { $_ }).Count } else { 0 } }
function LedgerCount([string]$pattern) { @(Get-Content $Ledger | Where-Object { $_ -match $pattern }).Count }

# Stub runner: records its args, prints the [LIVE] tag goal-runner prints, and
# ledgers one lane=loop iteration at $3 the way agent-loop would.
W (Join-Path $Root 'stub-runner.ps1') @'
param([switch]$Live, [string]$Only, [double]$MaxUsdPerGoal, [string]$RepoRoot, [string]$GoalsDir)
$calls = Join-Path $RepoRoot 'calls.txt'
[System.IO.File]::AppendAllText($calls, ("Only={0} MaxUsd={1}`r`n" -f $Only, $MaxUsdPerGoal))
$ts = (Get-Date).ToString('yyyy-MM-ddTHH:mm:ss')
[System.IO.File]::AppendAllText((Join-Path $RepoRoot 'runtime\agent-usage.log'), ("$ts agent=tester-loop status=ok cost_usd=3.0 lane=loop base=tester loop=$Only iter=1`r`n"))
Write-Output "[LIVE] $Only owner=tester -> agent-loop (stub)"
'@

try {
  $notToday = @('Mon','Tue','Wed','Thu','Fri','Sat','Sun') | Where-Object { $_.ToLower() -ne (Get-Date).DayOfWeek.ToString().Substring(0,3).ToLower() } | Select-Object -First 1
  Goal 'a-short'  'exit 1'
  Goal 'b-green'  'echo ok'
  Goal 'c-hold'   'echo [HOLD] backlog over cap'
  Goal 'd-paused' 'exit 1' 'paused'
  Goal 'e-notdue' 'exit 1' 'active' "cadence: weekly:$notToday"

  Write-Output "goal-watch tests | scratch $Root"

  # T1 refuses Live until ratified with a cap
  Reset-State; Cfg $false $null
  $r = Watch -Live
  Check 'T1 Live refused when not ratified (exit 3)' ($r.code -eq 3) "code=$($r.code)"
  Check 'T1 nothing dispatched' ((CallCount) -eq 0)
  Cfg $true $null
  $r = Watch -Live
  Check 'T1b Live refused when ratified but cap null' ($r.code -eq 3) "code=$($r.code)"

  # T2 dry-run classifies and dispatches nothing
  Reset-State; Cfg $true 20
  $r = Watch
  Check 'T2 dry exit 0' ($r.code -eq 0) "code=$($r.code)"
  Check 'T2 short goal WOULD-FIRE' ($r.out -match 'a-short\s+short\s+WOULD-FIRE')
  Check 'T2 green goal left alone' ($r.out -match 'b-green\s+green\s+none')
  Check 'T2 hold goal never fired' ($r.out -match 'c-hold\s+hold\s+none')
  Check 'T2 paused goal ignored' ($r.out -match 'd-paused\s+paused')
  Check 'T2 not-due cadence ignored' ($r.out -match 'e-notdue\s+notdue')
  Check 'T2 dry-run dispatched nothing' ((CallCount) -eq 0)
  Check 'T2 dry-run wrote no ledger lines' ((LedgerCount 'goalwatch') -eq 0)

  # T3 Live fires exactly the short goal, with the per-drive cap
  $r = Watch -Live
  $c = if (Test-Path $Calls) { Get-Content $Calls -Raw } else { '' }
  Check 'T3 fired once' ((CallCount) -eq 1) "calls=$(CallCount)"
  Check 'T3 fired the short goal only' ($c -match 'Only=a-short MaxUsd=8')
  Check 'T3 ledgered fired outcome=drove' ((LedgerCount 'agent=tester-goalwatch status=ok reason=fired .*loop=a-short.*outcome=drove|agent=tester-goalwatch status=ok reason=fired .*outcome=drove.*loop=a-short') -eq 1)
  Check 'T3 fired line carries cost 0 (no double count)' ((LedgerCount 'goalwatch status=ok reason=fired cost_usd=0(\s|\.0)') -eq 1)
  Check 'T3 tick log has LIVE lines' ((Get-Content (Join-Path $Root 'gw.log') -Raw) -match 'tick=LIVE goal=a-short')

  # T4 immediate second tick: cooldown
  $r = Watch -Live
  Check 'T4 cooldown blocks re-fire' ((CallCount) -eq 1) "calls=$(CallCount)"
  Check 'T4 says cooldown' ($r.out -match 'a-short\s+short\s+cooldown')

  # T5 cap: $19.50 already spent today by other loops -> $0.50 left < $1 min
  Reset-State; Cfg $true 20
  Seed "$(TS 5) agent=other-loop status=ok cost_usd=19.5 lane=loop base=other loop=zz-other iter=1"
  $r = Watch -Live; $r2 = Watch -Live
  Check 'T5 cap blocks the drive' ((CallCount) -eq 0) "calls=$(CallCount)"
  Check 'T5 says cap' ($r.out -match 'a-short\s+short\s+cap')
  Check 'T5 goal_cap ledgered once across two ticks' ((LedgerCount 'reason=goal_cap') -eq 1) "n=$(LedgerCount 'reason=goal_cap')"

  # T6 partial headroom: $15 spent -> drive capped at $5
  Reset-State; Cfg $true 20
  Seed "$(TS 5) agent=other-loop status=ok cost_usd=15 lane=loop base=other loop=zz-other iter=1"
  $r = Watch -Live
  Check 'T6 drive cap = remaining headroom' ((Get-Content $Calls -Raw) -match 'Only=a-short MaxUsd=5') ((Get-Content $Calls -Raw))

  # T6b yesterday's spend does not count against today's cap
  Reset-State; Cfg $true 20
  Seed "$((Get-Date).AddDays(-1).ToString('yyyy-MM-dd'))T00:00:01 agent=other-loop status=ok cost_usd=50 lane=loop base=other loop=zz-other iter=1"
  $r = Watch -Live
  Check 'T6b yesterday spend ignored by cap' ((CallCount) -eq 1) "calls=$(CallCount)"

  # T7 error streak: last 3 iterations today all errors (old enough to clear cooldown)
  Reset-State; Cfg $true 20
  foreach ($h in 7, 6, 5) { Seed "$(TS $h) agent=tester-loop status=error reason=api_error_max_turns cost_usd=1.0 lane=loop base=tester loop=a-short iter=1" }
  $r = Watch -Live; $r2 = Watch -Live
  Check 'T7 error streak blocks the drive' ((CallCount) -eq 0)
  Check 'T7 error_streak ledgered once' ((LedgerCount 'reason=error_streak') -eq 1)
  # T7b an ok after the errors breaks the streak
  Reset-State; Cfg $true 20
  foreach ($h in 8, 7, 6) { Seed "$(TS $h) agent=tester-loop status=error cost_usd=1.0 lane=loop base=tester loop=a-short iter=1" }
  Seed "$(TS 5) agent=tester-loop status=ok cost_usd=1.0 lane=loop base=tester loop=a-short iter=2"
  $r = Watch -Live
  Check 'T7b streak broken by an ok iteration' ((CallCount) -eq 1)

  # T8 max drives per day
  Reset-State; Cfg $true 20
  foreach ($h in 8, 7, 6, 5) { Seed "$(TS $h) agent=tester-goalwatch status=ok reason=fired cost_usd=0 lane=goalwatch base=tester loop=a-short outcome=drove" }
  $r = Watch -Live
  Check 'T8 max drives/day blocks' ((CallCount) -eq 0)
  Check 'T8 says maxfires' ($r.out -match 'a-short\s+short\s+maxfires')

  # T9 Report runs (Class C)
  $rr = & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $WatcherPath -Report -RepoRoot $Root -ConfigPath (Join-Path $Root 'gw.json') -UsageLog $Ledger -LogPath (Join-Path $Root 'gw.log') 2>&1 | Out-String
  Check 'T9 report exits 0' ($LASTEXITCODE -eq 0)
  Check 'T9 report reads green time' ($rr -match 'b-green\s+green\s+\d+/')

  # ---- goal-runner per-owner lock (real goal-runner, stub agent-loop) -----------
  $slug = 'zz-gwtest-lock'
  Remove-Item (Join-Path $Root 'goals\*.md') -Force
  Goal $slug 'exit 1'
  $loopCalls = Join-Path $Root 'loop-calls.txt'
  W (Join-Path $Root 'stub-loop.ps1') "param([string]`$ConfigPath, [string]`$ProjectDir)`r`n[System.IO.File]::AppendAllText('$loopCalls', ""called`r`n"")`r`n"
  $lockDir = Join-Path $Root '.loops\_locks'; $lockPath = Join-Path $lockDir 'tester.lock'
  New-Item -ItemType Directory -Force -Path $lockDir | Out-Null
  function GR { & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $RunnerPath -Live -Only $slug -RepoRoot $Root -GoalsDir (Join-Path $Root 'goals') -AgentLoopPath (Join-Path $Root 'stub-loop.ps1') 2>&1 | Out-String }
  function LoopCount { if (Test-Path $loopCalls) { @(Get-Content $loopCalls | Where-Object { $_ }).Count } else { 0 } }

  # L1 live holder (this test process keeps the handle open) -> busy, not driven
  $fs = [System.IO.File]::Open($lockPath, [System.IO.FileMode]::CreateNew, [System.IO.FileAccess]::Write, [System.IO.FileShare]::Read)
  $b = [System.Text.Encoding]::ASCII.GetBytes([string]$PID); $fs.Write($b, 0, $b.Length); $fs.Flush()
  $o = GR
  Check 'L1 live lock -> [busy]' ($o -match '\[busy\]') ($o.Substring(0, [Math]::Min(300, $o.Length)))
  Check 'L1 live lock -> agent-loop not called' ((LoopCount) -eq 0)
  Check 'L1 live lock survives' (Test-Path $lockPath)
  $fs.Dispose(); Remove-Item $lockPath -Force

  # L1b live pid, fresh, handle CLOSED -> the liveness/age check alone must hold it.
  # (L1 keeps the handle open, so Remove-Item fails and the check is never reached;
  # 10-22 mutants "ignore alive" and "invert the 6h window" survived L1.)
  W $lockPath ([string]$PID)
  $o = GR
  Check 'L1b live pid + fresh, closed handle -> [busy]' ($o -match '\[busy\]') ($o.Substring(0, [Math]::Min(300, $o.Length)))
  Check 'L1b agent-loop not called' ((LoopCount) -eq 0)
  Check 'L1b lock survives' (Test-Path $lockPath)

  # L1c live pid but lock older than 6h -> treated as stale: reclaimed, driven, released
  (Get-Item -LiteralPath $lockPath).LastWriteTime = (Get-Date).AddHours(-7)
  $o = GR
  Check 'L1c live pid + 7h old -> reclaimed, driven' ((LoopCount) -eq 1) ($o.Substring(0, [Math]::Min(300, $o.Length)))
  Check 'L1c lock released after the drive' (-not (Test-Path $lockPath))

  # L2 stale lock (dead pid) -> reclaimed, driven, released
  W $lockPath '999999'
  $o = GR
  Check 'L2 stale lock reclaimed -> driven' ((LoopCount) -eq 2) ($o.Substring(0, [Math]::Min(300, $o.Length)))
  Check 'L2 lock released after the drive' (-not (Test-Path $lockPath))

  # L3 no lock -> driven, released
  $o = GR
  Check 'L3 free -> driven' ((LoopCount) -eq 3)
  Check 'L3 lock released' (-not (Test-Path $lockPath))
}
finally {
  $cfgLeak = Join-Path $Repo 'bin\loops\configs\zz-gwtest-lock.loop.json'
  if (Test-Path $cfgLeak) { Remove-Item $cfgLeak -Force }
  Remove-Item $Root -Recurse -Force -ErrorAction SilentlyContinue
}
Write-Output ("goal-watch tests: {0} passed / {1} failed" -f $script:pass, $script:fail)
if ($script:fail -gt 0) { exit 1 } else { exit 0 }
