# ultron regate 9 resume: read-only inventory of scheduled-task actions that run as this user, and the
# script paths they name. Writes JSON to the path given. Changes nothing.
param([string]$Out)
$me = "$env:USERDOMAIN\$env:USERNAME"
$rows = foreach ($t in Get-ScheduledTask -ErrorAction SilentlyContinue) {
    $uid = "$($t.Principal.UserId)"
    if ($uid -and $uid -notmatch [regex]::Escape($env:USERNAME)) { continue }
    if (-not $uid -and $t.TaskPath -like '\Microsoft\*') { continue }
    foreach ($a in @($t.Actions)) {
        if (-not $a.Execute) { continue }
        $line = "$($a.Execute) $($a.Arguments)"
        $paths = [regex]::Matches($line, '(?i)[A-Z]:[\\/][^"''<>|*?\r\n]*?\.(ps1|py|pyw|cmd|bat|mjs|js|vbs|sh)\b') | ForEach-Object { $_.Value }
        [pscustomobject]@{ task = "$($t.TaskPath)$($t.TaskName)"; state = "$($t.State)"; exe = "$($a.Execute)"; scripts = @($paths) }
    }
}
$rows | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath $Out -Encoding utf8
"tasks with actions: " + @($rows).Count
"distinct script paths: " + (@($rows | ForEach-Object { $_.scripts } | Sort-Object -Unique)).Count
