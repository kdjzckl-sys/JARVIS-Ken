# Midas -> Pagani brief watcher.
#
# Watches JARVIS/wiki/raw/agents/midas/ for a FRESH Midas content brief landing.
# When a new *.md brief appears, dispatch `pagani` exactly once to produce the
# design/visual assets for that FINISHED shot-list via the Canva path.
#
# WHY THIS EXISTS (the registry.ps1 line-13 TODO):
#   Pagani is intentionally absent from the cron registry — it's event-triggered
#   by a Midas brief landing, not by a clock. The ferrari->midas+pagani bus chain
#   fans pagani off ferrari's CONCEPT; this watcher additionally fires pagani off
#   Midas's FINISHED brief (the higher-value run — assets for a completed
#   shot-list, not a raw concept). Both fires are intentional.
#
# IDEMPOTENCY (critical):
#   The bus chain map has NO dedup on chain dispatches. So this watcher keeps its
#   OWN .seen index (queue/midas-pagani/.seen.log) of midas-brief filenames it has
#   already dispatched, scoped to brief filenames, so a single brief fires pagani
#   EXACTLY ONCE no matter how many poll passes see it. Do NOT also add a
#   midas->pagani bus chain — that would create a THIRD pagani fire per the bus
#   map's double-fire warning.
#
# HARD-RULE NOTE: pagani via Canva is fine to headless — no LinkedIn, no send.
#
# Polling loop (NOT FileSystemWatcher): Win PS 5.1's Register-ObjectEvent action
# scriptblock runs in a child runspace that loses access to helper functions
# defined here and silently swallows errors. A ~5s poll is plenty for agent-pace
# brief drops and is much harder to break. (Same reason as clipping-watcher.ps1
# line 382.)
#
# Run: powershell -NoProfile -ExecutionPolicy Bypass -File bin/agents/midas-pagani-watcher.ps1
# Install as logon-trigger Scheduled Task: bin/agents/install-watcher.ps1

$ErrorActionPreference = "Stop"

