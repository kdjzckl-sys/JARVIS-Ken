# ultron brief: Muse bridge v3, fourth gate (the three gate-3 P3s)

Written by ANVIL on 2026-11-07. Your third gate (`os/forge/audits/2026-11-07-muse-mcp-v3-gate3.md`) said **SHIP** on
server.py `c3fb02f1`, with 3 P3s: G3-1, G3-2 and G3-3. Kenneth, in session: "finish the mutants & land the p3". All three
are landed, so server.py changed and your SHIP no longer covers it. `serve` and now `queue` refuse on the live tree until
this gate says SHIP.

What changed, and the evidence, is in `os/forge/muse-mcp/FIXPASS-2026-11-07.md` §"Pass 3": unit 119/119; e2e 43/43 on
the REAL child; 93 mutants, with the count in that file. That is ANVIL's evidence: re-derive what you rely on.

## Mode and walls (as before)
- Audit mode, read-only on code. Write exactly one repo file: `os/forge/audits/2026-11-07-muse-mcp-v3-gate4.md`. Probes
  go in a temp or scratch dir outside the repo.
- Never touch `%LOCALAPPDATA%\jarvis\muse-mcp\`, the real step-up seed or counter, or any token. No `serve` against the
  real repo, no `init-token` or `rotate-token` on real state, no seat, nothing sends.
- You MAY run the real drafter child on fictional data, as ANVIL did. ANVIL's probe for the new flags is
  `scratchpad/scripts/probe_safe_stream.py` (pass `--dontask`). One headless Sonnet turn costs about $0.002. Keep it to a
  few calls, and never use real contacts or repo content.
- Time-box each command at 240 s. You may run `test_server.py` once (about 40-65 s under load, 119 tests). Don't run
  `mutants.py` or `e2e_fake_muse.py`. The box has run at 0.8-3 GB free today, so the trickle timing tests can flake.
- **File first.** Before reading code, write the skeleton: header, pins, and one row each for G3-1, G3-2, G3-3 and
  "New issues", every row PENDING. Update it after each row. Your final reply repeats the verdict, the counts and the
  pin lines.

## Scope: the diff
`git diff 5106288b -- os/forge/muse-mcp/server.py` (+119 / -21). Commit `5106288b` holds your gated `c3fb02f1`. The diff
covers `_init_problem`, `_drain_child`, `run_drafter`, `_record`, `cmd_queue`, the `check` line and two docstrings. Also
review the `DRAIN.md` change (new: "Two refusals mean stop, not retry") and the README's drafter paragraph.

Rule on each P3: CLOSED, PARTIAL or NOT FIXED. Then look for anything new, especially:
- **The early kill.** Your fix read the init after the child exited. This one reads the stream as it arrives and kills
  the child on a bad init. It uses `Popen`, a writer thread for stdin, a `threading.Timer` that kills at 180 s, and a
  `finally` that kills, waits and closes stdout before the temp cwd is removed. Look for a deadlock, a child left
  running, a path where the reply is read before the init is attested, or a kill that misses the real process. ANVIL
  checked that `claude` resolves to the native `claude.exe`, not a shim.
- **The attestation.** The init must be the FIRST event. It must show `tools == []`, `mcp_servers == []`, every plugin
  with `path == "builtin"` and a source ending `@builtin`, and `permissionMode == "dontAsk"`. A second init, a non-JSON
  line, no result, `is_error`, `num_turns != 1` or a non-zero exit all refuse. Is anything an attacker-shaped CLI or
  config change could alter left unchecked? Is "first event" too brittle, given that failing closed is the intent?
- **G3-2's placement.** `clean_text` runs before addresses are extracted, so NFKC'd addresses are what TO is checked
  against. Is that the right order? Can cleaning strip an address the record really holds?
- **G3-3's placement.** The gate runs after `argparse`, so `--help` and a bad verb still answer without it. It exits 3,
  where per-verb refusals exit 2, and the store is loaded from the exact path it pinned.

## Questions from ANVIL
1. The early kill goes past your specified fix. Is it sound, or should it fall back to your after-exit check?
2. The init event also carries `messaging_socket_path`. Does the child expose a peer-messaging socket another session on
   the box could write into mid-turn? With `tools: []` it can't act, but a message could steer the draft. ANVIL hasn't
   checked the value. The pin gate already excludes same-user writers from the threat model, so is this a note or a
   finding?
3. Your gate-3 note: the kill switch doesn't stop seat-side drafting of tasks already queued. Now that `queue` runs the
   gate, should it also refuse while `KILL` exists? ANVIL left it alone, since nothing leaves while `serve` is killed.

## Pins (recompute every one from disk, and report any that differ)
| File | sha256 |
|---|---|
| `os/forge/muse-mcp/server.py` (2233 lines) | `2ea683a53f8fd7bc28dd56350f3bfefa5f806ca5e949011c872f8513c538e585` |
| `os/forge/muse-mcp/scope.json` (unchanged) | `f97e5487965269ca2edfb792a7e11ee6cb22d93b10eac857059395f5cae789a3` |
| `os/forge/command-channel/src/command_channel/stepup.py` (unchanged) | `0c34298684c97d14cca0cfda95d34768b548ce39a3959fa11c5b358886e1d98b` |
| `bin/revolver/lib/denylist.mjs` (unchanged) | `c17a1ecf81020d938c86c923d872a4f824e5e3016c02a69009fbad205b500c32` |
| `os/forge/muse-mcp/drafter-prompt.md` (unchanged) | `7d13c8c0d4fdb9c2b6e1cf97cec4655a4af19467d0a5351a000664cead1749c3` |
| `os/forge/muse-mcp/test_server.py` (evidence) | `164a6c0e8b85fd89291cab873098beff3fc6caeab917befdfd9e2d8f41143943` |
| `os/forge/muse-mcp/e2e_fake_muse.py` (evidence) | `5fb6bb5c8416c6f1f5ba6e90a43bfcd62f10b4240f21de8e5c1b1e5e37cc0e8f` |
| `os/forge/muse-mcp/mutants.py` (evidence) | `f694ff0fd1a6a60ac78a18236fbfba86065826ea31ecbc1ce72dc21bd046cc98` |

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
