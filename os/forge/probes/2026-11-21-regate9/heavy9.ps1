# ultron regate 9 resume: one heavy suite class under a RAM watchdog. Starts only at >= 1,200 MB free;
# kills the whole process tree if free RAM falls under 450 MB while it runs.
# usage: powershell -NoProfile -File heavy9.ps1 -Tag py3|venv -Py <exe> [-PyArgs -3] -Repo <repo> -Class Regate5Guard|Regate8Probes
param([string]$Tag, [string]$Py, [string]$PyArgs = '', [string]$Repo, [string]$Class)
$S = Split-Path -Parent $PSCommandPath
function Free { [int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1024) }
$f0 = Free
if ($f0 -lt 1200) { "$Tag $Class SKIP: $f0 MB free (needs 1,200)"; exit 4 }
$log = Join-Path $S "suite9_${Tag}_test_st_autosend_$Class.log"
$args2 = @(); if ($PyArgs) { $args2 += $PyArgs }
$args2 += @('-I', '-B', (Join-Path $S 'run_suite9.py'), $Repo, 'test_st_autosend', '--only', $Class)
$p = Start-Process -FilePath $Py -ArgumentList $args2 -RedirectStandardOutput $log -RedirectStandardError "$log.err" -NoNewWindow -PassThru
$min = $f0; $t0 = Get-Date
while (-not $p.HasExited) {
    Start-Sleep -Milliseconds 1500
    $f = Free; if ($f -lt $min) { $min = $f }
    if ($f -lt 450) { & taskkill.exe /T /F /PID $p.Id | Out-Null; "$Tag $Class KILLED on RAM: $f MB free"; exit 3 }
}
$p.WaitForExit()
$res = (@(Get-Content $log, "$log.err" -ErrorAction SilentlyContinue) | Where-Object { $_ -match '^(RESULT|Ran |OK|FAILED)' }) -join ' | '
"{0} {1} rc={2} {3:N0}s free_start={4}MB free_min={5}MB :: {6}" -f $Tag, $Class, $p.ExitCode, ((Get-Date) - $t0).TotalSeconds, $f0, $min, $res
