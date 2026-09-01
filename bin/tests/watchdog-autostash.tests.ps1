# Regression test for Restore-OrphanedAutostash in bin/jarvis-watchdog.ps1.
#
# WHY IT EXISTS. The watchdog's `git pull --rebase --autostash` stashes the working
# tree before rebasing. When the rebase then fails to start there is no rebase state
# for `rebase --abort` to unwind, so git never gives the stash back and the entry sits
# orphaned in refs/stash. Twelve of them accumulated between 2026-07-29 and
# 2026-09-01, holding real work nobody knew was missing.
#
# The recovery pops that entry - which means it WRITES to the working tree, which
# means the refuse-cases matter more than the happy path. B, C, D and F below are the
# ones worth keeping green: a daemon that pops when it should not is worse than the
# bug it replaces.
#
# Self-contained: extracts the functions under test straight out of the watchdog by
# name, so it cannot drift from a stale copy. Runs against scratch repos under TEMP;
# touches nothing in JARVIS.
#
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin\tests\watchdog-autostash.tests.ps1
$ErrorActionPreference = 'Continue'
$RepoOfRecord = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
$Watchdog     = Join-Path $RepoOfRecord 'bin\jarvis-watchdog.ps1'
if (-not (Test-Path $Watchdog)) { Write-Host "cannot find $Watchdog"; exit 2 }

# Pull out `function Get-StashTop` .. end of `Restore-OrphanedAutostash` by parsing,
# not by line number - a line range would rot on the next edit above it.
$ast  = [System.Management.Automation.Language.Parser]::ParseFile($Watchdog, [ref]$null, [ref]$null)
$want = 'Get-StashTop', 'Restore-OrphanedAutostash'
$src  = ($ast.FindAll({ param($n) $n -is [System.Management.Automation.Language.FunctionDefinitionAst] -and
                        $want -contains $n.Name }, $true) | ForEach-Object { $_.Extent.Text }) -join "`n"
if (-not $src) { Write-Host "could not extract the functions under test"; exit 2 }
Invoke-Expression $src

$SP   = Join-Path $env:TEMP 'wd-autostash-tests'
$Work = Join-Path $SP 'repo'
if (-not (Test-Path $SP)) { New-Item -ItemType Directory -Path $SP | Out-Null }

$script:LOG = @()
function Write-WatchdogLog { param([string]$m) $script:LOG += $m; Write-Host "    LOG: $m" }
function New-Repo {
    if (Test-Path $Work) { Remove-Item -LiteralPath $Work -Recurse -Force }
    New-Item -ItemType Directory -Path $Work | Out-Null
    & git -C $Work init -q
    & git -C $Work config user.email t@t.t
    & git -C $Work config user.name  T
    Set-Content -Path (Join-Path $Work 'f.txt') -Value 'base' -Encoding ascii
    & git -C $Work add -A; & git -C $Work commit -q -m base
}

$pass = 0; $fail = 0
function Check($name, $cond, $detail) {
    if ($cond) { Write-Host "  PASS  $name"; $script:pass++ }
    else { Write-Host "  FAIL  $name -- $detail"; $script:fail++ }
}

# ---- A: clean tree, HEAD unchanged, new autostash -> must POP -------------
Write-Host "`nA. orphaned autostash, clean tree, HEAD unchanged (the real-world case)"
New-Repo
$RepoRoot = $Work
$headBefore  = ("" + (& git -C $Work rev-parse HEAD)).Trim()
$stashBefore = Get-StashTop
Set-Content -Path (Join-Path $Work 'f.txt') -Value 'THE WORK THAT MUST COME BACK' -Encoding ascii
& git -C $Work stash push -q -m "autostash"          # what a failed --autostash pull leaves
Check "tree was reverted by the stash" ((Get-Content (Join-Path $Work 'f.txt') -Raw).Trim() -eq 'base') "unexpected content"
$script:LOG = @()
Restore-OrphanedAutostash -StashBefore $stashBefore -HeadBefore $headBefore
$content = (Get-Content (Join-Path $Work 'f.txt') -Raw).Trim()
Check "work restored to the tree" ($content -eq 'THE WORK THAT MUST COME BACK') "got: $content"
Check "stash entry consumed" (@(& git -C $Work stash list).Count -eq 0) "stash not dropped"
Check "logged the re-apply" (($script:LOG -join ' ') -match 're-applied orphaned autostash') "log: $($script:LOG -join ' | ')"

