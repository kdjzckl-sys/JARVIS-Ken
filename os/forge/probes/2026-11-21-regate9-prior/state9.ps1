# ultron regate 9: READ-ONLY state of the real repo for the RG9-P1-1 class (has it been used?).
# usage: powershell -NoProfile -File state9.ps1   (run from the repo root)
$ErrorActionPreference = 'Continue'
$g = Get-Item -Force .git
"'.git' is a: " + $(if ($g.PSIsContainer) { 'DIRECTORY' } else { 'FILE -> ' + (Get-Content .git -Raw) })
"hooks (non-sample): " + ((Get-ChildItem -Force .git\hooks | Where-Object { $_.Name -notlike '*.sample' } | ForEach-Object Name) -join ', ')
"gitlinks (mode 160000) in the index: " + @(git ls-files -s | Where-Object { $_ -like '160000*' }).Count
".gitmodules present: " + (Test-Path .gitmodules)
"root .gitattributes: " + $(if (Test-Path .gitattributes) { (Get-Content .gitattributes | Select-Object -First 5) -join ' | ' } else { 'none' })
".git/info/attributes: " + (Test-Path .git\info\attributes)
"extensions.worktreeConfig: " + (git config --get extensions.worktreeConfig)
$rx = '^(filter\.|diff\.[^.]+\.(textconv|command)|merge\.[^.]+\.driver|core\.(fsmonitor|hookspath|sshcommand|pager|editor|askpass|gitproxy|attributesfile)|gpg\.|commit\.gpgsign|tag\.gpgsign|credential\.|include\.|includeif\.|alias\.|submodule\.|sequence\.editor|pager\.|web\.browser|browser\.|uploadpack\.|receivepack\.|protocol\.|url\.)'
"program-naming config keys, every scope:"
git config --list --show-scope --show-origin | ForEach-Object {
  $parts = $_ -split "`t", 3
  if ($parts.Count -eq 3 -and ($parts[2] -split '=', 2)[0].ToLowerInvariant() -match $rx) { "  $($parts[0]) $($parts[2])" }
}
"nested .git entries under the work tree (depth <= 4, excluding the root .git and node_modules):"
Get-ChildItem -Force -Recurse -Depth 4 -Filter .git -ErrorAction SilentlyContinue |
  Where-Object { $_.FullName -ne (Resolve-Path .git).Path -and $_.FullName -notmatch '\\node_modules\\' } |
  ForEach-Object { $rel = $_.FullName.Substring((Get-Location).Path.Length + 1); $ign = (git check-ignore -q -- (Split-Path $rel -Parent)) ; "  $rel  ignored=" + ($LASTEXITCODE -eq 0) }
