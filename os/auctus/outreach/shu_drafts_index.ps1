# READ-ONLY index of SHU Outlook for desk.py and followup.py. Writes os\auctus\outreach\shu-drafts.json:
#   drafts : one row per recipient address of every unsent mail in Drafts (and every Drafts subfolder):
#            folder, subject, last-modified, categories. "The email is already written, it's in Drafts > Auctus send 2."
#   sent   : Sent Items since 2026-06-01, one row per recipient: date, subject, entry_id, conv (ConversationID),
#            greeting (the "Hi Tom," line). followup.py replies inside that thread and reuses that greeting.
#   inbox  : Inbox since 2026-06-01, senders outside shu.edu: from, date, subject, kind (mail | ndr) and, for a
#            bounce (non-delivery report), the addresses named in it. A reply or a bounce stops the sequence.
# Never creates, edits, moves or sends anything.
#   powershell -NoProfile -File os\auctus\outreach\shu_drafts_index.ps1
$ErrorActionPreference = 'Stop'
$S = Split-Path -Parent $MyInvocation.MyCommand.Path
$out = Join-Path $S 'shu-drafts.json'
$SINCE = '06/01/2026'
$ADDR = '([A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,})'
$ol = New-Object -ComObject Outlook.Application
$ns = $ol.GetNamespace('MAPI')
$store = $ns.Stores | Where-Object { $_.DisplayName -like '*student.shu.edu*' } | Select-Object -First 1
function Get-Folder([int]$id) { if ($store) { $store.GetDefaultFolder($id) } else { $ns.GetDefaultFolder($id) } }

function Get-Addrs($it) {
  $set = New-Object System.Collections.Generic.List[string]
  foreach ($x in ([string]$it.To -split ';')) {
    $x = $x.Trim().Trim("'")
    if ($x -match $ADDR) { $set.Add($Matches[1].ToLower()) }
  }
  foreach ($r in $it.Recipients) {
    $a = [string]$r.Address
    if ($a -notmatch '@') { try { $a = [string]$r.PropertyAccessor.GetProperty('http://schemas.microsoft.com/mapi/proptag/0x39FE001E') } catch {} }
    if ($a -match '@' -and -not $set.Contains($a.ToLower())) { $set.Add($a.ToLower()) }
  }
  return $set
}

function Get-Greeting($it) {
  try {
    foreach ($ln in (([string]$it.Body) -split "`r?`n")) {
      $t = $ln.Trim()
      if (-not $t) { continue }
      if ($t -match '^(Hi|Hello|Hey|Dear|Good (?:morning|afternoon))\b[^,]{0,40},$') { return $t }
      return ''
    }
  } catch {}
  return ''
}

function Get-Sender($it) {
  $a = ''
  try {
    if ($it.SenderEmailType -eq 'EX') { $a = [string]$it.Sender.GetExchangeUser().PrimarySmtpAddress }
    else { $a = [string]$it.SenderEmailAddress }
  } catch {}
  return $a.ToLower()
}

$drafts = New-Object System.Collections.Generic.List[object]
function Walk($folder, [string]$path) {
  foreach ($it in $folder.Items) {
    if ($it.Class -ne 43) { continue }   # MailItem only
    foreach ($a in (Get-Addrs $it)) {
      $drafts.Add([ordered]@{ to = $a; folder = $path; subject = [string]$it.Subject
                              modified = $it.LastModificationTime.ToString('yyyy-MM-dd'); categories = [string]$it.Categories
                              conv = [string]$it.ConversationID })
    }
  }
  foreach ($sub in $folder.Folders) { Walk $sub ($path + ' > ' + $sub.Name) }
}
Walk (Get-Folder 16) 'Drafts'

$sent = New-Object System.Collections.Generic.List[object]
foreach ($it in (Get-Folder 5).Items.Restrict("[SentOn] >= '$SINCE'")) {
  if ($it.Class -ne 43) { continue }
  $g = Get-Greeting $it
  foreach ($a in (Get-Addrs $it)) {
    $sent.Add([ordered]@{ to = $a; date = $it.SentOn.ToString('yyyy-MM-dd'); subject = [string]$it.Subject
                          entry_id = [string]$it.EntryID; conv = [string]$it.ConversationID; greeting = $g })
  }
}

$inbox = New-Object System.Collections.Generic.List[object]
foreach ($it in (Get-Folder 6).Items.Restrict("[ReceivedTime] >= '$SINCE'")) {
  $cls = 0
  try { $cls = [int]$it.Class } catch { continue }
  if ($cls -eq 46) {   # ReportItem: a non-delivery report. Record every address it names.
    $named = New-Object System.Collections.Generic.List[string]
    try { foreach ($m in [regex]::Matches([string]$it.Body, $ADDR)) { $v = $m.Value.ToLower(); if ($v -notlike '*shu.edu' -and -not $named.Contains($v)) { $named.Add($v) } } } catch {}
    $inbox.Add([ordered]@{ from = 'postmaster'; date = $it.CreationTime.ToString('yyyy-MM-dd'); subject = [string]$it.Subject
                           kind = 'ndr'; named = $named })
    continue
  }
  if ($cls -ne 43) { continue }
  $f = Get-Sender $it
  if (-not $f -or $f -like '*shu.edu') { continue }
  $kind = 'mail'
  $named = New-Object System.Collections.Generic.List[string]
  if ([string]$it.Subject -match '^(Undeliverable|Delivery Status Notification|Mail delivery failed|Returned mail)') {
    $kind = 'ndr'
    try { foreach ($m in [regex]::Matches([string]$it.Body, $ADDR)) { $v = $m.Value.ToLower(); if ($v -notlike '*shu.edu' -and $v -ne $f -and -not $named.Contains($v)) { $named.Add($v) } } } catch {}
  }
  $inbox.Add([ordered]@{ from = $f; date = $it.ReceivedTime.ToString('yyyy-MM-dd'); subject = [string]$it.Subject
                         kind = $kind; named = $named })
}

$doc = [ordered]@{ built = (Get-Date).ToString('yyyy-MM-ddTHH:mm'); account = 'SHU Outlook (read only)'
                   drafts = $drafts; sent = $sent; inbox = $inbox }
$json = $doc | ConvertTo-Json -Depth 5
[System.IO.File]::WriteAllText($out, $json, (New-Object System.Text.UTF8Encoding($false)))
"drafts: $($drafts.Count) addresses | sent since 06-01: $($sent.Count) | inbox since 06-01: $($inbox.Count) -> $out"
