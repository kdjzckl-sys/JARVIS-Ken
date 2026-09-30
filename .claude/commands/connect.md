---
description: The path layer under networking — for every person in the CRM and the LinkedIn graph, the warmest honest path to them and the one move that fits. Class C, deterministic, no spend. Picks the door; never drafts or sends.
---

# /connect [status | week | who | why <slug> | learn | benchmark]

Constitution: `os/career/connect/README.md`. Owned by **career** OS. Runs offline with
no model call. Sits upstream of `/pitch`: `/connect` decides *whether and how* to reach
someone, `/pitch` gates the words once a message exists.

## Read first
1. `os/career/connect/README.md` — "The ladder" and "The honest limits".
2. The tape, in one line: LinkedIn threads Kenneth opened replied 89/213 (42%); cold
   email produced 0 calls from 66 delivered. Quote the self-selection caveat with it.

## Steps
1. **status** (default) — `py -3 connect.py status` in `os/career/connect`. Report the
   rung table and the warmest open door. Lead with rungs 0–2.
2. **week** — `py -3 connect.py week`. This is the operating view: the moves for this
   week, capped, warmest first. Present it as the plan; do not pad it.
3. **who** — `py -3 connect.py who --rung <r> --lane <l> --n N`.
4. **why <slug>** — every bridge for one person, with the evidence text it came from.
   Before anything from it goes in a message, verify it against the cited source.
5. **learn** — the data layer. Report the numbers with their n and bounds. If the ledger
   is empty, say so; the ladder order is a prior until it isn't.
6. **benchmark** — scores any template in `benchmarks/` through `/pitch`'s gate. Drop a
   new published template there (with its `source:`) to test a claim before adopting it.

## Handoffs
- A move of `report_back`, `ask_for_intro`, `linkedin_note`, `affinity_open`,
  `exchange_feature`, `fomc`, `hsf_pitch` → **extro** drafts it in Kenneth's voice, then
  `/pitch score` gates it. `hsf_invite` → **pirate** (institutional). `tempo` /
  `auctus_build` → Auctus lane, not this one.
- LinkedIn people not yet in the CRM (`li:` ids) enter it through extro, which owns
  `areas/network/contacts/`. Connect never writes a contact file.

## Rules
- **Nothing sends, nothing automates LinkedIn.** Every message is hand-sent (CLAUDE.md §6).
- Never state a bridge as fact in a draft without checking its source line first.
- Never promote a rung-5/6 person above a rung-0/2 person on wording quality.
- Do not quote a warm-path rate: the denominator was never recorded.
