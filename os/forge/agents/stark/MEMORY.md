# stark -- memory

Owned by ANVIL (forge). Written by stark only, under the close ritual in its agent file (.claude/agents/stark.md, AGENT-HOME block). One dated fact per bullet. Superseded bullets are rewritten in place; dead ones move to MEMORY-archive.md, never deleted.

## Live

- 2026-11-20: Sender-principal (M fix) kit is STAGED at os/forge/sender-principal/ (preflight, setup-sender, promote, install-sender-task, the st-autosend code/data split as a .patch + patch/make_patch.py). Nothing applied; ultron gates it; ANVIL lands the patch after regate 7. README there is the source of truth.
- 2026-11-20: This box is Entra-joined (NOT AD-domain-joined), Intune + SCCM co-managed. Local accounts CodexSandboxOffline/Online exist since 10-02. Max password age 42 d, DisableDomainCreds=0, no AppLocker/WDAC enforcement, seclogon Manual. Reading SeBatchLogonRight needs elevation.
- 2026-11-20: From a Git Bash parent, `whoami.exe` resolves to Git's /usr/bin/whoami. PS scripts must call System32 tools by full path ([Environment]::GetFolderPath('System')); it is also the PATH-hijack vector for elevated scripts. PS 5.1 + $ErrorActionPreference='Stop' + `2>$null` on a native tool throws on any stderr line.
- 2026-11-20: Windows CPython honours python3XY._pth in a full (non-embeddable) layout: no_site=1 even without -S, sys.path is exactly the listed dirs, a planted site-packages .pth does not run (measured on a copy of uv 3.11.15).
- 2026-11-20: Global git core.autocrlf=true here, so `git apply` writes CRLF. Use `git -c core.autocrlf=false apply` for pinned files.
- 2026-11-20: A @dataclass in a module loaded via spec_from_file_location crashes (AttributeError in dataclasses._is_type) unless the module is put in sys.modules first. Use NamedTuple for exact-path modules.
- 2026-11-20: A sys.meta_path finder must not `import` inside find_spec: if the module isn't loaded yet, the import re-enters the finder until RecursionError (hit in the st-autosend write-through child). Import at module top, guard re-entry fail-closed.
- 2026-11-20: run.py manifest's digest restated in PowerShell (ordinal-sorted keys, json.dumps ', '/': ' separators, ensure_ascii escapes) matches Python byte for byte (sender-kit.ps1 Get-KitManifestDigest).

