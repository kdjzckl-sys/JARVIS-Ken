# Recalculate a workbook in Excel and save it, so formulas carry cached values.
#
#   powershell -NoProfile -File os/career/modeling/bin/recalc.ps1 -Path MODEL.xlsx
#
# openpyxl writes formulas but never computes them: until Excel recalculates and saves,
# every formula reads back as empty and audit_xlsx.py cannot test a single check row.
# Close the workbook in Excel first. A file open elsewhere comes back read-only and is refused.
param([Parameter(Mandatory = $true)][string]$Path)

$full = (Resolve-Path -LiteralPath $Path).Path
$xl = $null
$wb = $null
try {
    $xl = New-Object -ComObject Excel.Application
    $xl.Visible = $false
    $xl.DisplayAlerts = $false
    $wb = $xl.Workbooks.Open($full, 0, $false)
    if ($wb.ReadOnly) {
        Write-Output "REFUSED: $full opened read-only (it is open in Excel). Close it and rerun."
        $wb.Close($false)
        $wb = $null
        exit 3
    }
    $xl.CalculateFull()
    $wb.Save()
    $wb.Close($false)
    $wb = $null
    Write-Output "recalculated and saved: $full"
}
catch {
    Write-Output ("FAILED: " + $_.Exception.Message)
    exit 1
}
finally {
    if ($wb -ne $null) { $wb.Close($false) }
    if ($xl -ne $null) {
        $xl.Quit()
        [void][Runtime.InteropServices.Marshal]::ReleaseComObject($xl)
    }
    [GC]::Collect()
}
