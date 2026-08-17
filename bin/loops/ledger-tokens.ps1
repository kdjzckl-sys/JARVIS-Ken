# ledger-tokens.ps1 - measure what each lessons ledger costs an agent, per run.
# LEARNING-SPEC Phase 2, acceptance item 5: "stays under a stated cap (measure with
# count_tokens, not estimate)".
#
# THE CAP, STATED: 1,500 input tokens per ledger. A ledger rides in the prompt of
# EVERY run of its agent, so it is a standing tax, not a one-off. At 12 lessons that
# is ~125 tokens of budget each - enough for a concrete falsifiable rule with its
# evidence clause, and not enough for an essay. A ledger over the cap is a signal the
# cap should evict, not that the cap should rise.
#
# WHY IT REFUSES TO GUESS. There is no chars/4 fallback in here. The acceptance says
# measure, and a number labelled "measured" that was actually estimated is worse than
# no number - it is the same class as a proxy outcome recorded without its label. If
# no key is present this exits 2 and says so.
#
# count_tokens is a FREE endpoint - it bills nothing, so running this costs $0.
# Requires ANTHROPIC_API_KEY. `claude` CLI subscription auth cannot reach it.
#
#   $env:ANTHROPIC_API_KEY = '<key>'
#   powershell -NoProfile -ExecutionPolicy Bypass -File ledger-tokens.ps1
[CmdletBinding()]
param(
  [string]$LessonDir = "",
  [int]$Cap = 1500,
  [string]$Model = "claude-sonnet-5"
)
$ErrorActionPreference = "Stop"
. (Join-Path $PSScriptRoot "lib\ledger-lib.ps1")
if (-not $LessonDir) { $LessonDir = Join-Path $PSScriptRoot "lessons" }

if (-not $env:ANTHROPIC_API_KEY) {
  Write-Output "ledger-tokens: NO MEASUREMENT TAKEN - ANTHROPIC_API_KEY is not set."
  Write-Output ""
  Write-Output "  This script will not substitute a chars/4 estimate. The acceptance item"
  Write-Output "  says measure, and an estimate wearing a measurement's label is the exact"
  Write-Output "  failure this layer exists to stop."
  Write-Output ""
  Write-Output "  To measure (count_tokens is free, it bills nothing):"
  Write-Output "    `$env:ANTHROPIC_API_KEY = '<key>'"
  Write-Output "    powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\ledger-tokens.ps1"
  exit 2
}

function Measure-Tokens {
  param([string]$Text)
  $body = @{
    model    = $Model
    messages = @(@{ role = "user"; content = $Text })
  } | ConvertTo-Json -Depth 6 -Compress
  $headers = @{
    "x-api-key"         = $env:ANTHROPIC_API_KEY
    "anthropic-version" = "2023-06-01"
    "content-type"      = "application/json"
  }
  # FAIL CLEANLY, NOT WITH A STACK TRACE. Under $ErrorActionPreference='Stop' a bad key
  # or a network blip throws a raw WebException from inside the per-ledger loop - after
  # some ledgers have already been measured, so the run half-completes and reports
  # nothing usable. An auth failure is an ops problem with an obvious fix; say so.
  try {
    $r = Invoke-RestMethod -Method Post -Uri "https://api.anthropic.com/v1/messages/count_tokens" `
          -Headers $headers -Body ([System.Text.Encoding]::UTF8.GetBytes($body))
    return [int]$r.input_tokens
  } catch {
    $msg = $_.Exception.Message
    if ($_.ErrorDetails -and $_.ErrorDetails.Message) {
      try { $msg = (($_.ErrorDetails.Message | ConvertFrom-Json).error.message) } catch { $msg = $_.ErrorDetails.Message }
    }
    Write-Output ""
    Write-Output ("ledger-tokens: MEASUREMENT ABORTED - count_tokens rejected the request: {0}" -f $msg)
    Write-Output "  Nothing was measured. Check ANTHROPIC_API_KEY, then re-run."
    Write-Output "  (No estimate is substituted - see the header.)"
    exit 3
  }
}

$rows = @()
foreach ($f in (Get-ChildItem -LiteralPath $LessonDir -Filter '*.md' -File | Sort-Object Name)) {
  $led  = Read-Ledger $f.FullName
  # Measure the AGENT'S VIEW, not the file: retired lessons and header prose that the
  # agent never receives must not be charged to the per-run cost.
  $view = Get-LedgerPrompt $led
  if (-not $view) { continue }
  $tok  = Measure-Tokens $view
  $rows += [pscustomobject]@{
    Ledger = $f.Name
    Active = $led.Active.Count
    Tokens = $tok
    PerLesson = if ($led.Active.Count) { [math]::Round($tok / $led.Active.Count) } else { 0 }
    Over   = ($tok -gt $Cap)
  }
}

Write-Output ("ledger-tokens: cap {0} input tokens per ledger per run (model {1})" -f $Cap, $Model)
Write-Output ""
Write-Output ("{0,-30} {1,6} {2,8} {3,10}  {4}" -f "LEDGER","ACTIVE","TOKENS","PER-LESSON","STATUS")
foreach ($r in $rows) {
  Write-Output ("{0,-30} {1,6} {2,8} {3,10}  {4}" -f $r.Ledger, $r.Active, $r.Tokens, $r.PerLesson, $(if ($r.Over) { "OVER CAP" } else { "ok" }))
}
$total = ($rows | Measure-Object Tokens -Sum).Sum
Write-Output ""
Write-Output ("total across {0} ledger(s): {1} token(s); worst {2}" -f $rows.Count, $total, (($rows | Sort-Object Tokens -Descending | Select-Object -First 1).Tokens))
$over = @($rows | Where-Object { $_.Over })
if ($over.Count -gt 0) {
  Write-Output ("{0} ledger(s) OVER the cap - lower -Cap on curate.ps1 for those lanes." -f $over.Count)
  exit 1
}
exit 0
