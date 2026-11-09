# crosstalk: test record

## Final bytes
- `server.py`: sha256 `75efaab6eb6117e152a7fb667f6500174f98f37737569a8fc72c05ef59e4793c`. It imports
  `os/forge/muse-mcp/server.py` `8a11a104...`.
- `test_server.py`: `a139f47d...`
- `mutants.py`: `108e971d...`

## Results
| Check | Result |
|---|---|
| Unit + HTTP, `py -3 -I os/forge/crosstalk/test_server.py` | 79/79 OK |
| Mutants on the final `server.py`, `py -3 -I os/forge/crosstalk/mutants.py` | **65/65 CAUGHT**: run in the foreground in 5 batches on 11-09, at 4.1 GB free, with a passing control before each batch |
| Early-refusal aborts (scratchpad `crosstalk_rst_stress.py`) | 2/1,500 ConnectionAbortedError (WinError 10053) before the drain; 0/4,500 after |
| CLI smoke (throwaway state) | `init` prints paths, never secrets. `pair` from a seat is REFUSED (exit 2, no TTY). With local setup done, `serve` refuses on exactly the two gates, ratification and audit |

## The 65 mutants
- **x01-x54:** bind-all; auth bypass on each side; PKCE off; the redirect allowlist loosened; pairing, consent, code and
  refresh reuse; no filter, no class B, no caps; no kill switch, Muse kill ignored; Origin off, body cap off; the state
  dir allowed in the repo; any ratification, any verdict, the bridge unpinned; read output unfiltered; text written to
  the audit; answering without draining the body.
- **x55-x65 (the OpenAI API lane):** `store: true`; a model alias; redirects followed; an environment proxy used; ask
  skipping the relay's checks; the ask cap off, the in-flight cap off; the answer unfiltered; class-A leftovers in the
  context; ChatGPT's side getting `ask_chatgpt`; the key accepted from a pipe.

## Fixes along the way
- x12 and x50 had find strings that matched twice once the API lane landed, so they were narrowed.
- x65 was first caught only by a 300-second hang. Its test now fails at once.
