# Auctus call prep: note actions, email drafts, DM-first call sheet. Deterministic, Class C, zero-token
# (no model call anywhere in this file or what it runs).
#
# Kenneth 2026-11-16: "whenever I save the notes ... if it says to email them ... draft it in my email,
# and I'll send that out. Other than that, you should be taking care of other things ... pulls up the
# leads on the speed dialer that are open right now and have the highest rate of getting to a DM ...
# these should be tasks that run every single day in the morning, or they should be autonomous."
#
# The save and dial hooks act the moment a note is saved. This is the daily pass behind them
# (JARVIS-Auctus-Call-Prep, 07:20 / 12:20 / 17:20 ET, after JARVIS-Auctus-Open-Today at 07:00):
#   1. cockpit note-actions sweep   callbacks, not-interested -> Lost, bad numbers, for anything the
#                                   hooks missed. Once per instruction (areas/auctus/lambo/note-actions.json).
#   2. email lane, whole book       os/auctus/outbound/email-them: build.py, then SHU Outlook DRAFTS.
#                                   Never sends. Its own ledger; instructions > 21 days old are reported.
#   3. call tape refresh            bin/trainer/mine.py --write, so today's notes feed the DM-reach model.
#   4. DM-first call sheet          /api/dial/queue?order=dm -> os/auctus/dial/sheets/YYYY-MM-DD.md
#   5. one inbox line, first run of the day only, when there is something to look at.
# Log: runtime\auctus-call-prep.log
[CmdletBinding()]
param([int]$SheetSize = 25)
$ErrorActionPreference = "Continue"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..\..")).Path
Set-Location $RepoRoot
$Log = Join-Path $RepoRoot "runtime\auctus-call-prep.log"
function Stamp($m) { Add-Content -Path $Log -Value ("{0}  {1}" -f (Get-Date -Format "yyyy-MM-dd HH:mm:ss"), $m) -Encoding utf8 }
$Base = "http://127.0.0.1:3001"
# The cockpit's CSRF guard wants its header and an allow-listed Origin. This is the same box.
$Guard = @{ "x-jarvis-cockpit" = "1"; "Origin" = "http://127.0.0.1:3001" }
$Today = Get-Date -Format "yyyy-MM-dd"
Stamp "start"

# 0. Is the cockpit up? A cold start answers in ~25 s; give it three tries.
$up = $false
foreach ($i in 1..3) {
    try {
        $s = Invoke-RestMethod -Uri "$Base/api/status" -TimeoutSec 45 -UseBasicParsing
        if ($s.ok) { $up = $true; break }
    } catch { Start-Sleep -Seconds 20 }
}
if (-not $up) { Stamp "cockpit not answering on 3001: sweep and sheet skipped (email lane still runs)" }

# 0b. :3001 is a PRODUCTION build: a route added after the last build 404s until a rebuild. If this
# lane's route is missing, start the cockpit's own launcher (it builds into the idle slot while the live
# one keeps serving) -- but only with room for a build. A build started at <1 GB free dies mid-flight and
# tears the tree (project_jarvis_ui_dev_guard); at 2026-11-16 the box sat at 96% commit.
if ($up) {
    $stale = $false
    try { $null = Invoke-RestMethod -Uri "$Base/api/lambo/note-actions" -TimeoutSec 60 -UseBasicParsing }
    catch { if ($_.Exception.Response -and [int]$_.Exception.Response.StatusCode -eq 404) { $stale = $true } }
    if ($stale) {
        $os = Get-CimInstance Win32_OperatingSystem
        $freeMB = [int]($os.FreePhysicalMemory / 1KB)
        $headGB = [math]::Round($os.FreeVirtualMemory / 1MB, 1)
        if ($freeMB -ge 2500 -and $headGB -ge 3) {
            Start-ScheduledTask -TaskName "JarvisCockpit"
            Stamp "cockpit build predates this lane: rebuild started ($freeMB MB free); sweep and sheet run on the next pass"
        } else {
            Stamp "cockpit build predates this lane and RAM is short ($freeMB MB free, $headGB GB commit headroom): rebuild deferred"
        }
        $up = $false
    }
}

# 1. Note-actions sweep.
$acted = @(); $revisit = @()
if ($up) {
    try {
        $r = Invoke-RestMethod -Method Post -Uri "$Base/api/lambo/note-actions" -Headers $Guard -ContentType "application/json" -Body "{}" -TimeoutSec 120 -UseBasicParsing
        $acted = @($r.acted); $revisit = @($r.revisitDue)
        Stamp ("sweep: {0} lead(s) with fresh instructions, {1} acted, {2} revisit due" -f $r.leads, $acted.Count, $revisit.Count)
        foreach ($a in $acted) { Stamp ("  {0}: {1}" -f $a.id, ($a.summary -join "; ")) }
    } catch { Stamp ("sweep ERROR " + $_.Exception.Message) }
}

