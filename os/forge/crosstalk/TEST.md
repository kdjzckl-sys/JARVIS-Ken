# crosstalk: test record

## Final bytes
- `server.py`: sha256 `ff64443b72e2585079656c04b277ac5ab816083480afed6bfd26252cc2107877`. It imports
  `os/forge/muse-mcp/server.py` `8a11a104...`, which gate 5 says SHIP.
- `test_server.py`: `62b515ca...`
- `mutants.py`: `d55178f0...`

## Results
| Check | Result |
|---|---|
| Unit + HTTP, `py -3 -I os/forge/crosstalk/test_server.py` | 80/80 OK |
| Mutants on the final `server.py`, `py -3 -I os/forge/crosstalk/mutants.py` | **66/66 CAUGHT** (11-10). Five batches, each with a passing control; every catch is a FAIL or ERROR of a named test |
| Early-refusal aborts (scratchpad `crosstalk_rst_stress.py`) | 2/1,500 ConnectionAbortedError (WinError 10053) before the drain; 0/4,500 after |
| CLI smoke (throwaway state) | `init` prints paths, never secrets. `pair` from a seat is REFUSED (exit 2, no TTY). With local setup done, `serve` refuses on the audit gate. Ratification has cleared since 11-10 |

## Notes on the 11-10 mutant run
- x22 first "caught" by a 1,996 s timeout. The box paused during that window, and ultron's stream stalled in it too.
  Rerun alone, it was caught in 17 s by `test_pairing_codes_and_consents_are_single_use`.
- x66 is new (the drain left unbounded). It is caught by `test_the_drain_is_bounded`, which was added with ultron gate 5
  G5-3's 0.5 s bound.
- `test_serve_refuses_without_every_gate` now uses an empty root. The live repo has had a ratified crosstalk decision
  since 11-10, so the old version of the test depended on repo state.

## The 66 mutants
- **x01-x54:** bind-all; auth bypass on each side; PKCE off; the redirect allowlist loosened; pairing, consent, code and
  refresh reuse; no filter, no class B, no caps; no kill switch, Muse kill ignored; Origin off, body cap off; the state
  dir allowed in the repo; any ratification, any verdict, the bridge unpinned; read output unfiltered; text written to
  the audit; answering without draining the body.
- **x55-x65 (the OpenAI API lane):** `store: true`; a model alias; redirects followed; an environment proxy used; ask
  skipping the relay's checks; the ask cap off, the in-flight cap off; the answer unfiltered; class-A leftovers in the
  context; ChatGPT's side getting `ask_chatgpt`; the key accepted from a pipe.
- **x66:** an unbounded drain.
