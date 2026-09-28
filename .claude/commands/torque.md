---
description: TORQUE, the auctus OS front door. Work in, cashflow out. North star, roster, loops, what's stale, and the one next move. Read-only, Class C.
---

# /torque — TORQUE (auctus)

Argument: `$ARGUMENTS`

**TORQUE** is the `auctus` OS under the JARVIS kernel. *Work in, cashflow out.*
Manifest: `os/auctus/os.json`. Console: `http://127.0.0.1:3001/os/auctus` (`/os/torque` redirects).
JSON: `/api/os?id=auctus`. The id is canonical for paths and routing; the codename is for people.

North star: **qualified calls per week**, target 15.

## Route on the argument

| Argument | What to do |
|---|---|
| *(empty)* | The readout below, all of it |
| `show` | `python os/registry.py show auctus` (the manifest in full) |
| `health` | `python os/health.py --os auctus --days 7` (who ran, what it cost, what broke) |
| `afferent` | `python os/afferent.py --os auctus` (did anything come back from the world) |
| `ui` | Point to the console URL above |

## The readout

Run in one pass. All Class C: no model, no key, no cost.

```
python os/registry.py show auctus
python os/health.py --os auctus --days 7
python os/afferent.py --os auctus
```

Then report in this order, and nothing else:

1. **North star, measured or UNMEASURED.** Class C: count qualified calls this ISO week from `areas/auctus/lambo/log.csv` + `deals.json` (stage at or past meeting). If a row needs a judgement call, print it raw and say so rather than rounding. Never lift the manifest's `current` string and present it as this week's number; it is dated. Print its date if you quote it.
2. **Chief of staff.** **rolls** is the chief of staff: filled, weekly. If he last ran more than 7 days ago, that is the first finding.
3. **Roster.** Each agent with its last run from `health.py`. SILENT (was running, stopped) and NEVER RUN (never turned on) are different findings. Don't collapse them.
4. **Loops.** Each loop, last run, error rate. An error rate is a place to look, not a verdict: read the `reason=` lines before calling it broken.
5. **Stale or erroring.** Only what crossed a line: a weekly seat older than 7 days, a daily older than 2, an agent with errors this week.
6. **The one next move.** One sentence: the single thing that most closes the north-star gap. Not a list.

## What's specific to TORQUE

The constraint is the conversation, not lead volume: 1,172 sourced against 2 meetings (2026-09-16). A readout that leads with lead counts is reading the wrong gauge.

This OS's own commands: `/target` · `/enrich` · `/sequence` · `/outreach` · `/front-door` · `/pipeline-rollup` · `/gap-scan` · `/intent` · `/reps` · `/primerica` · `/spotter-scan` · `/scout` · `/gaas`.
Go deeper with `/pipeline-rollup` (rolls, weekly steer), `/front-door` (replies), `/outreach` (send under the gate).

## Rules

1. **Read-only.** `/torque` never edits a queue, a manifest, a directive or a routing record. It adds no authority; it reads what the chief of staff and the fleet already produce.
2. **An OS never writes kernel state.** Compass, memory and decisions stay untouched. Propose, don't append.
3. **Cost is imputed list price.** Report share of fleet spend, not dollars.
4. **No fabrication.** A number nobody logged is UNMEASURED. Say so plainly.
5. The cross-OS view lives in `/os`. Don't reach into another OS's fleet from here.
