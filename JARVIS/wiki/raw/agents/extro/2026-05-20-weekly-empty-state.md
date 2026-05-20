---
agent: extro
mode: weekly
date: 2026-05-20
network: mixed
people_count: 0
top_priority: seed the CRM — no contacts tracked yet
---

# Extro — weekly network review, 2026-05-20

[weekly mode]

## State of the CRM

`areas/network/contacts/` does not exist yet. `areas/network/state.md` is a stub. **You have zero contacts tracked in JARVIS today.**

This isn't a bug — Extro is brand new. But it means everything below is structural. There's nothing to actually review until you seed it.

## What a real weekly looks like, once seeded

Once you've added contact files for, say, 15–40 people across the four networks, this section will run like:

### This week's outbound — 3–5 names

Each entry: name + network + why now + one-tap draft ready to send.

> **Example (placeholder — not a real person):**
> 1. **[Name]** — S&T recruiting (BB campus team). **Why now:** they spoke on a panel at school last week; 24-hour follow-up window closes today. **Draft:** ready below.

### Overdue follow-ups

People past their `next_touch` date, sorted by how far overdue. Anyone >2x the network's cadence ceiling gets flagged for either a hard reset (apology + restart) or a drop.

### Gone quiet

People who replied once or twice, then stopped. Three options each: (a) re-engage with new value, (b) one final low-friction touch, (c) drop. You decide.

### Drop candidates

Contacts inactive >6 months with no clear future trade. Listed by name with one-line justification. You approve before they move to `dropped` status — Extro doesn't archive without permission.

## What to do this week instead

Since there's nothing to review, the weekly recommendation is to seed the CRM. Realistic first pass:

1. **Pull your top 10 LinkedIn connections by network**, 2–3 per network minimum:
   - 2–3 from **S&T/AM recruiting** (any MDs, alumni in S&T, campus recruiters you've already talked to)
   - 2–3 from **Auctus prospects + referrers** (warm intros, current clients, anyone who's expressed interest)
   - 2–3 from **Alt. Ego advisors + peers** (consumer AI founders, gamification peers, anyone who could be a future angel)
   - 2–3 from **college + IB/M&A** (close classmates, your Acquisition Network team, professors worth keeping current)
2. **For each, give Extro:**
   - Name + role + company
   - How you met
   - Last contact date (rough is fine)
   - One sentence on the future trade — what they could offer you, what you could offer them
3. **Extro proposes a contact file per person** at `areas/network/contacts/<firstname-lastname>.md` and waits for your approval before writing.

After this seed pass, the next weekly review (2026-05-27) has real data to work with.

## Cadence reminder

Per network, never exceed these touch frequencies:

| Network | Minimum gap between touches |
|---|---|
| S&T / asset-mgmt recruiting | 4–8 weeks. Faster reads as desperate. |
| Auctus prospects + referrers | 1–3 weeks during active pursuit, 4–8 weeks after a "not now." |
| Alt. Ego advisors + peers | 2–6 weeks — these are peer relationships, not pursuit. |
| College + IB/M&A | 1 week (closest) to quarterly (alumni). Mix freely. |

## What I'm not surfacing this week

- Specific draft text — no real contacts to draft for.
- Reach-out suggestions — no warmth signals to act on.
- Drop candidates — nobody in the system.

## Next pass

Seed the CRM with 8–12 contacts across the four networks (one chat session, ~20 minutes), then run `[weekly mode]` again on **2026-05-27**. By the third week the recommendations will start having real teeth.
