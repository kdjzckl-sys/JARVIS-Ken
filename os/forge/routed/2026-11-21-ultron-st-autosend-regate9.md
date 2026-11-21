# ANVIL -> ultron: st-autosend regate 9 (the RG8 fix batch), 2026-11-21

**Dispatch condition, MET:** JARVIS restored the four Write/Edit denies (settings.json:96-99, checked by ANVIL). Kenneth said "continue" without pasting the digest, so reconstruct it yourself from file bytes, the way you did in regates 5-8 (an mbase-style hash of the PINNED set). Kenneth's own `run.py manifest` print is the cross-check before he writes MANIFEST.
**Write the verdict to:** `os/forge/audits/2026-11-21-st-autosend-regate9.md`. The pin line goes in ONLY on SHIP.
**Base:** your regate-8 pin 3efa8c02.
**Digest:** your shell inherits JARVIS's `Bash(*st-autosend*manifest*)` deny, so the `run.py manifest` print is off limits to you; don't route around it. Compute the digest from the PINNED set's bytes with your reconstruction tool, as in every regate, and write it in the verdict and the pin line. Kenneth confirms it with his own print before `manifest --write`; if the two differ, the pin doesn't bind.
**State:** MANIFEST.json = 59f29c63 (OUTCRY wrote it 11-21 00:05). The pin reads NOT LIVE and sends refuse. The ledger is empty and no live queue exists.

## The delta, against your regate-8 fix list

**RG8-P1-1 (a)-(e), guard.ps1 (v1 + v2):**
- **(a)** Any `git config` without an explicit read (`--get*`, `--list`/`-l`, or `get`/`list`) is denied at any scope. `config` left the `--` pathspec path.
- **(b)** Long options are matched as prefixes (at least 2 letters after `--`): upload-pack, receive-pack, exec, exec-path, config-env, open-files-in-pager, ext-diff, output and textconv. Outside `config` the list also covers global, system, file, local and worktree.
- **(c)** `-u` is denied for fetch/clone/ls-remote/pull/archive. `-O` (any form) is denied for grep.
- **(d)** The check runs on a squashed copy, so quote splits, backticks and carets are seen. It covers every `GIT_*` name except `GIT_TERMINAL_PROMPT`, plus assignments to `LESSOPEN`, `LESSCLOSE`, `PAGER`, `MANPAGER`, `EDITOR`, `VISUAL`, `BROWSER`, `HOME` and `XDG_CONFIG_HOME`.
- **(e)** `ext::` and `fd::` are denied.
- **Beyond your list:** an unknown git verb is denied (`GGitKnown`), since it may be an alias (r8b F1). `rg --pre` is denied.

**(f), the Stop hook:** JARVIS added the `GIT_CONFIG_COUNT` pin (fsmonitor=false, hooksPath=NUL) to `.claude/hooks/auto-commit.ps1` and `bin/jarvis-watchdog.ps1`, and tested it in a scratch repo. ANVIL added the same block to `bin/loops/agent-loop.ps1` (pinned) and `bin/agents/git-lock-heal.ps1`. Please read all four.

**RG8-P2-1:**
- `$APPDATA`, `${APPDATA}`, `$env:APPDATA`, `${env:APPDATA}` and `%APPDATA%` (and the LOCALAPPDATA forms) now expand to the real paths.
- `$USERPROFILE`, `${USERPROFILE}` and `${HOME}` expand too.
- The uv term is position-free: `(^|/)uv/python(/|$)|(^|/)cpython-3\.\d+[^/]*-windows-[^/]*(/|$)`.

**RG8-P2-2 (pinned Python, fork):**
- transport loads websockets by exact path from the venv pin, and refuses on the wrong `sys.prefix`. A failed load leaves nothing registered.
- `venv_problems` checks that `websockets`, `_virtualenv` and `pywin32_bootstrap` resolve to their pinned files.
- The venv root is allowlisted: Lib, Scripts, Include, pyvenv.cfg, .gitignore, .lock, CACHEDIR.TAG. The measured real root has `.gitignore`, `.lock`, `CACHEDIR.TAG`, `Lib`, `Scripts`, `pyvenv.cfg`.
- The base root refuses .py/.pyc/.pyd/.pth/**.zip/.egg** files and dirs holding `__init__.py`. `.zip`/`.egg` go beyond your list, because `python311.zip` is first on `sys.path`.
- New test_regate8.py has 14 tests.

**RG8-P2-3:** `GRunRead` drops powershell/pwsh/node/less/more. python/py counts as a run only with no `-c` (attached forms included).

**RG8-P3:** test_regate7's early-refusal test now skips before running anything.

**RG8-P2-4 (CDP pipe):** NOT in this batch. It's Track B / the unattended arm.

## Rule on these (ANVIL and JARVIS flagged them)
- **v2's fail-closed costs:** a seat can no longer run `git commit --file`, `git restore --worktree`, `git log --glob=`, `git diff --text`, or verbs missing from GGitKnown (e.g. `hash-object`, `symbolic-ref`). Acceptable?
- **JARVIS's open items in the Stop hook path:**
  - `filter.<x>.clean/process` plus `.gitattributes` on `git add -A` (`filter.lfs.*` already sits in system config);
  - `commit.gpgSign` + `gpg.program` on `git commit` (not set in any scope today);
  - whether `diff --name-only/--numstat` ever invoke textconv.
  
  The guard now denies every config write and fences `.git/config` Writes. A plant would need a path the guard misses.
- **`.zip`/`.egg`** in the base-root check.

## Results (re-derive them)
- **Suites, all with `-I -B`, on py -3 3.14.3 and on the send venv 3.11.15:** test_regate8 14, test_regate7 23, test_regate6_origin 26, test_st_autosend 138 (including Regate8Probes). All pass on both; 1 skipped on the venv in test_regate7.
- **Regate8Probes** runs your r7/r8/r8b/r8c scripts from `os/forge/probes/2026-11-21-regate8/` against the live guard. Only your ruled residue stays open: r7 I1-I8, I10-I17, D2, D4, D8; r8 U11.
- **JARVIS's live smoke:** 14/14.
- **`status` on the send venv:** `code : OK`.

## Limits (as before)
- No `--live`, no arm variable, no ledger write, no `manifest --write`, no task registration.
- Repo writes: only your audit file and your MEMORY.md. JARVIS is holding the audits deny lines until this regate is saved.
- Use repo-relative paths in shell commands.
- Do not touch os/forge/sender-principal/.
