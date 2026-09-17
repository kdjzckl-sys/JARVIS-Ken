---
agent: extro
mode: campaign
date: 2026-09-17
network: s-and-t
people_count: 202
supersedes: 2026-09-17-santander-the-crm-was-not-the-network.md
top_priority: Anthony Rizzo — a J.P. Morgan derivatives trader said yes to a call, Kenneth cancelled it and never sent the replacement times
---

# The CRM is not the network

**[CRM mode + draft mode. Third pass of 2026-09-17. Extends, and generalises, the Santander brief
written earlier today.]**

---

## The finding

The Santander pass found four connections the CRM could not see. **Running the same method across
the whole graph found 198.**

| | |
|---|---|
| LinkedIn connections | **1,124** |
| CRM contact files | **251** |
| Connections at a named bank, fund or market-maker | **202** |
| …of those, in the CRM **when this session started** | **1** |
| …**of those, MISSING** | **201** |
| …in the CRM after this pass | 7 |

**The CRM had coverage of one — Aidan Kelly at Goldman Sachs — out of 202.**

And the gap is not a long tail of dormant accepts. **Twelve of the missing have replied to him.
Four of those sit on a trading desk.**

> ### ⚠ The first version of this brief said "4 already in the CRM." That was this tool's own bug, and it is worth recording rather than quietly fixing.
>
> Credentials ride in the LinkedIn **name** field, not the title: *"Albert Savastano, CFA, CPA"*,
> *"Jake Melillo, MBA"*, *"Paul Brignola Jr"*. The first slug function turned those into
> `albert-savastano-cfa-cpa`, which matches no contact file — and separately produced false
> positives that inflated the "already covered" count to four.
>
> **A name-matching tool that silently mismatches is the same class of failure as a CRM that
> silently reports zero.** It is fixed (`SUFFIX` in `linkedin_graph.py`) and the number above is
> re-derived. **Re-run `stats` rather than trusting this table.**

---

## Kenneth's outreach has a measured reply rate, and nobody knew

`os/career/outreach/README.md` opens: *"**This lane has sent zero emails.** … Nothing here predicts
a reply. Not one weight was fitted against an outcome,"* and records three pre-instrumentation first
touches that *"cannot be backfilled."*

**They can be backfilled. The export carries every message, with a timestamp and a direction.**

`python bin/network/linkedin_graph.py replies`:

| recipient class | sent | replied | rate |
|---|---|---|---|
| **bank — markets/trading seat** | 10 | **4** | **40%** |
| bank — senior, off-desk | 10 | 1 | 10% |
| bank — other | 21 | 6 | 29% |
| other (students, faculty, peers) | 163 | 73 | 45% |
| not a connection | 9 | 5 | 56% |
| **TOTAL** | **213** | **89** | **42%** |

**Read the caveats before quoting any of it.** A reply is not an outcome. The population is
self-selected — Kenneth chose every recipient. The bands are tiny. **Direction usable, level not**,
the same rule `levels.json` already applies to its n=6,337 dataset. **And it is LinkedIn, not email
— the email ledger really is empty and this does not backfill it.**

**But one thing in that table is worth saying out loud: the desk seats answered at 40% and the
senior off-desk seats answered at 10%.** n=10 each, so it is a direction and nothing more. It is
still the opposite of the folklore the lane was planning against.

---

## The five threads that were already open

### 1. Anthony Rizzo — J.P. Morgan, Cross Asset Derivatives Trader · `areas/network/contacts/anthony-rizzo.md`

**He replied to a cold message in ELEVEN MINUTES**, offered a call unprompted — *"give me a ring on
Friday should be a slower day"* — and confirmed 11am. **Kenneth cancelled two days out, wrote
*"I'll send timeslots of when I'm available,"* and never sent them.**

**That is not a dead lead. It is a yes that was never collected.**

⚠ And the number Kenneth gave him — *"this is my number 917703115"* — **is nine digits.** He may
have tried it. **Do not read the silence as disinterest until that is ruled out.**

### 2. Albert Savastano — Lazard Asset Management, Director, Financials Research · `albert-savastano.md`

