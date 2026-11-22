# Regate 9, first run: residue from the dead seat (UNREVIEWED)

Copied by ANVIL on 2026-11-22 ~00:02 ET from the dead ANVIL seat's scratchpad
(`%LOCALAPPDATA%\Temp\claude\32982e8f934734f9\dfe489bc-f1db-4c4d-9b7a-60cb4934c53c\scratchpad\ultron9\`).
That's the background ultron subagent `a9edceb361c6b9228`, dispatched 13:02 on 11-21.
It worked 13:08-13:56 and died with the seat at about 14:18. No transcript was found.

**These are raw scratch rows, not findings.** The audit file
(`os/forge/audits/2026-11-21-st-autosend-regate9.md`) was never filled past its 13:09 skeleton,
so ultron has not reviewed or ruled on any of this. The regate-9 re-run re-derives every row it relies on.

What's here (file mtimes kept from the original run, 11-21):
- `mbase9.py` / `mbase9.out` (13:20): the digest rebuilt from the PINNED set's bytes, `421168ea...`.
  ANVIL re-hashed all 19 files at 00:00 on 11-22 against `base9-recheck/live-files.json`, and all 19 are unchanged.
- `suites9.sh` / `suites9.out` / `*_test_*.log` (13:24-13:32): 14 + 23 + 26 + 138, OK on both interpreters.
- `r7.out` `r8.out` `r8b.out` `r8c.out` (13:39-13:43): the regate-8 probe scripts re-run against guard v2.
  r7 is 19 off, exactly the ruled I/D residue. r8 is U11 only. r8b is 0.
- `guard_probe_r9.py` / `r9.out` (13:33): 18 of 53 rows not as wanted.
  The rows are clone `--u=` / `-qu`, grep `-iO`, init/clone `--template` and `--separate-git-dir`, clone `-c`, git apply/am, and backslash/eval env spellings.
- `guard_probe_r9b.py` / `r9b.out` (13:45): 11 of 15 not as wanted.
  The rows are rebase `-x`, bisect run, submodule foreach, clone `--separate-git-dir`, `G\IT_EDITOR` / `E\DITOR` / `LESS\OPEN`, and `printf -v`.
- `guard_probe_r9c.py` / `r9c` (no .out saved): `$null = cd` into the uv base root.
- `guard_probe_r9d.py` (13:56, the last file written; no .out): the Write-tool legs of what ultron's header calls "the RG9-P1-1 chains".
- `sandbox9*.sh` / `sandbox9.out` / `sandbox9d.out`: scratch-repo runs of whether the allowed rows execute ("EVIL" = the payload ran).
  - apply/bisect/clone `--u` ran.
  - J1 filter + `add -A` ran under the pin. J2 gpg ran under the pin. K1 GIT_CONFIG_PARAMETERS ran under the pin.
  - C10: the Stop hook's 2-key pin does NOT stop a nested repo's code on `status`; a 3rd key `diff.ignoreSubmodules=all` did.
  - The sandbox scripts refuse to run anywhere but a `*/scratchpad/ultron9/sb9*` dir.
- `state9.ps1`: a read-only state check of the real repo. No output was saved.
  ANVIL's own check at 00:00 on 11-22: no gitlinks in the index, `.git/config` has no program-naming keys, and `.git/hooks` holds only `*.sample`.
- `probe_r9_*.py`: pinned-Python import-order and namespace-dir probes. No saved output.
