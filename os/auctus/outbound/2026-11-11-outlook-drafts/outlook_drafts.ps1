param([switch]$Create)
# Saves Auctus first-touch drafts into the classic Outlook profile's Drafts folder.
# NEVER calls .Send(). Phase 1 (no -Create): scans Sent Items + Drafts for recipients already touched.
$ErrorActionPreference = 'Stop'
$S = Split-Path -Parent $MyInvocation.MyCommand.Path
$data = Get-Content -Raw -Encoding UTF8 (Join-Path $S 'drafts.json') | ConvertFrom-Json
$ol = New-Object -ComObject Outlook.Application
$ns = $ol.GetNamespace('MAPI')
$acct = $ns.Accounts | ForEach-Object { $_.SmtpAddress }
Write-Output ('accounts: ' + ($acct -join ', '))
$PR_SMTP = 'http://schemas.microsoft.com/mapi/proptag/0x39FE001E'
function Get-Addrs($folder, $since) {
  $set = New-Object 'System.Collections.Generic.HashSet[string]'
  $items = $folder.Items
  if ($since) { $items = $items.Restrict("[LastModificationTime] >= '$since'") }
  $n = 0
  foreach ($it in $items) {
    $n++
    try {
      foreach ($r in $it.Recipients) {
        $a = $r.Address
        if ($a -notmatch '@') { try { $a = $r.PropertyAccessor.GetProperty($PR_SMTP) } catch {} }
        if ($a) { [void]$set.Add($a.ToLower()) }
      }
      # Unsent drafts carry unresolved recipients whose .Address is empty; the .To string holds the
      # SMTP address (found 2026-11-12). Without this the Drafts duplicate check could not see them.
      foreach ($x in ([string]$it.To -split ';')) { $x = $x.Trim().Trim("'"); if ($x -match '@') { [void]$set.Add($x.ToLower()) } }
    } catch {}
  }
  Write-Output ("scanned {0} items in {1}" -f $n, $folder.Name) | Out-Host
  return ,$set
}
$sent = Get-Addrs ($ns.GetDefaultFolder(5)) '06/01/2026'
$drafted = Get-Addrs ($ns.GetDefaultFolder(16)) $null
$want = $data.drafts
$hitSent = @($want | Where-Object { $sent.Contains($_.to.ToLower()) })
$hitDraft = @($want | Where-Object { $drafted.Contains($_.to.ToLower()) })
Write-Output ('already in Sent Items: ' + $hitSent.Count)
$hitSent | ForEach-Object { Write-Output ('  SENT  ' + $_.to + ' | ' + $_.title) }
Write-Output ('already in Drafts: ' + $hitDraft.Count)
$hitDraft | ForEach-Object { Write-Output ('  DRAFT ' + $_.to + ' | ' + $_.title) }
if (-not $Create) { return }
$skip = New-Object 'System.Collections.Generic.HashSet[string]'
foreach ($x in ($hitSent + $hitDraft)) { [void]$skip.Add($x.to.ToLower()) }
# best leads end up on top of Drafts: create in reverse priority order
$rank = { param($d) $p = 0; if ($d.evidence -eq 'verified') { $p += 2 }; if ($d.stage -eq 'contacted') { $p += 1 }; $p }
$ordered = $want | Sort-Object { & $rank $_ }
$made = 0; $log = @()
foreach ($d in $ordered) {
  if ($skip.Contains($d.to.ToLower())) { continue }
  $m = $ol.CreateItem(0)
  $m.To = $d.to
  $m.Subject = $d.subject
  $m.BodyFormat = 1
  $m.Body = $d.body
  $m.Categories = 'Auctus outreach'
  $m.Save()
  $made++
  $log += [pscustomobject]@{ to = $d.to; title = $d.title; subject = $d.subject; entry_id = $m.EntryID }
  [void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($m)
}
$log | ConvertTo-Json -Depth 3 | Out-File -Encoding utf8 (Join-Path $S 'outlook-created.json')
Write-Output ('drafts saved: ' + $made)
