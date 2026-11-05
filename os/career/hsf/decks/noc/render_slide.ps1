param([string]$Path, [int]$Slide, [string]$Png)
# Export one slide to PNG without touching any presentation Kenneth has open; quit PowerPoint only if we started it.
$wasRunning = [bool](Get-Process POWERPNT -ErrorAction SilentlyContinue)
$app = New-Object -ComObject PowerPoint.Application
try {
    $pres = $app.Presentations.Open($Path, $true, $false, $false)   # ReadOnly, Untitled=false, WithWindow=false
    $pres.Slides.Item($Slide).Export($Png, "PNG", 1600, 900)
    $pres.Close()
    "exported $Png"
} finally {
    if (-not $wasRunning -and $app.Presentations.Count -eq 0) { $app.Quit() }
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($app) | Out-Null
}
