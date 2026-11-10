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
| Gate 2 (`REGATE-1-BRIEF.md` -> `os/forge/audits/2026-11-10-crosstalk-gate2.md`) | `aa32a3c5` | dispatched 11-10 |

Until gate 2 says SHIP, `serve` refuses the current bytes, because gate 1's pins no longer match. That is the safe
direction.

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
