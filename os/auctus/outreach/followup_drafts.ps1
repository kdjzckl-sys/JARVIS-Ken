param([string]$File, [switch]$Create)
# Saves the outbox followup.py (or a hand-written first-touch file) builds as DRAFTS in SHU Outlook.
#   row with entry_id : Reply-All on that sent message (same thread), recipients reset to the one lead address
#   row without one   : a new mail to `to` with `subject` (a first email), category 'Auctus first touch'
# The footer comes from the file's footer_lines (follow-ups) or the first-touch signature (new mails), with the
# postal address read from bin\outbound\gate.config.json, as on Kenneth's approved first emails.
# NEVER calls .Send(): Kenneth reads and sends each one by hand. Without -Create it only reports what it would do.
# Idempotent: skips an address+step already in followup-drafted.json, and a thread that already holds an unsent draft.
#   powershell -NoProfile -File os\auctus\outreach\followup_drafts.ps1 -File os\auctus\outreach\followups\2026-11-23.json
#   powershell -NoProfile -File os\auctus\outreach\followup_drafts.ps1 -File os\auctus\outreach\followups\2026-11-23.json -Create
$ErrorActionPreference = 'Stop'
$S = Split-Path -Parent $MyInvocation.MyCommand.Path
$Repo = (Resolve-Path (Join-Path $S '..\..\..')).Path
if (-not $File) { Write-Output 'usage: -File <outbox.json> [-Create]'; exit 2 }
$data = (Get-Content -Raw -Encoding UTF8 $File).TrimStart([char]0xFEFF) | ConvertFrom-Json
$cfg = (Get-Content -Raw -Encoding UTF8 (Join-Path $Repo 'bin\outbound\gate.config.json')).TrimStart([char]0xFEFF) | ConvertFrom-Json
$addr = [string]$cfg.physical_address
if (-not $addr) { Write-Output 'NO POSTAL ADDRESS in gate.config.json: nothing drafted (CAN-SPAM footer)'; exit 1 }
$ledgerPath = Join-Path $S 'followups\followup-drafted.json'
$ledger = [ordered]@{}
if (Test-Path $ledgerPath) {
  $raw = (Get-Content -Raw -Encoding UTF8 $ledgerPath).TrimStart([char]0xFEFF)
  if ($raw.Trim()) { ($raw | ConvertFrom-Json).PSObject.Properties | ForEach-Object { $ledger[$_.Name] = $_.Value } }
}
$replyFooter = @($data.footer_lines | ForEach-Object { ([string]$_).Replace('{address}', $addr) }) -join "`n"
$newFooter = @('--', 'Kenneth Lionel', 'Founder, Auctus Systems & Ops', 'AI consultancy for mid-market companies',
               'auctussystemsops.com', $addr, "If you'd rather not hear from me, reply and I won't email again.") -join "`n"

function To-Html([string]$t) {
  $e = $t.Replace('&', '&amp;').Replace('<', '&lt;').Replace('>', '&gt;')
  $e = [regex]::Replace($e, '(https://[^\s<]+)', '<a href="$1">$1</a>')
  $paras = $e -split "`n`n" | ForEach-Object { '<p style="margin:0 0 11pt 0">' + ($_ -replace "`n", '<br>') + '</p>' }
  '<div style="font-family:Calibri,Arial,sans-serif;font-size:11pt">' + ($paras -join '') + '</div>'
}

