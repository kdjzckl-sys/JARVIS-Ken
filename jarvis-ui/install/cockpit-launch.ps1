# Hidden launcher for the jarvis-ui Next.js dev server.
# Invoked by the JarvisCockpit scheduled task. Output is appended to
# runtime/cockpit.log so we can debug without a console window.

$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..").Path
$LogDir = Join-Path $RepoRoot "runtime"
$LogFile = Join-Path $LogDir "cockpit.log"
if (-not (Test-Path $LogDir)) {
    New-Item -ItemType Directory -Path $LogDir | Out-Null
}

Set-Location $RepoRoot

# Stamp the log so we can tell restarts apart.
"`n--- cockpit started $(Get-Date -Format o) pid=$PID ---" |
    Out-File -FilePath $LogFile -Append -Encoding utf8

# npm.cmd resolves through PATHEXT; `*>&1` merges stderr into stdout so the
# tail of cockpit.log captures Next.js compile errors too.
& npm.cmd run dev *>&1 | ForEach-Object {
    $_ | Out-File -FilePath $LogFile -Append -Encoding utf8
}
