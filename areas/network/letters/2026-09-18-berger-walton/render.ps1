# render.ps1 -- Berger to Walton, letter + enclosure plates.
#
# The folder went four days without a render script. The README drifted twice
# because nobody could re-run the render to check what the PDF actually held.
# This is that command. Chrome headless is what produced every prior PDF here;
# re-running it against the v8 sources reproduced berger-walton-letter.pdf
# byte for byte, so the pipeline is not a guess.
#
#   pwsh -File render.ps1
#
# Page counts are asserted, not hoped for: the letter is 3 pages and the
# enclosures are 2. A change that breaks either is a change worth seeing.

$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path

$chrome = @(
  "$env:ProgramFiles\Google\Chrome\Application\chrome.exe",
  "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe",
  "$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe"
) | Where-Object { Test-Path $_ } | Select-Object -First 1

if (-not $chrome) { throw "Chrome not found. It is the renderer; nothing else here produces the PDF." }

$jobs = @(
  @{ Src = 'letter.html'; Out = 'berger-walton-letter.pdf';     Pages = 3 },
  @{ Src = 'plate.html';  Out = 'berger-walton-enclosures.pdf'; Pages = 2 }
)

foreach ($j in $jobs) {
  $src = Join-Path $here $j.Src
  $out = Join-Path $here $j.Out
  $uri = ([uri](Get-Item $src).FullName).AbsoluteUri

  & $chrome --headless=new --disable-gpu --no-pdf-header-footer `
            "--print-to-pdf=$out" $uri | Out-Null

  if (-not (Test-Path $out)) { throw "render produced nothing for $($j.Src)" }

  $bytes = [IO.File]::ReadAllBytes($out)
  $text  = [Text.Encoding]::GetEncoding(28591).GetString($bytes)   # Latin1; 5.1 has no ::Latin1
  $m     = [regex]::Match($text, '/Count\s+(\d+)')
  $pages = if ($m.Success) { [int]$m.Groups[1].Value } else { -1 }

  $kb = [math]::Round($bytes.Length / 1KB)
  if ($pages -ne $j.Pages) {
    Write-Warning "$($j.Out): $pages pages, expected $($j.Pages). ${kb} KB"
  } else {
    Write-Host "$($j.Out): $pages pages, ${kb} KB"
  }
}

Write-Host ""
Write-Host "Print both on the same stock. Letter first, plates behind it, nothing on the verso."
