# READ-ONLY index of unsent Auctus emails in SHU Outlook Drafts (and every Drafts subfolder), for desk.py.
# Writes os\auctus\outreach\shu-drafts.json: one row per recipient address with the folder, subject and
# last-modified date, so the desk can say "the email is already written, it's in Drafts > Auctus send 2"
# instead of asking for a new one. Also lists Sent Items recipients since 2026-06-01 (sent = the touch happened).
# Never creates, edits, moves or sends anything.
#   powershell -NoProfile -File os\auctus\outreach\shu_drafts_index.ps1
$ErrorActionPreference = 'Stop'
$S = Split-Path -Parent $MyInvocation.MyCommand.Path
$out = Join-Path $S 'shu-drafts.json'
$ol = New-Object -ComObject Outlook.Application
$ns = $ol.GetNamespace('MAPI')

function Get-Addrs($it) {
  $set = New-Object System.Collections.Generic.List[string]
  foreach ($x in ([string]$it.To -split ';')) {
    $x = $x.Trim().Trim("'")
    if ($x -match '([A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,})') { $set.Add($Matches[1].ToLower()) }
  }
  foreach ($r in $it.Recipients) {
    $a = [string]$r.Address
    if ($a -match '@' -and -not $set.Contains($a.ToLower())) { $set.Add($a.ToLower()) }
  }
  return $set
}

$drafts = New-Object System.Collections.Generic.List[object]
function Walk($folder, [string]$path) {
  foreach ($it in $folder.Items) {
    if ($it.Class -ne 43) { continue }   # MailItem only
    foreach ($a in (Get-Addrs $it)) {
      $drafts.Add([ordered]@{ to = $a; folder = $path; subject = [string]$it.Subject
                              modified = $it.LastModificationTime.ToString('yyyy-MM-dd'); categories = [string]$it.Categories })
    }
  }
  foreach ($sub in $folder.Folders) { Walk $sub ($path + ' > ' + $sub.Name) }
}
$root = $ns.GetDefaultFolder(16)          # olFolderDrafts
Walk $root 'Drafts'

$sent = New-Object System.Collections.Generic.List[object]
$items = $ns.GetDefaultFolder(5).Items.Restrict("[SentOn] >= '06/01/2026'")
foreach ($it in $items) {
  if ($it.Class -ne 43) { continue }
  foreach ($a in (Get-Addrs $it)) { $sent.Add([ordered]@{ to = $a; date = $it.SentOn.ToString('yyyy-MM-dd'); subject = [string]$it.Subject }) }
}

$doc = [ordered]@{ built = (Get-Date).ToString('yyyy-MM-ddTHH:mm'); account = 'SHU Outlook (read only)'
                   drafts = $drafts; sent = $sent }
$json = $doc | ConvertTo-Json -Depth 5
[System.IO.File]::WriteAllText($out, $json, (New-Object System.Text.UTF8Encoding($false)))
"drafts: $($drafts.Count) addresses · sent since 06-01: $($sent.Count) addresses -> $out"