$ol = New-Object -ComObject Outlook.Application
$ns = $ol.GetNamespace('MAPI')
$store = $ns.Stores | Where-Object { $_.DisplayName -like '*student.shu.edu*' } | Select-Object -First 1
if (-not $store) { Write-Output 'NO SHU STORE: nothing drafted'; exit 1 }
$draftsFolder = $store.GetDefaultFolder(16)
# Sent Items recipients, from the read-only index (shu_drafts_index.ps1): a first email never goes to anyone in it
$sentTo = New-Object System.Collections.Generic.HashSet[string]
$idx = Join-Path $S 'shu-drafts.json'
if (Test-Path $idx) {
  foreach ($x in ((Get-Content -Raw -Encoding UTF8 $idx).TrimStart([char]0xFEFF) | ConvertFrom-Json).sent) { [void]$sentTo.Add(([string]$x.to).ToLower()) }
} else { Write-Output 'NO INDEX: run shu_drafts_index.ps1 first'; exit 1 }
$made = 0
foreach ($d in @($data.drafts)) {
  $to = ([string]$d.to).ToLower()
  $step = if ($d.step) { [int]$d.step } else { 1 }
  $key = "$to#$step"
  if ($ledger.Contains($key)) { Write-Output "skip  $to  step $step already drafted $($ledger[$key].at)"; continue }
  $body = (([string]$d.body) -replace "`r", '')
  if ($d.entry_id) {
    try { $orig = $ns.GetItemFromID([string]$d.entry_id, $store.StoreID) } catch { Write-Output "MISS  $to  original not found by EntryID"; continue }
    $conv = $orig.ConversationID
    $open = $null
    foreach ($x in $draftsFolder.Items) { if ($x.Class -eq 43 -and $x.ConversationID -eq $conv) { $open = $x; break } }
    if ($open) { Write-Output "skip  $to  thread already has an unsent draft ($($open.Subject))"; continue }
    if (-not $Create) { Write-Output "would reply  $to  step $step  RE: $($orig.Subject)"; continue }
    $r = $orig.ReplyAll()
    for ($i = $r.Recipients.Count; $i -ge 1; $i--) { $r.Recipients.Remove($i) }
    $rc = $r.Recipients.Add([string]$d.to); $rc.Type = 1
    [void]$r.Recipients.ResolveAll()
    $text = $body + "`n`n" + $replyFooter
    if ($r.HTMLBody) {
      $html = To-Html $text
      $m = [regex]::Match($r.HTMLBody, '<body[^>]*>', 'IgnoreCase')
      if ($m.Success) { $r.HTMLBody = $r.HTMLBody.Insert($m.Index + $m.Length, $html) } else { $r.HTMLBody = $html + $r.HTMLBody }
    } else {
      $r.Body = ($text -replace "`n", "`r`n") + "`r`n`r`n" + $r.Body
    }
    $r.Categories = [string]$d.category
  } else {
    if (-not $d.subject) { Write-Output "MISS  $to  no entry_id and no subject"; continue }
    if ($sentTo.Contains($to)) { Write-Output "skip  $to  already in Sent Items: a first email is never sent twice"; continue }
    if (-not $Create) { Write-Output "would draft  $to  '$($d.subject)'"; continue }
    $r = $ol.CreateItem(0)
    $r.SendUsingAccount = ($ns.Accounts | Where-Object { $_.SmtpAddress -like '*student.shu.edu' } | Select-Object -First 1)
    $rc = $r.Recipients.Add([string]$d.to); $rc.Type = 1
    [void]$r.Recipients.ResolveAll()
    $r.Subject = [string]$d.subject
    $r.HTMLBody = To-Html ($body + "`n`n" + $newFooter)
    $r.Categories = 'Auctus first touch'
  }
  $r.Save()
  $ledger[$key] = [ordered]@{ status = 'drafted'; lead = [string]$d.lead; step = $step; subject = $r.Subject; at = (Get-Date -Format s) }
  $made++
  Write-Output "drafted  $to  step $step  $($r.Subject)"
}
if ($Create) {
  New-Item -ItemType Directory -Force (Split-Path $ledgerPath) | Out-Null
  [System.IO.File]::WriteAllText($ledgerPath, ($ledger | ConvertTo-Json -Depth 4), (New-Object System.Text.UTF8Encoding($false)))
}
Write-Output "done: $made drafted (never sent)"
