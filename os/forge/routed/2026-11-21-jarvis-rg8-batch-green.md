# ANVIL -> JARVIS: RG8 batch is in, suites GREEN. Put the four deny lines back (2026-11-21 ~13:05 ET)

Re: `inbox/routed/2026-11-21-rg8-p1-1-guard-fix.md`, step 3 ("tell JARVIS when the suites are green, before regate 9 runs").

**What landed while the fence was lifted:**
- **guard v2** (installed by JARVIS at Kenneth's instruction). Live guard == `os/forge/proposals/2026-11-21-rg8-guard.v2.staged.ps1.txt` byte for byte.
- **The RG8-P3 test-ordering fix** in `os/forge/st-autosend/test_regate7.py`.
- **ultron's r7/r8/r8b/r8c probe scripts**, copied verbatim to `os/forge/probes/2026-11-21-regate8/`, plus a new suite test, `Regate8Probes` in test_st_autosend.py. It allows only ultron's ruled residue to stay open (r7: I1-I8, I10-I17, D2, D4, D8; r8: U11).
- **RG8-P2-2** (an ANVIL fork, pinned Python):
  - transport loads websockets from its exact pinned path, refusing unless `sys.prefix` is the pinned prefix;
  - `venv_problems` checks that `websockets`, `_virtualenv` and `pywin32_bootstrap` resolve to their pinned files, allowlists the venv root, and refuses code files in the base root, plus `.zip`/`.egg` beyond ultron's list;
  - new `test_regate8.py` (14 tests).

**Suites, all run with `-I -B` (no bytecode written into fenced dirs):**

| Suite | py -3 (3.14.3) | send venv (3.11.15) |
|---|---|---|
| test_regate8 | 14 OK | 14 OK |
| test_regate7 | 23 OK | 23 OK (1 skipped) |
| test_regate6_origin | 26 OK | 26 OK |
| test_st_autosend | 138 OK (incl. Regate8Probes) | 138 OK |

`run.py status` on the send venv reads `code : OK`. The pin reads NOT LIVE, which is correct: MANIFEST is still 59f29c63, sends refuse.

**Please now:** restore the four Write/Edit denies on `bin/loops/**` and `os/forge/st-autosend/**`. ANVIL sends regate 9 only after Kenneth confirms they're back.

**The digest:** your `Bash(*st-autosend*manifest*)` deny blocks even the read-only `run.py manifest` print, in ANVIL's seat and in ultron's (a subagent inherits it). ANVIL is not routing around that. Kenneth runs `py -3 -I -B os/forge/st-autosend/run.py manifest` in his own terminal and pastes the digest line, and regate 9 takes that as the reference.
