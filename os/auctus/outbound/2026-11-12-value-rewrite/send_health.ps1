# READ-ONLY: why isn't the SHU Outbox draining? Lists today's Sent Items, today's bounce/block notices in
# the Inbox, and the send state of a few Outbox items. Touches nothing.
$ns = (New-Object -ComObject Outlook.Application).GetNamespace('MAPI')
Write-Output ("offline: " + $ns.Offline + "  exchange mode: " + $ns.ExchangeConnectionMode)
$today = (Get-Date).Date
Write-Output "--- Sent Items today"
foreach ($m in $ns.GetDefaultFolder(5).Items) { if ($m.SentOn -gt $today) { Write-Output ("  " + $m.SentOn.ToString('HH:mm') + "  " + $m.To + "  | " + $m.Subject) } }
Write-Output "--- Inbox notices today (bounce / restricted / quarantine)"
$inb = $ns.GetDefaultFolder(6).Items; $inb.Sort('[ReceivedTime]', $true)
$k = 0
foreach ($m in $inb) {
  if ($m.ReceivedTime -lt $today) { break }
  $s = [string]$m.Subject; $f = [string]$m.SenderEmailAddress
  if ($m.Class -ne 43 -or $s -match 'Undeliverable|Delivery|not delivered|restricted|blocked|quarantine|suspicious|unusual' -or $f -match 'postmaster|microsoft|MAILER') {
    Write-Output ("  " + $m.ReceivedTime.ToString('HH:mm') + "  class " + $m.Class + "  " + $f + "  | " + $s)
    $k++
    if ($k -le 2 -and $m.Class -ne 43) { try { Write-Output ("     " + ([string]$m.Body).Substring(0, [Math]::Min(400, ([string]$m.Body).Length)).Replace("`r`n", ' ')) } catch {} }
  }
}
Write-Output "--- Outbox sample"
$i = 0
foreach ($m in $ns.GetDefaultFolder(4).Items) {
  $i++; if ($i -gt 3) { break }
  $r = @(); foreach ($x in $m.Recipients) { $r += ($x.Name + '<' + $x.Address + '> resolved=' + $x.Resolved) }
  Write-Output ("  submitted=" + $m.Submitted + " sent=" + $m.Sent + "  | " + $m.Subject + "  | " + ($r -join '; '))
}
