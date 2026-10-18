<#
.SYNOPSIS
  Stop-hook auto-commit. Stages the working tree and commits it with a
  deterministic, diff-derived message so agent edits land in git without
  Kenneth touching the VSCode source-control panel.

.NOTES
  - Fires on the Claude Code `Stop` event (end of every turn in this repo).
  - Commits locally only. Never pushes (push stays a manual / explicit step).
  - Bails silently on a clean tree or mid-operation state (merge/rebase/cherry-pick).
  - `-DryRun` prints the message it would commit and changes nothing.
  - Always exits 0 so a hiccup here never blocks the turn.
  - DETACHED since 2026-10-17. The Stop hook only LAUNCHES a worker (`-Worker`) through
    WMI, which puts it outside the harness's process tree, and then returns. The harness's
    30s hook timeout used to kill `git add`/`git commit` mid-write on a big tree and leave
    a zero-byte .git/index.lock behind. Every later turn then failed on that lock, so the
    backlog only grew (memory project_autocommit_stop_hook, 5th recurrence). One worker at
    a time (named mutex). A failed add/commit now writes ONE P1 line per day to inbox.md
    and to runtime/auto-commit.log instead of failing silently.
#>
param([switch]$DryRun, [switch]$Worker)

$ErrorActionPreference = 'Stop'
$mutex = $null

