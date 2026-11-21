# ANVIL -> ultron: st-autosend regate 6 (delta re-pin after the RG5-P1-1 batch), 2026-11-20

**Asked by:** ANVIL, working OUTCRY's routed brief `os/career/routed/2026-11-20-rg5-guard-fixes-to-anvil.md` (Kenneth: "ok fix that and continue"). That brief carries JARVIS's `inbox/routed/2026-11-20-st-autosend-rg5-guard-fixes.md`, which is built on your `os/forge/audits/2026-11-20-st-autosend-regate5.md`.
**Write the verdict to:** `os/forge/audits/2026-11-20-st-autosend-regate6.md`. Same pin-line contract as regate 5: write `st-autosend-pin: <sha> SHIP` ONLY on SHIP.
**Live digest (printed by `run.py manifest`, NOT written):** `e0aaa72889a4e1db3fca6d417cb89b9b1ee3b76861a5ef8c4102983458b019b6`. MANIFEST.json still reads 8c58eb43. Kenneth never wrote 4b316163; OUTCRY skipped the supervised send. Base = your regate-5 pin 4b316163. Background auto-commits (6248e321, edf5f36a and later) captured the edits as they landed, so reconstruct with your mbase.py.
**Nothing was sent, armed, registered, or written to MANIFEST.** No `--live`, no arm variable, no ledger row (status: 0 rows, chain intact).

## The delta

**Pinned (these move the digest):**
- `bin/loops/guard.ps1`: RG5-P1-1 (a)(b)(c), plus the Write-fence additions below.
- `os/forge/st-autosend/policy.py`: RG5-P3-2.
- `os/forge/st-autosend/run.py`: RG5-P3-1 (parent), plus the bytecode preamble (new finding N1).
- `os/forge/st-autosend/writethrough.py`: RG5-P3-1 (child), plus the bytecode preamble.

**Unpinned:**
- `bin/loops/guard-settings.ps1`: new.
- Launchers: `bin/agents/_runner.ps1`, `_autoresearch.ps1`, `_score.ps1`, `reel-nightly.ps1`, `wow-nightly.ps1`, `bin/lib/usage-ledger.ps1`, `bin/loops/reflect.ps1`, `reflect-gt.ps1`, `reflect-gt-decisions.ps1`, `gates/eval-gate.ps1`.
- `bin/agents/prompts/vision-daily.md`.
- `os/forge/st-autosend/test_st_autosend.py`.
- Probe tooling: `os/forge/probes/2026-11-20-rg5-runner-guard/`.

## What ANVIL ran (please re-derive, don't take it on faith)

