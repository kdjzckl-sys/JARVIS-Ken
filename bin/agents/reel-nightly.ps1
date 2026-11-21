# reel-nightly.ps1 — overnight reel drafting, so a finished reel is waiting when
# Kenneth wakes.
#
# THE LOOP (per brand):
#   1. claude -p (headless) drafts ONE reel spec from the brand's live state —
#      faceless, cinematic, on-voice — and writes it to a temp JSON.
#   2. enqueue.mjs (deterministic) renders it with Remotion and drops it into
#      areas/reels/queue/<id>/ with status "rendered".
#   3. Kenneth reviews it in the /reels cockpit pane: approve → semi-manual post,
#      or send feedback → another crack.
#
# SECURITY GATE — this script is GATED OFF by default. It runs agent-authored
# React through Remotion and fetches remote stills; per CLAUDE.md §6 that surface
# must clear an Ultron audit before it fires unattended. It will refuse to draft
# until you pass -Activate (or set JARVIS_REELS_NIGHTLY=1). Until then it logs
# what it WOULD do and exits clean. NOT live-tested end-to-end yet.
#
# Usage (defaults to AUCTUS ONLY — see -Brands below):
#   pwsh -File bin/agents/reel-nightly.ps1                 # gated: dry preview, no drafting
#   pwsh -File bin/agents/reel-nightly.ps1 -Activate       # draft + render ONE auctus reel
#   pwsh -File bin/agents/reel-nightly.ps1 -Activate -Brands altego   # opt in to the manual lane

[CmdletBinding()]
param(
    # DEFAULT IS AUCTUS ONLY (Kenneth, 2026-07-30). Alt. Ego reels are a standing
    # MANUAL lane — Kenneth builds them himself because the Express automation
    # failed; agents support that lane with specs + free-stack assets, they do not
    # render it. Automating altego here would fight that decision, so it is now
    # explicit opt-in: pass -Brands altego (or "auctus","altego") on purpose.
    [ValidateSet("auctus", "altego")]
    [string[]]$Brands = @("auctus"),
    [switch]$Activate,
    [int]$MaxTurns = 30
)

$ErrorActionPreference = "Stop"

# Repo root = two levels up from bin/agents/.
$RepoRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$Enqueue  = Join-Path $RepoRoot "jarvis-reels\enqueue.mjs"
$LogDir   = Join-Path $RepoRoot "runtime\reels"
$Stamp    = Get-Date -Format "yyyy-MM-dd_HHmmss"
if (-not (Test-Path $LogDir)) { New-Item -ItemType Directory -Path $LogDir -Force | Out-Null }
$Log = Join-Path $LogDir "nightly-$Stamp.log"

function Write-Log($msg) {
    $line = "[{0}] {1}" -f (Get-Date -Format "HH:mm:ss"), $msg
    Write-Host $line
    Add-Content -Path $Log -Value $line
}

$gateOpen = $Activate -or ($env:JARVIS_REELS_NIGHTLY -eq "1")
if (-not $gateOpen) {
    Write-Log "GATED: reel-nightly is not activated (pending Ultron audit of the render surface)."
    Write-Log "Would draft + render one reel for: $($Brands -join ', ')."
    Write-Log "Activate with -Activate (or JARVIS_REELS_NIGHTLY=1) ONLY after Ultron clears it."
    exit 0
}

# Per-brand drafting context. The agent reads live state, then writes a spec.
$BrandCtx = @{
    auctus = "areas/auctus/state.md. Voice: ops-exec, quantified, problem-first. Audience: small/mid-market operators."
    altego = "areas/alt-ego/state.md AND areas/alt-ego/marketing-stack.md (the free-first, no-Higgsfield, faceless hard rules are BINDING) AND areas/alt-ego/ig-format-spec.md (IG format rules — hook timing, caption structure, CTA, and explicit rejects — ALL ARE BINDING) AND the reveal->plan->PROVE wedge. Audience: identity/self-development."
}

