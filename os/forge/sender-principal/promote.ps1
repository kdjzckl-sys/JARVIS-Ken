# promote.ps1 -- copy EXACTLY the pinned st-autosend file set into the send root (the M fix).
#
# KENNETH RUNS THIS, ELEVATED, from the installed kit:
#   powershell -NoProfile -ExecutionPolicy Bypass -File C:\ProgramData\jarvis-sender\bin\promote.ps1 `
#       -Digest <the 64-hex digest from ultron's report> `
#       -Audit  C:\Users\lionelke\Downloads\JARVIS\os\forge\audits\<date>-st-autosend-regateN.md
#   ... add -Apply to act. Without it, this is a dry run that changes nothing.
#
# It refuses unless ALL of these hold:
#   1. the PINNED list parses from the repo's run.py (read as text, never executed) and equals
#      the key set of the repo's MANIFEST.json;
#   2. every pinned file exists, is not a link, and the digest computed HERE over those bytes
#      equals -Digest (which Kenneth types) AND MANIFEST.json's digest, file by file;
#   3. the audit file sits in os\forge\audits, is named *-st-autosend*.md, and holds a line that
#      is EXACTLY `st-autosend-pin: <digest> SHIP`. A word in the prose never counts;
#   4. when PINNED includes venv-pin.json, it describes THIS send root's interpreter and equals
#      pin\python-pin.json, which setup-sender wrote from the admin-owned copy;
#   5. no send run holds the ledger lock.
# Then it writes the bytes it hashed (read once, no second read) into code.new-<ts>, re-hashes
# them, swaps code.new-<ts> in for code\ (the old one is kept as code.prev-<ts>), writes the pin
# line into pin\, and re-hashes code\ in place against the same digest.
#
# Trust: the -Digest you type must come from ultron's report as you read it in the session, not
# from a file. The audit file and MANIFEST.json live in the repo, which agents can write; they
# are consistency checks here, not the anchor.
#
# PowerShell 5.1, ASCII only.

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$Digest,
    [Parameter(Mandatory = $true)][string]$Audit,
    [switch]$Apply,
    [string]$SendRoot = 'C:\ProgramData\jarvis-sender',
    [string]$RepoRoot = ''
)

Set-StrictMode -Version 2.0
$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'sender-kit.ps1')

$SendRoot = Get-KitFullPath $SendRoot
$isDefaultRoot = Test-KitSameDir $SendRoot $script:KitDefaultRoot
if (-not $RepoRoot) {
    $kitJson = Join-Path $SendRoot 'bin\kit.json'
    if ((Test-KitUnder $PSScriptRoot (Join-Path $SendRoot 'bin')) -and (Test-Path -LiteralPath $kitJson)) {
        $RepoRoot = (Get-Content -LiteralPath $kitJson -Raw | ConvertFrom-Json).repo_root
    } else {
        $RepoRoot = Join-Path $PSScriptRoot '..\..\..'
    }
}
$RepoRoot = Get-KitFullPath $RepoRoot

if ($Digest -cnotmatch '^[0-9a-f]{64}$') { Stop-Kit "-Digest must be 64 lowercase hex characters (got '$Digest')" }
if ($Apply -and $isDefaultRoot) {
    if (-not (Test-KitElevated)) { Stop-Kit '-Apply into the real send root needs an elevated shell' }
    if (-not (Test-KitSameDir $PSScriptRoot (Join-Path $SendRoot 'bin'))) {
        Stop-Kit "-Apply runs only from the installed kit ($SendRoot\bin\promote.ps1). This copy is in the repo, where an agent can edit it."
    }
}

Write-Host "promote  mode: $(if ($Apply) { 'APPLY' } else { 'DRY RUN (nothing changes; -Apply acts)' })"
Write-Host "  repo     : $RepoRoot"
Write-Host "  send root: $SendRoot"
Write-Host "  digest   : $Digest"
Write-Host ''

