# The OS layer — constitution

JARVIS is the kernel. Under it run five operating systems, each owning its own
agents, state, loops and metric. This file says what an OS is, what the kernel
keeps, and the two rules that stop the boundary from rotting.

Front door: `/os`. Registry: `os/registry.py`. Manifests: `os/<id>/os.json`.

---

## Why this exists

By 2026-09-16 the fleet was 34 agents, 15 loops, 23 areas, 25 bin subsystems, 99
commands and 30 live scheduled tasks — with no statement anywhere of **who owns
what**. Nothing was broken. But a question as ordinary as "what does Auctus
actually consist of" had no answer except reading the whole tree, and an agent
could be added, a loop could stop firing, or an area could go cold without any
structure noticing.

The fix is not a folder move. It is a declaration, checked.

---

## What an OS is

An OS is a domain that can answer all five of these. If it cannot answer them, it
is a lane inside another OS, not an OS.

1. **A mission** — one sentence, no hedging.
2. **A north star** — one metric it is trying to move, that belongs to it and not
   to a neighbour.
3. **A chief of staff** — the agent that synthesizes and steers it. May be
   vacant, and a vacancy is reported, not hidden. It may also be **acting** —
   covered by an agent whose day job is elsewhere. Acting is not filled, and it
   gets its own block in `registry.py` output rather than disappearing into the
   filled column, because a finding that closes itself the moment someone puts a
   name in a field is not a finding. `chief_of_staff_acting: true` is what marks
   it. Career and Self are both acting under `chairman` as of 2026-09-17
   (`decisions/2026-09-17-chairman-acting-cos-career-self.md`).
4. **Its own state** — areas, stores, ledgers that are its to write.
5. **Its own loops** — work that runs whether or not Kenneth is looking.

### The five

| OS | Mission | North star | CoS |
|---|---|---|---|
| **auctus** | Turn AI-ops work into cashflow | qualified calls / week | rolls |
| **altego** | Build the identity-intelligence platform to beta | Instagram reach | maybach |
| **career** | Convert the work into an S&T seat | live recruiting conversations | chairman *(acting)* |
| **forge** | Ship and gate everything the others run on | verified increments · zero P0/P1 escapes | ultron |
| **self** | Keep the operator able to run all four | non-negotiables held / week | chairman *(acting)* |

---

## Owner vs operator — the distinction that makes this work

The obvious model breaks immediately: `rev-engine` is a loop **operated by
stark** that exists to move **Auctus revenue**. Filed under Forge because stark
runs it, Auctus's own manifest would not list the loop that drives its number.
Filed under Auctus with no mention of stark, Forge would look like it has no
work.

So every loop and system carries two fields:

- **`os`** — whose north star it moves. This is ownership.
- **`operator`** — which agent runs it. This is staffing.

Forge's agents appear as operators throughout the other four. That is not Forge
losing its work; it is Forge doing its job.

### Forge's own north star

Forge was the contested boundary — it builds *for* the other four, so the fear
was that its metric would always be someone else's. It is not, for two reasons:

1. **It owns the gate.** P0/P1 findings that reach production past `/predeploy`
   are Forge's number and nobody else's.
2. **It owns the products that have no OS yet.** PropSignal and Wall Street OS
   are real surfaces with real loops and no home. They incubate in Forge until
   one earns an OS of its own — which is the normal way a sixth OS gets born.

---

## The kernel

The kernel is what JARVIS keeps and never delegates:

```
compass.md      the bet, the non-negotiables      /compass only
memory.md       long-term continuity
decisions/      append-only, supersede never edit
board/          the Decision Board
routing/        the Routing Council + the class gate
goals/          the goal layer
journal/        daily, weekly, contracts
wiki/           the second brain
inbox.md        the unrouted queue
```

Kernel agents are the ones that serve every OS and belong to none: `chairman`
(the executive layer above the chiefs), `nissan` (writing), `clipper` (wiki
ingest), `inbox-processor`, `hermes-mail` (email triage), plus the generic
`claude` / `general-purpose` seats.

**An OS never writes kernel state.** It reads the compass; it does not edit it.
It proposes a decision; it does not append one. This is rule 2 and rule 5 of
`CLAUDE.md` §3, restated at the OS boundary.

---

## The two rules

### 1. Exactly one owner

Every agent, loop, area, goal and bin subsystem is owned by **exactly one** OS or
by the kernel. Zero owners is an orphan; two is a conflict. `registry.py check`
fails on both, and `--strict` exits non-zero.

This is the whole enforcement. A manifest nobody checks is a diagram.

