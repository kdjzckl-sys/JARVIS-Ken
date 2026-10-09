# test-mkt-precedence.ps1 - proves [GT] > [MKT] > judge-taste on a SCRATCH ledger.
#
# Never touches a live ledger: builds a throwaway ledger under %TEMP%, drives the real
# curate.ps1 with deltas BY FILE (powershell -File cannot bind [string[]]), and asserts
# on what Read-Ledger sees afterwards. Exit 0 = every assertion held, 1 = any failed.
#
# PS 5.1 / ASCII-only.
#   powershell -NoProfile -ExecutionPolicy Bypass -File bin\tests\test-mkt-precedence.ps1
$ErrorActionPreference = "Stop"
$Loops  = Join-Path (Split-Path -Parent $PSScriptRoot) "loops"
$Curate = Join-Path $Loops "curate.ps1"
. (Join-Path $Loops "lib\ledger-lib.ps1")

$dir = Join-Path $env:TEMP ("mkt-prec-" + [guid]::NewGuid().ToString("N").Substring(0,8))
New-Item -ItemType Directory -Path $dir -Force | Out-Null
$L   = Join-Path $dir "scratch-ledger.md"
$enc = New-Object System.Text.UTF8Encoding($false)
[System.IO.File]::WriteAllText($L, (@(
  "# Lessons: scratch",
  "",
  "## Lessons (newest first)",
  "- [les-00001] helpful=0 harmful=0 seen=2026-10-01 [2026-10-01] Use a dark cinematic grade on every reel so it reads premium.",
  "- [les-00002] helpful=3 harmful=0 seen=2026-10-01 [2026-10-01] Keep every caption under ten words so it reads at a glance.",
  "- [les-00003] helpful=1 harmful=0 seen=2026-10-01 [GT] [2026-10-01] Episodes that named the archetype in the first line started the beta."
) -join "`r`n") + "`r`n", $enc)

$pass = 0; $fail = 0
function Check([bool]$ok, [string]$what) {
  if ($ok) { $script:pass++; Write-Output "  PASS  $what" } else { $script:fail++; Write-Output "  FAIL  $what" }
}
function Run([string[]]$ops, [string[]]$flags = @()) {
  $df = Join-Path $dir ("d-" + [guid]::NewGuid().ToString("N").Substring(0,6) + ".txt")
  [System.IO.File]::WriteAllText($df, (($ops -join "`r`n") + "`r`n"), $enc)
  $a = @('-NoProfile','-ExecutionPolicy','Bypass','-File', $Curate, '-Ledger', $L, '-DeltaFile', $df) + $flags
  $out = & powershell @a 2>&1 | Out-String
  return $out
}
function Get-L { $x = Read-Ledger $L; return $x }
function Find([string]$id, $led) { return @(@($led.Active) + @($led.Retired) | Where-Object { $_.Id -eq $id })[0] }
function IsActive([string]$id) { $x = Get-L; return (@($x.Active | Where-Object { $_.Id -eq $id }).Count -eq 1) }

$m1 = "In product-showcase reels, hold each shot 2.0 to 3.5 seconds. Evidence: mkt-key=test:shot; n=16, 8 accounts, P(direction)=0.977; scratch test."
$m1b = "In product-showcase reels, hold each shot 2.0 to 3.5 seconds. Evidence: mkt-key=test:shot; n=19, 9 accounts, P(direction)=0.981; scratch test re-run."

Write-Output "1. [MKT] ADD lands tagged [MKT]"
$o = Run @("ADD | $m1") @('-FromMkt')
$x = Get-L; $m = Find 'les-00004' $x
Check ($m -and $m.Mkt -and -not $m.Gt) "les-00004 exists and is [MKT]"
Check ((Get-Content -LiteralPath $L -Raw) -match '\[MKT\] \[\d{4}-\d{2}-\d{2}\] In product-showcase') "serialized line carries the [MKT] tag"
Check ((Get-Content -LiteralPath $L -Raw).Contains('<!-- mkt-tier-note -->')) "curate -FromMkt wrote the tier note into the header"

