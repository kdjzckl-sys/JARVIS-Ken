# daily-workout.ps1 -- sends today's training session to Kenneth's phone.
#
# THE PROBLEM THIS SOLVES:
#   Bolt writes the current training block into JARVIS/wiki/raw/agents/bolt/ and
#   areas/health/training-plan.md points at it. That's the source of truth, but
#   it's not on Kenneth's phone at 6am when he's deciding whether to train. This
#   script bridges that gap: every morning it pulls the CURRENT block, extracts
#   the section for TODAY'S day-of-week, and delivers it to his phone.
#
# WHAT IT DOES (deterministic -- NO LLM call, runs in <1s, never hallucinates):
#   1. Resolves the current block brief from areas/health/training-plan.md
#      ("Current block:" pointer), falling back to the newest bolt brief.
#   2. Extracts the "**<Day> -- ...**" section for today (Mon..Sun).
#   3. Composes a terse, phone-clean (ASCII-folded) message + macro reminder.
#   4. Delivers by email (SMTP, STARTTLS -- same path as the daemon email channel)
#      and ALWAYS writes runtime/workout/<date>.md as an audit + fallback surface.
#
# DELIVERY IS FAIL-CLOSED: if the credential env vars are absent, it writes the
# file and exits 0 (never crashes the scheduled task). Set these to turn on send:
#   $env:JARVIS_WORKOUT_FROM      -- the mailbox JARVIS sends from (e.g. jarvis.k@gmail.com)
#   $env:JARVIS_WORKOUT_TO        -- the address your phone checks (e.g. you@icloud.com)
#   $env:JARVIS_EMAIL_PASSWORD    -- app password for the FROM mailbox (shared with the daemon email channel)
# Optional: JARVIS_WORKOUT_SMTP_HOST (default smtp.gmail.com), JARVIS_WORKOUT_SMTP_PORT (default 587).
#
# Usage:
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/agents/daily-workout.ps1
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/agents/daily-workout.ps1 -Date 2026-07-13
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin/agents/daily-workout.ps1 -DryRun

