---
description: Open any fleet agent as its own named Claude session (also reachable in the Claude app via Remote Control) so Kenneth can walk into a seat and delegate. Roster by OS, RAM-guarded. Opens sessions only; never sends.
---

# /fleet — walk into a seat

Argument: `$ARGUMENTS` (agent names, `--os <id|codename>`, `--chiefs`, `--all`, `--local`, `--dry-run`)

Run `python bin/agents/fleet.py $ARGUMENTS` and relay what it prints.

- No argument: print the roster grouped by OS (TORQUE / PRISM / OUTCRY / ANVIL / BALLAST + kernel), `*` marking seats already open, and the free-RAM headroom.
- With names or `--os`: each seat opens as a tab in the Windows Terminal window `jarvis`, running `claude --agent <name> --name <name> --remote-control <name>`. In the Claude app (web/phone) it appears under the agent's name.
- The RAM guard caps new sessions at free MB / 350. Do not pass `--force` on Kenneth's behalf; say how many fit and let him close tabs.
- An idle seat costs no tokens. Work given to a seat is interactive spend, not the headless $30/day lane pool.
- A seat keeps its agent's hard rules (draft-only, never auto-send, LinkedIn manual). Opening a seat changes no permission.

If a seat is already open, say so and point to its tab / the Claude app instead of opening a second copy.

## OS AIs (typed in any terminal, not inside Claude)

Each OS is its own AI. `torque` · `prism` · `outcry` · `anvil` · `ballast` run `claude --agent <codename> --settings os/<id>/walls.settings.json --name <CODENAME> --remote-control <CODENAME>`:
- **Identity:** `.claude/agents/<codename>.md` -- not JARVIS, not another OS; delegates only to its roster.
- **Memory:** `os/<id>/MEMORY.md`, written by that OS only. The shared auto-memory is denied to it.
- **Walls:** permission deny rules generated from the manifests -- no edits to other OSes' areas/bins/folders, the kernel, any manifest, `.claude/`, or its own walls. Verified 2026-09-29: TORQUE denied a Write into `os/career/`, allowed one into `os/auctus/`. A shell command can still write anywhere; the agent is instructed not to.
- Regenerate after any manifest ownership change: `python bin/agents/fleet.py --sync-os-ai`. Reinstall shims: `--install-consoles`.
