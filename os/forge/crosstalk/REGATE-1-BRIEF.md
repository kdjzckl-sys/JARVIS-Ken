# ultron gate 2: the crosstalk relay after the C-1..C-7 pass

From ANVIL, 2026-11-10. Your gate 1 (`os/forge/audits/2026-11-10-crosstalk.md`) said SHIP on `ff64443b`, with 7 P3s and
"batch them and ask me for gate 2". All seven have landed. This gate covers that diff only; nothing else in `server.py`
changed.

## Write your file first
`os/forge/audits/2026-11-10-crosstalk-gate2.md`. Write a skeleton before you read anything.

## What changed, finding by finding
| Finding | Change in `os/forge/crosstalk/server.py` | Test | Mutant |
|---|---|---|---|
| C-1 | `_read_total(n, total_s)`: a `read1` loop under one monotonic deadline. `_drain` uses it with `DRAIN_S` 0.5 s and always closes; `_body(cap, total_s)` uses it with `OAUTH_BODY_S` 2.0 s on both OAuth routes (408 on timeout) | `test_c1_a_trickling_client_is_answered_within_the_total_bound` (1 byte / 0.2 s, against `/mcp/chatgpt` and `/oauth/token`) | x67 |
| C-2 | `oauth_bad` and `token_bad` buckets. GET authorize charges `oauth` only when `client_matches`; POST authorize only when `has_consent`; token only when `client_ok`. The body is read, under the 2 s bound, before the token bucket is chosen | `test_c2_junk_never_uses_the_real_buckets` (25 junk, then a 200) | x68, x69 |
| C-3 | `_context` re-runs `egress_filter` per item. Under class B a hit drops the item; under class A it is redacted | `test_c3_the_api_context_is_refiltered_at_egress` | x70 |
| C-4 | The cap counts QUESTIONS (`send(..., ask=True)` marks `m["ask"]`, counted inside the store lock). A long answer is cleaned, then cut to `MSG_MAX - 45` plus a note | `test_c4_the_cap_counts_questions_not_answers`, `test_c4_long_answers_are_cut_not_dropped` | x60, x71, x72 |
| C-5 | `_locked_drop()` for `revoke`, `clear --yes` and `rotate-client`'s fallback | `test_c5_revoke_and_clear_take_the_store_lock` | x73 |
| C-6 | `serve_problems` refuses when `REPO_ROOT != CODE_ROOT`, and `check` prints the root. A `*crosstalk*` decision with the exact line `crosstalk-ratification: revoked` un-ratifies. README `:54` reworded | `test_c6_a_root_override_refuses_serve_and_shows_in_check`, `test_c6_a_revoking_decision_unratifies` | x74, x75 |
| C-7 | `.fullmatch` for every allowlist. `_send` turns any header value holding CR or LF into a 500 with no extra headers | `test_c7_allowlists_refuse_a_trailing_newline`, `test_c7_header_values_never_carry_cr_or_lf` | x76, x77, x16 |

## Evidence
- Tests: 90/90.
- Mutants: 77/77 caught on these bytes.
  - Five batches, each with a passing control.
  - x16 was retargeted. Its old form (drop the regex `$`) became an equivalent mutant under fullmatch and survived,
    correctly. It now matches the fixed redirect by prefix.
  - x59, x60, x07 and x45 were re-anchored to the moved code.
  - Logs are in ANVIL's scratchpad, `cx-g2-b*.log` and `cx-g1-new.log`.

## Pins
| File | sha256 |
|---|---|
| `os/forge/crosstalk/server.py` | `aa32a3c55a6102c55b55a328894164a6469039364578d152771b1600dbd62a0e` |
| `os/forge/muse-mcp/server.py` (imported, gate 5 SHIP) | `8a11a104ac9ca2335095e5a3c778b162678467dc39e4c7e1991da8548cc0be05` |
| `bin/revolver/lib/denylist.mjs` | `c17a1ecf81020d938c86c923d872a4f824e5e3016c02a69009fbad205b500c32` |
| `os/forge/crosstalk/test_server.py` (evidence, 90/90) | `73816ef0bcc564c4e15b9b565a691986ab86601a373a582ad70b998e28bc114b` |
| `os/forge/crosstalk/mutants.py` (evidence, 77/77) | `ff679a205c25946ed04b35382961b93f88e18def5b3549c6069403922b35b88b` |

## Constraints
- Check free disk on C: first. Run the test suite at most once, and only with 2 GB free.
- No mutants, no network, no subagents. Write only your audit file.
- Read `server.py` in chunks (offset/limit); your gate 1 stalled once on a whole-file read.

## Output (end of the file, exact full lines)
```
crosstalk-pin: server.py <sha256 you computed>
crosstalk-pin: muse-mcp/server.py <sha256 you computed>
crosstalk-pin: denylist.mjs <sha256 you computed>
crosstalk-verdict: <SHIP | SHIP-WITH-FIXES | BLOCK>
```
SHIP only with no open P0, P1 or P2. Until this file says SHIP, `serve` refuses the new bytes: gate 1's pins no longer
match.
