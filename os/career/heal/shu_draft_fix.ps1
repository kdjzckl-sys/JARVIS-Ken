# Re-address ONE SHU Outlook draft whose recipient never resolved (the 10-29 and 11-20 trap). The fix that
# worked both times: remove the recipients, add the SAME address back, ResolveAll, Save, then a send/receive
# so the server copy gets the address. A send/receive also pushes the Outbox, so it runs ONLY when the
# Outbox is empty.
# Refuses: anything not in Drafts, anything already sent, more than one recipient, an address the draft
# doesn't already name (it never changes who a draft goes to). DRAFTS ONLY: no send verb appears in this file
# on purpose, and test_heal.py checks that it never does.
# Only while Outlook is already open. ASCII only on purpose (the .ps1 BOM edit trap).
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\career\heal\shu_draft_fix.ps1 -EntryId <id> -Address <addr> [-DryRun]
param([Parameter(Mandatory = $true)][string]$EntryId, [Parameter(Mandatory = $true)][string]$Address, [switch]$DryRun)
$ErrorActionPreference = "Stop"
$PR_SMTP = "http://schemas.microsoft.com/mapi/proptag/0x39FE001F"
function Say($m) { Write-Host ("shu-fix: " + $m) }
if ($Address -notmatch '^[^@\s]+@[^@\s]+\.[A-Za-z]{2,}$') { Say "refused: not an address"; exit 2 }
if (-not (Get-Process OUTLOOK -ErrorAction SilentlyContinue)) { Say "Outlook is not open"; exit 3 }
try {
    $ol = New-Object -ComObject Outlook.Application
    $ns = $ol.GetNamespace("MAPI")
    $drafts = $ns.GetDefaultFolder(16)
    $it = $ns.GetItemFromID($EntryId)
    if ($it.Class -ne 43) { Say "refused: not a mail item"; exit 2 }
    if ($it.Parent.EntryID -ne $drafts.EntryID) { Say "refused: not in Drafts"; exit 2 }
    if ($it.Sent) { Say "refused: already sent"; exit 2 }
    if ($it.Recipients.Count -gt 1) { Say "refused: more than one recipient"; exit 2 }
    $named = ("" + $it.To + " " + $(if ($it.Recipients.Count -eq 1) { $it.Recipients.Item(1).Name + " " + $it.Recipients.Item(1).Address } else { "" })).ToLower()
    if (-not $named.Contains($Address.ToLower())) { Say "refused: the draft does not already name $Address"; exit 2 }
    if ($DryRun) { Say ("dry run OK: '" + $it.Subject + "' -> " + $Address); exit 0 }
    while ($it.Recipients.Count -gt 0) { $it.Recipients.Remove(1) }
    $r = $it.Recipients.Add($Address)
    $r.Type = 1
    [void]$it.Recipients.ResolveAll()
    $it.Save()
    $chk = $ns.GetItemFromID($it.EntryID)
    $a = $null
    try { $a = $chk.Recipients.Item(1).PropertyAccessor.GetProperty($PR_SMTP) } catch {}
    if (-not $a) { try { $a = $chk.Recipients.Item(1).Address } catch {} }
    if ("$a".ToLower() -ne $Address.ToLower() -or -not $chk.Recipients.Item(1).Resolved) { Say "FAILED: still unresolved after save"; exit 1 }
    $outbox = $ns.GetDefaultFolder(4)
    if ($outbox.Items.Count -eq 0) {
        $ns.SyncObjects.Item(1).Start()
        Say ("fixed and synced: '" + $chk.Subject + "' -> " + $a)
    } else {
        Say ("fixed locally; Outbox holds " + $outbox.Items.Count + " item(s), so no send/receive was started: '" + $chk.Subject + "'")
    }
    exit 0
} catch {
    Say ("FAILED " + $_.Exception.Message)
    exit 1
}
