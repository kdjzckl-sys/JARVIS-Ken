# Midas -> Pagani trigger.
#
# Watches JARVIS/wiki/raw/agents/midas/ (where midas writes on its runner lane)
# and runs pagani ONCE per settled burst of new midas briefs, through the
# _runner.ps1 registry lane.
#
# 2026-10-09 rework (ANVIL; decisions/2026-10-09-midas-pagani-claude-lane.md):
#   1. DISPATCH = THE RUNNER LANE, NOT THE BUS. The old bus line went to
#      subagent_client's claude engine, which runs ITS default model
#      (claude-sonnet-4-6, not the ratified claude-sonnet-5 pin), has no per-run
#      dollar cap, gives pagani no Write tool, and files the brief under
#      areas/alt-ego/pagani/<slug>/brief.md. The runner lane runs the registry
#      pin with the per-run, daily and weekly-group caps, the no-brief gate and a
#      ledger line, and files to JARVIS/wiki/raw/agents/pagani/.
#   2. ONE RUN PER BURST. One midas trigger can land up to 4 briefs (_score.ps1
#      re-runs midas up to 3 times below floor 12/20), and autoresearch writes a
#      candidate brief per iteration, then deletes or folds it. Firing per file
#      would run pagani once per candidate. So the watcher waits until midas is
#      idle (no live midas runner lock, no autoresearch .best.bak, no pending
#      retry hint) AND the newest new brief is $QuietMinutes old, then runs
#      pagani once and marks the whole burst seen. pagani reads the newest midas
#      brief itself (pagani-on-midas.md).
#
# IDEMPOTENCY: queue/midas-pagani/.seen.log holds every midas brief filename
# already handled. A brief fires pagani at most once, and a restart never
# re-fires the backlog: briefs older than watcher start are recorded as seen
# without a run. Do NOT add a midas->pagani bus chain on top of this.
#
# Polling loop, NOT FileSystemWatcher: Win PS 5.1's Register-ObjectEvent action
# scriptblock runs in a child runspace that loses helper functions and swallows
# errors. A 5s poll is plenty for agent-pace brief drops.
#
# Run: powershell -NoProfile -ExecutionPolicy Bypass -File bin/agents/midas-pagani-watcher.ps1
# Installed as a logon-trigger task (JARVIS-Watcher-MidasPagani) by
# bin/agents/install-watcher.ps1. The task keeps running the code it started
# with, so restart it after editing this file.
#
# Keep this file pure ASCII: it has no BOM, and Windows PowerShell 5.1 reads a
# BOM-less script as ANSI.

$ErrorActionPreference = "Stop"

