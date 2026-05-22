# Registers one Windows Scheduled Task per agent in the registry.
# Idempotent — re-running this overwrites prior registrations.
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/agents/install-cron.ps1
#
# Uninstall: bin/agents/uninstall-cron.ps1

$ErrorActionPreference = "Stop"
. "$PSScriptRoot\registry.ps1"

$RepoRoot = $global:JarvisRepoRoot
$Runner   = Join-Path $RepoRoot "bin\agents\_runner.ps1"

if (-not (Test-Path $Runner)) {
    Write-Error "Runner not found: $Runner"
}

foreach ($entry in $global:JarvisAgentRegistry) {
    $TaskName = $entry.TaskName

    # Day → DayOfWeek enum string. Task Scheduler expects array of [DayOfWeek].
    $trigger = if ($entry.Daily) {
        New-ScheduledTaskTrigger -Daily -At $entry.At
    } else {
        New-ScheduledTaskTrigger -Weekly -DaysOfWeek $entry.DaysOfWeek -At $entry.At
    }

    $action = New-ScheduledTaskAction `
        -Execute "powershell.exe" `
        -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Runner`" -Agent $($entry.Agent)" `
        -WorkingDirectory $RepoRoot

    $settings = New-ScheduledTaskSettingsSet `
        -AllowStartIfOnBatteries `
        -DontStopIfGoingOnBatteries `
        -StartWhenAvailable `
        -RestartCount 2 `
        -RestartInterval (New-TimeSpan -Minutes 5)

    # 4-hour cap per run — generous; the runner's own max-turns is the real ceiling.
    $settings.ExecutionTimeLimit = "PT4H"

    $principal = New-ScheduledTaskPrincipal `
        -UserId $env:USERNAME `
        -LogonType Interactive `
        -RunLevel Limited

    if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
        Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
    }

    Register-ScheduledTask `
        -TaskName $TaskName `
        -Action $action `
        -Trigger $trigger `
        -Settings $settings `
        -Principal $principal `
        -Description $entry.Description | Out-Null

    $schedLabel = if ($entry.Daily) { "daily @ $($entry.At)" } else { "$($entry.DaysOfWeek -join '/') @ $($entry.At)" }
    Write-Host "Registered $TaskName  ($schedLabel)" -ForegroundColor Green
}

# ─── Autoresearch overnight task ─────────────────────────────────────────
#
# Single nightly task that walks every agent with a rubric + recent brief
# and pushes scores toward the ceiling. Separate budget from the per-agent
# daytime runs. See bin/agents/_autoresearch.ps1.

$AutoresearchScript = Join-Path $RepoRoot "bin\agents\_autoresearch.ps1"
if (Test-Path $AutoresearchScript) {
    $arCfg = $global:JarvisAutoresearchConfig
    $arTask = $arCfg.TaskName

    $arTrigger = New-ScheduledTaskTrigger -Daily -At $arCfg.At
    $arAction = New-ScheduledTaskAction `
        -Execute "powershell.exe" `
        -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$AutoresearchScript`"" `
        -WorkingDirectory $RepoRoot

    # Wall-clock cap = PerAgentWallMinutes × agent count, padded. Belt-and-suspenders;
    # the loop also self-bounds via the global nightly budget.
    $arSettings = New-ScheduledTaskSettingsSet `
        -AllowStartIfOnBatteries `
        -DontStopIfGoingOnBatteries `
        -StartWhenAvailable `
        -RestartCount 1 `
        -RestartInterval (New-TimeSpan -Minutes 10)
    $arSettings.ExecutionTimeLimit = "PT6H"

    $arPrincipal = New-ScheduledTaskPrincipal `
        -UserId $env:USERNAME `
        -LogonType Interactive `
        -RunLevel Limited

    if (Get-ScheduledTask -TaskName $arTask -ErrorAction SilentlyContinue) {
        Unregister-ScheduledTask -TaskName $arTask -Confirm:$false
    }

    Register-ScheduledTask `
        -TaskName $arTask `
        -Action $arAction `
        -Trigger $arTrigger `
        -Settings $arSettings `
        -Principal $arPrincipal `
        -Description "Autoresearch overnight loop — pushes recent agent briefs toward ceiling score." | Out-Null

    Write-Host "Registered $arTask         (daily @ $($arCfg.At), nightly budget `$$($arCfg.NightlyBudgetUsd))" -ForegroundColor Cyan
} else {
    Write-Host "Skipped autoresearch task — $AutoresearchScript not found." -ForegroundColor DarkGray
}

Write-Host ""
Write-Host "All agent tasks registered. Trigger a manual test with:"
Write-Host "  Start-ScheduledTask -TaskName 'JARVIS-Agent-Mercedes'"
Write-Host "  Start-ScheduledTask -TaskName 'JARVIS-Autoresearch-Overnight'"
Write-Host ""
Write-Host "Invoke runners directly without Task Scheduler:"
Write-Host "  powershell -NoProfile -ExecutionPolicy Bypass -File bin\agents\_runner.ps1 -Agent mercedes"
Write-Host "  powershell -NoProfile -ExecutionPolicy Bypass -File bin\agents\_autoresearch.ps1 -DryRun"
Write-Host ""
Write-Host "Dry-run the autoresearch loop without spending tokens:"
Write-Host "  powershell -NoProfile -ExecutionPolicy Bypass -File bin\agents\_autoresearch.ps1 -DryRun"