**Replied to a generic cold template in FOUR MINUTES, gave his personal mobile unprompted, and had
Kenneth up to his office at 30 Rockefeller Center inside 48 hours. The meeting happened on
2026-03-19.**

**This is the only contact in the entire CRM Kenneth has met in person.** It has been dormant for
six months.

Kenneth's thank-you contained a promise: *"I will adjust based on your experiences and advice for
IB."* **There is no record of what he adjusted and Savastano has never been told.** A follow-up that
reports back on advice is the rarest thing a senior person gets from a student — **and it is the one
draft on this page JARVIS will not finish**, because it needs a fact only Kenneth holds. It ships as
a template with two named slots and a refusal to invent them.

### 3–5. Chris Bracco, Ryan McNeilly, David Bradley — Santander US Capital Markets

Covered in the superseded brief and unchanged: an MD who took his call, a coverage banker with a
lapsed thread, an MD who never replied. All three at 437 Madison Avenue.

---

## Every draft now passes a deterministic gate, and the first versions did not

`/pitch` (`os/career/outreach/`) scores a message against the mass corpus and against **what the
seat can actually do**. Six drafts were rewritten against its fix list:

| contact | seat | MASS ↓ | SIGNAL ↑ | ask | verdict |
|---|---|---|---|---|---|
| David Bradley | md | **5** | **84** | 1 min | SEND |
| Christine Milano | career_services | 7 | **84** | 1 min | SEND |
| Matthew McNeilly | md | 10 | **84** | 1 min | SEND |
| Anthony Rizzo | vp | 8 | 74 | 1 min | SEND |
| Ryan McNeilly | analyst | 7 | 74 | 1 min | SEND |
| Chris Bracco | md | 10 | 74 | 1 min | SEND |
| *Bracco, first version* | *md* | *33* | ***16*** | *15 min* | ***REWRITE*** |

*(gate: MASS ≤ 40, SIGNAL ≥ 60)*

**Every first draft asked for "fifteen minutes." Every one of them failed.** Three findings from the
fix lists, none of which was a matter of taste:

1. **`levels.json` forbids `call` at the `md` seat outright** — *"a personal time request to an MD is
   the wrong channel for a sophomore; campus recruiting owns the process, and the ask teaches them
   only that you did not know that."*
2. **"fifteen minutes" is flagged by SEVEN publishers** — *"THE most standardized sentence in the
   entire corpus."* The lexicon's own fix: *"the call is what they offer you, not what you request."*
3. **A hedge is not an ask.** The McNeilly rewrite tried *"over a call if you have one, in a line if
   you don't"* and scored **SIGNAL 30 — no ask detected**. Making the question itself the ask fixed
   it and scored 74.

**And the gate confirms what the tape already showed.** On 2026-02-28 Kenneth sent a near-identical
availability line to seven people in a 23-minute window. The two personalised ones got replies.
**Rizzo, Losavio, Rossi and McNeilly — the four finance contacts, three of whom had already engaged
him individually — all went silent.**

---

## The send order

| # | Send | Date | State |
|---|---|---|---|
| 1 | **Chris Bracco** — LinkedIn | **2026-09-18 (Fri)** | Spoke Jan 2026; has since moved firms |
| 2 | **Christine Milano** — email, `christine.milano@shu.edu` | **2026-09-21 (Mon)** | 17 days overdue; blocker now cleared |
| 3 | **Ryan McNeilly** — LinkedIn | **2026-09-22 (Tue)** | Third consecutive Kenneth send |
| 4 | **Anthony Rizzo** — LinkedIn | **2026-09-23 (Wed)** | The no-show. Opens with the apology |
| 5 | **Albert Savastano** — LinkedIn | **2026-09-24 (Thu)** | ⚠ **TEMPLATE. Two slots only Kenneth can fill** |
| 6 | David Bradley — LinkedIn | 2026-09-29, **only if #1 or #3 replied** | No reply to build on |
| 7 | Matthew McNeilly — LinkedIn | 2026-09-29, **blocked** | See the open question below |

