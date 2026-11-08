# gym-alert.ps1 — fires a Windows toast at 06:30 Mon–Sat with today's session label
# Scheduled by structuro 2026-11-08 as the cue-channel patch; registered via gym-alert-task.ps1
# Source of session label: today's daily note (CONNECT block "Train today?" line)

$day = (Get-Date).DayOfWeek
if ($day -eq 'Sunday') { exit 0 }

$noteDate = Get-Date -Format 'yyyy-MM-dd'
$notePath = "C:\Users\lionelke\Downloads\JARVIS\journal\daily\$noteDate.md"

$sessionLabel = 'Get to PF.'
if (Test-Path $notePath) {
    $line = (Get-Content $notePath -Raw) -split "`n" | Where-Object { $_ -match 'Train today\?' } | Select-Object -First 1
    if ($line) {
        $sessionLabel = ($line -replace '.*Train today\?\s*', '').Trim()
    }
}

$title = 'Gym — ' + $sessionLabel
$body  = 'Non-negotiable. 4x/wk. First thing.'

# BurntToast if available; fall back to a blocking MessageBox
if (Get-Command New-BurntToastNotification -ErrorAction SilentlyContinue) {
    New-BurntToastNotification -Text $title, $body
} else {
    Add-Type -AssemblyName System.Windows.Forms
    [System.Windows.Forms.MessageBox]::Show($body, $title, 'OK', 'Information') | Out-Null
}
