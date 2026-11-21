param([string]$File, [switch]$FixAsks, [switch]$Apply)
# Edits UNSENT Auctus drafts in SHU Outlook in place so they read like a conversation, not a pitch
# (Kenneth 2026-11-21: "it should sound like a conversation rather than a pitch every time I email them").
#   -File <followups/<date>-redraft.json> : replace the text TORQUE inserted in follow-up / touch-2 / first-touch drafts
#   -FixAsks : in every draft under Drafts > "Auctus send N", swap the "Do you have 20 minutes ... open time is here:
#              <link>" ask for "I'd love to get on the phone sometime and hear how you handle it."
# Without -Apply it only reports what it would change. NEVER calls .Send(). Never touches a sent item.
$ErrorActionPreference = 'Stop'
$S = Split-Path -Parent $MyInvocation.MyCommand.Path
$Repo = (Resolve-Path (Join-Path $S '..\..\..')).Path
$cfg = (Get-Content -Raw -Encoding UTF8 (Join-Path $Repo 'bin\outbound\gate.config.json')).TrimStart([char]0xFEFF) | ConvertFrom-Json
$addr = [string]$cfg.physical_address
$ol = New-Object -ComObject Outlook.Application
$ns = $ol.GetNamespace('MAPI')
$store = $ns.Stores | Where-Object { $_.DisplayName -like '*student.shu.edu*' } | Select-Object -First 1
$drafts = $store.GetDefaultFolder(16)
$DIV = '(?s)<div style="font-family:Calibri,Arial,sans-serif;font-size:11pt">.*?</div>'

function To-Html([string]$t) {
  $e = $t.Replace('&', '&amp;').Replace('<', '&lt;').Replace('>', '&gt;')
  $paras = $e -split "`n`n" | ForEach-Object { '<p style="margin:0 0 11pt 0">' + ($_ -replace "`n", '<br>') + '</p>' }
  '<div style="font-family:Calibri,Arial,sans-serif;font-size:11pt">' + ($paras -join '') + '</div>'
}

$changed = 0
if ($File) {
  $data = (Get-Content -Raw -Encoding UTF8 $File).TrimStart([char]0xFEFF) | ConvertFrom-Json
  $replyFooter = @($data.footer_lines | ForEach-Object { ([string]$_).Replace('{address}', $addr) }) -join "`n"
  $newFooter = @('--', 'Kenneth Lionel', 'Founder, Auctus Systems & Ops', 'auctussystemsops.com', $addr,
                 "If you'd rather not hear from me, reply and I won't email again.") -join "`n"
  $items = @($drafts.Items | Where-Object { $_.Class -eq 43 -and -not $_.Sent })
  foreach ($row in @($data.rows)) {
    $to = ([string]$row.to).ToLower()
    $cats = if ([int]$row.step -eq 1) { @('Auctus first touch') } else { @("Auctus follow-up $($row.step)", "Follow-up touch $($row.step)") }
    $hit = $items | Where-Object { ([string]$_.To).ToLower().Contains($to) -and ($cats -contains [string]$_.Categories) } | Select-Object -First 1
    if (-not $hit) { Write-Output "MISS   $to  no unsent draft with category $($cats -join '/')"; continue }
    if ($row.kind -eq 'new') {
      $newHtml = To-Html (([string]$row.body -replace "`r", '') + "`n`n" + $newFooter)
      if ($Apply) { $hit.HTMLBody = $newHtml; $hit.Save() }
    } else {
      $html = To-Html (([string]$row.body -replace "`r", '') + "`n`n" + $replyFooter)
      $m = [regex]::Match($hit.HTMLBody, $DIV)
      if (-not $m.Success) { Write-Output "MISS   $to  inserted text not found; left alone"; continue }
      if ($Apply) { $hit.HTMLBody = $hit.HTMLBody.Substring(0, $m.Index) + $html + $hit.HTMLBody.Substring($m.Index + $m.Length); $hit.Save() }
    }
    $changed++
    Write-Output ("{0}  {1}  email {2}  {3}" -f ($(if ($Apply) { 'redrafted' } else { 'would redraft' })), $to, $row.step, $hit.Subject)
  }
}
if ($FixAsks) {
  $ASK = '(?s)Do you have 20 minutes.*?(?:open time is here:\s*(?:<a [^>]*>.*?</a>|https?://\S+))'
  $NEW = "I'd love to get on the phone sometime and hear how you handle it."
  foreach ($f in @($drafts.Folders | Where-Object { $_.Name -like 'Auctus send*' })) {
    foreach ($it in @($f.Items | Where-Object { $_.Class -eq 43 -and -not $_.Sent })) {
      $h = [string]$it.HTMLBody
      if (-not [regex]::IsMatch($h, $ASK)) { continue }
      if ($Apply) { $it.HTMLBody = [regex]::Replace($h, $ASK, $NEW); $it.Save() }
      $changed++
      Write-Output ("{0}  [{1}]  {2}" -f ($(if ($Apply) { 'fixed ask' } else { 'would fix ask' })), $f.Name, $it.Subject)
    }
  }
}
Write-Output ("done: {0} draft(s) {1} (nothing sent)" -f $changed, $(if ($Apply) { 'changed' } else { 'to change' }))
