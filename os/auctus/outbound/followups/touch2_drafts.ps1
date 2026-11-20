param([string]$File, [switch]$Create)
# Saves follow-up replies as DRAFTS inside the original SHU Outlook thread (Reply-All on the sent message,
# found by EntryID, recipients reset to the one lead address, category 'Follow-up touch 2').
# NEVER calls .Send(): Kenneth reads and sends each one by hand. Without -Create it only reports.
# Idempotent: skips an address already in touch2-drafted.json, or whose thread already holds an unsent draft.
#   powershell -NoProfile -File os\auctus\outbound\followups\touch2_drafts.ps1            # report
#   powershell -NoProfile -File os\auctus\outbound\followups\touch2_drafts.ps1 -Create    # save drafts
$ErrorActionPreference = 'Stop'
$S = Split-Path -Parent $MyInvocation.MyCommand.Path
if (-not $File) { $File = Join-Path $S 'touch2-drafts.json' }
$CAT = 'Follow-up touch 2'
$data = (Get-Content -Raw -Encoding UTF8 $File).TrimStart([char]0xFEFF) | ConvertFrom-Json
$ledgerPath = Join-Path $S 'touch2-drafted.json'
$ledger = [ordered]@{}
if (Test-Path $ledgerPath) {
  $raw = (Get-Content -Raw -Encoding UTF8 $ledgerPath).TrimStart([char]0xFEFF)
  if ($raw.Trim()) { ($raw | ConvertFrom-Json).PSObject.Properties | ForEach-Object { $ledger[$_.Name] = $_.Value } }
}
function To-Html([string]$t) {
  $e = $t.Replace('&', '&amp;').Replace('<', '&lt;').Replace('>', '&gt;')
  $paras = $e -split "`n`n" | ForEach-Object { '<p style="margin:0 0 11pt 0">' + ($_ -replace "`n", '<br>') + '</p>' }
  '<div style="font-family:Calibri,Arial,sans-serif;font-size:11pt">' + ($paras -join '') + '</div>'
}
$ol = New-Object -ComObject Outlook.Application
$ns = $ol.GetNamespace('MAPI')
$store = $ns.Stores | Where-Object { $_.DisplayName -like '*student.shu.edu*' } | Select-Object -First 1
if (-not $store) { Write-Output 'NO SHU STORE: nothing drafted'; exit 1 }
$draftsFolder = $store.GetDefaultFolder(16)
$made = 0
foreach ($d in @($data.drafts)) {
  $to = $d.to.ToLower()
  if ($ledger.Contains($to)) { Write-Output "skip  $to  already drafted $($ledger[$to].at)"; continue }
  try { $orig = $ns.GetItemFromID($d.entry_id, $store.StoreID) } catch { Write-Output "MISS  $to  original not found by EntryID"; continue }
  $conv = $orig.ConversationID
  $open = $null
  foreach ($x in $draftsFolder.Items) { if ($x.Class -eq 43 -and $x.ConversationID -eq $conv) { $open = $x; break } }
  if ($open) { Write-Output "skip  $to  thread already has an unsent draft ($($open.Subject))"; continue }
  if (-not $Create) { Write-Output "would draft  $to  RE: $($orig.Subject)"; continue }
  $r = $orig.ReplyAll()
  for ($i = $r.Recipients.Count; $i -ge 1; $i--) { $r.Recipients.Remove($i) }
  $rc = $r.Recipients.Add($d.to); $rc.Type = 1
  [void]$r.Recipients.ResolveAll()
  $body = ($d.body -replace "`r", '')
  if ($r.HTMLBody) {
    $html = To-Html $body
    $m = [regex]::Match($r.HTMLBody, '<body[^>]*>', 'IgnoreCase')
    if ($m.Success) { $r.HTMLBody = $r.HTMLBody.Insert($m.Index + $m.Length, $html) } else { $r.HTMLBody = $html + $r.HTMLBody }
  } else {
    $r.Body = ($body -replace "`n", "`r`n") + "`r`n`r`n" + $r.Body
  }
  $r.Categories = $CAT
  $r.Save()
  $ledger[$to] = [ordered]@{ status = 'drafted'; subject = $r.Subject; entry_id = $r.EntryID; at = (Get-Date -Format s) }
  $made++
  Write-Output "drafted  $to  $($r.Subject)"
}
if ($Create) { ($ledger | ConvertTo-Json -Depth 4) | Out-File -Encoding utf8 $ledgerPath }
Write-Output "done: $made drafted (never sent)"
