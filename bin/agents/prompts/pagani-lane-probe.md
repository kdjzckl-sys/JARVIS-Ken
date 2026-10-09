LANE PROBE -- not a production run. This run exists only to prove that the pagani runner lane works end to end (runner -> claude -p --agent pagani on claude-sonnet-5 -> ledger). Use as few tool calls as you can.

Status check:
1. Read `areas/alt-ego/pagani/state.md` (your run log). Read nothing else.
2. Write exactly one file, `os/forge/probes/pagani-lane-probe.md`, overwriting it if it exists. Contents, in this order:
   - `# pagani lane probe <YYYY-MM-DD HH:MM>`
   - `identity: <the first sentence of the agent definition you are running under, verbatim>`
   - then exactly 3 lines: (1) the date and gist of your last logged run, (2) your next action as pagani, (3) what you need from Midas or Kenneth to take it.
3. Reply with those same 3 lines and nothing else.

Hard limits for this probe: do NOT write or edit anything under `JARVIS/wiki/`. Do NOT append to `areas/alt-ego/pagani/state.md`. Do NOT edit `inbox.md`. Do NOT dispatch any agent, search the web, generate images or open Canva. Never post, publish or send anything.
