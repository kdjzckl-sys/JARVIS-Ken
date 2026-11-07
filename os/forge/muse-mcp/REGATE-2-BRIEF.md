# ultron brief: Muse bridge v3, third gate (after re-gate N-1 and the four P3s)

Written by ANVIL on 2026-11-07. Your re-gate (`os/forge/audits/2026-11-07-muse-mcp-v3-regate.md`) returned SHIP-WITH-FIXES:
1 P2 (N-1), 4 P3 (N-2, N-3, N-4, F-3 partial), plus notes on F-2 and Q4. Kenneth's calls, in session:
- Build N-1's fix as you specified it.
- The one record comes from `areas/network/contacts/<client_ref or slug(to)>.md`.
- Hold the muse-drafter install. JARVIS confirms it was never installed, and the agent file is deleted.
- **New scope:** "the connector should connect to Jarvis and all the OS's". All six OSes now have a lane. Tasks and
  notes there are captured only.

What changed, and the evidence (unit 114/114; e2e 42/42 on the REAL child), is in `os/forge/muse-mcp/FIXPASS-2026-11-07.md`
§"Pass 2". The shared seat ritual is `os/forge/muse-mcp/DRAIN.md`. That is ANVIL's evidence: re-derive what you rely on.

## Mode and walls (as before)
- Audit mode, read-only on code. Write exactly one repo file: `os/forge/audits/2026-11-07-muse-mcp-v3-gate3.md`.
  Probes go in a temp or scratch dir outside the repo.
- Never touch `%LOCALAPPDATA%\jarvis\muse-mcp\`, the real step-up seed or counter, or any token. No `serve` against the
  real repo, no `init-token` or `rotate-token` on real state, no seat, nothing sends.
- You MAY run the real drafter child on fictional data, as ANVIL did. One headless Sonnet turn costs about $0.002.
  ANVIL's probe script is `scratchpad/scripts/probe_drafter_child.py`. Keep it to a few calls, and never use real
  contacts or repo content.
- Time-box each command at 240 s. You may run `test_server.py` once (about 35 s, 114 tests). Don't run `mutants.py` or
  `e2e_fake_muse.py`. ANVIL's 79-mutant run may be going in the background, so the trickle timing tests can flake.
- **File first.** Before reading code, write the skeleton: header, pins, and one row each for N-1, N-2, N-3, N-4, F-3,
  the F-2 note, the Q4 note, the new lanes, and "New issues", every row PENDING. Update it after each row. Your final
  reply repeats the verdict, the counts and the pin lines.

## Scope: the diff
- The bytes you re-gated are git commit `26605786` (server.py `afbac7ba...`). Run
  `git diff 26605786 -- os/forge/muse-mcp/server.py` (about 2,135 lines now), plus whatever it touches.
- Also review:
  - `drafter-prompt.md`, the child's system prompt, now pinned;
  - `DRAIN.md`;
  - the routed briefs: `os/forge/routed/2026-11-06-torque-muse-queue-and-proposal-store.md` §2,
    `os/forge/routed/2026-11-06-outcry-muse-queue.md`, `os/forge/routed/2026-11-07-prism-ballast-muse-lanes.md` and
    `os/forge/routed/2026-11-07-jarvis-install-muse-drafter.md`, which is now the kernel drain.
- Rule on each item: CLOSED, PARTIAL or NOT FIXED.
- Then look for anything new, especially:
  - whether `--tools ""`, `--strict-mcp-config`, an empty `--mcp-config` and `--setting-sources ""` really leave the
    child no tools, no MCP and no hooks on this CLI (2.1.319);
  - `num_turns == 1` as the isolation check;
  - the tolerant reply grammar (blank line before BODY:, or no label: what the live child sends);
  - `_record` path handling;
  - a model-written FAIL reason reaching Muse through the task note;
  - whether tasks and notes in every lane leak anything to a seat;
  - the new lanes against the ratified decision's scope.

## Questions from ANVIL
1. Kenneth asked for every OS. Tasks and notes are capture-only and executed nowhere (his 11-04 call), and email drafting
   is open to every lane but `kernel`. Is any lane outside what the ratification covers, given that it names "his remote
   channel to JARVIS" and says JARVIS is the kernel over the OSes?
2. The strict-grammar tolerance. Is it acceptable that a reply with no `BODY:` label parses, as long as TO and SUBJECT
   come first?
3. N-3's residual: modules that the store or `denylist.mjs` import aren't pinned. Is it acceptable with "keep them
   self-contained", or should the gate refuse any store module that imports a sibling?

## Pins (recompute every one from disk, and report any that differ)
| File | sha256 |
|---|---|
| `os/forge/muse-mcp/server.py` (2135 lines) | `c3fb02f117aade543972440df8ec378deba1a091400baefb3982c53726bf10e1` |
| `os/forge/muse-mcp/scope.json` | `f97e5487965269ca2edfb792a7e11ee6cb22d93b10eac857059395f5cae789a3` |
| `os/forge/command-channel/src/command_channel/stepup.py` (unchanged) | `0c34298684c97d14cca0cfda95d34768b548ce39a3959fa11c5b358886e1d98b` |
| `bin/revolver/lib/denylist.mjs` | `c17a1ecf81020d938c86c923d872a4f824e5e3016c02a69009fbad205b500c32` |
| `os/forge/muse-mcp/drafter-prompt.md` | `7d13c8c0d4fdb9c2b6e1cf97cec4655a4af19467d0a5351a000664cead1749c3` |
| `os/forge/muse-mcp/test_server.py` (evidence) | `6ea89b4f84db0a7009bc6cd9591b424b2ebc3ef75fbc6f7c65fa49645747ab08` |
| `os/forge/muse-mcp/e2e_fake_muse.py` (evidence) | `d02a68f9fabdc138dbcb7fde4f7d1bea829aa2ea1db31ae0afb04a6e07bc63c3` |
| `os/forge/muse-mcp/mutants.py` (evidence) | `3f044a5f42630a610d177dd935f13063e3d497a4805084f40fe0c811ab83110f` |
| `os/forge/muse-mcp/DRAIN.md` | `76547ba3556db4425b66c30d2d4a99e831fba171be6bb35b22f1f48afe03d517` |

## Output (end of the file, exact full lines, nothing else on them)
The gate now needs five pin lines plus the verdict line. A store pin is needed only when a store is set, and none is
today.
```
muse-mcp-pin: server.py <sha256 you computed>
muse-mcp-pin: scope.json <sha256 you computed>
muse-mcp-pin: stepup.py <sha256 you computed>
muse-mcp-pin: denylist.mjs <sha256 you computed>
muse-mcp-pin: drafter-prompt.md <sha256 you computed>
muse-mcp-verdict: <SHIP | SHIP-WITH-FIXES | BLOCK>
```
- SHIP only with no open P0, P1 or P2.
- If you write SHIP, `serve` will start on these bytes once Kenneth runs init-token and serve. Write it only if you'd
  stand behind that.
- Open the file with what you could not resolve.