try {
    # Run from the repo root (script lives in .claude/hooks/).
    $repo = Resolve-Path (Join-Path $PSScriptRoot '..\..')
    Set-Location $repo

    # Hook mode: launch the detached worker and return. A WMI-created process is not a child
    # of the hook, so the harness timeout cannot reach the git calls.
    if (-not $DryRun -and -not $Worker) {
        $cmd = 'powershell.exe -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "' + $PSCommandPath + '" -Worker'
        try {
            $null = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = $cmd; CurrentDirectory = [string]$repo }
        } catch {
            # WMI unavailable: fall back to a normal detached start (still faster than committing inline).
            Start-Process -FilePath 'powershell.exe' -ArgumentList @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-WindowStyle', 'Hidden', '-File', $PSCommandPath, '-Worker') -WorkingDirectory $repo -WindowStyle Hidden
        }
        exit 0
    }

    # Worker mode: one at a time. Wait up to 2 min for a running worker so this turn's
    # changes are not skipped; give up quietly after that (the next turn picks them up).
    if ($Worker) {
        $mutex = New-Object System.Threading.Mutex($false, 'Local\JARVIS-AutoCommit')
        try { if (-not $mutex.WaitOne(120000)) { $mutex = $null; exit 0 } }
        catch [System.Threading.AbandonedMutexException] { }   # previous worker died; we own it now
    }
    $acLog = Join-Path $repo 'runtime\auto-commit.log'
    function Write-AcLog([string]$msg) { try { Add-Content -Path $acLog -Value ("{0} {1}" -f (Get-Date -Format s), $msg) -Encoding ascii } catch { } }
    function Write-AcInbox([string]$what, [string]$detail) {
        try {
            $inbox = Join-Path $repo 'inbox.md'
            $existing = if (Test-Path -LiteralPath $inbox) { [System.IO.File]::ReadAllText($inbox) } else { '' }
            $today = Get-Date -Format 'yyyy-MM-dd'
            $key = "auto-commit FAILED at $what ($today)"
            if ($existing.Contains($key)) { return }
            $lead = if ($existing.Length -gt 0 -and -not $existing.EndsWith("`n")) { "`r`n" } else { '' }
            $line = "- [P1] $key`: $detail. Nothing commits until this is fixed. Run ``powershell -File .claude/hooks/auto-commit.ps1 -Worker`` to see it (memory project_autocommit_stop_hook)."
            [System.IO.File]::AppendAllText($inbox, $lead + $line + "`r`n", (New-Object System.Text.UTF8Encoding($false)))
        } catch { }
    }
    # Heal a provably stale .git/index.lock first (0 bytes, >10 min old, no git.exe running).
    # Four outages of 11h-4d came from a leftover lock (memory project_autocommit_stop_hook).
    $healer = Join-Path $repo 'bin\agents\git-lock-heal.ps1'
    if ((Test-Path (Join-Path $repo '.git\index.lock')) -and (Test-Path $healer)) {
        & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $healer -RepoRoot $repo | Out-Null
    }

    # Must be inside a work tree.
    if ((& git rev-parse --is-inside-work-tree 2>$null) -ne 'true') { exit 0 }

    # Don't auto-commit on top of an in-progress merge/rebase/cherry-pick.
    $gitDir = (& git rev-parse --git-dir 2>$null)
    if ($gitDir) {
        foreach ($marker in 'MERGE_HEAD', 'CHERRY_PICK_HEAD', 'rebase-merge', 'rebase-apply') {
            if (Test-Path (Join-Path $gitDir $marker)) { exit 0 }
        }
    }

    # Anything to commit at all?
    if (-not (& git status --porcelain)) { exit 0 }

    if (-not $DryRun) {
        # Capture stderr without letting PS 5.1 turn a CRLF warning into a terminating error.
        $ErrorActionPreference = 'Continue'
        $addOut = & git add -A 2>&1
        $addCode = $LASTEXITCODE
        $ErrorActionPreference = 'Stop'
        if ($addCode -ne 0) {
            # 2026-10-17: a scratch file named prn.py (PRN is a reserved Windows device name)
            # made every `git add -A` fatal for ~3 days, with no symptom. Say it out loud.
            $errLines = @($addOut | ForEach-Object { "$_" } | Where-Object { $_ -match '^(error|fatal):' } | Select-Object -First 2)
            $detail = if ($errLines.Count) { ($errLines -join ' | ') } else { "git add -A exited $addCode" }
            Write-AcLog ("ADD FAILED: " + $detail)
            Write-AcInbox 'git add' $detail
            exit 0
        }
    }

    # Control-byte gate (2026-10-09). A backslash escape that collapses on a shell write path leaves an
    # invisible control byte in the file (backspace, BEL, a bare CR). Hold any such text file out of the
    # commit and say so once in inbox.md, so corruption never lands in history silently. escape-guard.py
    # blocks the usual cause before it happens; this catches every other write path. Fails open: a crash
    # here must not stop the commit (memory project_autocommit_stop_hook).
    if (-not $DryRun) {
        try {
            $textExt = @('.md','.ps1','.psm1','.py','.mjs','.cjs','.js','.jsx','.ts','.tsx','.json','.yaml','.yml','.toml','.sh','.html','.css')
            $latin1  = [System.Text.Encoding]::GetEncoding(28591)
            $ctrlRx  = New-Object System.Text.RegularExpressions.Regex('[\x00-\x08\x0B\x0C\x0E-\x1F]|\r(?!\n)')
            $held = @()
            foreach ($f in @(& git diff --cached --name-only --diff-filter=ACMR)) {
                if (-not $f) { continue }
                if ($textExt -notcontains [System.IO.Path]::GetExtension($f).ToLower()) { continue }
                # Scraped raw pages under runtime/ carry bare CRs from the source site. That isn't
                # corruption, and holding them filed a P1 per scrape run (2026-10-17: 7 of 44 holds).
                if ($f -like 'runtime/*' -and $f.ToLower().EndsWith('.html')) { continue }
                $full = Join-Path $repo $f
                if (-not (Test-Path -LiteralPath $full -PathType Leaf)) { continue }
                if ((Get-Item -LiteralPath $full).Length -gt 5MB) { continue }
                $bytes = [System.IO.File]::ReadAllBytes($full)
                # UTF-16 files are full of 0x00 by design; skip them.
                if ($bytes.Length -ge 2 -and (($bytes[0] -eq 0xFF -and $bytes[1] -eq 0xFE) -or ($bytes[0] -eq 0xFE -and $bytes[1] -eq 0xFF))) { continue }
                $m = $ctrlRx.Match($latin1.GetString($bytes))
                if ($m.Success) {
                    & git reset -q -- $f | Out-Null
                    $held += [pscustomobject]@{ File = $f; Offset = $m.Index; Byte = [int][char]$m.Value[0] }
                }
            }
            if ($held.Count -gt 0) {
                $inbox = Join-Path $repo 'inbox.md'
                $existing = if (Test-Path -LiteralPath $inbox) { [System.IO.File]::ReadAllText($inbox) } else { '' }
                $today = Get-Date -Format 'yyyy-MM-dd'
                foreach ($h in $held) {
                    $key = "auto-commit held ``$($h.File)``"
                    if ($existing.Contains($key)) { continue }
                    $hex  = $h.Byte.ToString('X2')
                    $line = "- [P1] $key ($today): control byte 0x$hex at offset $($h.Offset), likely a collapsed backslash escape. Repair it (memory project_shell_patch_escape_collapse); it commits on the next turn once clean."
                    $lead = if ($existing.Length -gt 0 -and -not $existing.EndsWith("`n")) { "`r`n" } else { '' }
                    [System.IO.File]::AppendAllText($inbox, $lead + $line + "`r`n", (New-Object System.Text.UTF8Encoding($false)))
                    $existing += $lead + $line + "`r`n"
                }
            }
        } catch {}
    }

    # File list + per-file line stats from the staged set (or working tree in dry-run).
    if ($DryRun) {
        $files   = @(& git diff --name-only HEAD) + @(& git ls-files --others --exclude-standard) | Sort-Object -Unique
        $numstat = & git diff --numstat HEAD
    } else {
        $files   = @(& git diff --cached --name-only)
        $numstat = & git diff --cached --numstat
    }
    $files = @($files | Where-Object { $_ })
    if ($files.Count -eq 0) { exit 0 }

    # Scope = most common top-level path segment, refined past the JARVIS vault root.
    $tops  = $files | ForEach-Object { ($_ -split '/')[0] }
    $scope = ($tops | Group-Object | Sort-Object Count -Descending | Select-Object -First 1).Name
    if ($scope -eq 'JARVIS') {
        $subs = $files | Where-Object { $_ -like 'JARVIS/*' } | ForEach-Object { ($_ -split '/')[1] }
        $subTop = ($subs | Group-Object | Sort-Object Count -Descending | Select-Object -First 1).Name
        if ($subTop) { $scope = $subTop }
    }
    if (-not $scope) { $scope = 'repo' }

    # Subject line (kept under ~72 chars).
    if ($files.Count -eq 1) {
        $subject = "chore($scope): update $(Split-Path $files[0] -Leaf)"
    } else {
        $subject = "chore($scope): update $($files.Count) files"
    }

    # Body: per-file +adds/-dels, capped.
    $stats = @{}
    foreach ($line in $numstat) {
        $p = $line -split "`t", 3
        if ($p.Count -eq 3) { $stats[$p[2]] = @{ add = $p[0]; del = $p[1] } }
    }
    $cap = 20
    $bodyLines = foreach ($f in ($files | Select-Object -First $cap)) {
        if ($stats.ContainsKey($f)) {
            $s = $stats[$f]
            if ($s.add -eq '-' -and $s.del -eq '-') { "- $f (binary)" }
            else { "- $f (+$($s.add) -$($s.del))" }
        } else {
            "- $f (new/untracked)"
        }
    }
    if ($files.Count -gt $cap) { $bodyLines += "- ...and $($files.Count - $cap) more" }

    $message = ($subject + "`n`n" + ($bodyLines -join "`n") + "`n`nAuto-committed by Ultron (Stop hook).")

    if ($DryRun) {
        Write-Output "----- DRY RUN: commit message that WOULD be written -----"
        Write-Output $message
        Write-Output "---------------------------------------------------------"
        exit 0
    }

    # Commit via temp file (UTF-8, no BOM) to keep multi-line messages intact.
    $tmp = [System.IO.Path]::GetTempFileName()
    [System.IO.File]::WriteAllText($tmp, $message, (New-Object System.Text.UTF8Encoding($false)))
    $ErrorActionPreference = 'Continue'
    $commitOut = & git commit -F $tmp 2>&1
    $commitCode = $LASTEXITCODE
    $ErrorActionPreference = 'Stop'
    Remove-Item $tmp -ErrorAction SilentlyContinue
    if ($commitCode -eq 0) {
        Write-AcLog ("committed {0} files: {1}" -f $files.Count, $subject)
    } else {
        $errLines = @($commitOut | ForEach-Object { "$_" } | Where-Object { $_ -match '^(error|fatal):' } | Select-Object -First 2)
        $detail = if ($errLines.Count) { ($errLines -join ' | ') } else { "git commit exited $commitCode" }
        Write-AcLog ("COMMIT FAILED: " + $detail)
        Write-AcInbox 'git commit' $detail
    }
}
catch {
    # Never let an auto-commit failure surface as a turn error.
}
finally {
    if ($mutex) { try { $mutex.ReleaseMutex() } catch { } ; $mutex.Dispose() }
}
exit 0
