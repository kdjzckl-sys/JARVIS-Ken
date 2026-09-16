param([string]$Src, [string]$Dst, [string]$Png)
$ppt = New-Object -ComObject PowerPoint.Application
$pres = $ppt.Presentations.Open($Src, $true, $false, $false)
$pres.SaveAs($Dst, 32)
$pres.Close(); $ppt.Quit()
[System.Runtime.InteropServices.Marshal]::ReleaseComObject($ppt) | Out-Null
Start-Sleep -Milliseconds 400
if ($Png) {
  $py = "C:\Users\lionelke\AppData\Local\Python\bin\python.exe"
  $code = @"
import pymupdf, sys, os
d = pymupdf.open(r'$Dst')
out = r'$Png'
os.makedirs(out, exist_ok=True)
for i in range(len(d)):
    d[i].get_pixmap(dpi=88).save(os.path.join(out, 's%02d.png' % (i+1)))
print('rendered', len(d))
"@
  $tmp = [IO.Path]::GetTempFileName() + ".py"
  [IO.File]::WriteAllText($tmp, $code, [Text.UTF8Encoding]::new($false))
  & $py $tmp
  Remove-Item $tmp
}
"OK"
