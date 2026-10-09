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
#>
param([switch]$DryRun)

$ErrorActionPreference = 'Stop'

try {
    # Run from the repo root (script lives in .claude/hooks/).
    $repo = Resolve-Path (Join-Path $PSScriptRoot '..\..')
    Set-Location $repo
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

    if (-not $DryRun) { & git add -A | Out-Null }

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
    & git commit -F $tmp | Out-Null
    Remove-Item $tmp -ErrorAction SilentlyContinue
}
catch {
    # Never let an auto-commit failure surface as a turn error.
}
exit 0
