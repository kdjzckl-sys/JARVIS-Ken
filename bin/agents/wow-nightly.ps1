# wow-nightly.ps1 — the full WOW Brand nightly chain, end to end.
#
#   source (bmw, NY, NEW only) -> merge -> package (cruise) -> load to Neon -> report
#
# NEON (project "WOW Brand Cockpit") is the store the team's cockpit reads. leads.csv on
# disk is the local accumulator and is BOTH an input and an output of the merge — see the
# carry-forward block in bin/loops/wow-merge.py. Draft-only — nothing is ever sent.
#
# Agent steps use `claude -p` headless (same primitive as reel-nightly.ps1). The
# deterministic steps (merge/load/gate/report) are plain Python/Node/PowerShell.
#
# The LOAD step needs DATABASE_URL in areas/internships/wow-brand/.env.local. Without it
# the chain still sources + packages, but nothing reaches the team and the log says so
# with a WARN — that skip ran unnoticed for four weeks and is the failure to watch for.
#
# Usage:
#   pwsh -File bin/agents/wow-nightly.ps1                          # full live run
#   pwsh -File bin/agents/wow-nightly.ps1 -DryRun                  # spine only, no agents
#   pwsh -File bin/agents/wow-nightly.ps1 -Verticals automotive -PerVertical 3   # scoped
[CmdletBinding()]
param(
  # Slugs must match areas/internships/wow-brand/verticals.json (the canonical taxonomy).
  # Default stays the original three broad buckets so nightly token cost is unchanged;
  # source the premium/lifestyle + founder verticals on demand, e.g.
  #   -Verticals fashion,jewelry,cafe,hospitality,founder -PerVertical 8
  [ValidateSet("automotive","services","retail","fashion","footwear","handbags","eyewear",
               "jewelry","watches","perfume","giftware","stationery","cafe","hospitality","founder")]
  [string[]]$Verticals = @("automotive","retail","services"),
  [int]$PerVertical = 12,
  [int]$MaxTurns = 60,
  [switch]$DryRun
)
$ErrorActionPreference = "Stop"

$RepoRoot = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$Area     = Join-Path $RepoRoot "areas\internships\wow-brand"
$Merge    = Join-Path $RepoRoot "bin\loops\wow-merge.py"
$Loader   = Join-Path $RepoRoot "bin\wow-neon.js"
$Gate     = Join-Path $RepoRoot "bin\loops\gates\wow-podcast-outbound.ps1"
$Known    = Join-Path $Area "known-businesses.txt"
$LeadsCsv = Join-Path $Area "leads.csv"      # local exclusion source (see step 1)
$LogDir   = Join-Path $RepoRoot "runtime\wow"
$Stamp    = Get-Date -Format "yyyy-MM-dd_HHmmss"
if (-not (Test-Path $LogDir)) { New-Item -ItemType Directory -Path $LogDir -Force | Out-Null }
$Log = Join-Path $LogDir "nightly-$Stamp.log"

function Write-Log($msg) {
  $line = "[{0}] {1}" -f (Get-Date -Format "HH:mm:ss"), $msg
  Write-Host $line; Add-Content -Path $Log -Value $line
}

# --- config from .env.local ---
$env2 = @{}
$envFile = Join-Path $Area ".env.local"
if (Test-Path $envFile) {
  foreach ($ln in Get-Content $envFile) {
    if ($ln -match '^\s*#') { continue }
    if ($ln -match '^\s*([A-Z0-9_]+)\s*=\s*(.*)\s*$') { $env2[$Matches[1]] = $Matches[2].Trim() }
  }
}
# The store is NEON, not Supabase (migrated 2026-07-19; the loader followed on
# 2026-08-04). One DATABASE_URL replaces SUPABASE_URL + SUPABASE_SERVICE_KEY.
$DbUrl = $env2["DATABASE_URL"]
$HasDb = [bool]$DbUrl
$NeonHost = if ($HasDb) { ([Uri]$DbUrl).Host } else { "" }

