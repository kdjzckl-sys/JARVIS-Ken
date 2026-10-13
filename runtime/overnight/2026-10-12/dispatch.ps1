<#
Overnight dispatcher for the 2026-10-12 run. Class C: deterministic, no model call.

Each tick (Task Scheduler "Overnight-Dispatch-20261012" every 5 min, plus manual runs from a session):
  - reconciles every running worker against its process and the first line of its progress file,
  - resumes a worker that exited or stalled without finishing (claude -p --resume <session>, so the whole
    conversation comes back), with backoff when runs die fast or hit a usage/rate limit,
  - wakes a worker whose STATUS: WAITING-UNTIL time has arrived,
  - launches queued workers in priority order inside concurrency, memory and disk guards,
  - rewrites STATUS.md (the board) and appends events to dispatch.log.
A worker is finished only when its progress file's first line says STATUS: DONE or STATUS: BLOCKED.

  powershell -NoProfile -ExecutionPolicy Bypass -File dispatch.ps1 [-DryRun]
#>
param([switch]$DryRun)

$ErrorActionPreference = 'Stop'
$Root      = 'C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12'
$Repo      = 'C:\Users\lionelke\Downloads\JARVIS'
$Claude    = 'C:\Users\lionelke\.local\bin\claude.exe'
$Projects  = 'C:\Users\lionelke\.claude\projects\C--Users-lionelke-Downloads-JARVIS'
$QueuePath = Join-Path $Root 'queue.json'
$LogPath   = Join-Path $Root 'dispatch.log'
$LockPath  = Join-Path $Root 'locks\dispatch.lock'
$Cfg       = Join-Path $Root 'cfg'
$Utf8      = New-Object System.Text.UTF8Encoding $false

function Write-Log([string]$Message) {
    $line = (Get-Date -Format 'yyyy-MM-ddTHH:mm:ss') + ' ' + $Message
    [IO.File]::AppendAllText($LogPath, $line + [Environment]::NewLine, $Utf8)
    if ($DryRun) { Write-Host $line }
}

foreach ($d in @('locks', 'logs', 'progress')) { New-Item -ItemType Directory -Force -Path (Join-Path $Root $d) | Out-Null }

# Single instance: Task Scheduler and a supervising session may both run this.
if (Test-Path -LiteralPath $LockPath) {
    $age = ((Get-Date) - (Get-Item -LiteralPath $LockPath).LastWriteTime).TotalMinutes
    if ($age -lt 4) { exit 0 }
    Remove-Item -LiteralPath $LockPath -Force -ErrorAction SilentlyContinue
}
try { New-Item -ItemType File -Path $LockPath -ErrorAction Stop | Out-Null } catch { exit 0 }

# Workers must start as top-level sessions, not as children of whichever session ran this.
foreach ($v in @('CLAUDE_CODE_CHILD_SESSION', 'CLAUDECODE', 'CLAUDE_CODE_SESSION_ID', 'CLAUDE_PID',
                 'CLAUDE_CODE_MESSAGING_SOCKET', 'CLAUDE_CODE_MESSAGING_TOKEN', 'CLAUDE_CODE_SESSION_ATTENDED',
                 'CLAUDE_CODE_ENTRYPOINT', 'CLAUDE_EFFORT')) {
    Remove-Item -Path ('Env:' + $v) -ErrorAction SilentlyContinue
}
# Unattended runs: keep retrying dropped API connections instead of ending the turn.
$env:CLAUDE_CODE_RETRY_WATCHDOG = '1'

