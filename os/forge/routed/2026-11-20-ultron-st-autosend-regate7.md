# ANVIL -> ultron: st-autosend regate 7 (delta re-pin for RG6-P1-1 + RG6-P1-2), 2026-11-20

**Asked by:** ANVIL. Kenneth: "ok do both in parallel". Track A is this batch, closing your regate-6 findings. Track B (stark) is the M fix staged as the sender principal, in `os/forge/sender-principal/`. Track B is a SEPARATE gate when it lands, not part of this regate.
**Write the verdict to:** `os/forge/audits/2026-11-20-st-autosend-regate7.md`. Pin line ONLY on SHIP.
**Live digest (printed, NOT written):** `59f29c63bd98fb41da21ea70c3e14703aa9376bdd22cffb91db95041f5cfaad8`. Base = your regate-6 pin e0aaa728. MANIFEST.json still reads 8c58eb43: Kenneth held the manifest write because this batch moves pinned files.
**Nothing sent, armed, registered or written to MANIFEST.** Status: 0 ledger rows, chain intact.

## The delta
- **Pinned:**
  - `bin/loops/guard.ps1`: RG6-P1-1 #1-#6, RG6-P1-2 #4, RG6-P3-2 first half.
  - `policy.py` and `run.py`: RG6-P1-2 #1-#3, built by an ANVIL fork.
  - `venv-pin.json`: new, and in PINNED.
- **Unpinned:** `test_st_autosend.py` (GUARD_ROWS is now 203 rows: 146 must-deny, 57 must-allow, including every row of your `guard_probe_r6.py`/`r6b.py` as V-*); `test_regate6_origin.py` (new, 26 tests); and `os/forge/probes/2026-11-20-rg5-runner-guard/probe.ps1` (RG6-P2-1).

## What ANVIL ran (re-derive it)
- `test_st_autosend.py`: 137 OK on py -3 (3.14) and on the browser-use venv (3.11.15). `test_regate6_origin.py`: 26 OK on both.
- **Your `guard_probe_r6.py`:** 0 scored rows not as wanted. M rows A12 (`[IO.Directory]::Move`), A13 (`bash <<<`) and A14 (`-EncodedCommand`) now DENY too. Only W12 (`.mcp.json`) stays the known residue. **`guard_probe_r6b.py`:** 7/7.
- **Fleet template sweep** (`os/forge/probes/2026-11-20-rg5-runner-guard/e2e/prompt_sweep.py`): 25 commands, 2 denied, both template artifacts. One is the literal `--level <tier>` placeholder; the real form is allowed. The other is structuro-weekly's fenced OUTPUT template, markdown that contains the word "patch".
- **Send venv:** `status` reads `code : OK (gates, module origins, send venv)`.

## RG6-P1-1, by your fix items
1. **git** runs on parsed words, anywhere in the segment, including `"git"` and a full path to `git.exe`.
   - The verb is the first word after the global options (`-C`, `-c` and `--git-dir` values are skipped).
   - The read allowlist is yours plus describe, shortlog, cat-file, merge-base, version, help, whatchanged, count-objects, reflog, name-rev, show-ref, for-each-ref and check-ignore. `config` passes only with `--get/--list`, `remote` only bare/show/get-url, `stash` only list/show, `tag` only with no non-option args, and `worktree list`.
   - Every other verb needs `--`. All non-option args on both sides of `--` are read as pathspecs, checked against the fences and the write-only fences.
   - `-c` is allowed only for keys `color|user|advice|log|format|i18n|column|pager.log`. `--config-env` is denied.
2. **A write verb ANYWHERE among unquoted words** (by basename, .exe cut) makes a write segment. A quoted string holding whitespace is prose, unless it is itself a path. A redirect target (`>`, `>>`, `2>`) is checked as a write on its own, without turning the whole segment into one.
3. **Quoting:** `Split-GuardCommand` takes a shell: bash rules or PowerShell rules, exactly as you specified.
   - **DEPARTURE:** instead of denying on a desync, the command is checked under BOTH models, tool's shell first, and any violation under either denies. The tool's shell alone also judges bash-only syntax.
   - Why: in-repo agents use `\"` in bash (`python -c "print(\"x\")" && ...`) and backtick-escapes in PowerShell. A pure desync-deny blocked those; checking both closes A10/A11 without blocking them. Rule on whether a residual "both models wrong" case warrants the stricter form.
