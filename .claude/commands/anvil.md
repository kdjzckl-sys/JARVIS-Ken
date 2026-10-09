---
description: ANVIL, the forge OS front door. Nothing ships until it has been struck. North star, roster, loops, what's stale, and the one next move. Read-only, Class C.
---

# /anvil — ANVIL (forge)

Argument: `$ARGUMENTS`

**ANVIL** is the `forge` OS under the JARVIS kernel. *Nothing ships until it has been struck.*
Manifest: `os/forge/os.json`. Console: `http://127.0.0.1:3001/os/forge` (`/os/anvil` redirects).
JSON: `/api/os?id=forge`. The id is canonical for paths and routing; the codename is for people.

North star: **verified increments shipped per week, at zero P0/P1 escapes**, target escapes: 0.

## Route on the argument

| Argument | What to do |
|---|---|
| *(empty)* | The readout below, all of it |
| `show` | `python os/registry.py show forge` (the manifest in full) |
| `health` | `python os/health.py --os forge --days 7` (who ran, what it cost, what broke) |
| `afferent` | `python os/afferent.py --os forge` (did anything come back from the world) |
| `ui` | Point to the console URL above |

## The readout

Run in one pass. All Class C: no model, no key, no cost.

```
python os/registry.py show forge
python os/health.py --os forge --days 7
python os/afferent.py --os forge
```

Then report in this order, and nothing else:

1. **North star, measured or UNMEASURED.** Class C: verified increments this week from build-loop and EOD-loop run logs; escapes = any P0/P1 found in production that passed `/predeploy`. A green gate on a stale `.tsbuildinfo` is not verified. Never lift the manifest's `current` string and present it as this week's number; it is dated. Print its date if you quote it.
2. **Chief of staff.** **ultron** holds the seat by holding the gate, not by writing a rollup. There is no weekly Forge synthesis; the gate log is the rollup.
3. **Roster.** Each agent with its last run from `health.py`. SILENT (was running, stopped) and NEVER RUN (never turned on) are different findings. Don't collapse them.
4. **Loops.** Each loop, last run, error rate. An error rate is a place to look, not a verdict: read the `reason=` lines before calling it broken.
5. **Stale or erroring.** Only what crossed a line: a weekly seat older than 7 days, a daily older than 2, an agent with errors this week.
6. **The one next move.** One sentence: the single thing that most closes the north-star gap. Not a list.

## What's specific to ANVIL

Forge agents operate inside the other four OSes; that is Forge doing its job. Count throughput only where the gate ran. Also run `python os/registry.py check --strict` here: the declaration is Forge's to keep honest, and on drift routing wins.

**Ventures.** `os/forge/ventures/registry.json` holds every startup project and idea (the venture wheel `anvil` spins on entry reads it). After the north star, add one line: ventures on the wheel, how many the Pitch Council has judged, and every kill check that is past its date, by name. An overdue kill check is a finding, not a footnote.

This OS's own commands: `/greenlight` (the Pitch Council) · `/build` · `/audit` · `/predeploy` · `/deploy` · `/debug` · `/refactor` · `/test` · `/ci` · `/perf` · `/a11y` · `/auth` · `/rls` · `/schema` · `/endpoint` · `/form` · `/component` · `/scaffold` · `/feature` · `/migrate` · `/storage` · `/webhook` · `/realtime` · `/cache` · `/deps` · `/sweep` · `/observe` · `/document` · `/integrate` · `/cursor` · `/worktree` · `/build-loop` · `/spec` · `/seed` · `/models` · `/revolver` · `/token` · `/slop`.
Go deeper with `/predeploy`, `/audit`, `/build-loop`, `/models`, `/token`.

## Rules

1. **Read-only.** `/anvil` never edits a queue, a manifest, a directive or a routing record. It adds no authority; it reads what the chief of staff and the fleet already produce.
2. **An OS never writes kernel state.** Compass, memory and decisions stay untouched. Propose, don't append.
3. **Cost is imputed list price.** Report share of fleet spend, not dollars.
4. **No fabrication.** A number nobody logged is UNMEASURED. Say so plainly.
5. The cross-OS view lives in `/os`. Don't reach into another OS's fleet from here.
