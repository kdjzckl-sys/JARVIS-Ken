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
  # Works on the plain text (the asks come in ~30 phrasings), then rebuilds the HTML in the same Calibri style.
  # Every sentence with a booking link or a "20 minutes" ask goes; a paragraph left empty becomes Kenneth's Oct 20
  # line; a paragraph that still holds another question keeps it as the ask. Pitch clauses are cut, the observation stays.
  $NEW = "I'd love to get on the phone sometime and hear how it's going."
  $ASKRX = '(?i)calendly|https?://|\b20[- ]minutes?\b|pick a time|open time|any time here|works on my end|I.m free \w+day'
  # pitch: "<observation>, and we set up AI that ..." keeps the observation; a sentence that is only a pitch goes
  $CLAUSE = '(?i),\s*and\s+(?:we set (?:up )?AI|that.s (?:the kind of work|exactly what)|a lot of that is work AI|in 20 minutes I can)[^.]*\.'
  $PITCH = '(?i)\bI can show you\b|it.s a good time to look at|is the next place AI|^We set up AI|AI can already take'
  $shown = 0
  foreach ($f in @($drafts.Folders | Where-Object { $_.Name -like 'Auctus send*' })) {
    foreach ($it in @($f.Items | Where-Object { $_.Class -eq 43 -and -not $_.Sent })) {
      $body = ([string]$it.Body) -replace "`r", ''
      $sig = ''
      $cut = $body.IndexOf("`n--`n")
      if ($cut -ge 0) { $sig = $body.Substring($cut + 1); $body = $body.Substring(0, $cut) }
      $body = [regex]::Replace($body, $CLAUSE, '.')
      $paras = @($body.Trim() -split "`n\s*`n")
      $out = New-Object System.Collections.Generic.List[string]
      $added = $false; $touched = $false
      foreach ($p in $paras) {
        $sents = [regex]::Split($p.Trim(), '(?<=[.?!])\s+(?=[A-Z])')
        $keep = @($sents | Where-Object { $_ -notmatch $ASKRX -and $_ -notmatch $PITCH })
        if ($keep.Count -ne $sents.Count) { $touched = $true }
        if ($keep.Count -eq 0) {
          if (-not $added) { $out.Add($NEW); $added = $true }
        } else { $out.Add(($keep -join ' ')) }
      }
      $newText = ($out -join "`n`n")
      if (-not $touched -and $newText -eq $body.Trim()) { continue }
      $changed++
      if ($shown -lt 3) {
        Write-Output "----- [$($f.Name)] $($it.Subject)"
        Write-Output $newText
        $shown++
      } else {
        Write-Output ("{0}  [{1}]  {2}" -f ($(if ($Apply) { 'fixed' } else { 'would fix' })), $f.Name, $it.Subject)
      }
      if ($Apply) {
        $it.HTMLBody = To-Html ($newText + "`n`n" + $sig.Trim())
        $it.Save()
      }
    }
  }
}
Write-Output ("done: {0} draft(s) {1} (nothing sent)" -f $changed, $(if ($Apply) { 'changed' } else { 'to change' }))
