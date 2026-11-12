param([switch]$Apply)
# Kenneth 2026-11-12, answering "what should I do with them?": "Pull all, fix, pace (Recommended)".
# Moves the Auctus outreach items he sent (still sitting unsent in the Outbox, because Outlook is
# disconnected from the SHU server) back to Drafts so the fixed version can go out in paced batches.
# Only items tagged 'Auctus outreach' or carrying a batch subject move. Everything else stays in the
# Outbox and is listed. Never sends. No -Apply = report only.
$ErrorActionPreference = 'Stop'
$S = Split-Path -Parent $MyInvocation.MyCommand.Path
$spec = Get-Content -Raw -Encoding UTF8 (Join-Path $S 'signal-update.json') | ConvertFrom-Json
$subj = @{}; foreach ($u in $spec.update) { $subj[[string]$u.subject] = $true }
# v1 subjects that v2 changed. Submitted items can lose their category, so match these too.
foreach ($s in @('TRX and the next deal', 'CallTower and the next one', 'Modlin and Knight Frank', 'The new Woodbridge headquarters',
                 'Latham, and the next practice', 'Before you hire the legal assistants', 'KZA in Westchester',
                 'Two lapsed HPD registrations', '58 buildings, two lapsed registrations', 'One lapsed HPD registration',
                 'Calls that go to voicemail')) { $subj[$s] = $true }
$ns = (New-Object -ComObject Outlook.Application).GetNamespace('MAPI')
$ob = $ns.GetDefaultFolder(4); $drafts = $ns.GetDefaultFolder(16)
$items = @(); foreach ($m in $ob.Items) { $items += $m }
$n = 0; $fail = 0; $keep = @()
foreach ($m in $items) {
  $isA = ([string]$m.Categories -match 'Auctus') -or $subj.ContainsKey([string]$m.Subject)
  if (-not $isA) { $keep += [string]$m.Subject; continue }
  if ($Apply) {
    try { [void]$m.Move($drafts); $n++ } catch { $fail++; Write-Output ("MOVE FAILED: " + $m.Subject + " :: " + $_.Exception.Message) }
  } else { $n++ }
}
Write-Output ("pulled back to Drafts: $n  failed: $fail  (apply=" + [bool]$Apply + ")")
Write-Output ("left in Outbox (not this batch): " + $keep.Count)
foreach ($k in $keep) { Write-Output ("   " + $k) }
Write-Output ("outbox now: " + $ob.Items.Count + "  Auctus drafts in Drafts: " + (@($drafts.Items | Where-Object { $_.Categories -eq 'Auctus outreach' })).Count)
