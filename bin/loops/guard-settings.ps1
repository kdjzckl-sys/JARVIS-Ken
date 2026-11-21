<#
  guard-settings.ps1  --  the inline `claude --settings` JSON that wires bin/loops/guard.ps1 into a
  headless seat as a PreToolUse hook. Windows PowerShell 5.1. ASCII only (PS 5.1 reads a BOM-less
  file as ANSI).

  ultron RG5-P1-1 (2026-11-20): _runner.ps1 launched extro, hunter and pirate every day with
  --dangerously-skip-permissions and no guard; so did the other PowerShell launchers. Every one of
  them now dot-sources this file and appends Get-GuardSettingsArgs to its claude arguments.

  Same shape as bin/agents/spawn.py guard_settings_json and the bus engine's copy: permissions.deny
  plus ONE PreToolUse hook, matcher Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell, command
  `powershell -NoProfile -ExecutionPolicy Bypass -File <repo>/bin/loops/guard.ps1`. Passed INLINE,
  so no settings file sits on disk where a seat could edit it between the write and the read.

  The quoting trap (measured 2026-11-20 on PS 5.1.26100 against a native exe): PS 5.1 does not
  escape the quotes inside a native argument, strips them, and splits the argument at its spaces,
  and an argument that already carries quotes gets wrapped a second time. So the JSON goes out
  with NO literal whitespace (a space inside a JSON string is written as the escape  , which
  JSON decodes back to a space) and every quote escaped for the MSVCRT argv parser (a run of N
  backslashes before a quote becomes 2N backslashes, then \"). With no whitespace PS 5.1 passes
  the argument through untouched. On PowerShell 7.3+ with native argument passing Standard or
  Windows, the runtime escapes by itself, so the plain JSON is passed there.

  Usage (dot-source, then append):
      . (Join-Path <repo> 'bin\loops\guard-settings.ps1')
      $claudeArgs += @(Get-GuardSettingsArgs -Deny $denyList)
  Every function THROWS when guard.ps1 is missing or the JSON can't be made safe. Callers must
  refuse to launch on a throw: no guard, no seat.
#>

$script:JarvisGuardLibDir = $PSScriptRoot
$script:JarvisGuardMatcher = 'Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell'

function Get-GuardScriptPath {
    $dir = if ($script:JarvisGuardLibDir) { $script:JarvisGuardLibDir } else { $PSScriptRoot }
    $p = Join-Path $dir 'guard.ps1'
    if (-not (Test-Path -LiteralPath $p -PathType Leaf)) { throw "guard.ps1 not found at $p" }
    $full = ([System.IO.Path]::GetFullPath($p)) -replace '\\', '/'
    if ($full -match '\s') { $full = '"' + $full + '"' }
    return $full
}

function Get-GuardSettingsJson {
    param([string[]]$Deny = @())
    $gp = Get-GuardScriptPath
    $denyList = New-Object System.Collections.Generic.List[string]
    foreach ($d in @($Deny)) {
        $t = "$d".Trim()
        if ($t -and -not $denyList.Contains($t)) { $denyList.Add($t) }
    }
    $hook = [ordered]@{ type = 'command'; command = "powershell -NoProfile -ExecutionPolicy Bypass -File $gp" }
    $entry = [ordered]@{ matcher = $script:JarvisGuardMatcher; hooks = @($hook) }
    $obj = [ordered]@{
        permissions = [ordered]@{ deny = $denyList.ToArray() }
        hooks       = [ordered]@{ PreToolUse = @($entry) }
    }
    $json = $obj | ConvertTo-Json -Depth 10 -Compress
    # ConvertTo-Json unwraps a 1-element array on some PS 5.1 paths; the hook list must stay a list.
    if ($json -notmatch '"PreToolUse":\[\{' -or $json -notmatch '"hooks":\[\{"type":"command"') {
        throw "guard settings JSON lost its hook arrays: $json"
    }
    return $json
}

function ConvertTo-NativeJsonArg {
    param([Parameter(Mandatory)][string]$Json)
    $mode = Get-Variable -Name PSNativeCommandArgumentPassing -ValueOnly -ErrorAction SilentlyContinue
    if ($PSVersionTable.PSVersion.Major -ge 7 -and ("$mode" -in @('Standard', 'Windows'))) { return $Json }
    $bs = [string][char]92
    # -Compress leaves no whitespace between JSON tokens, so every space left is inside a string.
    $v = $Json.Replace(' ', $bs + 'u0020')
    if ($v -match '\s') { throw "guard settings JSON still holds whitespace after escaping" }
    $v = [regex]::Replace($v, '(\\*)"', { param($m) ($m.Groups[1].Value * 2) + $bs + '"' })
    return $v
}

function Get-GuardSettingsArgs {
    param([string[]]$Deny = @())
    return @('--settings', (ConvertTo-NativeJsonArg -Json (Get-GuardSettingsJson -Deny $Deny)))
}
