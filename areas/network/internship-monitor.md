---
type: superseded
superseded_by: areas/career/state.md
superseded_on: 2026-08-01
owner: hunter
status: retired
---

# Internship + Role Monitor — SUPERSEDED

**This file is retired. The live board is `areas/career/state.md`, owned by `hunter`.**
Front door: `/roles`.

Do not add to this file. It is kept only for the record of why it failed and for the open
questions it never got answers to.

---

## What happened

Stood up 2026-07-13 as a section of extro's remit. **It ran once and never again.** By
2026-08-01 it was three weeks stale with four open questions unanswered — and in that
window a VC fellowship Kenneth is an 88-fit for (Pear Fellows) came within **8 days of
closing** with nothing watching it.

**Root cause was structural, not analytical.** The monitor lived inside extro's daily
networking pass, which already carries two mandatory halves (source people, draft touches)
and runs at a 300K/20-turn ceiling. The monitor was the third thing in a two-thing budget,
so it lost every scheduling race. A monitor that runs when the other job finishes is not a
monitor.

The obvious fix — a second scheduled task under `Agent = "extro"` — would have been
**silently broken**. The per-agent mutex at `bin/agents/_runner.ps1:235` *skips* a duplicate
trigger for an already-running agent rather than queuing it, logging `status=skipped`. extro
holds 10:00 daily plus 24-7 autoresearch re-fires, so most triggers would have been dropped
without an error anywhere. Hence `hunter`: a separate agent identity, its own 08:00 trigger,
its own tools grant, and a gate that **fails on staleness** so this cannot recur quietly.

## What it got wrong — corrected first-party 2026-08-01

| Prior claim | Reality |
|---|---|
| Jane Street **FOCUS** = "freshman/sophomore pipeline program", listed **Tier 1** | **First-year students only**, plus stated access-barrier criteria. Kenneth enters year two — permanently ineligible. Killed: `areas/career/roles/jane-street-focus.md` |
| Jane Street **AMP** = "only if you're class of 2030" | Correct, and now moot — class of 2029 confirmed. Ineligible |
| Jane Street **FTTP** = Tier 1, "Fall 2026 priority #1" | Literally "**First**-Year Trading & Technology Program" — likely the same gate. Unverified; hunter confirms and kills if so |
| "Confirm your class year (2029 vs 2030)" | **Closed: class of 2029.** Flagship SA = **Summer 2028**, opening ~early-mid 2027 |

Its Tier 1 — the section telling Kenneth where to actually apply — was built largely on
programs whose window he had already passed. That is the cost of a monitor going three
weeks without a run.

## What it got right, and which carried forward

- **The core reality-check was correct and remains the board's governing clock:** the BB
  Summer-2027 SA cycle is class of 2028, not his, and nothing was lost by missing it.
- The Tier-3 flagship SA list (Citi, Barclays, BofA, BNP, D.E. Shaw, GS, JPM) is the right
  **watch** set for Summer 2028. Hunter re-sources those first-party on their real 2027
  clock rather than inheriting stale links.
- **D. E. Shaw** and **Houlihan Lokey** carried forward as tracked roles with verified
  eligibility: `areas/career/roles/de-shaw-strategy-bd.md`,
  `areas/career/roles/houlihan-lokey-corp-dev.md`.

## Open questions it never got answered — still open

1. **The CV.** `Kenneth Lionel CV FINAL.pdf` is an un-hydrated iCloud stub; every read
   timed out. Still unresolved, and it still degrades every application packet on the board.
   **Download it locally.**
2. **"Loki"** — a corp-dev role Kenneth named, never identified. Best guess was Houlihan
   Lokey, with the objection that HL is an advisory bank rather than a company with an
   internal corp-dev function. **A live HL posting titled "Corporate Development Intern"
   now answers that objection.** One word from Kenneth closes it.
3. **"Haiku"** — best phonetic guess HYCU, Inc. Unconfirmed.
4. **"Unlocked — Market Intelligence Analyst"** — never surfaced at all. Needs a link.

All four are carried in `areas/career/state.md` under Open threads.

## The one thing that changed structurally

The old monitor's §(d) parked person-targeting pending a "LinkedIn MCP link" that was never
going to arrive — LinkedIn automation is a standing hard block (`CLAUDE.md` §6). That was
the wrong dependency. The right one already existed: **extro's CRM.** Hunter now
cross-references `areas/network/contacts/` on every packet, and a posting at a firm already
in the CRM routes to extro as a referral ask. That join is the highest-value output in the
career system and nothing was doing it.
