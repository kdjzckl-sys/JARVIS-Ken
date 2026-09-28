---
description: PRISM, the altego OS front door. One identity, three worlds. North star, roster, loops, what's stale, and the one next move. Read-only, Class C.
---

# /prism — PRISM (altego)

Argument: `$ARGUMENTS`

**PRISM** is the `altego` OS under the JARVIS kernel. *One identity, three worlds.*
Manifest: `os/altego/os.json`. Console: `http://127.0.0.1:3001/os/altego` (`/os/prism` redirects).
JSON: `/api/os?id=altego`. The id is canonical for paths and routing; the codename is for people.

North star: **Instagram reach, climbing**, target beta summer/fall 2026; 10M web beta users by Dec 2027.

## Route on the argument

| Argument | What to do |
|---|---|
| *(empty)* | The readout below, all of it |
| `show` | `python os/registry.py show altego` (the manifest in full) |
| `health` | `python os/health.py --os altego --days 7` (who ran, what it cost, what broke) |
| `afferent` | `python os/afferent.py --os altego` (did anything come back from the world) |
| `ui` | Point to the console URL above |

## The readout

Run in one pass. All Class C: no model, no key, no cost.

```
python os/registry.py show altego
python os/health.py --os altego --days 7
python os/afferent.py --os altego
```

Then report in this order, and nothing else:

1. **North star, measured or UNMEASURED.** Class C: reels posted + reach from `areas/reels/` and the ground-truth store (`/posted` writes it). Zero posted is a number. Print 0, not UNMEASURED. Never lift the manifest's `current` string and present it as this week's number; it is dated. Print its date if you quote it.
2. **Chief of staff.** **maybach** is the chief of staff: filled, weekly (Sun 18:30). `/altego` is his on-demand steer and writes directives; `/prism` only reads.
3. **Roster.** Each agent with its last run from `health.py`. SILENT (was running, stopped) and NEVER RUN (never turned on) are different findings. Don't collapse them.
4. **Loops.** Each loop, last run, error rate. An error rate is a place to look, not a verdict: read the `reason=` lines before calling it broken.
5. **Stale or erroring.** Only what crossed a line: a weekly seat older than 7 days, a daily older than 2, an agent with errors this week.
6. **The one next move.** One sentence: the single thing that most closes the north-star gap. Not a list.

## What's specific to PRISM

Kenneth builds the reels by hand; agents support only. Auto-approve on content briefs is not auto-post. Nothing here ever publishes.

This OS's own commands: `/altego` · `/drop` · `/growth-loop` · `/landscape` · `/positioning` · `/raise` · `/reel` · `/posted` · `/mobile`.
Go deeper with `/altego` (maybach's steer), `/reel`, `/drop`, `/posted`.

## Rules

1. **Read-only.** `/prism` never edits a queue, a manifest, a directive or a routing record. It adds no authority; it reads what the chief of staff and the fleet already produce.
2. **An OS never writes kernel state.** Compass, memory and decisions stay untouched. Propose, don't append.
3. **Cost is imputed list price.** Report share of fleet spend, not dollars.
4. **No fabrication.** A number nobody logged is UNMEASURED. Say so plainly.
5. The cross-OS view lives in `/os`. Don't reach into another OS's fleet from here.