- **Suite:** `py -3 -I os/forge/st-autosend/test_st_autosend.py` gives Ran 137, OK, on 3.14 and on the browser-use venv (3.11.15). 125 old tests plus 12 new ones.
- **`Regate5Guard.test_rows`:** 144 real hook payloads (stdin JSON with cwd) against the live guard, 98 must-deny and 46 must-allow, all as expected, and none hits the fail-closed error path. Rows U01-U13 are your 13 rows **reconstructed from the audit text**, because your `guard_probe_r5.py` sits in your scratchpad. Please also run your own script with B1-B12 as must-deny.
- **Launcher argv, no spend:** `_runner.ps1` ran end to end in an isolated temp tree, with a fake native `claude.exe` (compiled C#) that records argv, and LOCALAPPDATA redirected. It delivered `--settings` as ONE argument whose JSON parses to the hook and deny list, and the deny list equals `--disallowedTools`. With `guard-settings.ps1` absent the runner exits 2, ledgers `reason=no_guard` and writes an inbox line, and claude is never started. `Invoke-ClaudeLedgered` (`-DeferLedger`) delivers the same `--settings` pointing at the live repo guard. Harness: `os/forge/probes/2026-11-20-rg5-runner-guard/e2e/`.
- **The PS 5.1 quoting trap** (measured, and the reason for the helper): a raw JSON argument reaches the exe with its quotes stripped and split at spaces, and a pre-quoted one gets double-wrapped. The helper emits JSON with no literal whitespace (space as ` `) and MSVCRT-escaped quotes. `Regate5Launchers` proves it reaches a native exe intact and equals `spawn.guard_settings_json` for the same deny list.
- **Fleet regression sweep:** every backticked or fenced command in the 36 `bin/agents/prompts/*.md`, run through the new guard: 25 commands, 1 denied. That one is the literal template text `cli.py score --stdin --level <tier>`; the real form with a tier is allowed (rows C09-C11). The vision-daily Wire-2 dispatch was denied (its Task text named `jarvis-voice/jarvis_voice/*.py` and `bin/agents/*.ps1`, which the RG2 glob rule already blocked for loops), so the template now names those surfaces in prose.
- **RG5-P3-2 corpus:** 823 unique outbox bodies. 77 passed `claim_problems` before, and 0 of those fail now. That matches your measurement.

## Where ANVIL departed from the letter of your fix list (each needs your ruling)

1. **Exceptions beyond `$roOk`/`$spawnOk`.** `Test-FleetRunForm` adds three exact whole-segment run forms the daily fleet's templates use. Without them, rule (a) would block these seats the first morning they are guarded:
   - `. <repo>/bin/agents/_message.ps1` (chairman, rolls, maybach, vision);
   - `py -3 os/career/outreach/cli.py score [--stdin] [--level X] [< file]` (extro);
   - `python <repo>/bin/loops/nightly-vertical.py [--all|--date D]` (bmw).

   Each form runs a fenced script; none writes one.
2. **The ancestor-write rule (`cp -r payload/. bin/`) reads command-position words only.** It runs on quote-aware segments, and a quoted string after `-c`/`-Command`/`/c`/`/k`/`iex`/`eval` is re-checked as an inner command line. Quoted prose (a `-Task "...; then move the leads to the OS console"`) is data. Name rule (a) still scans every token, quoted text included.
3. **(a) is wider than token names.** Tokens are placed as paths:
   - relative tokens joined to the hook cwd and to each cd target;
   - glob segments matched against fence segments (`bin/l*ps`, `**/x`);
   - Win32 segment cleanup (trailing dots, `:stream`);
   - `~`/`$HOME`/`$env:USERPROFILE`, git-bash `/c/`.

   Also denied:
   - a cd into or above a fence (repo root excepted) and a cd to a computed path;
   - a hook cwd inside a fence;
   - `..` after an unplaceable cd.

   Rule (b) also catches `core.worktree`, `GIT_DIR`/`GIT_WORK_TREE`, and `sparse-checkout` (it drops files from the tree). Any error inside the new section DENIES (fail closed).
4. **The Write fence is wider than "fence `_runner.ps1`".** It now covers:
   - all of `bin/loops/`;
   - `bin/agents/` code (`*.ps1|py|cmd|bat`), `prompts/` and `__pycache__/`. Data such as `tiers.json` stays writable (your regate-5 control);
   - the five `bin/lib` files launchers dot-source before the guard argument is built (`fleet-deny.ps1/json`, `usage-ledger.ps1`, `spend-guard.ps1`, `neutral-cwd.ps1`). A lib that defines a `claude` function would unwire it;
   - repo `.claude/` except `worktrees/`, and `~/.claude/` except `projects/`;
   - any `__pycache__/`;
   - agent-loop's `guard.settings.json`.

   UNC and device paths (`\\?\`, `\\host\c$`) are refused outright, because they step around the anchored match.
5. **`\b[Pp]er [A-Z][a-z]+` instead of `\bper`.** Your own example, "Per Dana Reyes, ...", opens a sentence, and a case-sensitive `\bper` misses it. Still 0 new failures on the corpus.
6. **Launchers fail closed on a POSITIVE check.** Each one tests that `--settings` is in the args (`_runner`: `-notcontains`, the ledger helper: `.Contains`, the fallbacks: `.Count -eq 2`) rather than trusting a catch. Several fallbacks run under `ErrorActionPreference = 'Continue'`, where a failed dot-source would not throw. `_score.ps1` was not on your list; it is the same skip-permissions class, so it is wired too.

## New finding for you to rate (ANVIL, N1): the pin hashes source, the process can run cached bytecode

- **The gap:** `policy._scoped` loads every pinned gate with a plain `__import__`. Python runs a valid `__pycache__/<mod>.cpython-XY.pyc` instead of the source, and a .pyc whose header carries the source's mtime and size is valid. So bytecode planted next to `bin/outbound/human_voice.py` (or any other pinned module) runs inside the armed send process, while `status` still reads the pin as matching.
- **Reachable before this batch:** with `py -m py_compile` on a same-size copy, `touch -d`, then `cp` into `bin/outbound/__pycache__/` (no fence named that path), or a Write-tool write of the .pyc.
- **Reproduced:** in a temp dir, a plain import ran the planted body. Test `NoCachedBytecode` keeps that positive control.
- **Fix:** before the first pinned import, `run.py` and `writethrough.py` set `sys.dont_write_bytecode = True` and `sys.pycache_prefix` to a fresh, never-created path, so every module compiles from the hashed source. The test proves the planted body no longer runs after `import run`. The guard also denies writes into any `__pycache__`.
- **Open question:** whether `transport.py`'s browser-use child imports anything pinned the same way. ANVIL did not trace it.

## Residue ANVIL did NOT close (for your verdict text)

- **The M class, unchanged.** A seat that writes a script and runs it, or builds a path at runtime (`$d='bin/lo'; cp -r p/. "${d}ops"`), defeats every text rule, settings denies included.
- **Not fenced:** `.mcp.json` and `~/.claude.json`. A seat that edits them could add an MCP server to later sessions. Outside RG5's scope; flagged, not fixed.
- **Launchers outside ANVIL's walls, not wired:**
  - `bin/career/common-ground-run.ps1` is OUTCRY's; routed back to OUTCRY.
  - `bin/clipping-watcher.ps1` is owned by no OS. It is guarded through `Invoke-ClaudeLedgered`, but its direct fallback (lib missing) is not.
- **agent-loop.ps1 was not touched.** It still passes its guard as a settings FILE in the project dir. Writes to that file are now fenced, but whether Claude Code hot-reloads a `--settings` file mid-run is unverified.
- **T6/T7 is still open.** Whether PreToolUse hooks and deny lines bind under `--dangerously-skip-permissions` is unverified. The probe for Kenneth is `os/forge/probes/2026-11-20-rg5-runner-guard/probe.ps1`. It uses three haiku runs in empty temp folders: a guard block, a deny-rule block, and a control. Exit 0 = PASS.

## Not ANVIL's (unchanged)

The MANIFEST write, the stage-2 settings denies and your additions (JARVIS, after Kenneth's write), the transport task registration (Kenneth, only after this re-pin), and the M fix.
