# FRIDAY launcher. Reuses the jarvis-voice venv - nothing to install.
#   .\run-friday.ps1              start the HUD
#   .\run-friday.ps1 -Devices     print the audio device report and exit
#   .\run-friday.ps1 -Selftest    run the 155 credential-free checks and exit
#
# ASCII only on purpose: Write/Edit strips the UTF-8 BOM from .ps1 files, and a
# non-ASCII character in a BOM-less file turns into mojibake that can terminate
# a string mid-script.
param(
    [switch]$Devices,
    [switch]$Selftest
)

$ErrorActionPreference = "Stop"
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$python = Join-Path (Split-Path -Parent $here) "jarvis-voice\.venv\Scripts\python.exe"

if (-not (Test-Path $python)) {
    Write-Error "jarvis-voice venv not found at $python - FRIDAY reuses it for faster-whisper and sounddevice."
}

Push-Location $here
try {
    if ($Selftest) {
        & $python "selftest.py"
    }
    elseif ($Devices) {
        & $python -m friday --devices
    }
    else {
        Write-Host "FRIDAY starting. Ctrl+Alt+M to arm, Ctrl+Alt+Space to answer, Ctrl+Alt+X to close out."
        & $python -m friday
    }
    exit $LASTEXITCODE
}
finally {
    Pop-Location
}
