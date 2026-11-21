# Read-only: list SHU Outlook Drafts whose recipients never resolved (the 10-29 and 11-20 trap: a COM draft
# made with `.To = <string>` syncs to the server with toRecipients address null). Writes JSON for heal.py.
# Never sends, saves, moves, marks or deletes anything. Runs only while Outlook is ALREADY open (exit 3
# otherwise), because starting Outlook costs ~1.2 GB. ASCII only on purpose (the .ps1 BOM edit trap).
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\career\heal\shu_drafts_check.ps1 [-Out <path>]
param([string]$Out = (Join-Path $env:LOCALAPPDATA "jarvis\career-heal\shu-drafts.json"))
$ErrorActionPreference = "Stop"
$PR_SMTP = "http://schemas.microsoft.com/mapi/proptag/0x39FE001F"
if (-not (Get-Process OUTLOOK -ErrorAction SilentlyContinue)) { Write-Host "shu-drafts: Outlook is not open, skipped"; exit 3 }
try {
    $ol = New-Object -ComObject Outlook.Application
    $ns = $ol.GetNamespace("MAPI")
    $drafts = $ns.GetDefaultFolder(16)
    $rows = New-Object System.Collections.ArrayList
    $n = 0
    foreach ($it in $drafts.Items) {
        if ($it.Class -ne 43) { continue }
        $n++
        $bad = $false
        $recips = New-Object System.Collections.ArrayList
        foreach ($r in $it.Recipients) {
            $a = $null
            try { $a = $r.PropertyAccessor.GetProperty($PR_SMTP) } catch {}
            if (-not $a) { try { $a = $r.Address } catch {} }
            $res = $false
            try { $res = [bool]$r.Resolved } catch {}
            if (-not $a -or -not $res) { $bad = $true }
            [void]$recips.Add([ordered]@{ name = "$($r.Name)"; address = "$a"; resolved = $res; type = [int]$r.Type })
        }
        if ($it.Recipients.Count -eq 0 -and "$($it.To)".Trim()) { $bad = $true }
        if ($bad) {
            [void]$rows.Add([ordered]@{
                entry_id = "$($it.EntryID)"; subject = "$($it.Subject)"; to = "$($it.To)"
                modified = $it.LastModificationTime.ToString("s"); recipients = @($recips)
            })
        }
    }
    $store = ""
    try { $store = $drafts.Store.DisplayName } catch {}
    $obj = [ordered]@{ checked_at = (Get-Date).ToString("s"); store = $store; drafts_read = $n; unresolved = @($rows) }
    $dir = Split-Path $Out
    if (-not (Test-Path $dir)) { New-Item -ItemType Directory -Path $dir | Out-Null }
    $obj | ConvertTo-Json -Depth 6 | Out-File -FilePath $Out -Encoding utf8
    Write-Host ("shu-drafts: {0} drafts read, {1} with an unresolved recipient -> {2}" -f $n, $rows.Count, $Out)
    exit 0
} catch {
    Write-Host ("shu-drafts: FAILED " + $_.Exception.Message)
    exit 2
}
