# ultron regate 9 resume: the Python-side probes on the THROWAWAY venv tv9 only. Refuses unless tv9's
# sys.prefix is tv9. Temp layouts go under scratch (TEMP/TMP), never the real uv base or send venv.
param([string]$Repo)
$ErrorActionPreference = 'Continue'
$U  = Split-Path -Parent (Split-Path -Parent $PSCommandPath)      # ...\scratchpad\ultron9
$TV = Join-Path $U 'tv9'
$PY = Join-Path $TV 'Scripts\python.exe'
$P9 = Join-Path $U 'py9'
$pre = ("" + (& $PY -I -B -c "import sys; print(sys.prefix)")).Trim()
if ($pre -ne $TV) { throw "refusing: tv9 python reports sys.prefix '$pre', not '$TV'" }
"tv9 sys.prefix: $pre | version: " + (& $PY -I -B -c "import sys; print(sys.version.split()[0])")
$tmp = Join-Path $U 'tmp9'; New-Item -ItemType Directory -Force $tmp | Out-Null
$env:TEMP = $tmp; $env:TMP = $tmp
"--- wsroot"; & $PY -I -B (Join-Path $P9 'probe_r9_py.py') $Repo $U wsroot 2>&1 | ForEach-Object { "$_" }
"--- vvroot, no plant"; & $PY -I -B (Join-Path $P9 'probe_r9_py.py') $Repo $U vvroot 2>&1 | ForEach-Object { "$_" }
$plant = Join-Path $TV '_virtualenv.py'; $mark = Join-Path $tmp 'vv_marker.txt'
[IO.File]::WriteAllText($plant, "open(r'$mark', 'w').write('ROOT _virtualenv PLANT RAN')`n")
"--- vvroot, with tv9\_virtualenv.py planted (rg8's plant)"
& $PY -I -B (Join-Path $P9 'probe_r9_py.py') $Repo $U vvroot 2>&1 | ForEach-Object { "$_" }
"    marker: " + $(if (Test-Path $mark) { Get-Content $mark } else { 'none' })
Remove-Item $plant, $mark -ErrorAction SilentlyContinue
"--- baseroot (described temp layouts)"; & $PY -I -B (Join-Path $P9 'probe_r9_py.py') $Repo $U baseroot 2>&1 | ForEach-Object { "$_" }
"--- imports"; & $PY -I -B (Join-Path $P9 'probe_r9_py.py') $Repo $U imports 2>&1 | ForEach-Object { "$_" }
"--- namespace dir"; & $PY -I -B (Join-Path $P9 'probe_r9_ns.py') $Repo 2>&1 | ForEach-Object { "$_" }
"--- when"; & $PY -I -B (Join-Path $P9 'probe_r9_when.py') $Repo 2>&1 | ForEach-Object { "$_" }
"--- leftovers in tv9 root: " + ((Get-ChildItem $TV -Force | ForEach-Object Name) -join ', ')
"--- leftovers in tmp9: " + @(Get-ChildItem $tmp -Force).Count
