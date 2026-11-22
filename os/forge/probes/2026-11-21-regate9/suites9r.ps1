# ultron regate 9 resume: the st-autosend suites on ONE interpreter, one module at a time, -I -B.
# Light step only: Regate5Guard and Regate8Probes are excluded here and run as their own steps.
# Excluded by method name on every interpreter: the two tests that pass `--live` (my hard limit).
# usage: powershell -NoProfile -File suites9r.ps1 -Tag py3|venv -Py <exe> [-PyArgs '-3'] -Repo <repo> [-Heavy Regate5Guard|Regate8Probes]
param([string]$Tag, [string]$Py, [string]$PyArgs = '', [string]$Repo, [string]$Heavy = '')
$S = Split-Path -Parent $PSCommandPath
$H = Join-Path $S 'run_suite9.py'
$live = 'test_live_send_refuses_before_any_repo_import,test_main_refuses_before_the_ledger'
function Free { [int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1024) }
$pre = @(); if ($PyArgs) { $pre = @($PyArgs) }
$steps = if ($Heavy) { @(, @('test_st_autosend', '--only', $Heavy)) } else { @(
    @('test_regate8', '--skip-tests', $live),
    @('test_regate7', '--skip-tests', $live),
    @('test_regate6_origin', '--skip-tests', $live),
    @('test_st_autosend', '--skip', 'Regate5Guard,Regate8Probes', '--skip-tests', $live)) }
foreach ($st in $steps) {
    $f = Free
    if ($f -lt 450) { "$Tag STOP before $($st[0]): $f MB free (floor 450)"; exit 3 }
    $log = Join-Path $S ("suite9_{0}_{1}{2}.log" -f $Tag, $st[0], $(if ($Heavy) { "_$Heavy" } else { '' }))
    $t0 = Get-Date
    & $Py @pre -I -B $H $Repo @st *> $log
    $rc = $LASTEXITCODE
    $res = (Get-Content $log | Where-Object { $_ -match '^(RESULT|Ran |OK|FAILED)' }) -join ' | '
    "{0} {1} rc={2} {3:N0}s free_before={4}MB :: {5}" -f $Tag, $st[0], $rc, ((Get-Date) - $t0).TotalSeconds, $f, $res
}
