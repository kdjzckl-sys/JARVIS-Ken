param([switch]$Apply)
# Kenneth 2026-11-13: "frame the website and instagram and everything else Auctus as an AI consultancy".
# Unsent Auctus drafts: footer line "AI operations for small and mid-market firms" -> "AI consultancy for small and
# mid-market firms", and the identity line "... Auctus Systems & Ops in Hoboken." -> "..., an AI consultancy in Hoboken."
# Scope: Drafts (category "Auctus outreach") and every Drafts subfolder whose name starts with "Auctus".
# The Outbox is never touched (submitted items lose their category; pulling them back is a separate, asked-for step).
# Guarded: only the exact old strings are replaced. The identity change is skipped if it would push the text
# above the signature past the 120-word voice limit. Never sends. No -Apply = report only.
# Rollback: rollback-<stamp>.json holds every changed draft's EntryID and old body.
$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
# 2026-11-14: Kenneth chose "mid-market" (targeting $10M+ firms), so both earlier footers move to the new line.
$footOlds = @('AI operations for small and mid-market firms', 'AI consultancy for small and mid-market firms')
$footNew = 'AI consultancy for mid-market companies'
$ident = @(
  @('I run Auctus Systems & Ops in Hoboken.', 'I run Auctus Systems & Ops, an AI consultancy in Hoboken.'),
  @('founder of Auctus Systems & Ops in Hoboken.', 'founder of Auctus Systems & Ops, an AI consultancy in Hoboken.'),
  @('from Auctus Systems & Ops in Hoboken.', 'from Auctus Systems & Ops, an AI consultancy in Hoboken.')
)
function WordsAbove([string]$b) {
  $top = ($b -split "(\r?\n)--(\r?\n)")[0]
  return @($top -split '\s+' | Where-Object { $_ -ne '' }).Count
}

$ol = New-Object -ComObject Outlook.Application
$ns = $ol.GetNamespace('MAPI')
$drafts = $ns.GetDefaultFolder(16)
$mode = $ns.Stores | ForEach-Object { $_ } | Select-Object -First 1
$folders = @($drafts)
foreach ($f in $drafts.Folders) { if ($f.Name -like 'Auctus*') { $folders += $f } }

$rollback = @(); $stats = @{ foot = 0; ident = 0; identSkippedWords = 0; already = 0; untouched = 0 }
$perFolder = @()
foreach ($f in $folders) {
  $n = 0
  $items = @(); foreach ($it in $f.Items) { $items += $it }
  foreach ($it in $items) {
    if ($it.Class -ne 43) { continue }                       # MailItem only
    $isTop = ($f.EntryID -eq $drafts.EntryID)
    if ($isTop -and $it.Categories -ne 'Auctus outreach') { continue }
    $b = [string]$it.Body
    $nb = $b
    foreach ($fo in $footOlds) { if ($nb.Contains($fo)) { $nb = $nb.Replace($fo, $footNew); $stats.foot++ } }
    foreach ($pair in $ident) {
      if ($nb.Contains($pair[0]) -and -not $nb.Contains($pair[1])) {
        $try = $nb.Replace($pair[0], $pair[1])
        if ((WordsAbove $try) -le 120) { $nb = $try; $stats.ident++ } else { $stats.identSkippedWords++; Write-Output ("ident kept (would pass 120 words): " + $it.To) }
        break
      }
    }
    if ($nb -eq $b) {
      if ($b.Contains($footNew) -or $b.Contains('an AI consultancy in Hoboken')) { $stats.already++ } else { $stats.untouched++ }
      continue
    }
    $rollback += [pscustomobject]@{ folder = $f.Name; entry = $it.EntryID; to = $it.To; subject = $it.Subject; old_body = $b }
    if ($Apply) { $it.Body = $nb; $it.Save() }
    $n++
  }
  $perFolder += ("{0}: {1} changed of {2}" -f $f.Name, $n, $f.Items.Count)
}
if ($Apply -and $rollback.Count) {
  $stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
  $rollback | ConvertTo-Json -Depth 3 | Out-File -Encoding utf8 (Join-Path $here "rollback-$stamp.json")
}
$perFolder | ForEach-Object { Write-Output $_ }
Write-Output ("footer lines: {0}  identity lines: {1}  identity kept for length: {2}  already done: {3}  no match: {4}  (apply={5})" -f `
  $stats.foot, $stats.ident, $stats.identSkippedWords, $stats.already, $stats.untouched, [bool]$Apply)
Write-Output ("outbox items (not touched): " + $ns.GetDefaultFolder(4).Items.Count + "   exchange mode: " + $ns.ExchangeConnectionMode)
