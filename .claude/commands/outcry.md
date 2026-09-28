---
description: OUTCRY, the career OS front door. The seat is won in conversation. North star, roster, loops, what's stale, and the one next move. Read-only, Class C.
---

# /outcry — OUTCRY (career)

Argument: `$ARGUMENTS`

**OUTCRY** is the `career` OS under the JARVIS kernel. *The seat is won in conversation.*
Manifest: `os/career/os.json`. Console: `http://127.0.0.1:3001/os/career` (`/os/outcry` redirects).
JSON: `/api/os?id=career`. The id is canonical for paths and routing; the codename is for people.

North star: **live recruiting conversations per week**, target Summer 2028 SA class; JPM or JPM AM S&T.

## Route on the argument

| Argument | What to do |
|---|---|
| *(empty)* | The readout below, all of it |
| `show` | `python os/registry.py show career` (the manifest in full) |
| `health` | `python os/health.py --os career --days 7` (who ran, what it cost, what broke) |
| `afferent` | `python os/afferent.py --os career` (did anything come back from the world) |
| `ui` | Point to the console URL above |

## The readout

Run in one pass. All Class C: no model, no key, no cost.

```
python os/registry.py show career
python os/health.py --os career --days 7
python os/afferent.py --os career
```

Then report in this order, and nothing else:

1. **North star, measured or UNMEASURED.** Class C: live recruiting conversations this ISO week = replies and calls logged via `bin/network/mark_reply.py` in the contact files under `areas/network/contacts/`. Drafts and sends are NOT conversations. If no reply has been logged, say whether that is 0 or UNMEASURED. Never lift the manifest's `current` string and present it as this week's number; it is dated. Print its date if you quote it.
2. **Chief of staff.** **No chief of staff of its own.** `chairman` covers it ACTING: reading and surfacing inside his daily run, no rollup, no queue edits, no new authority (`decisions/2026-09-17-chairman-acting-cos-career-self.md`, kill check 2026-11-17). Print it as ACTING every time. Cover is not a hire.
3. **Roster.** Each agent with its last run from `health.py`. SILENT (was running, stopped) and NEVER RUN (never turned on) are different findings. Don't collapse them.
4. **Loops.** Each loop, last run, error rate. An error rate is a place to look, not a verdict: read the `reason=` lines before calling it broken.
5. **Stale or erroring.** Only what crossed a line: a weekly seat older than 7 days, a daily older than 2, an agent with errors this week.
6. **The one next move.** One sentence: the single thing that most closes the north-star gap. Not a list.

## What's specific to OUTCRY

The channel is the SCHOOL, not cold MDs: SHU is on no target list. Kenneth sends every email; `areas/network/outbox/` holds drafts, and a draft count is never progress on this north star. OUTCRY carried the largest share of fleet spend at launch (57%) against an unmeasured north star. If that still holds, lead with it.

This OS's own commands: `/recruit` · `/reconnect` · `/grill` · `/roles` · `/playground` · `/fed` · `/pitch`.
Go deeper with `/recruit` (extro plays), `/reconnect`, `/pitch` (score a message), `/roles` (hunter), `/grill`.

## Rules

1. **Read-only.** `/outcry` never edits a queue, a manifest, a directive or a routing record. It adds no authority; it reads what the chief of staff and the fleet already produce.
2. **An OS never writes kernel state.** Compass, memory and decisions stay untouched. Propose, don't append.
3. **Cost is imputed list price.** Report share of fleet spend, not dollars.
4. **No fabrication.** A number nobody logged is UNMEASURED. Say so plainly.
5. The cross-OS view lives in `/os`. Don't reach into another OS's fleet from here.
