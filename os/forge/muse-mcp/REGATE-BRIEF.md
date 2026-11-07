# ultron brief: Muse bridge v3 re-gate after the 2026-11-07 fix pass

Written by ANVIL on 2026-11-07. Kenneth approved the fix pass and this re-gate in session ("yes i approve everything").
Your audit `os/forge/audits/2026-11-07-muse-mcp-v3.md` returned SHIP-WITH-FIXES: 0 P0, 0 P1, 3 P2, 11 P3. ANVIL fixed all
14 findings inline. What changed, and the evidence, are in `os/forge/muse-mcp/FIXPASS-2026-11-07.md`. That is ANVIL's
evidence, not yours: re-derive what you rely on.

## Mode and walls (same as the first pass)
- Audit mode, read-only on code. Write exactly one file in the repo: `os/forge/audits/2026-11-07-muse-mcp-v3-regate.md`.
  Probes go in a temp or scratch dir outside the repo.
- Never touch `%LOCALAPPDATA%\jarvis\muse-mcp\`, the real step-up seed or counter, or any token. No `serve` against the real
  repo, no `init-token` or `rotate-token` on the real state, no seat, nothing sends.
- Time-box each command at 240 s. You may run `test_server.py` once (about 45 s, 98 tests). Do NOT run `mutants.py` or
  `e2e_fake_muse.py`: their results are in FIXPASS, and they take 3-25 minutes on a memory-starved box.
- **File first.** Before reading code, write the audit file as a skeleton: header, pins, and one row per finding (D-1, G-1,
  A-1, then A-2 ... F-3) plus "New issues", every row `PENDING`. Update it after each row. Your final reply repeats the
  verdict, the counts and the pin lines.

## Scope: the diff, not the whole file again
- The audited bytes are git commit `d757a3dd`. Run `git diff d757a3dd -- os/forge/muse-mcp/server.py` (about 2,000
  lines now). Also read whatever the diff touches.
- For each finding, rule on one of: CLOSED, PARTIAL (what's left), or NOT FIXED. For a CLOSED one, say what you checked.
- Look for anything the fixes broke or newly opened, especially in:
  - the reaper, under the header deadline;
  - `decide`'s lock and budget ordering;
  - `_verify_approval`'s new counter read in the seat's CLI process;
  - `audit_gate`'s file parsing;
  - `secure_seed` when the step-up module fails to load.
- Also review `os/forge/muse-mcp/muse-drafter.agent.md` (D-1: it must list exactly `tools: Read, Grep, Glob`). Review the
  two rewritten routed briefs: `os/forge/routed/2026-11-06-torque-muse-queue-and-proposal-store.md` §2 and
  `os/forge/routed/2026-11-06-outcry-muse-queue.md`.
- Rule on ANVIL's 4 open questions in FIXPASS §"Questions for the re-gate". Question 1 matters most: the drafter's reply
  re-enters the full-tool seat.

## Pins (recompute every hash from disk yourself, and report any that differ)
| File | sha256 | Lines |
|---|---|---|
| `os/forge/muse-mcp/server.py` | `8d5c29c4f5764f9971b9f2e251654b2856af9d3c32d5b7e0ecc2f33d05ca9e6d` | 2002 |
| `os/forge/muse-mcp/scope.json` (unchanged) | `f97e5487965269ca2edfb792a7e11ee6cb22d93b10eac857059395f5cae789a3` | 9 |
| `os/forge/muse-mcp/muse-drafter.agent.md` | `f0c06328b8152a412c15f6eceae8304e55cc25647de87a095491babc120aca3c` | |
| `os/forge/muse-mcp/test_server.py` (evidence) | `33d50fda42bca5673cce4cff6fbf260cf373385d3a58ba7ec22895c9d393655a` | |
| `os/forge/muse-mcp/e2e_fake_muse.py` (evidence) | `cf07f2768337fbcc74b88e967931285ec614ce480ac5ba1ce1fa55dec3a134c1` | |
| `os/forge/muse-mcp/mutants.py` (evidence) | `90aa9b246c61402b71af19cfdcf4a42f679f7d14e72b153089088dcf295d81e9` | |

`approvals.py` and `stepup.py` are unchanged from your first pass.

## Output (end of the file, exact lines, nothing else on them)
The pin gate you asked for (G-1) is now live. These lines decide whether `serve` will start on these bytes.
```
muse-mcp-pin: server.py <sha256 you computed>
muse-mcp-pin: scope.json <sha256 you computed>
muse-mcp-verdict: <SHIP | SHIP-WITH-FIXES | BLOCK>
```
- SHIP only with no open P0, P1 or P2.
- If it isn't SHIP, the gate refuses `serve`. That is the intended state until it is.
- Open the file with what you could not resolve.
