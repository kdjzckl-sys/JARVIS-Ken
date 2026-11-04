# Compose channel assets from raw portraits using System.Drawing (no deps). Run: powershell -File compose.ps1
Add-Type -AssemblyName System.Drawing
$root = Resolve-Path (Join-Path $PSScriptRoot '..\..')
$raw = Join-Path $root 'channel\assets\raw'
$out = Join-Path $root 'channel\assets'


function New-Canvas($w, $h) {
  $bmp = New-Object System.Drawing.Bitmap $w, $h
  $g = [System.Drawing.Graphics]::FromImage($bmp)
  $g.SmoothingMode = 'AntiAlias'; $g.InterpolationMode = 'HighQualityBicubic'
  $g.PixelOffsetMode = 'HighQuality'; $g.TextRenderingHint = 'AntiAliasGridFit'
  return @($bmp, $g)
}
function Fill-Bg($g, $w, $h) {
  $rect = New-Object System.Drawing.Rectangle 0, 0, $w, $h
  $lg = New-Object System.Drawing.Drawing2D.LinearGradientBrush $rect, ([System.Drawing.Color]::FromArgb(255, 14, 12, 40)), ([System.Drawing.Color]::FromArgb(255, 44, 24, 70)), 20.0
  $g.FillRectangle($lg, $rect)
  # warm amber glow, bottom center
  $path = New-Object System.Drawing.Drawing2D.GraphicsPath
  $path.AddEllipse([int]($w * 0.2), [int]($h * 0.55), [int]($w * 0.6), [int]($h * 0.9))
  $pg = New-Object System.Drawing.Drawing2D.PathGradientBrush $path
  $pg.CenterColor = [System.Drawing.Color]::FromArgb(90, 255, 170, 60)
  $pg.SurroundColors = @([System.Drawing.Color]::FromArgb(0, 255, 170, 60))
  $g.FillPath($pg, $path)
}
function Draw-Portrait($g, $file, $cx, $cy, $d) {
  # crop top-left 700x700 of the 768 raw (drops the watermark), draw as a circle with amber ring
  $img = [System.Drawing.Image]::FromFile($file)
  $path = New-Object System.Drawing.Drawing2D.GraphicsPath
  $path.AddEllipse($cx - $d / 2, $cy - $d / 2, $d, $d)
  $st = $g.Save(); $g.SetClip([System.Drawing.Drawing2D.GraphicsPath]$path, [System.Drawing.Drawing2D.CombineMode]::Replace)
  $dest = New-Object System.Drawing.Rectangle ([int]($cx - $d / 2)), ([int]($cy - $d / 2)), $d, $d
  $g.DrawImage($img, $dest, 40, 0, 690, 690, [System.Drawing.GraphicsUnit]::Pixel)
  $g.Restore($st)
  $pen = New-Object System.Drawing.Pen ([System.Drawing.Color]::FromArgb(255, 255, 183, 77)), ([single]($d * 0.018))
  $g.DrawEllipse($pen, [single]($cx - $d / 2), [single]($cy - $d / 2), [single]$d, [single]$d)
  $img.Dispose()
}
function Draw-Centered($g, $text, $fontName, $size, $style, $color, $cx, $cy, $spacing) {
  $font = New-Object System.Drawing.Font $fontName, $size, $style, ([System.Drawing.GraphicsUnit]::Pixel)
  $sf = New-Object System.Drawing.StringFormat
  $sf.Alignment = 'Center'; $sf.LineAlignment = 'Center'
  $br = New-Object System.Drawing.SolidBrush $color
  $g.DrawString($text, $font, $br, [single]$cx, [single]$cy, $sf)
}
function Save-Jpg($bmp, $path) {
  $enc = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | ? { $_.MimeType -eq 'image/jpeg' }
  $p = New-Object System.Drawing.Imaging.EncoderParameters 1
  $p.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter ([System.Drawing.Imaging.Encoder]::Quality), 92L
  $bmp.Save($path, $enc, $p)
}
$cream = [System.Drawing.Color]::FromArgb(255, 255, 244, 224)
$amber = [System.Drawing.Color]::FromArgb(255, 255, 183, 77)

# --- avatar 800x800: Margot (host), square crop, no watermark ---
$c = New-Canvas 800 800; $bmp = $c[0]; $g = $c[1]
$img = [System.Drawing.Image]::FromFile((Join-Path $raw 'margot-1.jpg'))
$g.DrawImage($img, (New-Object System.Drawing.Rectangle 0, 0, 800, 800), 30, 0, 700, 700, [System.Drawing.GraphicsUnit]::Pixel)
$img.Dispose()
Save-Jpg $bmp (Join-Path $out 'avatar.jpg'); $g.Dispose(); $bmp.Dispose()

# --- banner 2560x1440; safe area 1546x423 centered: x 507..2053, y 508..931 ---
$W = 2560; $H = 1440
$c = New-Canvas $W $H; $bmp = $c[0]; $g = $c[1]
Fill-Bg $g $W $H
$d = 380
Draw-Portrait $g (Join-Path $raw 'margot-1.jpg') 260 720 440
Draw-Portrait $g (Join-Path $raw 'gus-1.jpg') 2300 720 440

Draw-Centered $g 'NAP TIME NETWORK' 'Georgia' 104 ([System.Drawing.FontStyle]::Bold) $cream 1280 680 0
Draw-Centered $g 'AI comedy by babies, for adults' 'Segoe UI' 56 ([System.Drawing.FontStyle]::Regular) $amber 1280 790 0
Draw-Centered $g 'New episodes daily' 'Segoe UI' 38 ([System.Drawing.FontStyle]::Regular) ([System.Drawing.Color]::FromArgb(200, 255, 244, 224)) 1280 868 0
Save-Jpg $bmp (Join-Path $out 'youtube-banner-2560x1440.jpg'); $g.Dispose(); $bmp.Dispose()

# --- Facebook cover 1640x624 (shows 820x312 @2x); text centered, portraits at edges ---
$W = 1640; $H = 624
$c = New-Canvas $W $H; $bmp = $c[0]; $g = $c[1]
Fill-Bg $g $W $H
$d = 300
Draw-Portrait $g (Join-Path $raw 'margot-1.jpg') 250 312 300
Draw-Portrait $g (Join-Path $raw 'gus-1.jpg') 1390 312 300

Draw-Centered $g 'NAP TIME' 'Georgia' 56 ([System.Drawing.FontStyle]::Bold) $cream 820 270 0
Draw-Centered $g 'NETWORK' 'Georgia' 56 ([System.Drawing.FontStyle]::Bold) $cream 820 345 0
Draw-Centered $g 'AI comedy, for adults' 'Segoe UI' 26 ([System.Drawing.FontStyle]::Regular) $amber 820 410 0
Save-Jpg $bmp (Join-Path $out 'facebook-cover-1640x624.jpg'); $g.Dispose(); $bmp.Dispose()

Get-ChildItem $out -Filter *.jpg | % { $i = [System.Drawing.Image]::FromFile($_.FullName); "{0} {1}x{2}" -f $_.Name, $i.Width, $i.Height; $i.Dispose() }
