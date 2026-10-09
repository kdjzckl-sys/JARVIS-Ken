"""Add an off-box backup freshness alarm to bin/loops/loop-health.ps1 (ANVIL, 2026-10-09).

Keeps the file's UTF-8 BOM and CRLF, applies exact-match-once replacements, stages every
change before writing, and backs up the original next to this script.
Usage: python -I patch_loop_health.py <repo_root>
"""
import hashlib
import os
import shutil
import sys

ROOT = sys.argv[1]
PATH = os.path.join(ROOT, "bin", "loops", "loop-health.ps1")
HERE = os.path.dirname(os.path.abspath(__file__))
BOM = bytes([0xEF, 0xBB, 0xBF])
CRLF = chr(13) + chr(10)

raw = open(PATH, "rb").read()
assert raw[:3] == BOM, "expected BOM"
text = raw[3:].decode("ascii").replace(CRLF, "\n")
assert "\r" not in text


def once(old, new):
    global text
    n = text.count(old)
    assert n == 1, "expected exactly 1 match, found %d: %r" % (n, old[:60])
    text = text.replace(old, new)


once("""$out = [ordered]@{
  generated = $now.ToString('s')
  summary   = $summary
  attention = $attention
  gitLock   = $gitLock
  loops     = $loops
}""", """# --- off-box backup freshness (2026-10-09) -----------------------------------
# GitHub rejected every push from 2026-09-22 to 2026-10-09 (a 149.6 MB file went in
# through the Stop hook's `git add -A`) and nobody saw it for 17 days: each rejection
# carried a unique Trace id, so the watchdog's dedup never fired, and nothing reads
# watchdog.log. This reads LOCAL refs only (origin/main is refreshed by the
# watchdog's fetch/push every tick, so no network here): if the oldest commit that
# exists only on this box is 24h+ old, the backup is not being received. Read-only.
$backup = $null
$prevEap = $ErrorActionPreference
try {
  $ErrorActionPreference = 'Continue'
  $repoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..\\..')).Path
  $unpushed = @(& git -C $repoRoot rev-list --reverse origin/main..main 2>$null)
  if ($LASTEXITCODE -eq 0 -and $unpushed.Count -gt 0) {
    $oldestTs = [long](("" + (& git -C $repoRoot log -1 --format=%ct $unpushed[0] 2>$null)).Trim())
    $oldest = ([DateTimeOffset]::FromUnixTimeSeconds($oldestTs)).LocalDateTime
    $ageH = [math]::Round(($now - $oldest).TotalHours, 1)
    if ($ageH -ge 24) {
      $backup = [ordered]@{ unpushed = $unpushed.Count; oldestUnpushed = $oldest.ToString('s'); ageHours = $ageH }
    }
  }
} catch { $backup = $null } finally { $ErrorActionPreference = $prevEap }

$out = [ordered]@{
  generated = $now.ToString('s')
  summary   = $summary
  attention = $attention
  gitLock   = $gitLock
  backup    = $backup
  loops     = $loops
}""")

once("""  $sb = New-Object System.Text.StringBuilder
  if ($gitLock) {""", """  $sb = New-Object System.Text.StringBuilder
  if ($backup) {
    [void]$sb.AppendLine(("- **Off-box backup STALE**: {0} commit(s) exist only on this box; the oldest is {1}h old ({2}). GitHub is not receiving pushes - check 'ERROR git-push' in the watchdog log." -f `
      $backup.unpushed, $backup.ageHours, $backup.oldestUnpushed))
  }
  if ($gitLock) {""")

out = BOM + text.replace("\n", CRLF).encode("ascii")
backup = os.path.join(HERE, "loop-health.ps1.pre-patch")
if not os.path.exists(backup):
    shutil.copyfile(PATH, backup)
open(PATH, "wb").write(out)
print("patched", PATH, "sha256", hashlib.sha256(out).hexdigest()[:16], "backup", backup)