# ---- B: dirty tree -> must REFUSE ----------------------------------------
Write-Host "`nB. dirty working tree (a pop could conflict) -> must refuse"
New-Repo
$RepoRoot = $Work
$headBefore  = ("" + (& git -C $Work rev-parse HEAD)).Trim()
$stashBefore = Get-StashTop
Set-Content -Path (Join-Path $Work 'f.txt') -Value 'stashed work' -Encoding ascii
& git -C $Work stash push -q -m "autostash"
Set-Content -Path (Join-Path $Work 'f.txt') -Value 'LOCAL EDIT AFTER THE STASH' -Encoding ascii
$script:LOG = @()
Restore-OrphanedAutostash -StashBefore $stashBefore -HeadBefore $headBefore
Check "stash left intact" (@(& git -C $Work stash list).Count -eq 1) "stash was consumed"
Check "local edit untouched" ((Get-Content (Join-Path $Work 'f.txt') -Raw).Trim() -eq 'LOCAL EDIT AFTER THE STASH') "clobbered the local edit"
Check "logged loudly" (($script:LOG -join ' ') -match 'tree is dirty, not popping') "log: $($script:LOG -join ' | ')"

# ---- C: HEAD moved -> must REFUSE ----------------------------------------
Write-Host "`nC. HEAD moved since the stash -> must refuse"
New-Repo
$RepoRoot = $Work
$headBefore  = ("" + (& git -C $Work rev-parse HEAD)).Trim()
$stashBefore = Get-StashTop
Set-Content -Path (Join-Path $Work 'f.txt') -Value 'stashed work' -Encoding ascii
& git -C $Work stash push -q -m "autostash"
Set-Content -Path (Join-Path $Work 'g.txt') -Value 'new commit' -Encoding ascii
& git -C $Work add -A; & git -C $Work commit -q -m later
$script:LOG = @()
Restore-OrphanedAutostash -StashBefore $stashBefore -HeadBefore $headBefore
Check "stash left intact" (@(& git -C $Work stash list).Count -eq 1) "stash was consumed"
Check "logged loudly" (($script:LOG -join ' ') -match 'HEAD moved, not popping') "log: $($script:LOG -join ' | ')"

# ---- D: a human's stash -> hands off -------------------------------------
Write-Host "`nD. a stash a human made by hand -> must not touch it"
New-Repo
$RepoRoot = $Work
$headBefore  = ("" + (& git -C $Work rev-parse HEAD)).Trim()
$stashBefore = Get-StashTop
Set-Content -Path (Join-Path $Work 'f.txt') -Value 'my wip' -Encoding ascii
& git -C $Work stash push -q -m "wip: my own experiment"
$script:LOG = @()
Restore-OrphanedAutostash -StashBefore $stashBefore -HeadBefore $headBefore
Check "stash left intact" (@(& git -C $Work stash list).Count -eq 1) "consumed a human's stash"
Check "logged hands-off" (($script:LOG -join ' ') -match 'not an autostash') "log: $($script:LOG -join ' | ')"

# ---- E: no new stash -> silent no-op -------------------------------------
Write-Host "`nE. pull failed but nothing was stashed -> silent no-op"
New-Repo
$RepoRoot = $Work
$headBefore  = ("" + (& git -C $Work rev-parse HEAD)).Trim()
$stashBefore = Get-StashTop
$script:LOG = @()
Restore-OrphanedAutostash -StashBefore $stashBefore -HeadBefore $headBefore
Check "no log noise" ($script:LOG.Count -eq 0) "log: $($script:LOG -join ' | ')"

# ---- F: a PRE-EXISTING stash must not be mistaken for a new one -----------
Write-Host "`nF. an older stash already present -> must not be popped"
New-Repo
$RepoRoot = $Work
Set-Content -Path (Join-Path $Work 'f.txt') -Value 'old orphan' -Encoding ascii
& git -C $Work stash push -q -m "autostash"     # an orphan from a previous tick
$headBefore  = ("" + (& git -C $Work rev-parse HEAD)).Trim()
$stashBefore = Get-StashTop                      # captured BEFORE this tick's pull
$script:LOG = @()
Restore-OrphanedAutostash -StashBefore $stashBefore -HeadBefore $headBefore
Check "old stash left alone" (@(& git -C $Work stash list).Count -eq 1) "popped a stash it did not create"
Check "no log noise" ($script:LOG.Count -eq 0) "log: $($script:LOG -join ' | ')"

Write-Host "`n==== $pass passed, $fail failed ===="
if (Test-Path $Work) { Remove-Item -LiteralPath $Work -Recurse -Force -ErrorAction SilentlyContinue }
if ($fail -gt 0) { exit 1 }
