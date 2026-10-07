# Installs the Auctus market-learning lane: two Windows Scheduled Tasks.
#
#   JARVIS-Agent-Spotter-Market  Wed 06:30  _runner.ps1 -Agent spotter -PromptTemplate spotter-market.md -Model claude-sonnet-5
#   JARVIS-Check-Market-Lane     Thu 07:30  market-check.ps1 (Class C, no model)
#
# Why Wednesday and not Monday 06:30: JARVIS-Agent-Spotter already owns Monday
# 06:30, and its real start time wanders (catch-up starts landed 12:05, 14:07 and
# 19:14 on the last three Mondays, runs take 13-27 min). Two days apart, the two
# spotter runs cannot meet on the runner's lock or the shared daily budget.
#
# FAIL-CLOSED. This lane is Class A (it reads and writes Auctus files), and a
# Class A lane does not run outside the routing table. The script refuses to
# register anything unless routing/policy.json is ratified_by_kenneth AND carries
# workload agent:spotter-market with status ratified or applied. Proposal:
# os/forge/proposals/2026-10-07-spotter-market-lane-workload.md
#
# Kept OUT of $JarvisAgentRegistry on purpose: install-cron.ps1 re-registers
# every entry in that array, so any unrelated re-install would have switched
# this lane on before the council ratified it. Move it into the array on
# ratification if you want install-cron to own it.
#
# Model: pinned here with _runner.ps1 -Model (added 2026-10-07, opt-in, no other
# task passes it). Without it the runner takes the FIRST spotter registry entry and
# this lane would run on claude-sonnet-4-6. Spotter's agent file pins no model, so
# the subagent inherits this one. MaxTurns 25 / 400k input / daily budget are
# still inherited from JARVIS-Agent-Spotter; a steady-state run (one firm, 2-8
# rows) fits inside them. See the proposal.
#
# Usage (dry run by default):
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/agents/install-market-lane.ps1
#   ... -Apply        register both tasks (only after ratification)
#   ... -Uninstall    remove both tasks

param(
    [switch]$Apply,
    [switch]$Uninstall
)

$ErrorActionPreference = "Stop"
. "$PSScriptRoot\registry.ps1"

$RepoRoot   = $global:JarvisRepoRoot
$Runner     = Join-Path $RepoRoot "bin\agents\_runner.ps1"
$CheckPs1   = Join-Path $RepoRoot "bin\agents\market-check.ps1"
$Policy     = Join-Path $RepoRoot "routing\policy.json"
$Workload   = "agent:spotter-market"
$AgentTask  = "JARVIS-Agent-Spotter-Market"
$CheckTask  = "JARVIS-Check-Market-Lane"
$LaneModel  = "claude-sonnet-5"   # full id, same string the ratified table uses for Sonnet 5

if ($Uninstall) {
    foreach ($t in @($AgentTask, $CheckTask)) {
        if (Get-ScheduledTask -TaskName $t -ErrorAction SilentlyContinue) {
            Unregister-ScheduledTask -TaskName $t -Confirm:$false
            Write-Host "Removed $t"
        } else {
            Write-Host "Not installed: $t"
        }
    }
    exit 0
}

# --- Ratification gate --------------------------------------------------------
$p = Get-Content -Raw -Path $Policy | ConvertFrom-Json
$w = $null
if ($p.workloads) { $w = $p.workloads.PSObject.Properties[$Workload] }
$status = if ($w) { $w.Value.status } else { "absent" }
$ratified = ($p.ratified_by_kenneth -eq $true) -and ($status -eq "ratified" -or $status -eq "applied")

Write-Host "workload $Workload : status=$status ; policy ratified_by_kenneth=$($p.ratified_by_kenneth)"
if (-not $ratified) {
    [Console]::Error.WriteLine("REFUSED: $Workload is not ratified in routing/policy.json. Nothing registered. See os/forge/proposals/2026-10-07-spotter-market-lane-workload.md")
    exit 3
}

foreach ($f in @($Runner, $CheckPs1, (Join-Path $RepoRoot "bin\agents\prompts\spotter-market.md"))) {
    if (-not (Test-Path $f)) {
        [Console]::Error.WriteLine("Missing: $f")
        exit 2
    }
}

if (-not $Apply) {
    Write-Host "Ratified. Dry run: would register $AgentTask (Wed 06:30) and $CheckTask (Thu 07:30). Re-run with -Apply."
    exit 0
}

# Same settings as install-cron.ps1 (WakeToRun is load-bearing; see there).
$settings = New-ScheduledTaskSettingsSet `
    -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries `
    -StartWhenAvailable `
    -WakeToRun `
    -RestartCount 2 `
    -RestartInterval (New-TimeSpan -Minutes 5)
$settings.ExecutionTimeLimit = "PT4H"

$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited

function Register-One($name, $argLine, $trigger, $desc) {
    $action = New-ScheduledTaskAction -Execute "powershell.exe" -Argument $argLine -WorkingDirectory $RepoRoot
    if (Get-ScheduledTask -TaskName $name -ErrorAction SilentlyContinue) {
        Unregister-ScheduledTask -TaskName $name -Confirm:$false
    }
    Register-ScheduledTask -TaskName $name -Action $action -Trigger $trigger -Settings $settings -Principal $principal -Description $desc | Out-Null
    Write-Host "Registered $name"
}

Register-One $AgentTask `
    "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Runner`" -Agent spotter -PromptTemplate `"spotter-market.md`" -Model $LaneModel" `
    (New-ScheduledTaskTrigger -Weekly -DaysOfWeek Wednesday -At "06:30" -RandomDelay (New-TimeSpan -Minutes 15)) `
    "Auctus market-learning lane: spotter decodes one AI-consulting firm's inbound motion into os/auctus/inbound/market. Internal only, sends nothing."

Register-One $CheckTask `
    "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$CheckPs1`"" `
    (New-ScheduledTaskTrigger -Weekly -DaysOfWeek Thursday -At "07:30" -RandomDelay (New-TimeSpan -Minutes 15)) `
    "Class C: market.py check; notes inbox.md if the market corpus is stale > 21 days. No model."