[CmdletBinding()]
param(
    [string]$Date = (Get-Date -Format "yyyy-MM-dd"),
    # file  = write the pinnable vault note JARVIS/today-workout.md (phone sync).
    # email = SMTP send (needs the credential env vars below).
    # auto  = email if creds present, else fall back to the runtime file.
    # none  = only the runtime audit file.
    [ValidateSet("auto","email","file","none")][string]$Deliver = "auto",
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"

# Repo root = two levels up from bin/agents/.
$RepoRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$AreaFile = Join-Path $RepoRoot "areas\health\training-plan.md"
$BoltDir  = Join-Path $RepoRoot "JARVIS\wiki\raw\agents\bolt"
$OutDir   = Join-Path $RepoRoot "runtime\workout"

# --- 1. Resolve the current block brief --------------------------------------
$briefPath = $null
$briefRel  = $null
if (Test-Path $AreaFile) {
    $area = Get-Content $AreaFile -Raw -Encoding UTF8
    # Single-quoted pattern so the backtick stays literal (it's PS's escape char).
    $m = [regex]::Match($area, '(?im)^Current block:\s*`([^`\r\n]+)`')
    if ($m.Success) {
        $rel  = $m.Groups[1].Value.Trim()
        $cand = Join-Path $RepoRoot ($rel -replace '/', '\')
        if (Test-Path $cand) { $briefPath = $cand; $briefRel = $rel }
    }
}
if (-not $briefPath -and (Test-Path $BoltDir)) {
    # Fallback: newest program/revision brief in the bolt folder.
    $f = Get-ChildItem -Path $BoltDir -Filter "*.md" -File |
        Sort-Object LastWriteTime -Descending | Select-Object -First 1
    if ($f) { $briefPath = $f.FullName; $briefRel = "JARVIS/wiki/raw/agents/bolt/$($f.Name)" }
}
if (-not $briefPath) {
    Write-Host "workout: no bolt block brief found -- nothing to send."
    exit 0
}

# --- 2. Extract today's day section ------------------------------------------
$dow  = (Get-Date $Date).DayOfWeek.ToString()   # Monday..Sunday
$abbr = $dow.Substring(0,3)                      # Mon..Sun

$brief = Get-Content $briefPath -Raw -Encoding UTF8
$lines = $brief -split "`r?`n"

$section = New-Object System.Collections.Generic.List[string]
$inSection = $false
foreach ($l in $lines) {
    if ($inSection) {
        # Stop at the next day header or the next "## " section heading.
        if ($l -match '^\s*##\s' -or $l -match '^\*\*(Mon|Tue|Wed|Thu|Fri|Sat|Sun)\b') { break }
        $section.Add($l)
    } elseif ($l -match "^\*\*$abbr\b") {
        $inSection = $true
        $section.Add($l)   # include the header line itself
    }
}
$sectionText = ($section -join "`n").Trim()
if (-not $sectionText) {
    $sectionText = "No section found for $dow in the current block. Open the full block: $briefRel"
}

# --- 2b. Split the day into its readiness variants ---------------------------
# Bolt writes three readiness-scaled versions of every training day under
# `### High` / `### Moderate` / `### Low` -- see the day-format contract in
# .claude/agents/bolt.md. Shipping all three verbatim gives Kenneth a wall of
# three sessions at 6am with no indication of which one to do. So: lead with the
# prescribed session and push the scaled-down options below a separator.
#
# The prescribed session is ALWAYS `### High` -- that is the readiness axis (how
# he feels), not the CNS axis (the day's planned neural demand). A LOW-CNS day's
# prescribed session is still its `### High` variant; the CNS tag is reported on
# its own line as context. Blocks written before the variant format have no
# `###` headers -- those fall through and ship the whole section unchanged.
$headerLine = if ($section.Count -gt 0) { $section[0] } else { "" }

$plannedTag = $null
$tm = [regex]::Match($headerLine, '(?i)planned:\s*(HIGH|LOW|OFF)')
if ($tm.Success) { $plannedTag = $tm.Groups[1].Value.ToUpper() }
elseif ($headerLine -match '(?i)\b(OFF|REST)\b') { $plannedTag = "OFF" }

$variants = [ordered]@{}
$cur = $null
foreach ($l in $section) {
    $vm = [regex]::Match($l, '(?i)^\s*###\s+(High|Moderate|Mod|Low)\b')
    if ($vm.Success) {
        $cur = switch -Regex ($vm.Groups[1].Value) {
            '(?i)^mod' { "Moderate" }
            '(?i)^high' { "High" }
            default { "Low" }
        }
        $variants[$cur] = New-Object System.Collections.Generic.List[string]
        continue
    }
    if ($cur) { $variants[$cur].Add($l) }
}

function Get-VariantText {
    param($Bag, [string]$Name)
    if (-not $Bag.Contains($Name)) { return $null }
    $t = ($Bag[$Name] -join "`n").Trim()
    if ($t) { return $t } else { return $null }
}

$bodyText = $sectionText
if ($variants.Count -gt 0) {
    # Prescribed = High. If a day is missing it, fall back to the first present.
    $today = Get-VariantText $variants "High"
    if (-not $today) {
        foreach ($k in $variants.Keys) {
            $t = Get-VariantText $variants $k
            if ($t) { $today = $t; break }
        }
    }
    $parts = New-Object System.Collections.Generic.List[string]
    $parts.Add("TODAY -- do this:")
    $parts.Add("")
    $parts.Add($today)

    $alts = New-Object System.Collections.Generic.List[string]
    foreach ($k in @("Moderate","Low")) {
        $t = Get-VariantText $variants $k
        # Skip the one already shipped as today's session.
        if ($t -and $t -ne $today) {
            $alts.Add("[$($k.ToUpper())]")
            $alts.Add($t)
            $alts.Add("")
        }
    }
    if ($alts.Count -gt 0) {
        $parts.Add("")
        $parts.Add("------------------------------------------------------------")
        $parts.Add("SCALED OPTIONS -- take one only if you're actually beat.")
        $parts.Add("")
        $parts.AddRange($alts)
    }
    $bodyText = ($parts -join "`n").Trim()
}

# Phase, for the header line (from the brief frontmatter).
$phase = "cut"
$pm = [regex]::Match($brief, '(?im)^phase:\s*(\w+)')
if ($pm.Success) { $phase = $pm.Groups[1].Value }

# --- 3. Compose the message (ASCII-folded for clean phone rendering) ----------
$subject = "Workout -- $dow $Date"
$cnsLine = if ($plannedTag) { "Planned CNS: $plannedTag" } else { "" }
$raw = @"
JARVIS -- Training for $dow, $Date  ($phase phase)
$cnsLine

$bodyText

--
Daily non-negotiable: weak-hand 2-ball series FIRST on every court day.
Fuel: hold your macros -- the cut is ~50% of the result.
Full block: $briefRel
"@

# Fold unicode punctuation to ASCII so it renders cleanly on any mail client.
$message = $raw
$message = $message -replace [char]0x2605, '*'     # star -> *
$message = $message -replace [char]0x2014, '--'    # em dash
$message = $message -replace [char]0x2013, '-'     # en dash
$message = $message -replace [char]0x2018, "'"     # left single quote
$message = $message -replace [char]0x2019, "'"     # right single quote
$message = $message -replace [char]0x201C, '"'     # left double quote
$message = $message -replace [char]0x201D, '"'     # right double quote

# --- 4a. Always write the audit/fallback artifact ----------------------------
if (-not (Test-Path $OutDir)) { New-Item -ItemType Directory -Path $OutDir -Force | Out-Null }
$outFile = Join-Path $OutDir "$Date.md"
Set-Content -Path $outFile -Value $message -Encoding utf8

if ($DryRun) {
    Write-Host $message
    Write-Host ""
    Write-Host "[dry-run] wrote $outFile (no send)."
    exit 0
}

# --- 4b. File mode: write the pinnable vault note (phone syncs the vault) -----
# JARVIS/ is the Obsidian vault root, so this note reaches the phone via vault
# sync. Single stable path, overwritten daily -- pin it once in Obsidian mobile
# and it's always today's session.
if ($Deliver -eq "file") {
    $VaultNote = Join-Path $RepoRoot "JARVIS\today-workout.md"
    $noteBody  = "# Today's Workout`n`n$message`n"
    Set-Content -Path $VaultNote -Value $noteBody -Encoding utf8
    Write-Host "Workout for $dow written -> JARVIS/today-workout.md (open/pin it in Obsidian mobile)."
    Write-Host "  archive: runtime/workout/$Date.md"
    exit 0
}

if ($Deliver -eq "none") {
    Write-Host "workout: wrote $outFile (delivery mode 'none')."
    exit 0
}

# --- 4b. Deliver by email (SMTP, STARTTLS) -----------------------------------
function Send-WorkoutEmail {
    param([string]$Subject, [string]$Body)
    $from = $env:JARVIS_WORKOUT_FROM
    $to   = $env:JARVIS_WORKOUT_TO
    $pw   = $env:JARVIS_EMAIL_PASSWORD
    $smtp = if ($env:JARVIS_WORKOUT_SMTP_HOST) { $env:JARVIS_WORKOUT_SMTP_HOST } else { "smtp.gmail.com" }
    $port = if ($env:JARVIS_WORKOUT_SMTP_PORT) { [int]$env:JARVIS_WORKOUT_SMTP_PORT } else { 587 }
    if (-not $from -or -not $to -or -not $pw) { return "nocreds" }
    $sec  = ConvertTo-SecureString $pw -AsPlainText -Force
    $cred = New-Object System.Management.Automation.PSCredential($from, $sec)
    Send-MailMessage -From $from -To $to -Subject $Subject -Body $Body `
        -SmtpServer $smtp -Port $port -UseSsl -Credential $cred `
        -Encoding ([System.Text.Encoding]::UTF8) -ErrorAction Stop
    return "sent"
}

$result = "failed"
try { $result = Send-WorkoutEmail -Subject $subject -Body $message }
catch { Write-Host "workout: email send failed -- $($_.Exception.Message)"; $result = "failed" }

switch ($result) {
    "sent"    { Write-Host "Workout for $dow delivered by email -> $($env:JARVIS_WORKOUT_TO)" }
    "nocreds" { Write-Host "workout: email creds not set (JARVIS_WORKOUT_FROM/TO + JARVIS_EMAIL_PASSWORD); wrote $outFile (delivery disabled)." }
    default   { Write-Host "workout: send failed; wrote $outFile as fallback." }
}
exit 0