# $PSScriptRoot is bin/agents/, so repo root is two levels up.
$RepoRoot     = (Resolve-Path "$PSScriptRoot\..\..").Path.TrimEnd('\')
$WatchDir     = Join-Path $RepoRoot "JARVIS\wiki\raw\agents\midas"
$Runner       = Join-Path $RepoRoot "bin\agents\_runner.ps1"
$LockDir      = Join-Path $RepoRoot "runtime\locks"
$RetryHint    = Join-Path $RepoRoot "runtime\agents\midas\retry-hint.txt"
$StateDir     = Join-Path $RepoRoot "queue\midas-pagani"
$SeenFile     = Join-Path $StateDir ".seen.log"
$LogFile      = Join-Path $StateDir ".watcher.log"
$PollSeconds  = 5
$QuietMinutes = 10

$WatcherStart = Get-Date

if (-not (Test-Path $WatchDir)) { throw "Watch dir missing: $WatchDir" }
if (-not (Test-Path $Runner))   { throw "Runner missing: $Runner" }
if (-not (Test-Path $StateDir)) { New-Item -ItemType Directory -Path $StateDir -Force | Out-Null }

function Write-Log {
    param([string]$msg)
    $ts = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $line = "[$ts] $msg"
    Write-Host $line
    Add-Content -Path $LogFile -Value $line -Encoding utf8
}

function Get-SeenSet {
    # One filename per line; the single source of truth for "already handled".
    $set = New-Object System.Collections.Generic.HashSet[string]
    if (Test-Path $SeenFile) {
        foreach ($ln in (Get-Content $SeenFile -ErrorAction SilentlyContinue)) {
            $t = $ln.Trim()
            if ($t.Length -gt 0) { [void]$set.Add($t) }
        }
    }
    # `,$set` is required. A bare `return $set` hands the HashSet to the pipeline,
    # which ENUMERATES it: 0 entries -> $null (.Contains() throws every poll),
    # 1 entry -> a [string] (.Contains() silently becomes SUBSTRING matching).
    return ,$set
}

function Mark-Seen {
    param([string]$leaf)
    $enc = New-Object System.Text.UTF8Encoding($false)
    $existing = ""
    if (Test-Path $SeenFile) { $existing = [System.IO.File]::ReadAllText($SeenFile, $enc) }
    if ($existing.Length -gt 0 -and -not $existing.EndsWith("`n")) { $existing += "`r`n" }
    [System.IO.File]::WriteAllText($SeenFile, $existing + $leaf + "`r`n", $enc)
}

function Get-RelativePath {
    param([string]$fullPath)
    $rel = $fullPath.Substring($RepoRoot.Length).TrimStart('\', '/')
    return $rel.Replace('\', '/')
}

function Get-MidasBusyReason {
    # A live midas runner. Same self-healing rule as _runner.ps1: a lock whose
    # PID is gone, or one older than the 4h task cap, is debris, not "busy".
    foreach ($lk in (Get-ChildItem $LockDir -Filter "midas-*.lock" -File -ErrorAction SilentlyContinue)) {
        if ($lk.BaseName -notmatch '-(\d+)$') { continue }
        if ($lk.LastWriteTime -le (Get-Date).AddHours(-4)) { continue }
        if (Get-Process -Id ([int]$Matches[1]) -ErrorAction SilentlyContinue) {
            return "midas runner in flight ($($lk.Name))"
        }
    }
    # _autoresearch.ps1 holds <brief>.md.best.bak for its whole per-agent loop,
    # and writes, then deletes or folds, a candidate brief per iteration.
    if (Get-ChildItem $WatchDir -Filter "*.best.bak" -File -ErrorAction SilentlyContinue | Select-Object -First 1) {
        return "autoresearch is sharpening a midas brief"
    }
    # _score.ps1 writes the hint, then re-runs midas; the runner consumes it.
    if (Test-Path $RetryHint) { return "a _score.ps1 retry of midas is pending" }
    return $null
}

function Start-PaganiLane {
    # Detached, so polling continues while pagani runs. The runner owns the rest:
    # per-agent mutex, fleet concurrency gate, daily + weekly caps, ledger line.
    # Never -IgnoreBudget / -IgnoreWeeklyCap from here.
    $argLine = "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$Runner`" -Agent pagani"
    $proc = Start-Process -FilePath "powershell.exe" -ArgumentList $argLine -WindowStyle Hidden -PassThru
    return $proc.Id
}

# --- main ---
Write-Log "midas-pagani watcher starting on $WatchDir"
Write-Log "dispatch: $Runner -Agent pagani (registry lane, not the bus)"
Write-Log "seen index: $SeenFile"
Write-Log "polling every ${PollSeconds}s; quiet window ${QuietMinutes}m; only briefs modified at/after $WatcherStart fire"

$lastWait = ""
while ($true) {
    try {
        $seen = Get-SeenSet
        $fresh = @()
        foreach ($f in (Get-ChildItem $WatchDir -Filter "*.md" -File -ErrorAction Stop)) {
            if ($f.Name.StartsWith(".")) { continue }
            if ($seen.Contains($f.Name)) { continue }
            # A restart must not re-fire the historical backlog.
            if ($f.LastWriteTime -lt $WatcherStart) {
                Mark-Seen $f.Name
                Write-Log "pre-existing brief recorded as seen (no run): $($f.Name)"
                continue
            }
            $fresh += $f
        }

        if ($fresh.Count -eq 0) {
            $lastWait = ""
        } else {
            $newest = $fresh | Sort-Object LastWriteTime -Descending | Select-Object -First 1
            $busy   = Get-MidasBusyReason
            $ageMin = ((Get-Date) - $newest.LastWriteTime).TotalMinutes
            $wait = if ($busy) { "waiting: $busy" }
                    elseif ($ageMin -lt $QuietMinutes) { "waiting: newest new brief is under the ${QuietMinutes}m quiet window" }
                    else { "" }
            if ($wait) {
                # Log a wait reason once per change, not every 5s.
                $waitKey = "$($newest.Name)|$wait"
                if ($waitKey -ne $lastWait) {
                    Write-Log "$($fresh.Count) new midas brief(s), newest $($newest.Name); $wait"
                    $lastWait = $waitKey
                }
            } else {
                $rel = Get-RelativePath $newest.FullName
                # Mark the burst seen BEFORE launching, so a failing launch can
                # never turn into one launch per poll.
                foreach ($f in $fresh) { Mark-Seen $f.Name }
                try {
                    $runnerPid = Start-PaganiLane
                    Write-Log "  pagani runner launched pid=$runnerPid for $rel ($($fresh.Count) brief(s) in burst; newest wins)"
                } catch {
                    Write-Log "  pagani launch FAILED for $rel : $($_.Exception.Message)"
                }
                $lastWait = ""
            }
        }
    } catch {
        Write-Log "scan error: $($_.Exception.Message)"
    }
    Start-Sleep -Seconds $PollSeconds
}
