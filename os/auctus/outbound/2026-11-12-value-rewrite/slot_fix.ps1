param([switch]$Apply)
# Calendly hours changed 2026-11-12 (Kenneth): Mon-Fri 12-5pm, Sat 3-5pm ET. The drafts were written under
# the old Fri/Sat rule and 46 of 60 name a slot that is no longer bookable. This maps each one to a slot
# inside the window. Fri/Sat are kept so the slot still falls after a Mon-Thu send. Only the
# Drafts\Auctus send 1-4 folders are touched. Never sends. No -Apply = report only.
$ErrorActionPreference = 'Stop'
$map = [ordered]@{ 'Friday at 9am' = 'Friday at 1pm'; 'Friday at 5:30pm' = 'Friday at 4pm'; 'Saturday at 11am' = 'Saturday at 3pm';
                   'Saturday at 1pm' = 'Friday at 3pm'; 'Saturday at 2:30pm' = 'Saturday at 4pm' }
$ns = (New-Object -ComObject Outlook.Application).GetNamespace('MAPI')
$d = $ns.GetDefaultFolder(16)
$n = 0; $ok = 0
foreach ($f in $d.Folders) {
  if ($f.Name -notlike 'Auctus send*') { continue }
  foreach ($it in $f.Items) {
    $b = [string]$it.Body; $nb = $b
    foreach ($k in $map.Keys) { if ($nb.Contains($k)) { $nb = $nb.Replace($k, $map[$k]); break } }
    if ($nb -ne $b) { if ($Apply) { $it.Body = $nb; $it.Save() }; $n++ } else { $ok++ }
  }
}
Write-Output ("slots moved: $n  already valid: $ok  (apply=" + [bool]$Apply + ")")
