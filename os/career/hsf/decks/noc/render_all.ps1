param([string]$Path, [string]$OutDir)
# Export every slide to PNG; quit PowerPoint only if this script started it and nothing else is open.
$wasRunning = [bool](Get-Process POWERPNT -ErrorAction SilentlyContinue)
New-Item -ItemType Directory -Force $OutDir | Out-Null
$app = New-Object -ComObject PowerPoint.Application
try {
    $pres = $app.Presentations.Open($Path, $true, $false, $false)
    for ($i = 1; $i -le $pres.Slides.Count; $i++) {
        $pres.Slides.Item($i).Export((Join-Path $OutDir ("s{0:D2}.png" -f $i)), "PNG", 1600, 900)
    }
    "exported $($pres.Slides.Count) slides"
    $pres.Close()
} finally {
    if (-not $wasRunning -and $app.Presentations.Count -eq 0) { $app.Quit() }
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($app) | Out-Null
}