# Neon's SQL-over-HTTP endpoint, so this script needs no psql and no node_modules
# (both get wiped by a repo restore). TLS 1.2 is forced because PS 5.1 can still
# negotiate 1.0 by default, which Neon refuses.
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
function Invoke-NeonSql($query) {
  $body = @{ query = $query; params = @() } | ConvertTo-Json -Compress
  Invoke-RestMethod -Method Post -Uri "https://$NeonHost/sql" `
    -Headers @{ "neon-connection-string" = $DbUrl } `
    -ContentType "application/json" -Body $body -TimeoutSec 60
}

Write-Log "=== WOW nightly start === verticals=$($Verticals -join ',') per=$PerVertical dryrun=$DryRun db=$HasDb"

# --- 1. build the exclusion list (so we source NEW leads) ---
#
# Neon is the accumulator, but it is NOT the only record of what we already
# have: leads.csv on disk carries every business ever merged. Falling back to it
# is what stops the pipeline spinning.
#
# THE BUG THIS FIXES (2026-07-29): with no DB key this branch skipped the
# exclusion list entirely and relied on "the loader upsert dedupes by slug" -
# but the loader is the DB step, which is also skipped without a key. So
# nothing deduped across runs. Each night the sourcing agent was handed no
# exclusions, re-found the same obvious top-12 businesses per vertical, and the
# merge collapsed them back to the same 36 rows. The gate sat at 31/40 for
# weeks while every run reported success. Same class of failure as the cockpit
# 500ing on /api/leads: a remote store went away and the local copy that could
# have answered was never consulted.
$knownNames = @()
if ($HasDb) {
  try {
    $r = Invoke-NeonSql "select business from wow_leads where user_id is null"
    $knownNames = @($r.rows | ForEach-Object { $_.business } | Where-Object { $_ })
    Write-Log "exclusion list: $($knownNames.Count) businesses already in Neon"
  } catch { Write-Log "WARN: could not read Neon for exclusion list ($($_.Exception.Message)); falling back to local" }
}
# Always union the LOCAL leads.csv. It is authoritative for anything staged on
# disk and harmless when Neon already returned the same names.
if (Test-Path $LeadsCsv) {
  try {
    $localNames = @(Import-Csv -Path $LeadsCsv | ForEach-Object { $_.business } | Where-Object { $_ })
    $before = $knownNames.Count
    $knownNames = @($knownNames + $localNames | Where-Object { $_ } | Sort-Object -Unique)
    Write-Log ("exclusion list: +{0} from local leads.csv -> {1} total" -f ($knownNames.Count - $before), $knownNames.Count)
  } catch { Write-Log "WARN: could not read $LeadsCsv for exclusion list ($($_.Exception.Message))" }
}
if ($knownNames.Count -gt 0) {
  Set-Content -Path $Known -Value ($knownNames -join "`n") -Encoding UTF8
  Write-Log "exclusion list written -> $Known"
} else {
  Write-Log "exclusion list EMPTY - first run, or leads.csv unreadable. Sourcing unconstrained."
}

# COST LEDGER. Every step of the nightly (source / verify / draft, per vertical)
# runs through here, discards the output, and until 2026-08-17 recorded nothing in
# runtime/agent-usage.log -- so the WOW lane's overnight burn was entirely invisible
# to /usage. The label becomes the ledger lane, so each step is separable.
$LedgerLib = Join-Path $PSScriptRoot "..\lib\usage-ledger.ps1"
if (Test-Path $LedgerLib) { . $LedgerLib } else { Write-Log "WARN: usage-ledger.ps1 not found; nightly spend will NOT be ledgered." }

