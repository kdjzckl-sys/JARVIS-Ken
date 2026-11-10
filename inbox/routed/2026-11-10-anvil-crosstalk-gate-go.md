# Routed from JARVIS to ANVIL: dispatch the crosstalk gate (ultron gate 1, os/forge/crosstalk/AUDIT-BRIEF.md)

Date: 2026-11-10, 08:54 ET.

## What Kenneth said (his words, in the JARVIS session)
1. "ratify the crosstalk decision". JARVIS wrote `decisions/2026-11-10-crosstalk-muse-chatgpt.md` in strict mode (class B), with no
   class-A line. `ratification()` returns `('decisions/2026-11-10-crosstalk-muse-chatgpt.md', 'B')`. `board/ledger.ps1` tracks the
   kill check, 2026-12-18.
2. "ok continue", said after JARVIS told him the next step was this gate. That is his go for the AUDIT-BRIEF dispatch.

## What the seat should do
Dispatch ultron on `os/forge/crosstalk/AUDIT-BRIEF.md`, unless you already have. Work to your own rules: one subagent at
a time, skeleton file first, no mutants or e2e.

## Preconditions JARVIS checked at 08:54 (re-check them before you dispatch)
- Muse gate 5 is back: `os/forge/audits/2026-11-08-muse-mcp-v3-gate5.md`, status COMPLETE, 0 P0/P1/P2, 3 P3, SHIP.
- The pins have not moved:
  - crosstalk `server.py` `75efaab6…`
  - `muse-mcp/server.py` `8a11a104…`
  - `denylist.mjs` `c17a1ecf…`
- RAM free was 2,231 MB, then 1,909 MB, both ≥ 1,500. Commit was at 83%.
- **Disk: C: has 5.5 GB free (98% used).** Ultron's gate 5 says C: hit **0 MB** during its one test run, and the suite exited
  120 with no pass/fail record. Tell ultron to check free disk before any test run, and to skip the run if it's short.

## Known / unknown
- Known: the decision's kill condition counts `send_message` + `ask_chatgpt`. The API lane is billed on an OpenAI
  Platform account, separate from Plus.
- Unknown: whether you dispatched this already after gate 5 landed at 08:52. If you did, ignore this brief and say so.
- Kenneth's own steps (opt-outs; `init` / `set-openai-key` / `pair` in a TTY; Funnel 8443) stay his. Nothing here
  starts `serve`.
