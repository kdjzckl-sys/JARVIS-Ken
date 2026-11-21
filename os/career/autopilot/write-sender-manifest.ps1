# Kenneth runs this himself. It writes the S&T sender's MANIFEST at the digest Ultron pinned in regate 7.
#   powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\lionelke\Downloads\JARVIS\os\career\autopilot\write-sender-manifest.ps1
# It refuses unless the live digest is exactly the regate-7 SHIP pin. It sends nothing, arms no task and
# registers nothing. Written by OUTCRY 2026-11-20 (the write itself stays Kenneth's keystroke by design).
$ErrorActionPreference = 'Stop'
$Pin = '59f29c63bd98fb41da21ea70c3e14703aa9376bdd22cffb91db95041f5cfaad8'
Set-Location 'C:\Users\lionelke\Downloads\JARVIS'

$audit = 'os\forge\audits\2026-11-20-st-autosend-regate7.md'
if (-not (Select-String -Path $audit -Pattern "st-autosend-pin: $Pin SHIP" -SimpleMatch -Quiet)) {
  Write-Host "STOP: $audit has no SHIP pin line for $Pin." -ForegroundColor Red; exit 1
}

$printed = (& py -3 -I os/forge/st-autosend/run.py manifest 2>&1 | Out-String)
$m = [regex]::Match($printed, 'digest\s+([0-9a-f]{64})')
if (-not $m.Success) { Write-Host "STOP: could not read the live digest:`n$printed" -ForegroundColor Red; exit 1 }
$live = $m.Groups[1].Value
Write-Host "live digest : $live"
Write-Host "regate 7 pin: $Pin"
if ($live -ne $Pin) { Write-Host 'STOP: they differ. The pin does not cover this code; ask ANVIL for a new delta.' -ForegroundColor Red; exit 1 }

$ans = Read-Host 'They match. Write the manifest now? (type yes)'
if ($ans -ne 'yes') { Write-Host 'Nothing written.'; exit 0 }

& py -3 -I os/forge/st-autosend/run.py manifest --write
Write-Host ''
Write-Host '--- status (expect: audit pin : OK, pinned by 2026-11-20-st-autosend-regate7.md; code : OK) ---'
& py -3 -I os/forge/st-autosend/run.py status
Write-Host ''
Write-Host 'Done. This binds the pin and allows ONE supervised run. The unattended task stays blocked on RG7-P1-1 / RG7-P1-2 (Track B).'
