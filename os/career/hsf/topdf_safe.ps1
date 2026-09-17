# Render a built deck to PDF (and optionally PNG pages) via PowerPoint COM.
#
# SAFE variant. The naive version calls $ppt.Quit() unconditionally, which closes every
# presentation Kenneth has open, not just ours. This one only quits PowerPoint if it was
# not already running before we attached, and only ever closes the presentation it opened.
#
# -Notes exports NOTES PAGES instead of slides: each slide reduced at the top of the
# page with its talk track printed underneath. That is the run sheet -- the paper
# backup for a lectern that gives you a mirrored screen instead of presenter view.
param(
  [Parameter(Mandatory = $true)][string]$Src,
  [Parameter(Mandatory = $true)][string]$Dst,
  [string]$Png,
  [int]$Dpi = 96,
  [switch]$Notes
)

$ErrorActionPreference = 'Stop'
$wasRunning = [bool](Get-Process POWERPNT -ErrorAction SilentlyContinue)

$ppt = New-Object -ComObject PowerPoint.Application
$pres = $null
try {
  # ReadOnly, no window, untitled=false -- never disturbs the open editing session
  $pres = $ppt.Presentations.Open($Src, $true, $false, $false)
  if ($Notes) {
    # ExportAsFixedFormat(Path, PDF=2, Intent Print=2, FrameSlides=msoFalse,
    #                     HandoutOrder, OutputType NotesPages=5, PrintHidden=msoFalse)
    # SaveAs cannot reach notes pages -- it only ever writes slides.
    $pres.ExportAsFixedFormat($Dst, 2, 2, 0, 1, 5, 0)
  }
  else {
    $pres.SaveAs($Dst, 32)   # ppSaveAsPDF
  }
}
finally {
  if ($pres) { $pres.Close() }
  if (-not $wasRunning) { $ppt.Quit() }
  [System.Runtime.InteropServices.Marshal]::ReleaseComObject($ppt) | Out-Null
  [GC]::Collect(); [GC]::WaitForPendingFinalizers()
}

Write-Output "PDF: $Dst"

if ($Png) {
  $code = @"
import fitz, os, sys
d = fitz.open(sys.argv[1])
out = sys.argv[2]
os.makedirs(out, exist_ok=True)
for i in range(len(d)):
    d[i].get_pixmap(dpi=$Dpi).save(os.path.join(out, 's%02d.png' % (i + 1)))
print('PNG: %d pages -> %s' % (len(d), out))
"@
  $tmp = [IO.Path]::GetTempFileName() + ".py"
  [IO.File]::WriteAllText($tmp, $code, [Text.UTF8Encoding]::new($false))
  try { & py $tmp $Dst $Png } finally { Remove-Item $tmp -ErrorAction SilentlyContinue }
}
