# Hidden launcher for the jarvis-ui Next.js dev server.
# Invoked by the JarvisCockpit scheduled task.
#
# Why cmd /c instead of piping npm through PowerShell:
#   The PowerShell pipeline (& npm | ForEach-Object Out-File) creates
#   back-pressure on stdout that, under Task Scheduler with no real
#   console attached, causes node to exit silently shortly after Next.js
#   prints "Ready in X.Xs". cmd.exe with native > redirection has no
#   such issue — the file handle is opened by cmd itself, node writes
#   to it directly, no PS pipeline in the path.
#
# -Wait keeps THIS launcher process alive holding the cmd -> npm -> node
# chain. The scheduled task stays in "Running" state for the whole
# server lifetime.

$ErrorActionPreference = "Stop"

$RepoRoot = (Resolve-Path "$PSScriptRoot\..").Path
$LogDir = Join-Path $RepoRoot "runtime"
$LogFile = Join-Path $LogDir "cockpit.log"
if (-not (Test-Path $LogDir)) {
    New-Item -ItemType Directory -Path $LogDir | Out-Null
}

# Stamp the log so restarts are easy to identify when debugging.
"`n--- cockpit started $(Get-Date -Format o) launcher pid=$PID ---" |
    Out-File -FilePath $LogFile -Append -Encoding utf8

Set-Location $RepoRoot

# Use cmd /c so stdout + stderr land in the log file via cmd's native
# redirection. PowerShell never sees the npm output, so there is no
# pipeline that can deadlock under Task Scheduler.
$logForCmd = $LogFile.Replace('"', '""')
$cmdLine   = "npm.cmd run dev >> `"$logForCmd`" 2>&1"

Start-Process -FilePath "cmd.exe" `
    -ArgumentList "/c", $cmdLine `
    -WorkingDirectory $RepoRoot `
    -WindowStyle Hidden `
    -Wait
