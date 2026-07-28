param([string]$ListFile, [int]$Start=0, [int]$Count=400, [string]$OutFile)

$ProgressPreference='SilentlyContinue'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
[Net.ServicePointManager]::DefaultConnectionLimit = 64
$ua = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"

$urls = @(Get-Content $ListFile | Select-Object -Skip $Start -First $Count | ForEach-Object { [string]$_ })

# STRICT: phone / call / voicemail / reachability only
$kw = 'phone|voicemail|voice mail|call back|calls back|callback|call you back|return(?:ed|ing|s)? (?:my |our |your |the )?calls?|answer(?:ed|s|ing)? the (?:phone|call)|never answers|doesn.t answer|does not answer|didn.t answer|pick(?:s|ed|ing)? up (?:the )?(?:phone|call)|won.t pick up|unreachable|can.?t (?:be )?reach|cannot (?:be )?reach|impossible to reach|hard to reach|no answer|hung up|on hold|dial|hotline|answering service'
$cut = [datetime]'2025-01-01'

$out = New-Object System.Collections.ArrayList
$n=0; $err=0
foreach($u in $urls){
  $n++
  $h = $null
  try {
    $wc = New-Object System.Net.WebClient
    $wc.Headers.Add('User-Agent',$ua)
    $h = $wc.DownloadString($u)
  } catch { $err++; continue }
  if(-not $h -or $h -notmatch 'atApproved'){ continue }

  $bld = ''; $unt = ''
  if($h -match '(\d[\d,]*)\s*buildings?'){ $bld = $matches[1] }
  if($h -match '(\d[\d,]*)\s*units?'){ $unt = $matches[1] }
  $name = ($u -split '/')[-1]

  foreach($m in [regex]::Matches($h,'atApproved\\?"\s*:\s*\\?"(\d{4}-\d{2}-\d{2})')){
    $d = [datetime]$m.Groups[1].Value
    if($d -lt $cut){ continue }
    $s = [Math]::Max(0, $m.Index-2200)
    $blob = $h.Substring($s, $m.Index-$s)
    $b = $blob.LastIndexOf('{\"cons\"')
    if($b -lt 0){ $b = $blob.LastIndexOf('{"cons"') }
    if($b -ge 0){ $blob = $blob.Substring($b) }
    if($blob -notmatch $kw){ continue }
    $txt = $blob -replace '\\"','"' -replace '\\n',' ' -replace '\\u0026','&'
    $txt = ($txt -replace '\s+',' ').Trim()
    if($txt.Length -gt 1000){ $txt = $txt.Substring(0,1000) }
    [void]$out.Add(("{0}`t{1}`t{2}`t{3}`t{4}`t{5}" -f $name,$m.Groups[1].Value,$bld,$unt,$u,$txt))
  }
}
"SCANNED=$n ERR=$err HITS=$($out.Count)"
if($OutFile){ $out | Out-File -Encoding utf8 $OutFile }
