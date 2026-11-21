# Launcher for one wfloop tick (os/forge/wfloop/wfloop.py). ASCII only on purpose (the PS 5.1 BOM trap).
# Builds the guard hook + fleet denies exactly as bin/agents/_runner.ps1 does (no guard, no run), adds a hard deny on
# the logged-in browser and LinkedIn tools (CLAUDE.md section 6: no headless LinkedIn, ever), stamps today in ET, and
# hands off to the Class C supervisor. Logs to runtime/wfloop/wfloop.log.
#   powershell -NoProfile -ExecutionPolicy Bypass -File os\forge\wfloop\run-wfloop.ps1 -Config os\career\loops\jobs.wfloop.json
#   ... -Config <cfg> -DryRun     (the $0 preflight only: guards + stubbed run, no model call)
#   ... -Smoke                    (one tiny headless Workflow call; must PASS before install-wfloop-cron.ps1 will install)
param([string]$Config, [switch]$DryRun, [switch]$Smoke)
$ErrorActionPreference = "Continue"
$RepoRoot = (Resolve-Path "$PSScriptRoot\..\..\..").Path
Set-Location $RepoRoot
$Py = "C:\Users\lionelke\AppData\Local\Python\bin\python.exe"
$PyArgs = @()
if (-not (Test-Path $Py)) { $Py = "py"; $PyArgs = @("-3") }
$LogDir = Join-Path $RepoRoot "runtime\wfloop"
if (-not (Test-Path $LogDir)) { New-Item -ItemType Directory -Path $LogDir | Out-Null }
$Log = Join-Path $LogDir "wfloop.log"
$et = [System.TimeZoneInfo]::ConvertTimeBySystemTimeZoneId([DateTime]::UtcNow, 'Eastern Standard Time')
$today = $et.ToString('yyyy-MM-dd')

$argFile = $null
if (-not $DryRun) {
    try {
        . (Join-Path $RepoRoot 'bin\lib\fleet-deny.ps1')
        . (Join-Path $RepoRoot 'bin\loops\guard-settings.ps1')
        $denyCsv = Get-FleetDenyArg -Also @('mcp__claude-in-chrome', 'mcp__linkedin')
        $guardJson = Get-GuardSettingsJson -Deny ($denyCsv -split ',')
        $extra = @('--disallowedTools', $denyCsv, '--settings', $guardJson)
    } catch {
        Add-Content -Path $Log -Value ("[{0}] REFUSED no guard: {1}" -f (Get-Date -Format "yyyy-MM-dd HH:mm:ss"), $_.Exception.Message)
        Write-Host "wfloop: refusing an unguarded run: $($_.Exception.Message)"
        exit 2
    }
    $argFile = Join-Path $LogDir ("guard-{0}.json" -f [guid]::NewGuid().ToString('N'))
    [System.IO.File]::WriteAllText($argFile, (ConvertTo-Json -InputObject $extra -Compress), (New-Object System.Text.UTF8Encoding $false))
}

if ($Smoke) {
    $PyArgs += @("-I", (Join-Path $PSScriptRoot "wfloop.py"), "smoke", "--today", $today, "--guard-args", $argFile)
} else {
    if (-not $Config) { Write-Host "wfloop: pass -Config <path> or -Smoke"; exit 2 }
    $PyArgs += @("-I", (Join-Path $PSScriptRoot "wfloop.py"), "tick", $Config, "--today", $today)
    if ($DryRun) { $PyArgs += "--dry-run" } else { $PyArgs += @("--guard-args", $argFile) }
}
Add-Content -Path $Log -Value ("[{0}] START {1}{2}" -f (Get-Date -Format "yyyy-MM-dd HH:mm:ss"), $(if ($Smoke) { "smoke" } else { $Config }), $(if ($DryRun) { " (dry run)" } else { "" }))
$out = & $Py @PyArgs 2>&1 | Out-String
$rc = $LASTEXITCODE
if ($argFile) { Remove-Item $argFile -Force -ErrorAction SilentlyContinue }
Add-Content -Path $Log -Value ("[{0}] rc={1} {2}" -f (Get-Date -Format "yyyy-MM-dd HH:mm:ss"), $rc, $out.Trim())
Write-Host $out.Trim()
exit $rc