# $PSScriptRoot is bin/agents/, so repo root is two levels up.
$RepoRoot   = (Resolve-Path "$PSScriptRoot\..\..").Path.TrimEnd('\')
$WatchDir   = Join-Path $RepoRoot "JARVIS\wiki\raw\agents\midas"
$BusFile    = Join-Path $RepoRoot "runtime\agent-bus.jsonl"
$StateDir   = Join-Path $RepoRoot "queue\midas-pagani"
$SeenFile   = Join-Path $StateDir ".seen.log"
$LogFile    = Join-Path $StateDir ".watcher.log"
$PollSeconds = 5

# Only brief files modified AT OR AFTER watcher start fire pagani. Pre-existing
# briefs in the dir are treated as already-handled (the .seen index also covers
# them on first pass) — we don't want a watcher restart to re-fire the entire
# backlog of historical Midas briefs.
$WatcherStart = Get-Date

if (-not (Test-Path $WatchDir)) { throw "Watch dir missing: $WatchDir" }
if (-not (Test-Path $StateDir)) { New-Item -ItemType Directory -Path $StateDir -Force | Out-Null }

function Write-Log {
    param([string]$msg)
    $ts = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $line = "[$ts] $msg"
    Write-Host $line
    Add-Content -Path $LogFile -Value $line -Encoding utf8
}

function Wait-ForStableFile {
    param([string]$path, [int]$timeoutMs = 15000)
    $sw = [Diagnostics.Stopwatch]::StartNew()
    $lastLen = -1
    while ($sw.ElapsedMilliseconds -lt $timeoutMs) {
        Start-Sleep -Milliseconds 500
        try {
            $len = (Get-Item $path -ErrorAction Stop).Length
            if ($len -eq $lastLen -and $len -gt 0) { return $true }
            $lastLen = $len
        } catch {
            # file may have been locked or moved mid-read; keep waiting
        }
    }
    return $false
}

function Get-SeenSet {
    # The .seen index is the single source of truth for "this brief already fired
    # pagani". One filename per line. Scoped to midas-brief leaf filenames so a
    # given brief never re-fires.
    $set = New-Object System.Collections.Generic.HashSet[string]
    if (Test-Path $SeenFile) {
        foreach ($ln in (Get-Content $SeenFile -ErrorAction SilentlyContinue)) {
            $t = $ln.Trim()
            if ($t.Length -gt 0) { [void]$set.Add($t) }
        }
    }
    # `,$set` is required. A bare `return $set` hands the HashSet to the pipeline,
    # which ENUMERATES it, and the caller gets the elements rather than the set:
    #   0 entries -> $null      -> $seen.Contains() throws "method on a null-valued
    #                              expression" every poll (this watcher never once
    #                              worked; it errored every 5s from first start)
    #   1 entry   -> a [string] -> .Contains() silently becomes SUBSTRING matching,
    #                              so any brief whose name contains the seen one is
    #                              wrongly treated as already dispatched
    #   2+ entries-> [object[]] -> works by accident
    # The comma wraps it in a one-element array so the set survives intact.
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

function Dispatch-Pagani {
    # Append ONE agent.dispatch line to runtime/agent-bus.jsonl, matching the
    # exact JSON shape append_dispatch() in agent_bus.py writes:
    #   id, ts, from, type='agent.dispatch', to='pagani', task, priority,
    #   [engine], [context_brief]
    # context_brief is the repo-relative path of the new Midas brief so pagani
    # (claude engine has the Read tool) reads the finished shot-list itself.
    param([string]$contextBriefRel)
    $ts = Get-Date -Format "yyyy-MM-ddTHH:mm:ss"
    $obj = [ordered]@{
        id            = "$ts-watcher-pagani"
        ts            = $ts
        from          = "midas-watcher"
        type          = "agent.dispatch"
        to            = "pagani"
        task          = "Assist: produce design/visual assets for the FINISHED Midas shot-list at the attached brief via the Canva path. Faceless, dark, premium. Write your brief."
        priority      = "normal"
        engine        = "claude"
        context_brief = $contextBriefRel
    }
    # Compress-Object to single-line JSON; UTF-8 no-BOM append so the Python
    # watcher (utf-8-sig reader) parses every line cleanly.
    $json = ($obj | ConvertTo-Json -Compress -Depth 5)
    $enc = New-Object System.Text.UTF8Encoding($false)
    $existing = ""
    if (Test-Path $BusFile) { $existing = [System.IO.File]::ReadAllText($BusFile, $enc) }
    if ($existing.Length -gt 0 -and -not $existing.EndsWith("`n")) { $existing += "`n" }
    [System.IO.File]::WriteAllText($BusFile, $existing + $json + "`n", $enc)
}

function Get-RelativePath {
    param([string]$fullPath)
    $rel = $fullPath.Substring($RepoRoot.Length).TrimStart('\', '/')
    return $rel.Replace('\', '/')
}

# --- main ---
Write-Log "midas-pagani watcher starting on $WatchDir"
Write-Log "bus file: $BusFile"
Write-Log "seen index: $SeenFile"
Write-Log "polling every ${PollSeconds}s; only briefs modified at/after $WatcherStart fire"

while ($true) {
    try {
        $seen = Get-SeenSet
        Get-ChildItem $WatchDir -Filter "*.md" -File -ErrorAction Stop | ForEach-Object {
            $leaf = $_.Name
            if ($leaf.StartsWith(".")) { return }
            # Already dispatched once -> skip (idempotency).
            if ($seen.Contains($leaf)) { return }
            # Only fire on briefs that landed since the watcher started — a
            # restart must not re-fire the entire historical backlog. Pre-existing
            # briefs get recorded as seen below without dispatching.
            if ($_.LastWriteTime -lt $WatcherStart) {
                Mark-Seen $leaf
                Write-Log "pre-existing brief recorded as seen (no dispatch): $leaf"
                return
            }
            Write-Log "new Midas brief: $leaf"
            if (-not (Wait-ForStableFile $_.FullName)) {
                Write-Log "  give up - brief never stabilized: $leaf"
                return
            }
            $rel = Get-RelativePath $_.FullName
            try {
                Dispatch-Pagani $rel
                Mark-Seen $leaf
                Write-Log "  dispatched pagani (context_brief=$rel)"
            } catch {
                Write-Log "  dispatch failed for $leaf : $($_.Exception.Message)"
            }
        }
    } catch {
        Write-Log "scan error: $($_.Exception.Message)"
    }
    Start-Sleep -Seconds $PollSeconds
}
