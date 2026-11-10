# crosstalk: test record

## Final bytes (after ultron gate 1's C-1..C-7)
- `server.py`: sha256 `aa32a3c55a6102c55b55a328894164a6469039364578d152771b1600dbd62a0e`. It imports
  `os/forge/muse-mcp/server.py` `8a11a104...` (gate 5 SHIP).
- `test_server.py`: `73816ef0...`
- `mutants.py`: `ff679a20...`

## Gate history
| Gate | Bytes | Verdict |
|---|---|---|
| Gate 1 (`os/forge/audits/2026-11-10-crosstalk.md`) | `ff64443b` | SHIP, 7 P3s (C-1..C-7) |
| Gate 2 (`os/forge/audits/2026-11-10-crosstalk-gate2.md`) | `aa32a3c5` | **SHIP**: 0 P0/P1/P2, 2 P3s (C2-1, C2-2). ANVIL verified the pins and that the live audit_gate clears |

`serve` now clears both gates on `aa32a3c5`: the ratified decision (class B) and gate 2's SHIP.

After gate 2, landed with no `server.py` change:
- **C2-2:** `test_c2_junk_posts_never_use_the_real_buckets`, plus x78 and x79, both CAUGHT with a passing control.
- The harness now prints the sha256 of the bytes it mutates.
- **C2-1 part 1:** the README documents the revocation line.
- `test_serve_refuses_without_every_gate` now uses an empty audits dir as well as an empty root, so it no longer reads
  live repo state.

Tests: 91/91 (test file `496dd12a`, mutants `8196a715`).

Held for the next `server.py` batch, which will need a gate 3:
- C2-1 part 2, a forgiving revocation matcher;
- an audit line when the CR/LF guard fires.

## Results on aa32a3c5
| Check | Result |
|---|---|
| Unit + HTTP, `py -3 -I os/forge/crosstalk/test_server.py` | 90/90 OK |
| Mutants, `py -3 -I os/forge/crosstalk/mutants.py` | **77/77 CAUGHT** (11-10): batches x01-18, x16+x19-32, x33-50, x51-65, x66-77, each with a passing control |
| Early-refusal aborts (scratchpad `crosstalk_rst_stress.py`) | 2/1,500 before the drain; 0/4,500 after |

## Mutant notes
- **x16:** its old form (drop the regex `$`) became an EQUIVALENT mutant once C-7 moved every allowlist to fullmatch.
  It survived, correctly. Retargeted to "the fixed redirect matched by prefix", and caught.
- **x07, x45, x59, x60:** re-anchored to the code C-4 and C-7 moved.
- **x67-x77:** one mutant per gate-1 finding, each caught by the test written for that finding.
- **x22 (11-10, earlier run):** a 1,996 s timeout while the box paused. Rerun alone, it was caught in 17 s.
