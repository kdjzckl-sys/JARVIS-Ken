# crosstalk: test record

Final bytes: `server.py` sha256 `723d68fd07b4f161aa2aedce513be7cd1578cdc87d587ac6a7fb8993fee0af4c`
(it imports `os/forge/muse-mcp/server.py` `8a11a104...`). The test file is `3f096c64...`; `mutants.py` is `baee78dc...`.

| Check | Result |
|---|---|
| Unit + HTTP, `py -3 -I os/forge/crosstalk/test_server.py` | 62/62 OK, on three runs in a row |
| Mutants on the final bytes | 41/41 CAUGHT (x01-x41) before Claude Code's low-memory reaper stopped the background run (11-09, commit 98%). x54 (no drain) was caught in its own run on the final bytes |
| Mutants x42-x53 | 12/12 CAUGHT on the pre-drain bytes. The only change since then is the drain in `_send` and `_body`. Owed: one foreground run on the final bytes, `py -3 -I os/forge/crosstalk/mutants.py x42 x43 x44 x45 x46 x47 x48 x49 x50 x51 x52 x53` (~3 min) |
| Early-refusal aborts (scratchpad `crosstalk_rst_stress.py`) | before the drain, 2/1,500 ConnectionAbortedError (WinError 10053). After: 0/4,500 |
| CLI smoke (throwaway state) | `init` prints paths, never secrets. `pair` from a seat is REFUSED (exit 2, no TTY). With local setup done, `serve` refuses on exactly the two gates: ratification and audit |
