param([string]$File, [switch]$Create)
# Kenneth 2026-11-12: "when it says email them, her, him ... draft an email" / "it should automatically
# draft it when the note saves". Saves build.py's drafts into the SHU Outlook Drafts folder, category
# 'Call follow-up'. NEVER calls .Send(). Without -Create it only reports.
# Skips an address already emailed from Sent Items in the last 120 days (the CRM lies about who was sent;
# Sent Items doesn't), and one that already has a 'Call follow-up' draft. An older draft to the same
# address under another category (e.g. a held cold draft) is reported, not touched.
$ErrorActionPreference = 'Stop'
$S = Split-Path -Parent $MyInvocation.MyCommand.Path
if (-not $File) { $File = Join-Path $S 'drafts.json' }
$CAT = 'Call follow-up'
$data = Get-Content -Raw -Encoding UTF8 $File | ConvertFrom-Json
$want = @($data.drafts)
if ($want.Count -eq 0) { Write-Output 'nothing to draft'; return }
$ledgerPath = Join-Path $S 'drafted.json'
$ledger = [ordered]@{}
if (Test-Path $ledgerPath) {
  $raw = (Get-Content -Raw -Encoding UTF8 $ledgerPath).TrimStart([char]0xFEFF)
  if ($raw.Trim()) { ($raw | ConvertFrom-Json).PSObject.Properties | ForEach-Object { $ledger[$_.Name] = $_.Value } }
}
$ol = New-Object -ComObject Outlook.Application
$ns = $ol.GetNamespace('MAPI')
function Find-Items($folder, $addr, $dm, $sinceDate, [switch]$Deep) {
  # Outlook does the matching (a DASL filter on the display-To line), so only hits come back over COM.
  # Reading every item and its recipients one call at a time took minutes on a cold Outlook, which a
  # save-triggered run can't afford. An item matches on the address, or on the decision-maker's full
  # name, since Outlook shows a resolved recipient by name. Over-matching only ever skips a draft.
  $q = @("""urn:schemas:httpmail:displayto"" LIKE '%" + $addr.Replace("'", "''") + "%'")
  if ($dm -and ($dm.Trim() -split '\s+').Count -ge 2) { $q += ("""urn:schemas:httpmail:displayto"" LIKE '%" + $dm.Trim().Replace("'", "''") + "%'") }
  $f = '@SQL=(' + ($q -join ' OR ') + ')'
  if ($sinceDate) { $f += " AND ""urn:schemas:httpmail:date"" >= '$sinceDate'" }
  $hits = @()
  $tbl = $folder.GetTable($f)
  [void]$tbl.Columns.Add('Categories')
  while (-not $tbl.EndOfTable) { $r = $tbl.GetNextRow(); $hits += ($folder.Name + ':' + [string]$r.Item('Categories')) }
  if ($Deep) { foreach ($sub in $folder.Folders) { $hits += @(Find-Items $sub $addr $dm $null -Deep) } }
  return $hits
}
$sentFolder = $ns.GetDefaultFolder(5)
$draftFolder = $ns.GetDefaultFolder(16)
$made = 0
foreach ($d in $want) {
  $to = $d.to.ToLower()
  # Already followed up = an email to them on or after the day of the call note. A cold email sent
  # before the call doesn't count: the call is what this draft follows up on.
  $since = ([datetime]::ParseExact([string]$d.since, 'yyyy-MM-dd', $null)).ToString('MM/dd/yyyy')
  if (@(Find-Items $sentFolder $to $d.dm $since).Count) { Write-Output "skip (already emailed since $($d.since), Sent Items): $to | $($d.title)"; $ledger[$d.key] = @{ status = 'already-sent'; to = $to; at = (Get-Date -Format s) }; continue }
  $prior = @(Find-Items $draftFolder $to $d.dm $null -Deep)
  if ($prior | Where-Object { $_ -match [regex]::Escape(":$CAT") }) { Write-Output "skip (follow-up draft already exists): $to | $($d.title)"; continue }
  if (-not $Create) { Write-Output ("would draft: $to | $($d.subject)" + $(if ($prior.Count -and $prior[0]) { "  [older draft: $($prior -join ', ')]" } else { '' })); continue }
  $m = $ol.CreateItem(0)
  $m.To = $d.to
  $m.Subject = $d.subject
  $m.BodyFormat = 1
  $m.Body = $d.body
  $m.Categories = $CAT
  $m.Save()
  $made++
  $ledger[$d.key] = @{ status = 'drafted'; to = $to; subject = $d.subject; entry_id = $m.EntryID; at = (Get-Date -Format s) }
  Write-Output ("drafted: $to | $($d.subject)" + $(if ($prior.Count -and $prior[0]) { "  [older draft also there: $($prior -join ', ')]" } else { '' }))
  [void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($m)
}
# UTF-8 without a BOM: build.py reads this ledger too
[IO.File]::WriteAllText($ledgerPath, ($ledger | ConvertTo-Json -Depth 4), (New-Object System.Text.UTF8Encoding $false))
Write-Output ("drafts saved: $made  (create=" + [bool]$Create + ")  outbox: " + $ns.GetDefaultFolder(4).Items.Count)