# Read any cockpit feedback from the past 7 days (changes_requested entries).
# Returns a formatted string of feedback bullets, or empty string if none.
function Get-RecentFeedback {
    param([string]$Brand, [string]$QueueDir)
    $cutoff = (Get-Date).AddDays(-7)
    $bullets = @()
    $dirs = Get-ChildItem -Path $QueueDir -Directory -Filter "$Brand-*" -ErrorAction SilentlyContinue
    foreach ($d in $dirs) {
        $sf = Join-Path $d.FullName "status.json"
        if (-not (Test-Path $sf)) { continue }
        try {
            $s = Get-Content $sf -Raw | ConvertFrom-Json
        } catch { continue }
        if ($s.status -ne "changes_requested") { continue }
        if (-not $s.feedback) { continue }
        # Parse updatedAt to filter by recency
        $updated = $null
        try { $updated = [datetime]::Parse($s.updatedAt) } catch { $updated = $cutoff }
        if ($updated -lt $cutoff) { continue }
        $title = if ($s.title) { $s.title } else { $d.Name }
        $bullets += "- Reel `"$title`": $($s.feedback)"
    }
    return ($bullets -join "`n")
}

$QueueDir = Join-Path $RepoRoot "areas\reels\queue"

$failures = 0
foreach ($brand in $Brands) {
    # Backlog hold (2026-10-09): the same cap the goal loop obeys. When the brand's
    # posting-ready-but-unposted backlog is over it, content-drop.ps1 prints a
    # [HOLD] verdict and this lane skips the brand with that reason in its log,
    # rather than rendering into a pile nobody is posting.
    $dropGate = Join-Path $RepoRoot "bin\loops\gates\content-drop.ps1"
    if (Test-Path $dropGate) {
        $holdOut = (& powershell.exe -NoProfile -ExecutionPolicy Bypass -File $dropGate -Brand $brand 2>&1 | Out-String).Trim()
        if ($holdOut -match '\[HOLD\]') {
            Write-Log "  SKIPPED $brand - $holdOut"
            continue
        }
    }
    Write-Log "drafting $brand reel ..."
    $tempSpec = Join-Path ([System.IO.Path]::GetTempPath()) "reel-$brand-$Stamp.json"

    # Pull cockpit feedback (may be empty on the first run)
    $feedbackCtx = Get-RecentFeedback -Brand $brand -QueueDir $QueueDir
    $feedbackBlock = if ($feedbackCtx) {
        @"

FEEDBACK FROM KENNETH'S REVIEW PANE (last 7 days — incorporate into hook + card choices):
$feedbackCtx
Apply this feedback: adjust hook framing, card depth, or format as directed. Do NOT repeat a hook structure Kenneth already flagged.
"@
    } else { "" }

    $prompt = @"
You are drafting ONE short-form vertical reel for the brand "$brand".

Read $($BrandCtx[$brand]) Pick one timely, specific, on-wedge topic — not generic.
$feedbackBlock
Produce a reel spec that EXACTLY matches the schema in jarvis-reels/src/schema.ts:
- brand: "$brand"
- hook: the scroll-stopper, one line, <= ~9 words
- cards: 1-6 items, each { text, sub?, imagePrompt? }. One idea per card. imagePrompt
  is an optional free background still — a cinematic, dark, minimal SUBJECT only,
  NO text in the image and NO real or recognizable human faces.
- outro: closing line / CTA
- caption: the post caption in Kenneth's voice
- hashtags: 3-6, on-platform

Rules: faceless, premium/cinematic/minimal, dark, finance-native and tight. No hype,
no emoji spam, no Higgsfield, commercial-safe imagery only.

WRITE the spec as raw JSON (no markdown fence) to this exact path, then STOP:
  $tempSpec
Do not render anything. Do not post anything. Output only a one-line confirmation.
"@

    # COST LEDGER. The spec-drafting call's output is discarded (the agent writes
    # the spec to $tempSpec), so switching to --output-format json inside the lib
    # costs nothing and buys the cost envelope this call was throwing away.
    $ledgerLib = Join-Path $PSScriptRoot "..\lib\usage-ledger.ps1"
    if (Test-Path $ledgerLib) {
        . $ledgerLib
        try {
            Push-Location $RepoRoot
            Invoke-ClaudeLedgered -Prompt $prompt -Agent "pagani" -Lane "reel" `
                -MaxTurns $MaxTurns -SkipPermissions -RepoRoot $RepoRoot `
                -LedgerExtra @{ brand = $brand } | Out-Null
        } finally { Pop-Location }
    } else {
        Write-Host "WARN: usage-ledger.ps1 not found; reel spend will NOT be ledgered."
        $claudeArgs = @("-p", "--max-turns", $MaxTurns.ToString(), "--dangerously-skip-permissions",
                        "--disallowedTools", "mcp__claude_ai_Higgsfield,mcp__claude_ai_Higgsfield__*")   # fleet deny floor (bin/lib/fleet-deny.json)
        $prevEAP = $ErrorActionPreference
        $ErrorActionPreference = "Continue"
        try {
            Push-Location $RepoRoot
            # RG5-P1-1: the fallback carries the guard hook too; no hook = throw, nothing runs.
            $rnGuard = @(); try { . (Join-Path (Split-Path -Parent $PSScriptRoot) 'loops\guard-settings.ps1'); $rnGuard = @(Get-GuardSettingsArgs -Deny @('mcp__claude_ai_Higgsfield', 'mcp__claude_ai_Higgsfield__*')) } catch { $rnGuard = @() }
            if ($rnGuard.Count -ne 2) { throw 'refused: no guard hook (bin/loops/guard-settings.ps1)' }
            $claudeArgs += $rnGuard
            $null = $prompt | & claude @claudeArgs 2>&1 | Out-String
        } finally {
            Pop-Location
            $ErrorActionPreference = $prevEAP
        }
    }

    if (-not (Test-Path $tempSpec)) {
        Write-Log "  FAILED: agent did not write a spec for $brand"
        $failures++
        continue
    }

    Write-Log "  enqueue + render $brand ..."
    Push-Location $RepoRoot
    try {
        $id = & node $Enqueue $tempSpec "--platforms=linkedin,instagram" 2>&1 | Select-Object -Last 1
    } finally {
        Pop-Location
        Remove-Item $tempSpec -Force -ErrorAction SilentlyContinue
    }

    if ($LASTEXITCODE -eq 0) {
        Write-Log "  queued $brand reel -> $id"
    } else {
        Write-Log "  FAILED: render/enqueue for $brand (exit $LASTEXITCODE)"
        $failures++
    }
}

Write-Log "done. $($Brands.Count - $failures)/$($Brands.Count) reels queued for review in the /reels pane."
exit ([int]($failures -gt 0))
