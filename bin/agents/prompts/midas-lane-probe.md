LANE PROBE -- not a content run. This run exists only to prove that the midas runner lane works end to end (runner -> claude -p --agent midas on claude-sonnet-5 -> ledger). Use as few tool calls as you can.

Status check:
1. Read `areas/alt-ego/midas/state.md` (your run log). Read nothing else.
2. Write exactly one file, `os/forge/probes/midas-lane-probe.md`, overwriting it if it exists. Contents, in this order:
   - `# midas lane probe <YYYY-MM-DD HH:MM>`
   - `identity: <the first sentence of the agent definition you are running under, verbatim>`
   - then exactly 3 lines: (1) the date and gist of your last logged run, (2) your next action as midas, (3) what you need from Ferrari or Kenneth to take it.
3. Reply with those same 3 lines and nothing else.

Hard limits for this probe: do NOT write or edit anything under `JARVIS/wiki/` (a midas brief there wakes the pagani watcher and the overnight autoresearch loop, and both spend). Do NOT append to `areas/alt-ego/midas/state.md`. Do NOT edit `inbox.md`. Do NOT dispatch any agent, search the web or generate images. Never post or send anything.
