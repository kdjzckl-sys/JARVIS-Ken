---
description: BALLAST, the self OS front door. The weight that keeps the rest upright. North star, roster, loops, what's stale, and the one next move. Read-only, Class C.
---

# /ballast — BALLAST (self)

Argument: `$ARGUMENTS`

**BALLAST** is the `self` OS under the JARVIS kernel. *The weight that keeps the rest upright.*
Manifest: `os/self/os.json`. Console: `http://127.0.0.1:3001/os/self` (`/os/ballast` redirects).
JSON: `/api/os?id=self`. The id is canonical for paths and routing; the codename is for people.

North star: **non-negotiables held per week**, target 7/7.

## Route on the argument

| Argument | What to do |
|---|---|
| *(empty)* | The readout below, all of it |
| `show` | `python os/registry.py show self` (the manifest in full) |
| `health` | `python os/health.py --os self --days 7` (who ran, what it cost, what broke) |
| `afferent` | `python os/afferent.py --os self` (did anything come back from the world) |
| `ui` | Point to the console URL above |

## The readout

Run in one pass. All Class C: no model, no key, no cost.

```
python os/registry.py show self
python os/health.py --os self --days 7
python os/afferent.py --os self
```

Then report in this order, and nothing else:

1. **North star, measured or UNMEASURED.** Class C: for each of the six compass non-negotiables (8h sleep, 4 gym days, 15 min reading a day, learning, people time, diet), count days held this ISO week from `os/self/data/checkins.jsonl` (the store the console reads), falling back to the last 7 daily notes in `journal/daily/`. A day with no check-in and no note is UNKNOWN, not held. Print X/7 per item. Never lift the manifest's `current` string and present it as this week's number; it is dated. Print its date if you quote it.
2. **Chief of staff.** **No chief of staff of its own.** `chairman` covers it ACTING: a daily read of the non-negotiables out of the last 7 daily notes. A reader is not a loop. Kill check 2026-11-17: if the number still isn't readable, this OS needs a loop.
3. **Roster.** Each agent with its last run from `health.py`. SILENT (was running, stopped) and NEVER RUN (never turned on) are different findings. Don't collapse them.
4. **Loops.** Each loop, last run, error rate. An error rate is a place to look, not a verdict: read the `reason=` lines before calling it broken.
5. **Stale or erroring.** Only what crossed a line: a weekly seat older than 7 days, a daily older than 2, an agent with errors this week.
6. **The one next move.** One sentence: the single thing that most closes the north-star gap. Not a list.

## What's specific to BALLAST

**ZERO loops. Nothing here runs unless Kenneth runs it.** Say that on the first line, every time: every other OS borrows against this one. A non-negotiable missed 3+ days running is a P1 that outranks any business gap. The scheduled agents here (structuro, ford, berkshire) do research and design; none is a loop on the north star. Health, training and family data is Class A and never leaves Anthropic.

This OS's own commands: `/habit` · `/deep` · `/explain` · `/learn` · `/learned` · `/book` · `/breakdown` · `/earnings`.
Go deeper with `/habit` (structuro), `/learned`, `/deep`, bolt via the `/train` dashboard.

## Rules

1. **Read-only.** `/ballast` never edits a queue, a manifest, a directive or a routing record. It adds no authority; it reads what the chief of staff and the fleet already produce.
2. **An OS never writes kernel state.** Compass, memory and decisions stay untouched. Propose, don't append.
3. **Cost is imputed list price.** Report share of fleet spend, not dollars.
4. **No fabrication.** A number nobody logged is UNMEASURED. Say so plainly.
5. The cross-OS view lives in `/os`. Don't reach into another OS's fleet from here.