Write-Output "2. [MKT] CONTRADICT retires a judge-taste lesson outright"
$o = Run @("CONTRADICT | les-00001 | grade=dark loses 0.37x in the showcase lab") @('-FromMkt')
$j = Find 'les-00001' (Get-L)
Check (-not (IsActive 'les-00001')) "les-00001 (judge-taste) is no longer active"
Check ($j.RetiredReason -like 'contradicted by market evidence*') "retired reason names market evidence: '$($j.RetiredReason)'"

Write-Output "3. [MKT] can never overrule [GT]"
$o = Run @("CONTRADICT | les-00003 | market says otherwise", "RETIRE | les-00003 | market says otherwise", "REVISE | les-00003 | Market wording replacing a ground-truth lesson must never land.") @('-FromMkt')
$g = Find 'les-00003' (Get-L)
Check ((IsActive 'les-00003') -and $g.Harmful -eq 0 -and $g.Text -like 'Episodes that named*') "les-00003 [GT] untouched (active, harmful=0, text intact)"
Check ($o -match 'cannot overrule') "curate reported the refusal"

Write-Output "4. judge-taste can never overrule [MKT] (or [GT])"
$o = Run @("CONTRADICT | les-00004 | judge disliked it", "RETIRE | les-00004 | judge disliked it", "REVISE | les-00004 | A judge rewrite of a market lesson must never land here.", "CONTRADICT | les-00003 | judge disliked it")
$m = Find 'les-00004' (Get-L); $g = Find 'les-00003' (Get-L)
Check ((IsActive 'les-00004') -and $m.Harmful -eq 0 -and $m.Text -eq (ConvertTo-LedgerAscii $m1)) "les-00004 [MKT] untouched by judge-taste"
Check ((IsActive 'les-00003') -and $g.Harmful -eq 0) "les-00003 [GT] untouched by judge-taste (was reachable before 2026-10-08)"

Write-Output "5. [MKT] REVISE keeps id + counters, swaps the numbers"
$o = Run @("REINFORCE | les-00004 | lab re-run, n grew", "REVISE | les-00004 | $m1b") @('-FromMkt')
$m = Find 'les-00004' (Get-L)
Check ($m.Text -like '*n=19, 9 accounts*' -and $m.Helpful -eq 1 -and $m.Mkt) "les-00004 revised in place, helpful=1, still [MKT]"

Write-Output "6. [GT] CONTRADICT retires an [MKT] lesson, and the lab cannot re-add it"
$o = Run @("CONTRADICT | les-00004 | our own posts: 2.0-3.5s shots finished below our median") @('-FromGt')
$m = Find 'les-00004' (Get-L)
Check (-not (IsActive 'les-00004') -and $m.RetiredReason -like 'contradicted by ground truth*') "les-00004 retired by [GT]: '$($m.RetiredReason)'"
$o = Run @("ADD | $m1") @('-FromMkt')
Check (-not (IsActive 'les-00004') -and $o -match 'duplicate of retired les-00004') "lab re-run cannot resurrect a [GT]-retired lesson"

Write-Output "7. [MKT] slot budget (default 4)"
$adds = 1..5 | ForEach-Object { "ADD | Budget rule number $_ for the scratch test holds across accounts. Evidence: mkt-key=test:b$_; n=9, 4 accounts." }
$o = Run $adds @('-FromMkt')
$x = Get-L
Check (@($x.Active | Where-Object { $_.Mkt }).Count -eq 4) "exactly 4 [MKT] lessons active"
Check ($o -match 'budget full \(4/4 active\)') "5th ADD refused: budget full"

Write-Output "8. a lesson the bridge parked comes back when its cell is admitted again"
$b1 = @($x.Active | Where-Object { $_.Text -like 'Budget rule number 1 *' })[0]
$o = Run @("RETIRE | $($b1.Id) | mkt: held for Kenneth - conflicts with a standing preference") @('-FromMkt')
Check (-not (IsActive $b1.Id)) "$($b1.Id) parked"
$o = Run @("ADD | Budget rule number 1 for the scratch test holds across accounts. Evidence: mkt-key=test:b1; n=11, 5 accounts.") @('-FromMkt')
Check ((IsActive $b1.Id) -and $o -match 're-admitted') "$($b1.Id) re-admitted with its old id"

