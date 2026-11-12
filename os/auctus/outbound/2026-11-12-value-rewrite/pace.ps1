param([switch]$Apply)
# Kenneth 2026-11-12: "Pull all, fix, pace". Moves the 60 sendable Auctus drafts into Drafts\Auctus send 1..4
# (15 each, plan in pace.json) so each day's batch is one folder. Never sends. No -Apply = report only.
$ErrorActionPreference = 'Stop'
$S = Split-Path -Parent $MyInvocation.MyCommand.Path
$plan = Get-Content -Raw -Encoding UTF8 (Join-Path $S 'pace.json') | ConvertFrom-Json
$ns = (New-Object -ComObject Outlook.Application).GetNamespace('MAPI')
$drafts = $ns.GetDefaultFolder(16)
$dest = @{}
foreach ($p in $plan.PSObject.Properties) {
  $f = $null; foreach ($x in $drafts.Folders) { if ($x.Name -eq $p.Name) { $f = $x } }
  if (-not $f -and $Apply) { $f = $drafts.Folders.Add($p.Name) }
  foreach ($t in $p.Value) { $dest[$t.ToLower()] = @{ name = $p.Name; folder = $f } }
}
$items = @(); foreach ($it in $drafts.Items) { if ($it.Categories -eq 'Auctus outreach') { $items += $it } }
$n = 0; $miss = 0
foreach ($it in $items) {
  $to = ([string]$it.To).Trim().Trim("'").ToLower()
  if (-not $dest.ContainsKey($to)) { $miss++; Write-Output ("not in plan: " + $to + " | " + $it.Subject); continue }
  if ($Apply) { [void]$it.Move($dest[$to].folder) }
  $n++
}
Write-Output ("moved into send folders: $n  not in plan: $miss  (apply=" + [bool]$Apply + ")")
foreach ($x in $drafts.Folders) { Write-Output ("   " + $x.Name + ": " + $x.Items.Count) }
Write-Output ("outbox: " + $ns.GetDefaultFolder(4).Items.Count)
