# READ-ONLY audit of the SHU Outbox after Kenneth's sends on 2026-11-12. Touches nothing.
$ErrorActionPreference = 'Stop'
$S = Split-Path -Parent $MyInvocation.MyCommand.Path
$spec = Get-Content -Raw -Encoding UTF8 (Join-Path $S 'signal-update.json') | ConvertFrom-Json
$v2 = @{}; foreach ($u in $spec.update) { $v2[$u.to.ToLower()] = $u }
$held = @{}; foreach ($h in $spec.hold) { $held[$h.ToLower()] = $true }
$ns = (New-Object -ComObject Outlook.Application).GetNamespace('MAPI')
Write-Output ("Outlook offline: " + $ns.Offline)
$ob = $ns.GetDefaultFolder(4)
$rows = @()
foreach ($m in $ob.Items) {
  $to = ([string]$m.To).Trim().Trim("'").ToLower()
  $ver = 'other'
  if ($v2.ContainsKey($to)) { if ($m.Subject -eq $v2[$to].subject) { $ver = 'v2' } elseif ([string]$m.Body -match 'AI operations for small and mid-market firms') { $ver = 'v1+sig' } else { $ver = 'v1' } }
  if ($held.ContainsKey($to)) { $ver = 'HELD-' + $ver }
  $rows += [pscustomobject]@{ to = $to; ver = $ver; cat = [string]$m.Categories; subject = [string]$m.Subject; defer = [string]$m.DeferredDeliveryTime; submitted = [bool]$m.Submitted }
}
$rows | Group-Object ver | Select-Object Name, Count | Format-Table -AutoSize | Out-String | Write-Output
$rows | Where-Object { $_.ver -like 'HELD*' -or $_.ver -eq 'other' } | Select-Object to, ver, subject | Format-Table -AutoSize | Out-String -Width 200 | Write-Output
($rows | Select-Object -First 1 | Format-List defer, submitted | Out-String) | Write-Output
$sent = $ns.GetDefaultFolder(5).Items; $sent.Sort('[SentOn]', $true)
$n = 0; foreach ($m in $sent) { if ($m.SentOn -gt (Get-Date).Date) { $n++ } }
Write-Output ("Sent Items dated today: $n")