**One firm, one week, one message.** Bracco and Ryan McNeilly are four days apart and that is the
floor.

---

## New tooling, both Class C — no model, no keys

- **`bin/network/linkedin_graph.py`** — `gap` · `stats` · `firm` · `thread` · `replies`. Reads
  Kenneth's own export and the CRM, **no network at all**. Ranks the gap by *reply → markets seat →
  seniority*, because an answered message is the only evidence in the dataset that cannot be
  manufactured by picking a better title. Writes `areas/network/graph-gap.csv`.
  ⚠ It handles the export being an **extracted folder** rather than a zip, which is what it is on
  this box — a zip-only reader dies with `PermissionError`, and **that reads exactly like "no data."**
- **`bin/career/workday.py` + `workday.json`** — the poll the Santander role file called *"the entire
  monitoring solution for this role"* and which **nothing was running.** Three watches, global
  req-id dedupe across overlapping terms, silent seeding on first run, new reqs appended to
  `inbox.md`. `boards.py` could never have caught this: **the banks are not on Greenhouse or Ashby.**

---

## What the Workday poll found on its first day

`searchText:"2027"` went **0 → 1** between the morning pass and the afternoon:
**`2027 Investment Banking Summer Associate Program – New York`, Req1613138, posted 2026-09-17.**
`"Sophomore"` still returns 0. **The cycle containing Kenneth's programme has opened.**

And reading the body produced a finding the page-level sweep could never reach:

> **Santander publishes a CORE-SCHOOL LIST — inside the requisition, not on the careers site.**
> *"Application Deadline Dates — **Non-Core School: Friday, November 13th**. **Core School (Chicago
> Booth, Cornell Johnson, NYU Stern, UVA Darden, UPenn Wharton):** Review your school's website."*
>
> The role file says *"No published target-school list."* **True of every careers page, false of the
> req body.** And the structure is better news than a closed list: **non-core is not excluded, it is
> LATER.** Seton Hall would be Non-Core.
>
> **This is the MBA programme's rule and must not be read across to the sophomore req as fact.** It
> is a strong prior about *where* the sophomore rule will be published — in the body — and nothing
> more.

---

## Three questions only Kenneth can answer

1. **Are Matthew McNeilly (HSBC DCM MD) and Ryan Nuno McNeilly (Santander CIB sub-IG) related?**
   Same surname, both Seton Hall, both in credit, both connected to him. **Asserted nowhere.**
   If yes, it reorders the Santander board. Five seconds from memory.
2. **Which phone number is live?** He gave Bracco `917-703-1115`, Ryan McNeilly `917-704-4995`, and
   Rizzo `917703115` — **nine digits.** Three variants, one of them provably malformed.
3. **What did he actually change after the Savastano meeting?** The single highest-value unsent
   message on the board depends on it, and **it cannot be invented — Savastano was in the room.**

---

## What did NOT change

- **No constructed email addresses.** Every draft here runs on LinkedIn or on an address retrieved
  first-party. ⚠ Separately noted: `areas/network/outbox/st-emails.json` still holds **8 messages to
  pattern-built `first.last@jpmorgan.com` addresses** — while Kenneth holds live reply threads with
  **two JPMorgan traders**. That queue needs a second look; it is not this brief's to edit.
- **Refusals stand.** "Mahika Sethi" is still refused. Jorge Suarez is still not a path.
- **No class years, no degrees, no unverified seats asserted in any message.** Rizzo, Savastano and
  Matthew McNeilly are **absent from FINRA**, which is normal for their seat types and is recorded
  as *LinkedIn-stated, not independently verified* in all three files.
- **A connection is still not a relationship.** 160 of the 198 have never been messaged. **They rank
  last on purpose.**

## Standing reminder

**Nothing has been sent. Extro sends nothing.** Seven drafts, six gate-cleared, one deliberately
unfinished. Every one is for manual send by Kenneth from his own account.

**The constraint on this lane was never draft supply. It was that the CRM reported a zero and
nobody checked whether the zero was about the network or about the index.**