function Invoke-ClaudeHeadless($prompt, $label) {
  if ($DryRun) { Write-Log "  [dry-run] would run claude -p: $label"; return }
  if (Get-Command Invoke-ClaudeLedgered -ErrorAction SilentlyContinue) {
    try {
      Push-Location $RepoRoot
      $lane = ($label -replace '[^A-Za-z0-9]+','-').Trim('-').ToLower()
      if (-not $lane) { $lane = "nightly" }
      $c = Invoke-ClaudeLedgered -Prompt $prompt -Agent "wow" -Lane $lane `
             -MaxTurns $MaxTurns -SkipPermissions -RepoRoot $RepoRoot
      if ($c.IsError) { Write-Log "  claude reported an error on '$label' (cost still ledgered)" }
    } finally { Pop-Location }
    return
  }
  $prev = $ErrorActionPreference; $ErrorActionPreference = "Continue"
  try {
    Push-Location $RepoRoot
    # RG5-P1-1: the fallback carries the guard hook too; no hook = throw, nothing runs.
    $wnGuard = @(); try { . (Join-Path (Split-Path -Parent $PSScriptRoot) 'loops\guard-settings.ps1'); $wnGuard = @(Get-GuardSettingsArgs -Deny @('mcp__claude_ai_Higgsfield', 'mcp__claude_ai_Higgsfield__*')) } catch { $wnGuard = @() }
    if ($wnGuard.Count -ne 2) { throw 'refused: no guard hook (bin/loops/guard-settings.ps1)' }
    $null = $prompt | & claude -p --max-turns $MaxTurns.ToString() --dangerously-skip-permissions --disallowedTools $(if (Get-Command Get-FleetDenyArg -ErrorAction SilentlyContinue) { Get-FleetDenyArg } else { 'mcp__claude_ai_Higgsfield,mcp__claude_ai_Higgsfield__*' }) @wnGuard 2>&1 | Out-String
  } finally { Pop-Location; $ErrorActionPreference = $prev }
}

# --- 2. SOURCE (bmw prompt, per vertical, NY-only, NEW only) ---
# vertical -> search terms. Built-in fallback for the original three, then overlaid
# from the canonical taxonomy (verticals.json) so new verticals need no code change here.
$vLabels = @{ automotive = "car washes, auto repair, detailing, tire, body shops, mechanics";
              retail = "clothing/specialty retail, restaurants/cafes/bakeries, salons/barbers, gyms/fitness, spas";
              services = "HVAC, plumbing, electrical, landscaping, cleaning, contractors, movers, pest control, roofing" }
$taxFile = Join-Path $Area "verticals.json"
if (Test-Path $taxFile) {
  try {
    $tax = Get-Content $taxFile -Raw -Encoding UTF8 | ConvertFrom-Json
    foreach ($g in $tax.groups) { foreach ($v in $g.verticals) { if ($v.terms) { $vLabels[$v.slug] = $v.terms } } }
  } catch { Write-Log "WARN: could not parse verticals.json ($($_.Exception.Message)); using built-in labels" }
}
foreach ($v in $Verticals) {
  $csv = Join-Path $Area "leads-$v.csv"
  $srcPrompt = @"
You are a lead-sourcing agent for WOW Brand, a company running an in-house PODCAST featuring
small-business owners + entrepreneurs. Find NEW guest prospects: owner-operated small/medium
businesses in NEW YORK ONLY (NYC five boroughs + Long Island + Westchester + Hudson Valley; NO New
Jersey), vertical = $v ($($vLabels[$v])). The guest must be the OWNER/founder. Prefer an active
Instagram presence.

EXCLUDE any business already sourced: read '$Known' (one business name per line) and do NOT return
any business on that list. Return only NEW ones.

For each lead, VERIFIED (no fabricated contacts; public data only): business, owner full name+title,
a direct phone that reaches the owner, email (blank if none published), instagram handle (if any),
ig_followers (if visible), city+state (must be NY), a specific findable HOOK (why they'd be a great
podcast guest), confidence (high|med).

Target ~$PerVertical NEW verified leads. Quality over padding; no fabrication.

WRITE a CSV to this exact path, overwriting it, then STOP:
  $csv
Header row EXACTLY:
rank,business,owner,title,phone,email,ig_handle,ig_followers,city,vertical,hook,confidence,source
Quote any field containing a comma. vertical must be "$v". Output only a one-line confirmation.
"@
  Write-Log "source: $v ..."
  Invoke-ClaudeHeadless $srcPrompt "source-$v"
  if (-not $DryRun) {
    if (Test-Path $csv) { $n = (@(Import-Csv $csv)).Count; Write-Log "  sourced $n rows -> leads-$v.csv" }
    else { Write-Log "  WARN: no leads-$v.csv produced" }
  }
}

# --- 3. MERGE ---
Write-Log "merge ..."
if (-not $DryRun) { & python $Merge 2>&1 | ForEach-Object { Write-Log "  $_" } }
else { & python $Merge 2>&1 | ForEach-Object { Write-Log "  $_" } }   # merge is safe to run in dry-run

# --- 4. PACKAGE (cruise prompt, per vertical) ---
foreach ($v in $Verticals) {
  $pkgPrompt = @"
You are a cruise (outbound copy) agent for WOW Brand's podcast guest acquisition. The offer to each
prospect is a FREE guest feature promoting THEIR business (exposure) — never a service sale.
Draft-only; nothing sends.

Read '$Area\leads.csv'. For EACH row where vertical == '$v' AND no file yet exists at
'$Area\outreach\<outreach_slug>.md', write that file (filename = the row's exact outreach_slug):
1. Header: business | owner (title) | city | phone | email or IG | confidence.
2. The hook (copy the row's hook verbatim).
3. ## Invite — if email present: a cold EMAIL (Subject + ~120-160w body), hook-first, WIIFM (free
   podcast feature, they keep the clips), CTA a 10-min call. If no email but an ig_handle: an
   Instagram DM (~60-90w). If neither: a phone-first opener note.
4. ## Phone follow-up script — booking call (~150-220w): opener naming the hook, the ask, 2
   objections + responses, a close that books a taping slot.
5. Final line: > Draft only - a human sends the invite and makes the call. Verify the phone first.
Warm, specific, founder-tone, no template smell, no fabricated facts, never invent an email.
Output only a one-line confirmation when done.
"@
  Write-Log "package: $v ..."
  Invoke-ClaudeHeadless $pkgPrompt "package-$v"
}

# re-merge so newly-written outreach files flip status -> packaged
Write-Log "merge (post-package) ..."
& python $Merge 2>&1 | ForEach-Object { Write-Log "  $_" }

# --- 5. LOAD to Neon (accumulates; this is what the team's cockpit reads) ---
#
# Skipped silently from 2026-07-08 to 2026-08-04: it required a SUPABASE_SERVICE_KEY
# that was never supplied, and by 07-19 the store had moved to Neon, so the key
# would have loaded into a decommissioned project anyway. Four weeks of nightly
# output never left this box. If this step ever starts skipping again, that is the
# whole pipeline going dark - it is a WARN, not an info line.
if ($HasDb) {
  Write-Log "load -> Neon ..."
  if (-not $DryRun) { & node $Loader 2>&1 | ForEach-Object { Write-Log "  $_" } }
  else { Write-Log "  [dry-run] would run node wow-neon.js" }
} else {
  Write-Log "WARN SKIP load: no DATABASE_URL in .env.local. Tonight's leads are staged"
  Write-Log "  locally and the team's cockpit will NOT see them."
}

# --- 6. REPORT ---
Write-Log "gate (local batch checkpoint) ..."
& powershell -NoProfile -ExecutionPolicy Bypass -File $Gate -Target 40 2>&1 | ForEach-Object { Write-Log "  $_" }
if ($HasDb) {
  try {
    # The team-facing number. The gate above counts the LOCAL batch; this counts
    # what the cockpit actually serves. They diverged for four weeks and only this
    # line would have shown it.
    $r = Invoke-NeonSql "select count(*)::int as n from wow_leads where user_id is null"
    Write-Log "Neon wow_leads master pool: $($r.rows[0].n)"
  } catch { Write-Log "WARN: could not read Neon total ($($_.Exception.Message))" }
}
Write-Log "=== WOW nightly done ==="
