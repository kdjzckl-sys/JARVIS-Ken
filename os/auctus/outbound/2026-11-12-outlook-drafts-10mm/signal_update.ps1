param([switch]$Apply)
# Kenneth 2026-11-12: "make sure for the leads there is a strong signal".
# Rewrites the drafts whose lead has a strong dated signal (signal-led opening line) and moves the
# no-signal drafts into Drafts\Auctus hold - no signal, so they can't be sent by mistake.
# Reversible: drag a held draft back to Drafts. NEVER calls .Send(). Without -Apply it only reports.
$ErrorActionPreference = 'Stop'
$S = Split-Path -Parent $MyInvocation.MyCommand.Path
$spec = Get-Content -Raw -Encoding UTF8 (Join-Path $S 'signal-update.json') | ConvertFrom-Json
$ol = New-Object -ComObject Outlook.Application
$ns = $ol.GetNamespace('MAPI')
$drafts = $ns.GetDefaultFolder(16)
$PR_SMTP = 'http://schemas.microsoft.com/mapi/proptag/0x39FE001E'
$holdName = 'Auctus hold - no signal'
$hold = $null
foreach ($f in $drafts.Folders) { if ($f.Name -eq $holdName) { $hold = $f } }
if (-not $hold -and $Apply) { $hold = $drafts.Folders.Add($holdName) }
$upd = @{}; foreach ($u in $spec.update) { $upd[$u.to.ToLower()] = $u }
$hl = @{}; foreach ($h in $spec.hold) { $hl[$h.ToLower()] = $true }
$items = @(); foreach ($it in $drafts.Items) { if ($it.Categories -eq 'Auctus outreach') { $items += $it } }
$nu = 0; $nh = 0
foreach ($it in $items) {
  $to = ''
  foreach ($r in $it.Recipients) { $a = $r.Address; if ($a -notmatch '@') { try { $a = $r.PropertyAccessor.GetProperty($PR_SMTP) } catch {} }; $to = ([string]$a).ToLower() }
  if ($upd.ContainsKey($to)) {
    if ($Apply) { $it.Subject = $upd[$to].subject; $it.Body = $upd[$to].body; $it.Save() }
    $nu++
  } elseif ($hl.ContainsKey($to)) {
    if ($Apply) { [void]$it.Move($hold) }
    $nh++
  }
}
Write-Output ("rewritten: $nu  moved to hold: $nh  (apply=" + [bool]$Apply + ")")
Write-Output ("Auctus drafts left in Drafts: " + (@($drafts.Items | Where-Object { $_.Categories -eq 'Auctus outreach' })).Count)
Write-Output ("outbox: " + $ns.GetDefaultFolder(4).Items.Count)
