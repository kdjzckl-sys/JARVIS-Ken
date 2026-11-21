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
    # -Partial: the rest of the tree still committed (a file skipped or held), so not "nothing commits".
    function Write-AcInbox([string]$what, [string]$detail, [switch]$Partial) {
        try {
            $inbox = Join-Path $repo 'inbox.md'
            $existing = if (Test-Path -LiteralPath $inbox) { [System.IO.File]::ReadAllText($inbox) } else { '' }
            $today = Get-Date -Format 'yyyy-MM-dd'
            $verb = if ($Partial) { 'NEEDS ATTENTION' } else { 'FAILED' }
            $key = "auto-commit $verb at $what ($today)"
            if ($existing.Contains($key)) { return }
            $lead = if ($existing.Length -gt 0 -and -not $existing.EndsWith("`n")) { "`r`n" } else { '' }
            $tail = if ($Partial) { 'Details in runtime/auto-commit.log.' } else { 'Nothing commits until this is fixed. Run ``powershell -File .claude/hooks/auto-commit.ps1 -Worker`` to see it.' }
            $line = "- [P1] $key`: $detail. $tail (memory project_autocommit_stop_hook)"
            [System.IO.File]::AppendAllText($inbox, $lead + $line + "`r`n", (New-Object System.Text.UTF8Encoding($false)))
        } catch { }
    }
    # RG8-P1-1 (f), os/forge/audits/2026-11-21-st-autosend-regate8.md: this hook is the one
    # unguarded git consumer running as Kenneth, so a seat that plants `core.fsmonitor` or
    # `core.hooksPath` in repo config would get code run here. GIT_CONFIG_COUNT entries act like
    # `git -c` (command scope beats system/global/local) on every git call below and its children.
    # Aliases are not pinned: git never lets an alias shadow a builtin (status/add/commit/diff).
    $env:GIT_CONFIG_COUNT   = '2'
    $env:GIT_CONFIG_KEY_0   = 'core.fsmonitor'
    $env:GIT_CONFIG_VALUE_0 = 'false'
    $env:GIT_CONFIG_KEY_1   = 'core.hooksPath'
    $env:GIT_CONFIG_VALUE_1 = 'NUL'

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
        # 2026-10-17: a scratch file named prn.py (PRN is a reserved Windows device name) made
        # every `git add -A` fatal for ~3 days. ONE unindexable file must not block the whole
        # tree, so exclude it, retry, commit everything else, and name the file loudly.
        # A lock error gets one heal + retry.
        $excluded = @(); $healedOnce = $false; $addCode = 1; $addOut = @()
        for ($try = 0; $try -lt 8; $try++) {
            $addArgs = @('add', '-A', '--', '.') + @($excluded | ForEach-Object { ":(exclude,literal)$_" })
            # Capture stderr without letting PS 5.1 turn a CRLF warning into a terminating error.
            $ErrorActionPreference = 'Continue'
            $addOut = @(& git @addArgs 2>&1 | ForEach-Object { "$_" })
            $addCode = $LASTEXITCODE
            $ErrorActionPreference = 'Stop'
            if ($addCode -eq 0) { break }
            $bad = $null
            foreach ($l in $addOut) {
                if ($l -match "unable to index file '([^']+)'") { $bad = $Matches[1]; break }
                if ($l -match 'open\("([^"]+)"\)') { $bad = $Matches[1]; break }
            }
            if ($bad -and ($excluded -notcontains $bad)) { $excluded += $bad; continue }
            if (-not $healedOnce -and ($addOut -match 'index\.lock')) {
                $healedOnce = $true
                if (Test-Path $healer) { & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $healer -RepoRoot $repo | Out-Null }
                continue
            }
            break
        }
        if ($addCode -ne 0) {
            $errLines = @($addOut | Where-Object { $_ -match '^(error|fatal):' } | Select-Object -First 2)
            $detail = if ($errLines.Count) { ($errLines -join ' | ') } else { "git add -A exited $addCode" }
            Write-AcLog ("ADD FAILED: " + $detail)
            Write-AcInbox 'git add' $detail
            exit 0
        }
        if ($excluded.Count -gt 0) {
            $names = ($excluded | ForEach-Object { '`' + $_ + '`' }) -join ', '
            Write-AcLog ("ADD EXCLUDED (unindexable, rest committed): " + ($excluded -join ', '))
            Write-AcInbox -Partial 'git add (file skipped)' ("git cannot index " + $names + " (a reserved Windows name like CON/PRN/AUX/NUL/COM1, or an unreadable path). Everything else committed. Rename or delete it")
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
            $held = @(); $repaired = @()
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
                $txt = $latin1.GetString($bytes)
                # A doubled CR before LF is always a CRLF line re-written with CRLF (2026-10-17: 37
                # career role files). Unambiguous, so repair it in place, restage, and log it.
                # Every other control byte is still held for a human.
                $dbl = "`r`r`n"
                if ($txt.Contains($dbl)) {
                    while ($txt.Contains($dbl)) { $txt = $txt.Replace($dbl, "`r`n") }
                    [System.IO.File]::WriteAllBytes($full, $latin1.GetBytes($txt))
                    & git add -- $f 2>$null | Out-Null
                    $repaired += $f
                }
                $m = $ctrlRx.Match($txt)
                if ($m.Success) {
                    & git reset -q -- $f | Out-Null
                    $held += [pscustomobject]@{ File = $f; Offset = $m.Index; Byte = [int][char]$m.Value[0] }
                }
            }
            if ($repaired.Count -gt 0) { Write-AcLog ("REPAIRED doubled CR (\r\r\n -> \r\n) in " + $repaired.Count + " file(s): " + ($repaired -join ', ')) }
            if ($held.Count -gt 0) {
                # One inbox line per day, not one per file (2026-10-17: 44 holds = 44 P1 lines).
                # The full list goes to runtime/auto-commit.log on every run.
                foreach ($h in $held) { Write-AcLog ("HELD control byte 0x{0} at offset {1}: {2}" -f $h.Byte.ToString('X2'), $h.Offset, $h.File) }
                $first = ($held | Select-Object -First 3 | ForEach-Object { '`' + $_.File + '`' }) -join ', '
                $more  = if ($held.Count -gt 3) { " and $($held.Count - 3) more" } else { '' }
                Write-AcInbox -Partial 'control-byte gate (files held)' ("$($held.Count) file(s) held out of the commit: $first$more. Each has an invisible control byte, likely a collapsed backslash escape (memory project_shell_patch_escape_collapse). Full list with offsets in runtime/auto-commit.log. A file commits on the next turn once it's clean")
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
