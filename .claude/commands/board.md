---
description: Convene the Decision Board — isolated seats, anonymized cross-read, capped debate, protected dissent — on a consequential, hard-to-reverse call. Stages a decision; never executes it.
---

# /board

Convene the Decision Board. Read `board/BOARD.md` first — it is the constitution and it binds this run.

Argument: the decision to deliberate. Optionally `--quick` (3 seats, no debate) or `--full` (all seats, 3 rounds).

$ARGUMENTS

---

## Before anything

1. Read `board/BOARD.md` — jurisdiction, seats, the Class A constraint, procedure, hard rules.
2. Read `compass.md`, `memory.md`, and today's daily note. A decision that doesn't serve the compass needs that said out loud.
3. Read `decisions/` — has this been decided before? If a prior decision covers it, this is a **supersede**, not a fresh call, and the prior entry is context the board must see.
4. Pull the actual numbers for anything in scope — area state, KPIs, pipeline, spend. No seat opinionates before the numbers are on the table.

**Check jurisdiction before convening.** If the call is reversible in under a week and cheap to unwind, say so and route it to `/decide` instead. Do not convene a board to feel rigorous.

## Step 0 — Restate gate

Ask each seat to restate the decision in one sentence, independently, before any analysis.

**If the restatements diverge materially, stop the board.** Report the divergence, re-scope with Kenneth, reconvene. This is the cheapest error-catch in the process and skipping it is how a board answers the wrong question perfectly.

## Step 1 — Independent positions

Dispatch the seats **in parallel**, each scoped to its own slice, **none seeing another's brief**:

- **chairman** (Operator) — does this survive the real calendar, fleet, and ramp? Name what it displaces.
- **kenny** (Capital) — the math. Cost, return, sensitivity, and which variable dominates the outcome.
- **berkshire** (Bear) — `effort: high`. **Instructed to find the kill condition**, not asked whether one exists. Bear case before upside.
- **ultron** (Adversary) — `effort: high`. Blast radius, security exposure, irreversibility, what it's expensive to unwind.
- **rolls** and/or **maybach** (Domain) — seated only when a business is in scope. Does this help or hurt mine, specifically?

Each returns: **Position** (`PROCEED` / `PROCEED WITH CONDITIONS` / `DEFER` / `DO NOT PROCEED`), **Confidence** (HIGH/MEDIUM/LOW + why), **Evidence** (a named file, number, run, or observed failure — not an intuition), and a **Falsifier** (what evidence would change the position).

A seat with no falsifier is asserting, not reasoning. Downweight it and say so.

## Step 2 — Anonymized cross-read

Strip seat identity. Positions become A, B, C, D. Return the anonymized set to every seat for ranking.

Do not skip this to save a turn. With names attached, seats defer to whoever sounds most authoritative on the topic rather than to the better argument.

## Step 3 — Debate (skip on `--quick`, 1 round default, 3 on `--full`)

- A position change **requires citing new evidence**. Bare agreement is void.
- **Hard cap 3 rounds.** Past that, deliberation amplifies whoever spoke last instead of adding information.
- **Dissent quota:** if agreement exceeds ~70% after Round 1, assign a seat to argue the strongest opposing case. Fast unanimity on a hard call means the read was shallow.

## Step 4 — Fresh eyes

Dispatch **ford** with the synthesized verdict **and nothing else** — no transcript, no positions, no mention that a board ran. Ask what's wrong with the conclusion.

Never leak the deliberation into this seat. Its entire value is that it cannot see the groupthink.

## Step 5 — Write

You are the Chair. You do not vote.

Write `decisions/YYYY-MM-DD-slug.md`, in this order:

1. **Unresolved** — what the board could not settle, and what evidence would settle it. **This goes first.**
2. **The call** — recommendation with conditions
3. **Vote** — per seat, with confidence. Splits stay split; never average dissent into false consensus.
4. **Protected dissent** — every minority position, **verbatim and attributed**. Never paraphrased, never cut for length.
5. **Kill condition** — what would mean this was wrong. Emit it in exactly this shape, two lines, so `board/ledger.ps1` can find it:

   ```
   **Kill condition:** <one line, checkable against a file or a number>
   **Kill check:** YYYY-MM-DD
   ```

   The condition must be checkable by someone who wasn't in the room. "If Auctus underperforms" is not a kill condition; "if verified pipeline is under 40 by the check date" is. Set the date far enough out that the bet has actually had a chance to play, and near enough that a wrong call doesn't run for a year.

6. **Rejected and why** — what stops the idea returning next month

Also set a `**Status:**` line — `accepted`, `active`, `superseded`, or `rejected`. The ledger reads it to stop chasing closed calls.

Then write the deliberation brief to `JARVIS/wiki/raw/agents/board/YYYY-MM-DD-slug.md`, and carry the kill-condition line into the relevant area state.

Finally, run `powershell -NoProfile -ExecutionPolicy Bypass -File board/ledger.ps1` and confirm the new decision parsed into the ledger with the right kill date. A kill condition the scanner can't see is a kill condition nobody will ever check.

## Then stop

Report: the unresolved question first, the call, where the seats split, and the kill-condition date. Tell Kenneth it's staged.

**The board stages; Kenneth ratifies.** Nothing executes, sends, spends, or commits on a board verdict.

## Hard limits

- **Every seat runs on Claude.** Class A is the default and a decision prompt carries PII, source, and financials. No seat is routed off-vendor for cost or for diversity — the diversity comes from isolation and role, per `BOARD.md` §3.
- **Never edit `compass.md`.** Recommend; Kenneth runs `/compass refresh`.
- **Never edit a past `decisions/` entry.** Append a superseding entry that cites it.
- **Never fabricate a number.** Unmeasured is reported as unmeasured, and the board routes conservatively.
- **Routing table edits are not decisions.** Those go to `/council`. A change to a routing *hard rule* does come here.
- Not a task manager. Not coursework. (`CLAUDE.md` §8, §9.)