# 2. Email lane over the whole book. Same mutex as the save-triggered run.ps1, so they never overlap.
$et = Join-Path $RepoRoot "os\auctus\outbound\email-them"
$mx = New-Object System.Threading.Mutex($false, 'Local\jarvis-email-them')
try { $got = $mx.WaitOne([TimeSpan]::FromMinutes(5)) } catch [System.Threading.AbandonedMutexException] { $got = $true }
if ($got) {
    try {
        $out = & py -3 -X utf8 (Join-Path $et "build.py") 2>&1 | ForEach-Object { "$_" }
        Stamp ("email build: " + (($out | Select-Object -Last 1) -join ""))
        $drafts = Join-Path $et "drafts.json"
        $n = 0
        try { $n = @((Get-Content -Raw -Encoding UTF8 $drafts | ConvertFrom-Json).drafts).Count } catch { $n = 0 }
        if ($n -gt 0) {
            try {
                $o = & (Join-Path $et "outlook_drafts.ps1") -File $drafts -Create 2>&1 | ForEach-Object { "$_" }
                Stamp ("outlook: " + ($o -join " | "))
            } catch {
                Stamp ("outlook ERROR " + $_.Exception.Message + " (Outlook must be running for COM)")
                Add-Content -Path (Join-Path $RepoRoot "inbox.md") -Encoding utf8 -Value "`n- $Today auctus-call-prep: $n email draft(s) are staged but Outlook wasn't reachable. Open Outlook; the next run (12:20 / 17:20) saves them.`n"
            }
        }
    } finally { $mx.ReleaseMutex() }
} else { Stamp "email lane skipped: another draft run held the lock for 5 min" }
$mx.Dispose()

# 3. Tape refresh: today's notes become tomorrow's evidence.
$t = & py -3 -X utf8 "bin\trainer\mine.py" --write 2>&1 | ForEach-Object { "$_" }
Stamp ("tape: exit $LASTEXITCODE " + (($t | Select-Object -Last 1) -join ""))

# 4. DM-first call sheet.
$sheetRel = "os\auctus\dial\sheets\$Today.md"
if ($up) {
    try {
        $q = Invoke-RestMethod -Uri "$Base/api/dial/queue?order=dm&limit=$SheetSize" -TimeoutSec 120 -UseBasicParsing
        $md = New-Object System.Collections.Generic.List[string]
        $md.Add("# DM-first call sheet, $Today")
        $md.Add("")
        $md.Add(("Built {0} ET by os/auctus/dial/morning.ps1. Live order: **/dial -> DM-first** (re-ranks against the clock; this file doesn't). Work order {1} dialable; tape {2} calls." -f (Get-Date -Format "HH:mm"), $q.totalEligible, $q.tapeRows))
        $md.Add("")
        $md.Add("DM% = chance it's the decision-maker when someone answers. Reach = DM conversations per dial. ``prior`` means no call evidence yet, only the line type.")
        $md.Add("")
        $cbs = @($q.queue | Where-Object { $_.callback })
        if ($cbs.Count) {
            $md.Add("## Callbacks you asked for")
            $md.Add("")
            foreach ($c in $cbs) { $md.Add(("- **{0}** {1}: {2} ({3})" -f $c.title, $c.phoneDisplay, $c.callback.label, $c.callback.status)) }
            $md.Add("")
        }
        if ($revisit.Count) {
            $md.Add("## Lost leads whose revisit date is here")
            $md.Add("")
            foreach ($v in $revisit) { $md.Add(("- **{0}**: revisit {1} (you parked it). Move it back to Contacted to dial." -f $v.title, $v.revisit)) }
            $md.Add("")
        }
        $md.Add("## Top $SheetSize")
        $md.Add("")
        $md.Add("| # | Firm | Phone | DM% | Reach | Line | Open | Why |")
        $md.Add("|---|---|---|---|---|---|---|---|")
        $i = 0
        foreach ($l in $q.queue) {
            $i++
            $r = $l.dmReach
            $open = if ($l.openToday) { $l.openToday.b } else { "hours unknown" }
            $why = (@($r.why) | Select-Object -Skip 1 -First 2) -join "; "
            if (-not $why) { $why = $r.basis }
            $md.Add(("| {0} | {1} | {2} | {3}% | {4}% | {5} | {6} | {7} |" -f $i, ($l.title -replace '\|', '/'), $l.phoneDisplay, [int]($r.pDm * 100), [int]($r.pReach * 100), $r.line, $open, ($why -replace '\|', '/')))
        }
        $sheet = Join-Path $RepoRoot $sheetRel
        New-Item -ItemType Directory -Force -Path (Split-Path $sheet) | Out-Null
        [IO.File]::WriteAllLines($sheet, $md, (New-Object System.Text.UTF8Encoding $false))
        Stamp ("sheet: $sheetRel ({0} leads, {1} callbacks due)" -f $i, $q.callbacksDue)
    } catch { Stamp ("sheet ERROR " + $_.Exception.Message) }
}

# 5. One inbox line per day, first run only, and only when there is something to look at.
$marker = Join-Path $RepoRoot "runtime\auctus-call-prep.last"
$last = if (Test-Path $marker) { (Get-Content -Raw $marker).Trim() } else { "" }
if ($last -ne $Today -and $up) {
    $bits = @()
    if ($acted.Count) { $bits += "$($acted.Count) note instruction(s) applied" }
    if ($q -and $q.callbacksDue) { $bits += "$($q.callbacksDue) callback(s) due" }
    if ($revisit.Count) { $bits += "$($revisit.Count) Lost lead(s) at their revisit date" }
    if ($bits.Count) {
        Add-Content -Path (Join-Path $RepoRoot "inbox.md") -Encoding utf8 -Value "`n- $Today auctus-call-prep: $($bits -join ', '). DM-first sheet: $($sheetRel -replace '\\','/'). Live: /dial -> DM-first.`n"
    }
    Set-Content -Path $marker -Value $Today -Encoding ascii
}
Stamp "done"
