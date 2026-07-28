$ProgressPreference='SilentlyContinue'
[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
$ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"

# url, distinctive phrase, expected date
$checks = @(
 @('https://www.openigloo.com/contact/nyc/db92388f-7d19-4439-b39e-6810116975cc/regal-management-services-llc','Emergency phone numbers rarely pick up','2025-11-23'),
 @('https://www.openigloo.com/contact/nyc/e45bea7d-f2e8-408e-afeb-436deecb6b3c/topaz-realty-management-llc','calling the super close to 20 times','2025-03-03'),
 @('https://www.openigloo.com/contact/nyc/e6ed4b12-5684-4115-b41a-ac5a883a7e8a/elmord-management-llc','don''t answer the phone','2026-04-22'),
 @('https://www.openigloo.com/contact/nyc/068b7c4b-2045-4762-8011-96ae4119a30f/east-village-property-mg','they will not respond to your emails, phone calls, letters','2026-07-08'),
 @('https://www.openigloo.com/contact/nyc/f85b9969-f612-441f-afc3-ada8a528772d/rotner-management','cannot be reached by any means besides phone call','2026-04-02'),
 @('https://www.openigloo.com/contact/nyc/6665a403-16d5-41fe-9743-07517ddc3d57/dominion-management-company','numbers go to voicemail','2026-06-26'),
 @('https://www.openigloo.com/contact/nyc/a1b3045f-3baf-42f7-9471-fb69a18c8597/tri-hill-management','without water for 5 days once because management','2025-09-08'),
 @('https://www.openigloo.com/contact/nyc/d3a5e915-2f4b-4a4a-8a1e-b1101fc36b97/joyland-management','unreachable for repairs','2025-09-29'),
 @('https://www.openigloo.com/contact/nyc/53172203-121e-4a3b-b5a1-9fac403937e0/principal-mgmt','bounce you around until you get sent to voicemail','2025-01-23'),
 @('https://www.openigloo.com/contact/nyc/4c601934-1b0f-4105-b5ad-ff9c9a307b68/dalan-management','management would not answer for several days','2026-06-26')
)

foreach($c in $checks){
  $u=$c[0]; $ph=$c[1]; $dt=$c[2]
  try{ $wc=New-Object System.Net.WebClient; $wc.Headers.Add('User-Agent',$ua); $h=$wc.DownloadString($u) }catch{ "FETCHFAIL $u"; continue }
  $flat = ($h -replace '\\"','"' -replace '\\n',' ' -replace '\\u0026','&')
  $flat = $flat -replace '\s+',' '
  $hasPhrase = $flat.Contains($ph)
  $idx = $flat.IndexOf($ph)
  $dateNear = $false
  if($idx -ge 0){
    $win = $flat.Substring($idx, [Math]::Min(2500, $flat.Length-$idx))
    $m = [regex]::Match($win,'atApproved"\s*:\s*"(\d{4}-\d{2}-\d{2})')
    if($m.Success){ $found=$m.Groups[1].Value; $dateNear = ($found -eq $dt) } else { $found='none' }
  } else { $found='n/a' }
  "{0,-45} phrase={1,-5} expDate={2} foundDate={3}" -f ($u -split '/')[-1], $hasPhrase, $dt, $found
}