function Get-ProgressPath([string]$Slug) { return (Join-Path $Root ('progress\' + $Slug + '.md')) }

function Get-ProgressHead([string]$Slug) {
    $p = Get-ProgressPath $Slug
    if (-not (Test-Path -LiteralPath $p)) { return '' }
    $first = Get-Content -LiteralPath $p -TotalCount 1 -Encoding UTF8 -ErrorAction SilentlyContinue
    if ($null -eq $first) { return '' }
    return ([string]$first).Trim().TrimStart([char]0xFEFF)
}

function Get-ProgressNext([string]$Slug) {
    $p = Get-ProgressPath $Slug
    if (-not (Test-Path -LiteralPath $p)) { return '' }
    $lines = @(Get-Content -LiteralPath $p -Encoding UTF8 -ErrorAction SilentlyContinue)
    for ($i = 0; $i -lt $lines.Count; $i++) {
        if ($lines[$i] -match '^##\s*Next') {
            for ($j = $i + 1; $j -lt $lines.Count; $j++) {
                if ($lines[$j] -match '^##') { return '' }
                if ($lines[$j].Trim()) { return $lines[$j].Trim() }
            }
        }
    }
    return ''
}

function Test-Alive($W) {
    if (-not $W.pid -or [int]$W.pid -le 0) { return $false }
    $p = Get-Process -Id ([int]$W.pid) -ErrorAction SilentlyContinue
    if (-not $p) { return $false }
    if ($p.ProcessName -ne 'claude') { return $false }
    if ($W.pid_start) {
        try {
            if ([math]::Abs(($p.StartTime - [datetime]::Parse($W.pid_start)).TotalSeconds) -gt 5) { return $false }
        } catch { }
    }
    return $true
}

function Get-LastActivity($W) {
    $files = @()
    if ($W.log) { $files += [string]$W.log }
    if ($W.session_id) {
        $files += (Join-Path $Projects ($W.session_id + '.jsonl'))
        $sub = Join-Path $Projects ($W.session_id + '\subagents')
        if (Test-Path -LiteralPath $sub) {
            $files += @(Get-ChildItem -LiteralPath $sub -Filter '*.jsonl' -ErrorAction SilentlyContinue | ForEach-Object { $_.FullName })
        }
    }
    $files += (Get-ProgressPath $W.slug)
    $latest = $null
    foreach ($f in $files) {
        if ($f -and (Test-Path -LiteralPath $f)) {
            $t = (Get-Item -LiteralPath $f).LastWriteTime
            if ($null -eq $latest -or $t -gt $latest) { $latest = $t }
        }
    }
    return $latest
}

function Get-FileTail([string]$Path, [int]$Bytes) {
    if (-not $Path -or -not (Test-Path -LiteralPath $Path)) { return '' }
    try {
        $fs = [IO.File]::Open($Path, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::ReadWrite)
        try {
            $n = [int][Math]::Min([int64]$Bytes, $fs.Length)
            if ($n -le 0) { return '' }
            [void]$fs.Seek(-$n, [IO.SeekOrigin]::End)
            $buf = New-Object byte[] $n
            [void]$fs.Read($buf, 0, $n)
            return [Text.Encoding]::UTF8.GetString($buf)
        } finally { $fs.Close() }
    } catch { return '' }
}

function Test-Throttled($W) {
    if (-not $W.log) { return $false }
    $t = (Get-FileTail ([string]$W.log) 8000) + (Get-FileTail (([string]$W.log) -replace '\.jsonl$', '.err') 4000)
    return ($t -match 'usage limit|rate_limit_error|rate limit reached|overloaded_error|Credit balance is too low')
}

function Stop-Tree([int]$ProcId) {
    try { & taskkill.exe /T /F /PID $ProcId 2>&1 | Out-Null } catch { }
}

function Set-Resume($W, [datetime]$Now, [string]$Why) {
    $prog = Get-ProgressPath $W.slug
    $productive = $false
    if ($W.started_at -and (Test-Path -LiteralPath $prog)) {
        try { if ((Get-Item -LiteralPath $prog).LastWriteTime -gt [datetime]::Parse($W.started_at)) { $productive = $true } } catch { }
    }
    if ($productive) { $W.fails = 0 } else { $W.fails = [int]$W.fails + 1 }
    $ranMin = 0
    if ($W.started_at) { try { $ranMin = ($Now - [datetime]::Parse($W.started_at)).TotalMinutes } catch { } }
    if ([int]$W.fails -ge [int]$W.max_attempts) {
        $W.status = 'failed'
        Write-Log ('FAILED ' + $W.slug + ' after ' + $W.fails + ' runs in a row with no progress (' + $Why + ')')
        return
    }
    $delay = 0
    if (Test-Throttled $W) { $delay = 30 }
    elseif ((-not $productive) -and $ranMin -lt 8) { $delay = 10 * [int]$W.fails }
    $W.status = 'resume'
    if ($delay -gt 0) { $W.not_before = $Now.AddMinutes($delay).ToString('s') } else { $W.not_before = '' }
    Write-Log ('RESUME-QUEUED ' + $W.slug + ' (' + $Why + ', ran ' + [int]$ranMin + ' min, progress=' + $productive + ', backoff ' + $delay + ' min)')
}

function Start-Worker($W, [string]$Mode) {
    $run   = [int]$W.attempts + 1
    $brief = Join-Path $Root ('briefs\' + $W.slug + '.md')
    $prog  = Get-ProgressPath $W.slug
    $rules = Join-Path $Root 'RULES.md'
    if (-not $W.session_id) { $W.session_id = [guid]::NewGuid().ToString(); $Mode = 'new' }
    $transcript = Join-Path $Projects ($W.session_id + '.jsonl')
    if ($Mode -ne 'new' -and -not (Test-Path -LiteralPath $transcript)) { $Mode = 'new' }
    if ($Mode -eq 'new') {
        $prompt = 'You are the overnight worker ' + $W.slug + '. Read ' + $rules + ', then your brief ' + $brief +
                  ', and do the work. Your progress file is ' + $prog + '. Create it first.'
        $a = '-p --session-id ' + $W.session_id
    } elseif ($Mode -eq 'window') {
        $prompt = 'The time your progress file was waiting for has come (now ' + (Get-Date -Format 'yyyy-MM-ddTHH:mm') +
                  '). Re-read your progress file ' + $prog + ' and your brief ' + $brief +
                  ', then carry out the step you were waiting for. End with the STATUS line set.'
        $a = '-p --resume ' + $W.session_id
    } else {
        $prompt = 'Your previous run stopped before it finished (this is run ' + $run + '). Re-read your progress file ' + $prog +
                  ' and your brief ' + $brief + ', check what is already on disk, and continue from the Next section.' +
                  ' Do not redo finished steps. End with the STATUS line set.'
        $a = '-p --resume ' + $W.session_id
    }
    if ($W.agent) { $a += ' --agent ' + $W.agent }
    if ($W.model) { $a += ' --model ' + $W.model } else { $a += ' --fallback-model sonnet' }
    if ($W.effort) { $a += ' --effort ' + $W.effort }
    switch ([string]$W.mcp) {
        'none'       { $a += ' --strict-mcp-config --mcp-config ' + (Join-Path $Cfg 'mcp-none.json') }
        'playwright' { $a += ' --strict-mcp-config --mcp-config ' + (Join-Path $Cfg 'mcp-playwright.json') }
        'web'        { $a += ' --strict-mcp-config --mcp-config ' + (Join-Path $Cfg 'mcp-web.json') }
        default      { $a += ' --settings ' + (Join-Path $Cfg 'settings-lean.json') }
    }
    if ($W.chrome) { $a += ' --chrome' } else { $a += ' --no-chrome' }
    $a += ' --permission-mode auto --output-format stream-json --verbose "' + ($prompt -replace '"', "'") + '"'
    $log = Join-Path $Root ('logs\' + $W.slug + '.' + $run + '.jsonl')
    $err = Join-Path $Root ('logs\' + $W.slug + '.' + $run + '.err')
    if ($DryRun) { Write-Log ('DRYRUN start ' + $W.slug + ' [' + $Mode + '] claude ' + $a); return $false }
    $empty = Join-Path $Cfg 'empty-stdin.txt'
    if (-not (Test-Path -LiteralPath $empty)) { [IO.File]::WriteAllText($empty, '', $Utf8) }
    $p = Start-Process -FilePath $Claude -ArgumentList $a -WorkingDirectory $Repo -RedirectStandardInput $empty `
         -RedirectStandardOutput $log -RedirectStandardError $err -WindowStyle Hidden -PassThru
    $W.attempts   = $run
    $W.pid        = $p.Id
    try { $W.pid_start = $p.StartTime.ToString('o') } catch { $W.pid_start = (Get-Date).ToString('o') }
    $W.started_at = (Get-Date).ToString('s')
    $W.log        = $log
    $W.status     = 'running'
    $W.not_before = ''
    Write-Log ('START ' + $W.slug + ' [' + $Mode + '] run ' + $run + ' pid ' + $p.Id + ' session ' + $W.session_id)
    return $true
}

try {
    $q = Get-Content -LiteralPath $QueuePath -Raw -Encoding UTF8 | ConvertFrom-Json
    foreach ($w in $q.workers) {
        if (-not ($w.PSObject.Properties.Name -contains 'fails')) { $w | Add-Member -NotePropertyName 'fails' -NotePropertyValue 0 }
    }
    $now        = Get-Date
    $os         = Get-CimInstance Win32_OperatingSystem
    $commitFree = [int]($os.FreeVirtualMemory / 1KB)
    $diskFree   = [int]((Get-PSDrive C).Free / 1MB)

    # 1. Reconcile running workers.
    foreach ($w in $q.workers) {
        if ($w.status -ne 'running') { continue }
        $head    = Get-ProgressHead $w.slug
        $alive   = Test-Alive $w
        $last    = Get-LastActivity $w
        $idleMin = 999
        if ($last) { $idleMin = ($now - $last).TotalMinutes }
        if ($head -match '^STATUS:\s*DONE') {
            $w.status = 'done'
            Write-Log ('DONE ' + $w.slug)
            if ($alive -and $idleMin -gt 10) { Stop-Tree ([int]$w.pid); Write-Log ('REAP lingering process of ' + $w.slug) }
        } elseif ($head -match '^STATUS:\s*BLOCKED') {
            $w.status = 'blocked'
            $w.note   = $head
            Write-Log ('BLOCKED ' + $w.slug + ' :: ' + $head)
            if ($alive -and $idleMin -gt 10) { Stop-Tree ([int]$w.pid) }
        } elseif ($head -match '^STATUS:\s*WAITING-UNTIL\s+(\S+)') {
            $until = $Matches[1]
            if (-not $alive) {
                $w.status = 'waiting'; $w.not_before = $until
                Write-Log ('WAITING ' + $w.slug + ' until ' + $until)
            } elseif ($idleMin -gt 10) {
                Stop-Tree ([int]$w.pid)
                $w.status = 'waiting'; $w.not_before = $until
                Write-Log ('WAITING ' + $w.slug + ' until ' + $until + ' (reaped its idle process)')
            }
        } elseif (-not $alive) {
            Set-Resume $w $now 'exited without finishing'
        } elseif ($idleMin -gt [double]$q.stall_minutes) {
            Stop-Tree ([int]$w.pid)
            Set-Resume $w $now ('stalled, no activity for ' + [int]$idleMin + ' min')
        }
    }

    # 2. Wake waiting workers whose time has come.
    foreach ($w in $q.workers) {
        if ($w.status -eq 'waiting' -and $w.not_before) {
            try { if ($now -ge [datetime]::Parse($w.not_before)) { $w.status = 'window'; Write-Log ('WINDOW open for ' + $w.slug) } } catch { }
        }
    }

    # 3. Launch inside the guards.
    $running = @($q.workers | Where-Object { $_.status -eq 'running' }).Count
    $hold = ''
    if ($now -gt [datetime]::Parse($q.window_end)) { $hold = 'past window_end ' + $q.window_end }
    elseif ($commitFree -lt [int]$q.min_commit_free_mb) { $hold = 'memory guard: ' + $commitFree + ' MB commit free' }
    elseif ($diskFree -lt [int]$q.min_disk_free_mb) { $hold = 'disk guard: ' + $diskFree + ' MB free' }
    $state = @{}
    foreach ($w in $q.workers) { $state[$w.slug] = [string]$w.status }
    $cands = @($q.workers | Where-Object { @('queued', 'resume', 'window') -contains $_.status } | Sort-Object { [int]$_.priority })
    $launched = 0
    if ($hold -and $cands.Count -gt 0) { Write-Log ('HOLD ' + $cands.Count + ' waiting launch(es): ' + $hold) }
    foreach ($w in $cands) {
        if ($hold) { break }
        if ($running -ge [int]$q.max_running) { break }
        if ($launched -ge [int]$q.max_launch_per_tick) { break }
        if ($w.after) {
            $ready = $true
            foreach ($dep in ([string]$w.after -split ',')) {
                $dep = $dep.Trim()
                if ($dep -and (@('done', 'blocked', 'failed') -notcontains $state[$dep])) { $ready = $false }
            }
            if (-not $ready) { continue }
        }
        if ($w.status -ne 'window' -and $w.not_before) {
            try { if ($now -lt [datetime]::Parse($w.not_before)) { continue } } catch { }
        }
        $mode = 'resume'
        if ($w.status -eq 'queued') { $mode = 'new' } elseif ($w.status -eq 'window') { $mode = 'window' }
        if (Start-Worker $w $mode) { $running++; $launched++ }
    }

    # 4. Persist and write the board.
    if (-not $DryRun) { [IO.File]::WriteAllText($QueuePath, ($q | ConvertTo-Json -Depth 6), $Utf8) }
    $sb = New-Object System.Text.StringBuilder
    [void]$sb.AppendLine('# Overnight run status (rewritten every dispatcher tick)')
    [void]$sb.AppendLine('')
    [void]$sb.AppendLine('Updated ' + (Get-Date -Format 'yyyy-MM-dd HH:mm') + ' | running ' + $running + '/' + $q.max_running +
                         ' | commit free ' + $commitFree + ' MB | disk free ' + $diskFree + ' MB' + $(if ($hold) { ' | HOLD: ' + $hold } else { '' }))
    [void]$sb.AppendLine('')
    [void]$sb.AppendLine('| worker | status | runs | started | progress | next |')
    [void]$sb.AppendLine('|---|---|---|---|---|---|')
    foreach ($w in @($q.workers | Sort-Object { [int]$_.priority })) {
        $head = (Get-ProgressHead $w.slug) -replace '\|', '/'
        $next = (Get-ProgressNext $w.slug) -replace '\|', '/'
        if ($next.Length -gt 100) { $next = $next.Substring(0, 100) + '...' }
        $st = [string]$w.status
        if ($w.not_before -and @('resume', 'waiting') -contains $st) { $st += ' (after ' + $w.not_before + ')' }
        [void]$sb.AppendLine('| ' + $w.slug + ' | ' + $st + ' | ' + $w.attempts + ' | ' + $w.started_at + ' | ' + $head + ' | ' + $next + ' |')
    }
    if (-not $DryRun) { [IO.File]::WriteAllText((Join-Path $Root 'STATUS.md'), $sb.ToString(), $Utf8) } else { Write-Host $sb.ToString() }

    # 5. Morning notes, collated every tick from each worker's own progress file (status line, Notes for Kenneth, Files),
    #    so the morning summary completes itself even if no supervising session is awake.
    $nb = New-Object System.Text.StringBuilder
    [void]$nb.AppendLine('# Overnight workers: notes for Kenneth (auto-collated every dispatcher tick)')
    [void]$nb.AppendLine('')
    [void]$nb.AppendLine('Updated ' + (Get-Date -Format 'yyyy-MM-dd HH:mm') + '. Read MORNING.md first; this file is the raw per-worker detail.')
    foreach ($w in @($q.workers | Sort-Object { [int]$_.priority })) {
        $pp = Get-ProgressPath $w.slug
        [void]$nb.AppendLine('')
        [void]$nb.AppendLine('## ' + $w.slug + ' (' + $w.status + ')')
        if (-not (Test-Path -LiteralPath $pp)) { [void]$nb.AppendLine('(no progress file yet)'); continue }
        $plines = @(Get-Content -LiteralPath $pp -Encoding UTF8 -ErrorAction SilentlyContinue)
        if ($plines.Count -gt 0) { [void]$nb.AppendLine($plines[0]) }
        $take = $false
        foreach ($ln in $plines) {
            if ($ln -match '^##\s*(Notes for Kenneth|Files)') { $take = $true; [void]$nb.AppendLine(''); [void]$nb.AppendLine('#' + $ln); continue }
            if ($ln -match '^##\s') { $take = $false; continue }
            if ($take) { [void]$nb.AppendLine($ln) }
        }
    }
    if (-not $DryRun) { [IO.File]::WriteAllText((Join-Path $Root 'MORNING-auto.md'), $nb.ToString(), $Utf8) }
} catch {
    Write-Log ('ERROR ' + $_.Exception.Message + ' (line ' + $_.InvocationInfo.ScriptLineNumber + ')')
} finally {
    Remove-Item -LiteralPath $LockPath -Force -ErrorAction SilentlyContinue
}