### 2. New work lands in its OS

Adopted 2026-09-16, hybrid migration. Nothing existing moved — 30 live scheduled
tasks and 17 ratified routing workloads point at current paths, and a missed path
does not error, it returns empty. That failure mode is recorded four times over
in this repo's own memory files.

So: **existing paths stay; anything built from today lands physically inside its
OS folder**, and the manifest points at it. The tree converges on the clean
structure without a big-bang migration. Each manifest declares where its new work
goes in `new_work_lands_in`.

When an OS's scattered paths are eventually consolidated, it happens **one OS at
a time**, and the checklist is: update `routing/policy.json` (ratified — needs
Kenneth), re-run `install-cron` for that OS's scheduled tasks, grep for
repo-relative paths in `bin/**` and `jarvis-ui/**`, then run `registry.py check
--strict`.

---

## Using it

Two tools, answering the two halves of the only question that matters about a
fleet.

```bash
# registry.py -- who is SUPPOSED to be doing what (reads the manifests)
python os/registry.py                 # all five: counts, vacancies, coverage
python os/registry.py show auctus     # one OS in full
python os/registry.py check           # orphans, conflicts, ghosts, routing drift
python os/registry.py check --strict  # exit 1 on any of them
python os/registry.py who bmw         # which OS owns this thing?

# health.py -- who ACTUALLY did it, what it cost, what broke (reads the log)
python os/health.py                   # last 7 days, all five
python os/health.py --days 30
python os/health.py --os auctus       # one OS, with its agent roster

# test_health.py -- pins the usage-log format and the attribution chain
python os/test_health.py

# afferent.py -- did anything COME BACK? (reads the outcome stores)
python os/afferent.py                 # all five: wrapper / instrumented / learning
python os/afferent.py --os auctus     # one OS's stores, with label provenance
python os/afferent.py --strict        # exit 1 if any OS has no external signal
```

`afferent.py` is the third question. Registry says who should be doing what;
health says who did it and what it cost; afferent says whether reality ever
answered. An OS can be fully declared, fully staffed, busy every day, and still
learn nothing -- because every label it resolves was written by another agent in
this repo. First pass on 2026-09-17: 1,586 decision rows in 30 days, 329 labeled,
**64 labeled against anything outside this repo**, all 64 from one store that was
mined out of old prose rather than collected. Constitution: `os/AFFERENT.md`.

`runtime/agent-usage.log` has **seven writers across two languages** and no shared
schema. A parser reading seven independent writers is the join most likely to
break silently here: change a key in one of them and `health.py` keeps running,
keeps printing, and quietly stops seeing that writer's runs — the OS looks
*cheaper and quieter* than it is, which is the worst direction for a monitoring
layer to fail in. `test_health.py` pins the format verbatim from real log lines,
and asserts against the live log that nothing which spent budget is attributed to
nobody. It runs at a **30-day** window on purpose: the 7-day view missed six real
lanes.

Class C throughout — no model, no key, no cost.

### What health.py is built to catch

- **SILENT** — declared, but nothing in the window. Quiet is a state, not an
  absence of state. This repo found an EOL'd model id because "an agent seemed
  quiet", and read a `0` from hunter as an empty market when it was an
  unreachable block.
- **NEVER RUN** — declared, wired, dispatched zero times ever. A different
  finding with a different fix: silent means something broke, never-run means it
  was never turned on.
- **UNMAPPED** — a name that spent real budget and no manifest declares. The
  first run of this found `wow` — a cron-installed lane at ~41 dispatches a week
  that no part of the fleet acknowledged.

Agents marked `interactive: true` (nissan, belfort, stark, maverick) are invoked
in-session or from a dashboard, neither of which writes to the usage log, so they
are exempt from the never-run check. A permanent false positive is how a check
stops being read.

### Read the cost column with its label on

`cost_usd` is **imputed API list price, not a bill** — autonomous work runs
through `claude -p` on the subscription. Use it for SHARE ("career is 58% of the
burn"), never as an absolute. It will not reconcile with the usage ledger and
should not be made to. The ceiling that actually binds is the $30/day lane pool
(`docs/jarvis-usage-control.md`).

---

## What this layer is not

It is not a task manager, not a second routing table, and not a place to put
state. It says who owns what. The state stays in `areas/`, the routes stay in
`routing/policy.json`, and the decisions stay in `decisions/`.

If an OS manifest and `routing/policy.json` ever disagree about a loop, the
routing policy wins — it is the ratified one. `registry.py check` reports the
disagreement rather than silently picking a side.
