param([switch]$Apply)
# Kenneth 2026-11-12: "create a brand new signature for my emails regard auctus work on my outlook email".
# The "Auctus" signature lives in %APPDATA%\Microsoft\Signatures (Auctus.htm / Auctus.txt). It is NOT set
# as the account default, because the SHU account also carries school mail. This script puts the same
# signature into the plain-text Auctus outreach drafts in Drafts by expanding the compliance footer line.
# The postal address and the unsubscribe line stay, as the law requires. Never sends. No -Apply = report only.
$ErrorActionPreference = 'Stop'
$old = 'Auctus Systems & Ops, 923 Garden St, Apt 2, Hoboken, NJ 07030'
$new = "Kenneth Lionel`r`nFounder, Auctus Systems & Ops`r`nAI consultancy for small and mid-market firms`r`nauctussystemsops.com`r`n923 Garden St, Apt 2, Hoboken, NJ 07030"
$ns = (New-Object -ComObject Outlook.Application).GetNamespace('MAPI')
$drafts = $ns.GetDefaultFolder(16)
$items = @(); foreach ($it in $drafts.Items) { if ($it.Categories -eq 'Auctus outreach') { $items += $it } }
$n = 0; $skip = 0; $done = 0
foreach ($it in $items) {
  $b = [string]$it.Body
  if ($b.Contains('AI consultancy for small and mid-market firms')) { $done++; continue }
  if (-not $b.Contains($old)) { $skip++; Write-Output ("no footer line: " + $it.To); continue }
  if ($Apply) { $it.Body = $b.Replace($old, $new); $it.Save() }
  $n++
}
Write-Output ("signed: $n  already signed: $done  skipped: $skip  (apply=" + [bool]$Apply + ")  outbox: " + $ns.GetDefaultFolder(4).Items.Count)