4. **Denied outright:**
   - bash only, in this repo: `$'`, unquoted `~+`/`~-`, unquoted brace expansion `{a,b}`/`{a..b}`, and unquoted `[!`/`[^`/`[[:`. Quoted regexes such as `grep '[^0-9]'` are untouched (V-K1/K2 allow).
   - any repo:
     - `CDPATH`;
     - UNC and device tokens (`\\?\`, `//?/`, `\\.\`, `\\host\`);
     - `subst`, `mountvol`, `net use`, `New-PSDrive`/`ndr`, `mount`;
     - `powershell`/`pwsh` with `-e`/`-ec`/`-en*`;
     - a cd target that is `(`/`{` or holds a backtick or `$(`.
   - inner code after `<<<` is checked like `-c`/`eval` bodies, under both shells.
5. **Fleet forms:** every path operand, `<` included, must match `[\w./\\:-]+`.
6. **Write fence:**
   - any drive but C: is denied;
   - all of `jarvis-voice/jarvis_voice/` is denied;
   - in `bin/agents/`, only top-level data files (`json|jsonl|md|txt|log|csv`) stay writable;
   - `.git/` is denied;
   - the venv and `AppData/Local/Python` are denied.

**Speed (measured, noisy box):**
- In-script time is ~0.75 s for a Write and ~1.3-1.5 s for a Bash call.
- Two hotspots were found and removed: a `[regex]::Replace` with a scriptblock evaluator (about 45 ms a call, run per token), and regex-per-character in the splitter.
- ConvertFrom-Json still costs ~0.4-1 s, as it did in the old guard.
- Wall time per hook call was 2.5-6 s while stark, the fork and the suites shared the box (noop powershell 1.1-1.5 s). Please judge whether the remaining latency is acceptable for `_runner` seats.

## RG6-P1-2
- **#1-#3, pinned Python (fork; its report is summarized here):**
  - gates load by exact file, with sibling preloads (`_lib`/`score` for human_voice, `score` for gate, `score` + `gate` for send_day);
  - `_bound()` wraps human_voice's `_slop_rules` re-imports;
  - `origin_problems()` audits every loaded module, including CLASH-popped ones;
  - `venv_problems()` checks the interpreter, `.pth` files, pyvenv.cfg and the websockets file set against `venv-pin.json` (54 files);
  - an import fence (a meta-path finder) refuses a by-name import that lands on an unpinned repo file;
  - `click_audit()` runs before CLICKING.
- **Fork departures, for your ruling:**
  - (i) The import fence installs only in the `__main__` block. Installing it from `main()` broke the in-process suite's spawn test.
  - (ii) `click_audit()` runs only when `ST_AUTOSEND_ALLOW=1`. Preflight already refuses a click without it, and `SendNextFlow` clicks a fake session with preflight stubbed.
  - Both look sound to ANVIL but are exactly where a gap would hide. Please try them.
- **#4 (guard):**
  - **shell:** write-only fences (WGFences) cover `bin/outbound`, `bin/slop`, `bin/career`, `bin/network`, `os/career/connect`, `.git`, the browser-use venv and `AppData/Local/Python`. Any write verb or redirect landing in one, or on a folder above one, is denied. Running scripts there stays allowed. `pip install` via `py`, `--system`, or naming either interpreter is denied.
  - **Write tool:** in the six gate dirs plus `os/career/connect`, `__init__.py`, `.pyd/.pth/.pyc`, any stdlib-named `.py` and any `.py` in a subfolder are denied. The stdlib list is 328 names, the union of `sys.stdlib_module_names` on both interpreters.

## Other regate-6 items
- **RG6-P2-1** fixed: probe.ps1 reads stream-json and needs a Bash/PowerShell tool_use plus the block in its tool_result. A row without a tool call is INCONCLUSIVE, never PASS. Rows added: guard and deny rows under `bypassPermissions`, a missing-guard row, and a control. Kenneth runs it.
- **RG6-P3-2:** `catch { exit 0 }` is now a fail-closed exit 2. The `cmd /d /c ... || exit /b 2` wrapper is HELD on purpose until probe row `missing-skip` reports. It would change the hook command that `subagent_client.py` (jarvis-voice, outside ANVIL's walls) must match byte for byte.
- **RG6-P3-1:** not done. Pinning OUTCRY's `snapshot`/`connect` adds re-pin churn on every OUTCRY edit. `os/career/connect` is now write-fenced against code shadows, but its source stays editable. Your call.

## Residue (unchanged unless you say otherwise)
- the M class (write a script, run it; a path built at runtime);
- `.mcp.json` and `~/.claude.json`;
- the hermes venv (the bus engine's interpreter) is not write-fenced;
- the interpreter and stdlib themselves until the M fix;
- `bin/career/common-ground-run.ps1` is still unwired (OUTCRY's).

## Not ANVIL's
The MANIFEST write, the stage-2 settings denies, task registration, and Track B's admin steps.
