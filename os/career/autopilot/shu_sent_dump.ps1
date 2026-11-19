# Read-only: every recipient address in SHU Outlook Sent Items for the last N days ->
# %LOCALAPPDATA%\jarvis\career-autopilot\shu-sent.json. The autopilot treats these addresses as already
# touched, so nobody Kenneth emailed by hand from SHU gets a second first email (verifier #10: the CRM
# missed five people sent from SHU on 2026-11-10). Never sends, moves, marks or deletes anything.
# ASCII only on purpose (the .ps1 BOM edit trap).
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\career\autopilot\shu_sent_dump.ps1 [-Days 365]
param([int]$Days = 365)
$ErrorActionPreference = "Stop"
$StateDir = Join-Path $env:LOCALAPPDATA "jarvis\career-autopilot"
if (-not (Test-Path $StateDir)) { New-Item -ItemType Directory -Path $StateDir | Out-Null }
$Out = Join-Path $StateDir "shu-sent.json"
$PR_SMTP = "http://schemas.microsoft.com/mapi/proptag/0x39FE001F"
try {
    $ol = New-Object -ComObject Outlook.Application
    $ns = $ol.GetNamespace("MAPI")
    $sent = $ns.GetDefaultFolder(5)
    $since = (Get-Date).AddDays(-$Days).ToString("MM/dd/yyyy HH:mm")
    $items = $sent.Items.Restrict("[SentOn] >= '$since'")
    $last = @{}
    $n = 0
    foreach ($it in $items) {
        if ($it.Class -ne 43) { continue }
        $n++
        $d = $it.SentOn.ToString("yyyy-MM-dd")
        foreach ($r in $it.Recipients) {
            $a = $null
            try { $a = $r.PropertyAccessor.GetProperty($PR_SMTP) } catch {}
            if (-not $a) { try { $u = $r.AddressEntry.GetExchangeUser(); if ($u) { $a = $u.PrimarySmtpAddress } } catch {} }
            if (-not $a) { $a = $r.Address }
            if ($a -and $a -match "@") {
                $k = $a.Trim().ToLower()
                if (-not $last.ContainsKey($k) -or $last[$k] -lt $d) { $last[$k] = $d }
            }
        }
    }
    $store = ""
    try { $store = $sent.Store.DisplayName } catch {}
    $ls = [ordered]@{}
    foreach ($k in ($last.Keys | Sort-Object)) { $ls[$k] = $last[$k] }
    $obj = [ordered]@{
        exported = (Get-Date).ToString("yyyy-MM-dd")
        exported_at = (Get-Date).ToString("s")
        mailbox = "SHU Outlook Sent Items"
        store = $store
        days = $Days
        messages_read = $n
        addresses = @($last.Keys | Sort-Object)
        last_sent = $ls
    }
    $obj | ConvertTo-Json -Depth 3 | Out-File -FilePath $Out -Encoding utf8
    Write-Host ("shu-sent: {0} messages, {1} addresses from '{2}' -> {3}" -f $n, $last.Count, $store, $Out)
    exit 0
} catch {
    Write-Host ("shu-sent: FAILED, outreach will stay held: " + $_.Exception.Message)
    exit 2
}
