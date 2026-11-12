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
function Get-Rows($folder, $filter, [switch]$Deep) {
  # One Table read per folder: the display-To and Categories columns for every item, in a few COM
  # calls per row. Walking Items -> Recipients -> PropertyAccessor (the old way) made 3+ round trips
  # per recipient and took minutes on Sent Items, which a save-triggered run can't afford.
  $rows = New-Object System.Collections.Generic.List[string]
  $tbl = if ($filter) { $folder.GetTable($filter) } else { $folder.GetTable() }
  [void]$tbl.Columns.Add('To')
  [void]$tbl.Columns.Add('Categories')
  while (-not $tbl.EndOfTable) {
    $r = $tbl.GetNextRow()
    $rows.Add(($folder.Name + '|' + [string]$r.Item('Categories') + '|' + ([string]$r.Item('To')).ToLower()))
  }
  if ($Deep) { foreach ($f in $folder.Folders) { foreach ($x in (Get-Rows $f $null -Deep)) { $rows.Add($x) } } }
  return ,$rows
}
# A sent or drafted item matches when its To line holds the address, or the decision-maker's full name
# (Outlook shows a resolved recipient by name). Over-matching only ever skips a draft, never doubles one.
function Find-Rows($rows, $addr, $dm) {
  $needles = @($addr.ToLower())
  if ($dm -and ($dm.Trim() -split '\s+').Count -ge 2) { $needles += $dm.Trim().ToLower() }
  return @($rows | Where-Object { $row = $_; ($needles | Where-Object { $row.Split('|')[2].Contains($_) }).Count -gt 0 })
}
$since = (Get-Date).AddDays(-120).ToString('MM/dd/yyyy')
$sent = Get-Rows ($ns.GetDefaultFolder(5)) "[SentOn] >= '$since'"
$draftRows = Get-Rows ($ns.GetDefaultFolder(16)) $null -Deep
Write-Output ("read {0} sent items (120 days) and {1} drafts" -f $sent.Count, $draftRows.Count)
$made = 0
foreach ($d in $want) {
  $to = $d.to.ToLower()
  if ((Find-Rows $sent $to $d.dm).Count) { Write-Output "skip (already emailed, Sent Items): $to | $($d.title)"; $ledger[$d.key] = @{ status = 'already-sent'; to = $to; at = (Get-Date -Format s) }; continue }
  $prior = @(Find-Rows $draftRows $to $d.dm | ForEach-Object { $p = $_.Split('|'); $p[0] + ':' + $p[1] })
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
