# Removes the JarvisCockpit scheduled task and stops any running instance.

$ErrorActionPreference = "Stop"

$TaskName = "JarvisCockpit"

if (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue) {
    try { Stop-ScheduledTask -TaskName $TaskName } catch { }
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
    Write-Host "Unregistered $TaskName." -ForegroundColor Yellow
} else {
    Write-Host "$TaskName isn't registered." -ForegroundColor DarkGray
}

# Kill any leftover next/node listening on 3001 from the dev server.
$pids = (Get-NetTCPConnection -LocalPort 3001 -State Listen -ErrorAction SilentlyContinue).OwningProcess | Sort-Object -Unique
foreach ($p in $pids) {
    try {
        Stop-Process -Id $p -Force -ErrorAction Stop
        Write-Host "Killed leftover process pid=$p on :3001." -ForegroundColor Yellow
    } catch {
        Write-Warning "Couldn't kill pid=$p -- $($_.Exception.Message)"
    }
}