try {
    # 1. the pinned list, from the repo's own run.py, cross-checked against MANIFEST.json
    $rels = Get-KitPinnedList $RepoRoot
    $manPath = Join-Path $RepoRoot ($script:KitStRel + '\MANIFEST.json')
    if (-not (Test-Path -LiteralPath $manPath -PathType Leaf)) { throw "no MANIFEST.json at $manPath" }
    Assert-KitNoReparse $manPath $RepoRoot
    $man = Read-KitManifestJson $manPath
    $relSet = New-Object 'System.Collections.Generic.HashSet[string]' ([StringComparer]::Ordinal)
    foreach ($r in $rels) { [void]$relSet.Add($r) }
    $manSet = New-Object 'System.Collections.Generic.HashSet[string]' ([StringComparer]::Ordinal)
    foreach ($k in $man.Files.Keys) { [void]$manSet.Add($k) }
    if (-not $relSet.SetEquals($manSet)) {
        $onlyRun = @($rels | Where-Object { -not $manSet.Contains($_) })
        $onlyMan = @($man.Files.Keys | Where-Object { -not $relSet.Contains($_) })
        throw "run.py PINNED and MANIFEST.json disagree. Only in PINNED: $($onlyRun -join ', '). Only in MANIFEST: $($onlyMan -join ', ')"
    }
    Write-Host "[ok] PINNED parsed from run.py: $($rels.Count) files, same set as MANIFEST.json"

    # 2. read every pinned file once; digest here; compare three ways
    $files = Read-KitPinnedFiles $RepoRoot $rels
    $map = New-KitOrdinalMap
    foreach ($f in $files) { $map[$f.Rel] = $f.Sha }
    $mine = Get-KitManifestDigest $map
    foreach ($f in $files) {
        if ($man.Files[$f.Rel] -ne $f.Sha) { throw "MANIFEST.json says $($f.Rel) is $($man.Files[$f.Rel].Substring(0, [Math]::Min(16, $man.Files[$f.Rel].Length))), the file on disk is $($f.Sha.Substring(0, 16))" }
    }
    if ($mine -ne $man.Digest) { throw "MANIFEST.json digest $($man.Digest) does not match its own file map ($mine)" }
    if ($mine -ne $Digest) { throw "the pinned files hash to $mine, not the -Digest you typed ($Digest). Do not promote: the code on disk is not what ultron pinned." }
    Write-Host "[ok] digest computed here = -Digest = MANIFEST.json: $mine"

    # 3. the audit line
    $hits = Find-KitAuditPinLines $Audit $Digest $RepoRoot
    if ($hits.Count -eq 0) { throw "$Audit holds no line that is exactly 'st-autosend-pin: $Digest SHIP'" }
    $auditFull = Get-KitFullPath $Audit
    $auditSha = Get-KitSha256File $auditFull
    Write-Host "[ok] $([IO.Path]::GetFileName($auditFull)) line $($hits -join ',') is exactly 'st-autosend-pin: $Digest SHIP'"

    # 4. the interpreter pin belongs to this send root
    $vp = @($files | Where-Object { $_.Rel -eq ($script:KitStRel -replace '\\', '/') + '/venv-pin.json' })
    if ($vp.Count -eq 1) {
        $pyPin = Join-Path $SendRoot 'pin\python-pin.json'
        if (-not (Test-Path -LiteralPath $pyPin -PathType Leaf)) { throw "venv-pin.json is pinned but $pyPin is missing: run setup-sender -Step Python first" }
        $vpText = [Text.Encoding]::UTF8.GetString($vp[0].Bytes)
        $wantPrefix = (Join-Path $SendRoot 'python').ToLowerInvariant()
        $vpPrefix = [string]($vpText | ConvertFrom-Json).prefix
        if ($vpPrefix -ne $wantPrefix) { throw "the pinned venv-pin.json describes $vpPrefix, not this send root's interpreter ($wantPrefix). Copy $pyPin into the repo as venv-pin.json and re-pin." }
        $d = Compare-KitPythonPin $vpText ([IO.File]::ReadAllText($pyPin, [Text.Encoding]::UTF8))
        if ($d.Count -gt 0) { throw "the pinned venv-pin.json differs from $pyPin`: $(($d | Select-Object -First 3) -join '; ')" }
        $pyBad = Test-KitPythonTree (Join-Path $SendRoot 'python') $pyPin
        if ($pyBad.Count -gt 0) { throw "the sender interpreter does not verify: $(($pyBad | Select-Object -First 3) -join '; ')" }
        Write-Host "[ok] venv-pin.json = $pyPin, and $SendRoot\python verifies against it"
    } else {
        Write-Host "[--] PINNED has no venv-pin.json: the interpreter is not covered by the digest (run.py's venv check decides at run time)"
    }

    Write-Host ''
    foreach ($f in $files) { Write-Host ("  {0}  {1,8}  {2}" -f $f.Sha.Substring(0, 16), $f.Bytes.Length, $f.Rel) }
    Write-Host ("  {0}  {1,8}  {2}  (pin_state's comparator, not itself pinned)" -f (Get-KitSha256Bytes $man.Raw).Substring(0, 16), $man.Raw.Length, ($script:KitStRel -replace '\\', '/') + '/MANIFEST.json')
    Write-Host ''
    if (-not $Apply) {
        Write-Host "GATE: PASS. Dry run: would write $($files.Count + 1) files into $SendRoot\code and the pin line into $SendRoot\pin\$($script:KitPinName)."
        exit 0
    }

    # ---------------------------------------------------------------- apply
    foreach ($d in @('code', 'pin')) {
        $p = Join-Path $SendRoot $d
        if (-not (Test-Path -LiteralPath $p)) {
            if ($d -eq 'code') { [void][IO.Directory]::CreateDirectory($p) } else { throw "$p is missing: run setup-sender -Step Root first" }
        }
    }
    $task = $null
    if ($isDefaultRoot) {
        $q = Invoke-KitNative 'schtasks.exe' @('/Query', '/TN', $script:KitTaskName)
        if ($q.Code -eq 0) {
            $task = $script:KitTaskName
            $r = Invoke-KitNative 'schtasks.exe' @('/Change', '/TN', $task, '/DISABLE') -WithStderr
            if ($r.Code -ne 0) { throw "could not disable $task for the swap: $($r.Lines -join ' ')" }
            Write-Host "[..] disabled $task for the swap"
        }
    }
    # 5. no send in progress (after the task is disabled, so none can start mid-swap)
    $lock = Join-Path $SendRoot 'state\run.lock'
    if (Test-Path -LiteralPath $lock) {
        try { $fh = [IO.File]::Open($lock, [IO.FileMode]::Open, [IO.FileAccess]::ReadWrite, [IO.FileShare]::None); $fh.Dispose() }
        catch { throw "a send run holds $lock right now (or it is unreadable). Wait for it to finish (each run is capped at 15 minutes), then retry." }
    }
    $ts = Get-Date -Format 'yyyyMMddHHmmssfff'
    $stage = Join-Path $SendRoot "code.new-$ts"
    [void][IO.Directory]::CreateDirectory($stage)
    $manRel = ($script:KitStRel -replace '\\', '/') + '/MANIFEST.json'
    $want = New-KitOrdinalMap
    foreach ($f in $files) {
        $dst = Join-Path $stage ($f.Rel -replace '/', '\')
        [void][IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($dst))
        [IO.File]::WriteAllBytes($dst, $f.Bytes)
        $want[$f.Rel] = $f.Sha
    }
    [IO.File]::WriteAllBytes((Join-Path $stage ($manRel -replace '/', '\')), $man.Raw)
    $want[$manRel] = Get-KitSha256Bytes $man.Raw
    $got = Get-KitTreeMap $stage
    foreach ($k in $want.Keys) { if (-not $got.ContainsKey($k) -or $got[$k] -ne $want[$k]) { throw "staging copy of $k does not match what was hashed" } }
    foreach ($k in $got.Keys) { if (-not $want.ContainsKey($k)) { throw "unexpected file in staging: $k" } }
    if ((Get-KitCodeDigest $stage).Digest -ne $Digest) { throw "staging digest (as run.py would compute it there) is not $Digest" }

    $code = Join-Path $SendRoot 'code'
    $prev = Join-Path $SendRoot "code.prev-$ts"
    $pinFile = Join-Path $SendRoot ('pin\' + $script:KitPinName)
    if (Test-Path -LiteralPath $pinFile) { [IO.File]::Copy($pinFile, "$pinFile.prev-$ts", $true) }
    [IO.Directory]::Move($code, $prev)
    [IO.Directory]::Move($stage, $code)
    if ($isDefaultRoot) {
        Invoke-KitIcacls @($code, '/setowner', "*$($script:KitSidAdmins)", '/T', '/C', '/Q') -Apply
        Invoke-KitIcacls @("$code\*", '/reset', '/T', '/C', '/Q') -Apply
    } else {
        Write-Host '[--] ACL normalisation skipped (test root)'
    }
    $tmp = "$pinFile.tmp"
    [IO.File]::WriteAllText($tmp, "st-autosend-pin: $Digest SHIP`n", [Text.Encoding]::ASCII)
    if (Test-Path -LiteralPath $pinFile) { Remove-Item -LiteralPath $pinFile -Force }
    [IO.File]::Move($tmp, $pinFile)
    $prov = [ordered]@{ digest = $Digest; audit = $auditFull; audit_sha256 = $auditSha; audit_lines = $hits; promoted_at = (Get-Date).ToString('s'); promoted_by = "$env:USERDOMAIN\$env:USERNAME"; files = $files.Count; previous_code = $prev }
    [IO.File]::WriteAllText((Join-Path $SendRoot 'pin\promoted.json'), ($prov | ConvertTo-Json -Depth 3), (New-Object Text.UTF8Encoding($false)))

    # re-hash code\ in place: same files, same digest, and the pin file reads back exactly
    $final = Get-KitTreeMap $code
    foreach ($k in $want.Keys) { if (-not $final.ContainsKey($k) -or $final[$k] -ne $want[$k]) { throw "code\ after the swap: $k does not match" } }
    foreach ($k in $final.Keys) { if (-not $want.ContainsKey($k)) { throw "code\ after the swap holds an extra file: $k" } }
    if ((Get-KitCodeDigest $code).Digest -ne $Digest) { throw "code\ after the swap does not hash to $Digest" }
    if ((Read-KitPinFile $SendRoot) -ne $Digest) { throw "the pin file does not read back as $Digest" }
    if ($task) {
        $r = Invoke-KitNative 'schtasks.exe' @('/Change', '/TN', $task, '/ENABLE') -WithStderr
        if ($r.Code -ne 0) { Write-KitError "promoted, but could not re-enable $task`: $($r.Lines -join ' ')" } else { Write-Host "[..] re-enabled $task" }
    }
    Write-Host "PROMOTED $Digest : $($files.Count + 1) files in $code, pin in $pinFile. Previous code kept in $prev."
    Write-Host "Undo: rename $code to code.bad-$ts, rename $prev back to code, and restore $pinFile.prev-$ts (if present) as $pinFile."
    exit 0
} catch {
    $left = ''
    if ($Apply -and (Get-Variable -Name task -ValueOnly -ErrorAction SilentlyContinue)) { $left = " The task $script:KitTaskName was left DISABLED; re-enable it only after you have looked." }
    Stop-Kit "promote refused: $($_.Exception.Message)$left"
}
