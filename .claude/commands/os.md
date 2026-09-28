---
description: The OS layer — five operating systems under the JARVIS kernel. Who owns what, which boundaries are vacant, and whether the declaration still matches the tree.
---

# /os — the operating-system layer

Argument: `$ARGUMENTS`

JARVIS is the kernel. Under it: **auctus · altego · career · forge · self**.
Constitution: `os/README.md`. Manifests: `os/<id>/os.json`.

Each OS has a codename, declared in its manifest's `identity` block (codename,
tagline, why, accent): **TORQUE** (auctus) · **PRISM** (altego) · **OUTCRY**
(career) · **ANVIL** (forge) · **BALLAST** (self). The id stays canonical
everywhere a path, a routing record or the registry needs it. The codename is
for people. Accept either as the argument. Each codename is also its own
read-only front door: `/torque` · `/prism` · `/outcry` · `/anvil` · `/ballast`.

**Consoles:** `/os` in the cockpit (:3001) lists all five; `/os/<id>` (or
`/os/<codename>`, which redirects) is one OS: north star, live roster from
`health.py`, loops, copyable commands, dashboards, hard rules. JSON at
`/api/os[?id=<id|codename>]`. Same Class C sources as below, rendered.

## Route on the argument

| Argument | What to do |
|---|---|
| *(empty)* | `python os/registry.py` — all five, health, vacancies, coverage |
| `<os-id>` or codename | `python os/registry.py show <id>` — one OS in full (map a codename to its id first) |
| `ui` / `ui <os>` | Point to `http://127.0.0.1:3001/os` or `/os/<id>` — the console |
| `check` | `python os/registry.py check` — orphans, conflicts, ghosts, routing drift |
| `who <thing>` | `python os/registry.py who <thing>` — which OS owns an agent / loop / area / goal |
| `kernel` | `python os/registry.py show kernel` — what JARVIS keeps and never delegates |
| `health` | `python os/health.py` — what actually ran, what it cost, what broke |
| `health <os-id>` | `python os/health.py --os <id>` — one OS's agent roster, live |
| `afferent` | `python os/afferent.py` — did anything come back? wrapper / instrumented / learning per OS |
| `afferent <os-id>` | `python os/afferent.py --os <id>` — one OS's outcome stores, with label provenance |

All Class C — no model, no key, no cost. Safe to run on every question.

**The three answer different questions and you usually want all three.** The
registry reads the manifests — who is *supposed* to be doing what. Health reads
`runtime/agent-usage.log` — who actually did it, and what it cost. Afferent reads
the outcome stores — whether anything came back. A clean registry with a silent
agent is a fleet that looks right on paper and isn't running. A busy fleet with
no afferent signal is a fleet talking to itself: it spends, it produces, and it
cannot get better with use, because nothing about the world reaches it.

**Afferent counts provenance, not fill rate.** The healthiest-looking store in
the repo is 99.9% "measured" and 100% of those labels come from a sibling agent's
gate — one model grading another. A proxy label is never summed with an external
one, and a single-class resolved set scores INSTRUMENTED, not LEARNING, however
large it is. Constitution: `os/AFFERENT.md`.

## How to read the output

**A VACANT chief of staff is a finding, not a formatting artifact.** Say it
plainly when it comes up — don't let the dash scroll past.

**An ACTING chief of staff (`*`) is still that finding.** Auctus has rolls and
Alt. Ego has maybach. Career and Self have `chairman` covering both inside his
existing daily run — reading and surfacing, no second rollup, no queue edits, no
new authority (`decisions/2026-09-17-chairman-acting-cos-career-self.md`). Cover
is not a hire. It prints in its own **CoS ACTING (*) — covered, not filled**
block precisely so it does not quietly retire an open question, and it stays open
until the seat is filled or the metric is measured. Kill check 2026-11-17.

**"NO AUTONOMOUS WORK" means that OS runs only when Kenneth runs it.** Today that
is `self` — the one holding the non-negotiables the compass says he refuses to
trade. Every other OS has automation. Acting cover does not change this: chairman
reads the non-negotiables out of the daily notes, which surfaces a slip; it does
not run anything. A reader is not a loop.

**These checks run on a cadence now, not only when you type `/os`.** `/weekly`
runs `registry.py check --strict` and `health.py --days 30`; chairman reads fleet
health every morning at 05:00. Both Class C. Before that, the only call site was
this command — a diagnostic you had to remember to run.

**An orphan is not automatically a bug.** It may genuinely belong to the kernel.
But it should be *said*, not left blank — that is the whole point of the check.

**A passing `check` proves the declarations are well-formed, not correct.**
Spot-check declared containers whose children belong to different OSes, and
report "the owner has no mechanism to act on this" as a separate finding.

**Define "filled in" before measuring a store.** State the emptiness predicate
first, and measure at the authorship boundary — per section or field, with
machine-written and hand-written parts counted separately. When parallel
auditors disagree, resolve the definition instead of voting.

**SILENT and NEVER RUN are different findings.** Silent means something broke;
never-run means it was never turned on. Don't collapse them into "not working."

**An error rate is a place to look, not a verdict.** The agent bus replays a
backlog after downtime, and a draining queue looks exactly like a burst of
failures — `project_agent_bus_staleness_guard` records that exact misreading.
Check the `reason=` on the actual log lines before concluding anything.

**The cost column is imputed list price, not money.** Report the share, not the
dollars.

**On DRIFT, routing wins.** `routing/policy.json` is ratified by Kenneth; a
manifest is not. Never "fix" drift by editing the routing policy — report it and
let him take it to `/council`. No agent commits a route change (CLAUDE.md §8).

## Adding to an OS

When you build something new, add it to the owning manifest in the same change —
an agent, loop, area, bin, goal or command that nobody declared will show up as
an orphan on the next check, which is the system working.

Two fields matter and are easy to get backwards:

- **`os`** — whose north star it moves. This is *ownership*.
- **`operator`** — which agent runs it. This is *staffing*.

`rev-engine` is operated by **stark** (Forge) and owned by **auctus**, because it
moves Auctus revenue. Forge agents appear as operators throughout the other four;
that is Forge doing its job, not losing its work.

## The migration rule (hybrid, adopted 2026-09-16)

**Nothing existing moves. Anything new lands inside its OS folder.**

30 live scheduled tasks and 17 ratified routing workloads point at current paths,
and a missed path does not error — it returns empty. So new work goes in
`os/<id>/` (each manifest names its own `new_work_lands_in`), and the tree
converges without a big-bang migration.

If Kenneth ever asks to consolidate an OS physically, it happens **one OS at a
time** and the checklist is: update `routing/policy.json` (ratified — needs his
sign-off), re-run `install-cron` for that OS's scheduled tasks, grep `bin/**` and
`jarvis-ui/**` for repo-relative paths, then `python os/registry.py check
--strict`.

## Rules

1. **An OS never writes kernel state.** It reads the compass; it does not edit
   it. It proposes a decision; it does not append one.
2. **Exactly one owner.** Zero is an orphan, two is a conflict, and a deliberate
   share must carry `shared_with` on the entry — declared, never inferred.
3. **Don't invent a sixth OS to file something awkward.** A domain that cannot
   name its own north-star metric is a lane inside an existing OS. Products
   without a home incubate in `forge` until they earn one.
