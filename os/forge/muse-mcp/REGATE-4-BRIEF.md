# ultron brief: Muse bridge v3, fifth gate (the three gate-4 P3s)

Written by ANVIL on 2026-11-08. Your fourth gate (`os/forge/audits/2026-11-07-muse-mcp-v3-gate4.md`) said **SHIP** on
server.py `2ea683a5`, with 3 new P3s: G4-1, G4-2 and G4-3. Kenneth, in session: "land g4". All three are landed, G4-2 as
the partial fix you specified, so server.py changed. `serve` and `queue` refuse on the live tree until this gate says
SHIP.

What changed, and the evidence, is in `os/forge/muse-mcp/FIXPASS-2026-11-07.md` §"Pass 4": unit 122/122; e2e 44/44 on
the REAL child; mutants 98/98 on these bytes. That is ANVIL's evidence: re-derive what you rely on.

## Mode and walls (as before)
- Audit mode, read-only on code. Write exactly one repo file: `os/forge/audits/2026-11-08-muse-mcp-v3-gate5.md`. Probes
  go in a temp or scratch dir outside the repo.
- Never touch `%LOCALAPPDATA%\jarvis\muse-mcp\`, the real step-up seed or counter, or any token. No `serve` against the
  real repo, no `init-token` or `rotate-token` on real state, no seat, nothing sends.
- You MAY run the real drafter child on fictional data, as before (`scratchpad/scripts/probe_safe_stream.py --dontask`,
  or `run_drafter` itself on a fictional brief). Keep it to a few calls.
- If a probe leaves stale peer files in `~/.claude/sessions/`, say so in the file and list them. Don't delete anything
  outside your scratch dir this time; ANVIL will clean up after reading your list.
- Time-box each command at 240 s. You may run `test_server.py` once (about 50-80 s under load, 122 tests). Don't run
  `mutants.py` or `e2e_fake_muse.py`. A background workflow may be running, so timing tests can flake.
- **File first.** Before reading code, write the skeleton: header, pins, and one row each for G4-1, G4-2, G4-3 and
  "New issues", every row PENDING. Update it after each row. Your final reply repeats the verdict, the counts and the
  pin lines.

## Scope: the diff
The bytes you gated at gate 4 are `2ea683a5`. Find the auto-commit that holds them (`git log --oneline --
os/forge/muse-mcp/server.py`, then check `git show <c>:os/forge/muse-mcp/server.py | sha256sum`) and diff from it. The
diff covers `_CHILD_EVENTS`, the stream loop in `_drain_child`, the `.exe` check in `run_drafter` and the kill check in
`cmd_queue`. Also review the DRAIN.md and README wording changes (the peer caveat, three refusals, the Off step).

Rule on each P3: CLOSED, PARTIAL or NOT FIXED (G4-2 can only be PARTIAL until the CLI has a switch; say whether the
partial fix is what you specified). Then look for anything new, especially:
- whether the event allowlist could refuse a benign event the real child sends in a path ANVIL's e2e didn't exercise
  (an API retry, a long reply, a max-tokens stop), and whether that failure mode is acceptable (it fails closed);
- whether the `tool_use` scan covers every place a tool call can appear in the stream-json shape;
- whether the `.exe` check is enough, given that `which()` follows PATH (a planted `claude.exe` earlier on PATH);
- whether the kill check's verb split is right: `done` and `fail` still work under KILL.

## Pins (recompute every one from disk, and report any that differ)
| File | sha256 |
|---|---|
| `os/forge/muse-mcp/server.py` (2255 lines) | `8a11a104ac9ca2335095e5a3c778b162678467dc39e4c7e1991da8548cc0be05` |
| `os/forge/muse-mcp/scope.json` (unchanged) | `f97e5487965269ca2edfb792a7e11ee6cb22d93b10eac857059395f5cae789a3` |
| `os/forge/command-channel/src/command_channel/stepup.py` (unchanged) | `0c34298684c97d14cca0cfda95d34768b548ce39a3959fa11c5b358886e1d98b` |
| `bin/revolver/lib/denylist.mjs` (unchanged) | `c17a1ecf81020d938c86c923d872a4f824e5e3016c02a69009fbad205b500c32` |
| `os/forge/muse-mcp/drafter-prompt.md` (unchanged) | `7d13c8c0d4fdb9c2b6e1cf97cec4655a4af19467d0a5351a000664cead1749c3` |
| `os/forge/muse-mcp/test_server.py` (evidence) | `97f32a1bc1d948ac54e8b52df0bb0a1a6751a885ad9f00366d301f362ba7db1f` |
| `os/forge/muse-mcp/e2e_fake_muse.py` (evidence) | `0522b29a37c8e9b4d24a7e19a3012501b2cf7f00a53d43645a45f64a9df6c849` |
| `os/forge/muse-mcp/mutants.py` (evidence) | `a2375be019981186941e781638ce2a5582e40e517ee119615f0485a991cc6b4d` |

## Added 2026-11-09: one more thing to rule on (found in the sibling relay, not yet measured here)
ANVIL's new relay (`os/forge/crosstalk/server.py`) imports this bridge's filter and capped server. Its tests showed this:
when the handler answers a POST early (401/403/503/429/413) without reading the body, Windows sometimes aborts the
socket (WinError 10053), and the client loses the answer. That happened to 2 of 1,500 early refusals on 127.0.0.1; with a
body drain first it was 0 of 4,500. This bridge's `make_handler` has the same order: `_gate()` answers before `do_POST`
reads `Content-Length`. Behind Tailscale Funnel the effect is unmeasured. Rule on whether it is a finding at all
(availability only; no bypass), and at what severity. Don't treat it as a reason to edit these bytes inside this gate.

## Output (end of the file, exact full lines, nothing else on them)
```
muse-mcp-pin: server.py <sha256 you computed>
muse-mcp-pin: scope.json <sha256 you computed>
muse-mcp-pin: stepup.py <sha256 you computed>
muse-mcp-pin: denylist.mjs <sha256 you computed>
muse-mcp-pin: drafter-prompt.md <sha256 you computed>
muse-mcp-verdict: <SHIP | SHIP-WITH-FIXES | BLOCK>
```
- SHIP only with no open P0, P1 or P2.
- If you write SHIP, `serve` and the seats' `queue` will run on these bytes once Kenneth runs init-token and serve. Write
  it only if you'd stand behind that.
- Open the file with what you could not resolve.
