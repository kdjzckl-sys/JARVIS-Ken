# Proposal: gate the career goals on send-ready supply (the pull system)

**From:** OUTCRY, 2026-10-22. Follows `2026-10-22-goals-nonstop.md`. Kenneth: "ok figure out a solution to this."
**Whose call:** the `goals/` gate lines are kernel-owned (Kenneth or JARVIS edits them). The hourly watcher is ANVIL's. Everything below the line marked BUILT is already in OUTCRY's walls and running.

## The diagnosis

The fleet doesn't stall on agent time. It stalls on Kenneth's click. Both career goal files say so in their own words:
- network-outreach: "~80+ already-verified, already-drafted messages sitting in the queue". The gate reads `draftsToday 0/2 FAIL` every day, and extro deliberately refuses to pad.
- career-pipeline: finished packets expired unsubmitted (Churchill was "the eighth unactioned expiry").

So "nonstop" agents would only grow a pile that rots: titles go stale, asks name dates that have passed. 43 of 84 verified S&T drafts on disk today had exactly that rot (no call ask, or a Tuesday/Thursday/hard-coded date).

## The fix: produce to the buffer, not to a quota

Agents should work exactly when the ready-to-send buffer runs low, and Kenneth's sending is what drains it. The goal is short when there aren't two send days of fresh, rule-clean, verified drafts behind today. It's green when there are.

### BUILT (OUTCRY walls, 2026-10-22)
- `bin/career/send_day.py` merges every outbox source. It drops anything already sent, bounced, moved on or cut, and lints each ask against Kenneth's standing rules (call ask, Mon/Wed/Fri, no hard-coded dates). It ranks due follow-ups, then small-firm, then junior and mid seats, then the md gate. It writes `areas/network/outbox/send-day/SEND.html` (20 cards, one click each into SHU Outlook) plus `supply.json` and `rewrite-queue.json`.
- `send_day.py --gate --floor 40` exits 0 when at least 40 sendable first touches are ready and every due follow-up has a draft, and exits 1 otherwise. Today: **41 ready, GREEN** (after `bin/career/fix_asks.py` repaired 43 stale asks).
- `os/career/outreach/sendpage.py` is the durable click-to-send page builder (it replaces a scratchpad-only script).

### PROPOSED (kernel: edit `goals/network-outreach.md`)
`gate: cmd \`py -3 bin/career/send_day.py --gate --floor 40\` exits 0`. This replaces `-MinDraftsToday 2`, which can't go green without padding. Extro's job becomes: keep 40 fresh, verified, rule-clean drafts ready, source the next ones, and draft every due follow-up. When Kenneth sends 20, the gate goes short and extro refills 20. When he doesn't send, the gate stays green and extro spends $0.

### PROPOSED (ANVIL: the hourly watcher in `2026-10-22-goals-nonstop.md`, option C)
Use the gate above as the network-outreach trigger. That gives nonstop in effect: work fires within the hour of the buffer draining, never otherwise. career-pipeline gets the same shape later (gate on "every open S&T packet closing within 14 days is finished"), but that is hunter's gate file and a separate edit.

## Numbers to watch
- `supply.json` `ready_first_touches` (floor 40) and `md_gate_held` (21 today). One md-gate ratification from Kenneth adds 21 to the supply.
- North star: replies and calls per week on the outcome ledger. Target 3 calls a week, which needs about 20 sends on each of Mon/Wed/Fri at about 8-10% reply.
- **Kill condition:** if 2 weeks of send days at 20 or more produce 0 replies, the bottleneck is copy or targeting, not supply; stop refilling and re-diagnose. **Kill check:** 2026-11-06.
