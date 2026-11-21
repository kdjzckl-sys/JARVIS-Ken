# OPTIONAL model repair tier for the career self-healing loop. OFF until Kenneth turns it on.
# For one open red-test ticket at a time, a guarded `claude -p` reads the failure and DRAFTS a fix as
# os/career/heal/patches/<ticket>.json (exact-substring edits). It applies nothing. `heal.py ingest` turns the
# draft into an approve-only ticket; `heal.py approve <id>` applies it, re-runs the suite and puts every file
# back if the suite is still red.
#
# Refuses (exit 0, logged) unless policy.json llm_repair.enabled is true. Turning it on needs Kenneth's word AND a
# ratified route for workload career-heal-repair (os/career/proposals/2026-11-21-career-heal-llm-repair.md).
# Guards, same pattern as bin/career/common-ground-run.ps1 (ultron RG5-P1-1 step 2):
#   - allowlist + dontAsk: Read/Grep/Glob, Write ONLY to patches/<ticket>.json, Bash ONLY the ticket's exact
#     pytest command; everything else is denied (no web, no Edit, no sub-agents, no git);
#   - bin/loops/guard.ps1 as an inline PreToolUse hook; no guard, no run;
#   - RAM floor and a lock. ASCII only on purpose (the .ps1 BOM edit trap).
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\career\heal\heal-agent.ps1 [-DryRun]
param([switch]$DryRun)
$ErrorActionPreference = "Continue"
$Repo = (Resolve-Path "$PSScriptRoot\..\..\..").Path
Set-Location $Repo
$Dir = Join-Path $Repo "os\career\heal"
$Log = Join-Path $Dir "heal.log"
$Lock = Join-Path $Dir ".agent.lock"
function Note($m) { Add-Content -Path $Log -Value ("{0}  heal-agent: {1}" -f (Get-Date -Format "yyyy-MM-dd HH:mm"), $m) -Encoding utf8 }

$pol = Get-Content (Join-Path $Dir "policy.json") -Raw | ConvertFrom-Json
$lr = $pol.llm_repair
if (-not $lr -or $lr.enabled -ne $true) { Note "REFUSED: policy llm_repair.enabled is not true"; exit 0 }
$free = [int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1024)
if ($free -lt [int]$lr.ram_floor_mb -and -not $DryRun) { Note "SKIPPED: RAM $free MB free (floor $($lr.ram_floor_mb))"; exit 0 }
if (Test-Path $Lock) {
    if (((Get-Date) - (Get-Item $Lock).LastWriteTime).TotalHours -lt 2) { Note "SKIPPED: another run holds the lock"; exit 0 }
    Remove-Item $Lock -Force
}
Set-Content -Path $Lock -Value $PID
try {
    $q = (& py -3 (Join-Path $Dir "heal.py") llm-queue --max ([int]$lr.max_per_run) 2>&1 | Out-String)
    $tickets = @($q | ConvertFrom-Json)
    if ($tickets.Count -eq 0 -or -not $tickets[0].id) { Note "nothing queued"; return }
    $base = Get-Content (Join-Path $Dir "repair-prompt.md") -Raw
    foreach ($t in $tickets) {
        if ($t.id -notmatch '^[a-z]{1,3}-[0-9a-f]{6}$') { Note "REFUSED: odd ticket id"; continue }
        if ($t.key -notmatch '^[A-Za-z0-9_./-]+\.py$') { Note "REFUSED: ticket $($t.id) has no plain suite path"; continue }
        $suite = $t.key
        # Same rule as heal.py suite_argv: bin/career + bin/network suites are plain scripts, the rest pytest.
        $isPytest = Select-String -Path (Join-Path $Repo $suite) -Pattern '^\s*(import|from) (unittest|pytest)\b' -Quiet
        $pytest = $(if ($isPytest) { "py -3 -m pytest -q -p no:cacheprovider $suite" } else { "py -3 $suite" })
        $patch = "os/career/heal/patches/$($t.id).json"
        $allow = "Read,Grep,Glob,Write($patch),Bash($pytest)"
        $deny = @('Edit', 'NotebookEdit', 'WebFetch', 'WebSearch', 'Agent', 'Write(os/career/outreach/**)', 'Write(os/career/heal/*.py)', 'Write(os/career/heal/*.json)', 'Write(os/career/heal/*.ps1)')
        $guard = @()
        $gerr = ''
        try {
            . (Join-Path $Repo 'bin\loops\guard-settings.ps1')
            $guard = @(Get-GuardSettingsArgs -Deny $deny)
        } catch { $guard = @(); $gerr = "$_" }
        if ($guard.Count -ne 2 -or $guard[0] -ne '--settings') {
            Note ("REFUSED: no guard hook (bin/loops/guard-settings.ps1)" + $(if ($gerr) { ": $gerr" } else { "" }))
            return
        }
        $prompt = $base + "`n`nToday is $(Get-Date -Format yyyy-MM-dd). Ticket id: $($t.id). Write ONLY $patch.`n`nTicket:`n" + ($t | ConvertTo-Json -Depth 5)
        $claudeArgs = @('-p', '--output-format', 'text', '--permission-mode', 'dontAsk', '--allowedTools', $allow,
                        '--disallowedTools', ($deny -join ','), '--max-turns', "$([int]$lr.max_turns)", '--model', "$($lr.model)") + $guard
        if ($DryRun) { Note ("DRY RUN " + $t.id + ": claude " + (($claudeArgs | ForEach-Object { if ("$_".Length -gt 80) { "$_".Substring(0, 80) + '...' } else { "$_" } }) -join ' ')); $claudeArgs; continue }
        Note ("START " + $t.id + " (" + $suite + ", RAM $free MB)")
        $out = $prompt | & claude @claudeArgs 2>&1 | Out-String
        Note ("DONE " + $t.id + ": " + ((($out.Trim() -split "`n") | Select-Object -Last 3) -join " "))
    }
    if (-not $DryRun) {
        $ing = & py -3 (Join-Path $Dir "heal.py") ingest 2>&1 | Out-String
        Note ("ingest: " + $ing.Trim())
    }
} finally {
    Remove-Item $Lock -Force -ErrorAction SilentlyContinue
}
