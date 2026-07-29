---
area: network
owner: extro
last_pass: 2026-07-28
next_pass: 2026-08-04
crm_status: live
contacts_total: 10
---

# Network

## Current state

**The CRM is live as of 2026-07-28.** Six consecutive passes (06-22 → 07-13)
reported "CRM empty" and shipped slot-based templates with no real names. That
loop is closed. Extro now sources its own contacts from public surfaces instead
of waiting on a LinkedIn CSV export that was never going to happen.

**10 contacts, all through the five-field verification gate** (full name ·
current firm · current seat · specific why-them · retrieved public source URL).
**6 first-touch drafts written; 12 draft messages total including follow-ups.**
Zero sent — Kenneth sends every message by hand.

### Counts by network

| Network | Contacts | Drafted | Staged (no draft yet) |
|---|---|---|---|
| `s-and-t` (recruiting / asset mgmt) | 4 | 2 | 2 |
| `auctus` (prospects + referrers) | 2 | 1 | 1 (blocked) |
| `alt-ego` (advisors + peers) | 1 | 1 | 0 |
| `college` (+ IB/M&A) | 3 | 2 | 1 |
| **Total** | **10** | **6** | **4** |

Recruiting-weighted as directed: 4 of 10 sit in `s-and-t`, and two more
(Droussiotis, Amatelli) are credit/markets-experienced people filed under
`college` because the *relationship* is a campus one. Effective markets-relevant
coverage is 6 of 10.

### Send queue — next 10 days

| Date | Person | Network | Channel | Status |
|---|---|---|---|---|
| **Wed 2026-07-29** | Chris Droussiotis | college | SHU email (pull address from directory — do not guess) | ready |
| **Wed 2026-07-29** | Emily L. Wood | auctus | LinkedIn note, 271 ch | ready |
| **Thu 2026-07-30** | Vina Reddy | s-and-t | LinkedIn note, 291 ch | ready |
| **Fri 2026-07-31** | Fai Nur | alt-ego | LinkedIn note / X DM, 298 ch | ready |
| **Mon 2026-08-03** | Aubrey Amatelli | college | LinkedIn note, 276 ch | ready |
| **Mon 2026-08-17** | Michael Gormally | s-and-t | LinkedIn note, 292 ch | ready, held to Aug |

Five sends across five business days, then a two-week gap before Gormally. That
spacing is deliberate — see "Sequencing discipline" below.

### Staged — drafts written in a later pass, on purpose

| Date | Person | Network | Why staged |
|---|---|---|---|
| 2026-09-14 | Alison Kruse | s-and-t | 2nd of 4 SHU Alumni Board members; spaced behind Reddy |
| 2026-09-21 | Juan Sebastian Agudelo | s-and-t | 3rd board member; PGIM bridge is the angle |
| 2026-10-05 | Andrew Mancini | college | 4th board member; furthest lane from the S&T goal |
| gated | Joseph Brecher | auctus | **Blocked behind emily-wood.md** — one door per house |

## Open threads

1. **Nothing has been sent yet.** Every contact is `status: cold`, `first_touch`
   empty. The entire pass converts to zero value if the 2026-07-29 sends don't
   go out by hand. This is the only real open loop.
2. **Droussiotis email address** — his SHU profile lists Jubilee Hall and
   908-930-4725 but no address. Pull it from the campus directory. **Do not
   guess a pattern.**
3. **`pirate` collision — needs a decision.** Four contacts are flagged
   `pirate_overlap: true` (Reddy, Amatelli, Kruse, Agudelo). All are Seton Hall
   alumni who are also prime Hall Street Fund speaker targets. Agudelo is the
   sharp one: he is **Vice President of the SHU Alumni Board**, and pirate's
   institutional speaker ask may genuinely be the better *opening* move, with
   the 1:1 relationship built off the back of it. Kenneth decides which ask
   leads. Do not run both inside a 4-week window on any of the four.
4. **`bmw` collision at Trivium.** Trivium Real Estate Advisors is both an extro
   relationship (Wood, Brecher) and a plausible bmw account. Extro owns the two
   named humans. Nobody else in the fleet contacts anyone at Trivium without
   checking here first.
5. **Feed the internship monitor.** The **PGIM Fixed Income Investment Analyst
   Program (Portfolio Analysis Group, Newark)** surfaced during Gormally's
   sourcing and is not in `internship-monitor.md`. It is NJ-local, buy-side,
   fixed-income, and it is the documented route Gormally himself took onto the
   desk. Add to Tier 1.
6. **Monitor open asks still unanswered** from 2026-07-13: class year confirmed
   as 2029 (per memory), CV still an un-hydrated iCloud stub, "Unlocked /
   Haiku / Loki" companies still unconfirmed.

## Sequencing discipline — why this pass sends 5, not 10

Ten cold messages in one week from a college freshman is not a network, it is a
campaign, and it reads that way from the receiving end. Four of these people sit
on the same alumni board and talk to each other.

The rules applied:

- **One door per house.** Wood *or* Brecher at Trivium, never both.
- **Alumni board spread across ten weeks**, not one — and each later touch gets
  rewritten to reference whatever came back from the earlier ones, which turns
  cold touches into warm ones.
- **Gormally held to 2026-08-17.** Late July is the deadest reply window on a
  credit desk and a cold note to a sitting PM is a one-shot asset.
- **`s-and-t` cadence ceiling: 4–8 weeks, one follow-up maximum, then park.**
  Burning an MD or a PM is unrecoverable, and these relationships need to be
  warm by early 2027 — which is a reason for patience, not speed.

## Recent context

- **2026-07-28** — First real sourcing pass. 10 contacts written, 12 drafts. Six
  prior passes returned templates; this one returned people. Brief:
  `JARVIS/wiki/raw/agents/extro/2026-07-28-daily-networking-pass.md`
- **2026-07-13** — Internship + role monitor stood up (`internship-monitor.md`).
  Key finding: the BB Summer-2027 SA cycle is class-of-2028 and already closed.
  Kenneth's flagship is **Summer 2028**, opening ~early 2027 — which is the
  clock every `s-and-t` contact in this CRM is being warmed against.
- **2026-06-22 → 2026-07-13** — Six passes, zero contacts. Root cause was the
  ask, not the CRM: every pass prescribed a LinkedIn CSV export as homework and
  the homework never ran. Fixed by making extro source its own names.

## Rules that govern this area

- **No automation, ever.** No scripts, no headless sessions, no scraping, no
  scheduled sends. Extro produces draft text; Kenneth copy-pastes. Account loss
  ends all network access.
- **The five-field gate is absolute.** A stale title is a fabrication. Never
  guess an email. Never invent a mutual connection.
- **Contacts are private.** Nothing in `areas/network/contacts/` gets surfaced
  by name in a shared brief or a wiki page without Kenneth's explicit ask.
- **24-hour rule.** After any real conversation, the follow-up goes out inside a
  day referencing one specific thing that was said.
