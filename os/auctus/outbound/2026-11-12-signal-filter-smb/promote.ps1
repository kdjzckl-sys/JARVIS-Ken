param([switch]$Apply)
# Kenneth 2026-11-12: "make sure for the leads there is a strong signal".
# A held draft whose lead later turns up a STRONG dated signal (held-signal-pass) gets its line after the
# intro swapped for that signal, then moves from Drafts\Auctus hold - no signal back into Drafts.
# Reads promote.json {promote:[{to,subject,body,expect}]}. `expect` = the line being replaced; a draft
# that no longer contains it was hand-edited and is left alone. NEVER calls .Send(). No -Apply = report only.
$ErrorActionPreference = 'Stop'
$S = Split-Path -Parent $MyInvocation.MyCommand.Path
$spec = Get-Content -Raw -Encoding UTF8 (Join-Path $S 'promote.json') | ConvertFrom-Json
$ns = (New-Object -ComObject Outlook.Application).GetNamespace('MAPI')
$drafts = $ns.GetDefaultFolder(16)
$hold = $null
foreach ($f in $drafts.Folders) { if ($f.Name -eq 'Auctus hold - no signal') { $hold = $f } }
if (-not $hold) { throw 'hold folder not found' }
$p = @{}; foreach ($u in $spec.promote) { $p[$u.to.ToLower()] = $u }
function Flat([string]$t) { return (($t -replace '\s+', ' ').Trim()) }
$items = @(); foreach ($it in $hold.Items) { $items += $it }
$n = 0; $k = 0; $seen = @{}
foreach ($it in $items) {
  $to = ([string]$it.To).Trim().Trim("'").ToLower()
  if (-not $p.ContainsKey($to)) { continue }
  $seen[$to] = $true
  $exp = [string]$p[$to].expect
  if ($exp -and -not (Flat $it.Body).Contains((Flat $exp))) { Write-Output "skip (hand-edited): $to"; $k++; continue }
  if ($Apply) {
    $it.Subject = $p[$to].subject; $it.Body = $p[$to].body; $it.Save()
    [void]$it.Move($drafts)
  }
  $n++
}
foreach ($t in $p.Keys) { if (-not $seen.ContainsKey($t)) { Write-Output "not in hold folder: $t" } }
Write-Output ("promoted: $n  skipped hand-edited: $k  (apply=" + [bool]$Apply + ")")
Write-Output ("Auctus drafts in Drafts: " + (@($drafts.Items | Where-Object { $_.Categories -eq 'Auctus outreach' })).Count + "  in hold: " + $hold.Items.Count)
Write-Output ("outbox: " + $ns.GetDefaultFolder(4).Items.Count)