Write-Output "9. over cap the lower tier is evicted first"
$x = Get-L
$df = Join-Path $dir "empty.txt"; [System.IO.File]::WriteAllText($df, "", $enc)
& powershell -NoProfile -ExecutionPolicy Bypass -File $Curate -Ledger $L -RetireOnly -Cap 5 | Out-Null
$x = Get-L
Check (-not (IsActive 'les-00002')) "judge-taste les-00002 (helpful=3) evicted before unproven [MKT]/[GT] at cap 5"
Check ((IsActive 'les-00003')) "[GT] les-00003 survives the cap"

Write-Output "10. retired boilerplate does not multiply across writes"
& powershell -NoProfile -ExecutionPolicy Bypass -File $Curate -Ledger $L -RetireOnly -Cap 5 -Fingerprint "w=0 d=0" | Out-Null
& powershell -NoProfile -ExecutionPolicy Bypass -File $Curate -Ledger $L -RetireOnly -Cap 5 -Fingerprint "w=0 d=1" | Out-Null
$n = @(Get-Content -LiteralPath $L | Where-Object { $_.Trim() -eq 'Kept for audit and to stop the reflector re-deriving what was already ruled out.' }).Count
Check ($n -eq 1) "boilerplate appears once after repeated writes (found $n)"

Write-Output "11. one batch, one tier"
# PS 5.1 turns a child's stderr into a terminating error under Stop; the refusal IS
# the expected output here, so read it under Continue.
$prevEap = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
$o = & powershell -NoProfile -ExecutionPolicy Bypass -File $Curate -Ledger $L -RetireOnly -FromGt -FromMkt 2>&1 | Out-String
$code = $LASTEXITCODE
$ErrorActionPreference = $prevEap
Check ($code -ne 0 -and $o -match 'ONE source tier') "-FromGt -FromMkt together is refused (exit $code)"

Write-Output "12. CLI error text never becomes a lesson"
$o = Run @("ADD | You've hit your monthly spend limit raise it at claude.ai/settings/usage your session limit resets 2:20pm.")
Check ($o -match 'CLI/API error text') "spend-limit text refused at the writer"

Write-Output "13. a retired reason with parentheses round-trips without eating the lesson text"
$mangled = "- [les-00099] helpful=0 harmful=0 seen=2026-08-26 [2026-08-26] (retired: evicted at cap 12 (score 0) ) Reframe the problem as timing."
$p = ConvertFrom-LedgerLine $mangled
Check ($p.RetiredReason -eq 'evicted at cap 12 (score 0)' -and $p.Text -eq 'Reframe the problem as timing.') "already-mangled line heals: reason='$($p.RetiredReason)' text='$($p.Text)'"
# One same-tier strike on a helpful=0 lesson is enough: harmful 1 > helpful 0.
$o = Run @("CONTRADICT | $($b1.Id) | with 0 clients this can only be met by invention (CLAUDE.md Sec.3 rule 10)") @('-FromMkt')
$x = Get-L; $r = Find $b1.Id $x
Check ((-not (IsActive $b1.Id)) -and $r.Text -like 'Budget rule number 1 *' -and $r.RetiredReason -eq 'harmful=1 > helpful=0 - with 0 clients this can only be met by invention (CLAUDE.md Sec.3 rule 10)') "same-tier CONTRADICT retires on counters and keeps its note; text intact: '$($r.RetiredReason)'"
$line = @(Get-Content -LiteralPath $L | Where-Object { $_.Contains("[$($b1.Id)]") })[0]
$back = ConvertFrom-LedgerLine $line
Check ($back.Text -eq $r.Text -and $back.RetiredReason -eq $r.RetiredReason) "serialized retired line parses back identically"

Write-Output ""
Write-Output ("scratch ledger: {0}" -f $L)
Write-Output ("test-mkt-precedence: {0} passed, {1} failed" -f $pass, $fail)
if ($fail -gt 0) { exit 1 }
Remove-Item -LiteralPath $dir -Recurse -Force -ErrorAction SilentlyContinue
exit 0
