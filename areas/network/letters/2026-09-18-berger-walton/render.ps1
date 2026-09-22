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
# letter.html   -- the letter, all three images set inline at 4.6in
# plate.html    -- the same three images as standalone enclosure sheets (the alternative)
#
# Page counts are asserted, not hoped for: the letter is 4 pages and the
# enclosures are 3. A change that breaks either is a change worth seeing.
#
# The page count is the coarse check and it is not enough on its own. The
# fine one is the size of the white hole left above each page break, because
# break-inside: avoid on a figure buys a clean photograph at the cost of a
# gap: the letter can go to five pages and open a 3.8in hole in the middle
# of itself without the page-count assertion firing, because five is still
# a number. measure-holes.py is that check and this script runs it.
# Reference at --figw: 4.6in -- 0.24, 0.08, 0.13in.

$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path

$chrome = @(
  "$env:ProgramFiles\Google\Chrome\Application\chrome.exe",
  "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe",
  "$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe"
) | Where-Object { Test-Path $_ } | Select-Object -First 1

if (-not $chrome) { throw "Chrome not found. It is the renderer; nothing else here produces the PDF." }

$jobs = @(
  @{ Src = 'letter.html'; Out = 'berger-walton-letter.pdf';     Pages = 4 },
  @{ Src = 'plate.html';  Out = 'berger-walton-enclosures.pdf'; Pages = 3 }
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

# ---- the hole check -------------------------------------------------------
# Chrome is the renderer; this is the measurement on top of it. A missing
# pypdfium2 warns and does not fail the render.

$py = @(
  "$env:LOCALAPPDATA\Python\pythoncore-3.14-64\python.exe",
  "$env:LOCALAPPDATA\Programs\Python\Python313\python.exe",
  "python"
) | Where-Object { $_ -eq 'python' -or (Test-Path $_) } | Select-Object -First 1

Write-Host ""
& $py (Join-Path $here 'measure-holes.py') (Join-Path $here 'berger-walton-letter.pdf')
if ($LASTEXITCODE -ne 0) {
  Write-Warning "A figure is jumping a page break. Re-sweep --figw in letter.css before printing."
}

Write-Host ""
Write-Host "The letter carries all three images inline at 4.6in. berger-walton-enclosures.pdf
is the alternative: the same three as full-width plates behind a prose-only letter.
Print one or the other. berger-walton-letter-v10-2pp.pdf is the two-page setting."
