# Backtest baseline: every email Kenneth actually SENT from SHU Outlook to an address in the Auctus
# pipeline, and whether that address ever wrote back (Inbox). Read-only. Writes history.json beside it.
$ErrorActionPreference = 'Stop'
$S = Split-Path -Parent $MyInvocation.MyCommand.Path
$deals = (Get-Content -Raw -Encoding UTF8 'C:\Users\lionelke\Downloads\JARVIS\areas\auctus\lambo\deals.json' | ConvertFrom-Json).deals
$side = Get-Content -Raw -Encoding UTF8 'C:\Users\lionelke\Downloads\JARVIS\areas\auctus\enrich\channels.json' | ConvertFrom-Json
$addr = @{}
foreach ($d in $deals) { $e = [string]$d.channels.email; if ($e -match '^[^@\s]+@[^@\s]+\.[a-z]+$' -and $e -notmatch '^firstname@') { $addr[$e.ToLower()] = $d.title } }
foreach ($p in $side.PSObject.Properties) { foreach ($q in $p.Value.PSObject.Properties) { $v = $q.Value; if ($v -is [psobject] -and $v.email) { $addr[([string]$v.email).ToLower()] = $p.Name } } }
$ns = (New-Object -ComObject Outlook.Application).GetNamespace('MAPI')
$sent = $ns.GetDefaultFolder(5).Items
$inbox = $ns.GetDefaultFolder(6).Items
$rows = @(); $to = @{}
foreach ($m in $sent) {
  if ($m.Class -ne 43) { continue }
  $r = ([string]$m.To).Trim().Trim("'").ToLower()
  foreach ($x in ($r -split ';')) {
    $x = $x.Trim().Trim("'")
    if ($addr.ContainsKey($x)) {
      $rows += [pscustomobject]@{ to = $x; firm = $addr[$x]; subject = [string]$m.Subject; sent = $m.SentOn.ToString('yyyy-MM-dd'); words = (([string]$m.Body -split '\s+') | Where-Object { $_ }).Count; body = ([string]$m.Body).Substring(0, [Math]::Min(700, ([string]$m.Body).Length)) }
      $to[$x] = $true
    }
  }
}
$rep = @{}
foreach ($m in $inbox) {
  if ($m.Class -ne 43) { continue }
  $f = ([string]$m.SenderEmailAddress).ToLower()
  if ($to.ContainsKey($f)) { $rep[$f] = [pscustomobject]@{ from = $f; subject = [string]$m.Subject; got = $m.ReceivedTime.ToString('yyyy-MM-dd'); text = ([string]$m.Body).Substring(0, [Math]::Min(300, ([string]$m.Body).Length)) } }
}
@{ sent = $rows; replies = @($rep.Values) } | ConvertTo-Json -Depth 4 | Out-File -Encoding utf8 (Join-Path $S 'history.json')
Write-Output ("pipeline addresses: " + $addr.Count + "  sent emails to them: " + $rows.Count + "  distinct recipients: " + $to.Count + "  replied: " + $rep.Count)
