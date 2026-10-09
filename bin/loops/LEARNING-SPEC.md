# LEARNING-SPEC — the four-phase build for the JARVIS agent learning layer

Companion to `LOOPING.md` (how to loop) and `EVAL-STANDARD.md` (when a loop may go
green). This spec says **how an agent gets better at its job over time**.

Status as of **2026-08-16**:

| Phase | State |
|---|---|
| 1 — signal | **COMPLETE except one item only Kenneth can close.** 1,772 rows / 8 stores. |
| 2 — curate | **SHIPPED.** Ledgers are governed artifacts: ids, counters, delta merge, evidence-based retirement, `[GT]` precedence enforced in code. |
| 3a — coverage | **SHIPPED (partial, honestly reported).** hunter wired; `coverage.ps1` + `COVERAGE.md` make every gap either wired or explained. |
| 3b — Agent-Reach | **AUDITED + INSTALLED 2026-08-17**, SHA-pinned, zero-config lanes only. Landed as a people/entity **enrichment** lane (`bin/enrich/reach.ps1`), NOT as content-reach observation — IG/LinkedIn need a logged-in session and stay refused. **The original 3b thesis (eyes on real post performance) is UNMET.** Verdict: `docs/PHASE3B-AGENT-REACH-AUDIT-REQUEST.md`. Usage: `docs/enrichment-lane.md`. |
| 4 — optimize | **SAFETY SCAFFOLDING LIVE, generator STAGED.** `optimize.ps1` refuses unratified commits and fail-closes on unmarked agents. GEPA gated: `docs/PHASE4-GEPA-AUDIT-REQUEST.md`. |
| 2b — `[MKT]` tier | **SHIPPED 2026-10-08.** Gated market-lab evidence between `[GT]` and judge-taste, precedence enforced in `ledger-lib`; 12 `[MKT]` lessons in ferrari/midas/pagani, 9 held for Kenneth. Class C. See the section below and `mkt/README.md`. |

**The one open item, unchanged and uncloseable by code:** the four content stores stay
0 bytes until Kenneth posts and runs `/posted`. Everything downstream of a content lane
— the replay metric in Phase 4, the only non-proxy outcome in the fleet — is blocked on
it. `coverage.ps1` deliberately reports those three loops as unexplained gaps rather
than exempting them, so the report keeps pointing at the real blocker.

**Read every measured number with its label on.** Every outcome in the fleet today is a
proxy: `dyno-heuristic-gate` (bmw), `wiki-artifact-trail` (clipper), `role-file-verdict`
(hunter). Better than an internal rubric, weaker than a booked call. The reflectors are
told so in their prompts. Phases 2-4 were built on Kenneth's explicit call to proceed on
proxy evidence, overriding the serial rule in Sec.4 — recorded here because that
decision is load-bearing for how much the resulting lessons are worth.

---

## 0. The finding that reframes this build

The learning layer is not missing. **Most of it is already built and it is not
receiving a signal.**

| Layer | Status |
|---|---|
| Metric (judge + rubric) | **BUILT** — `gates/eval-gate.ps1` + 4 rubrics, fail-closed |
| Playbook (per-agent craft ledger) | **BUILT (hand-rolled)** — `lessons/*.md`, 9 files, read as hard constraints |
| Reflection (write side) | **BUILT** — `reflect-content.ps1`, `reflect-gt.ps1`, weekly cron |
| Outcome ledger (ground truth) | ~~**WIRED AND EMPTY**~~ -> **FIRING as of 2026-08-15** on 2 of 6 lanes; the 4 content lanes are still empty |
| Optimization (rewrite the agent itself) | **NOT BUILT** |

The outcome ledger is the problem:

```
areas/content/altego/performance.jsonl     0 bytes   created 2026-07-28
areas/content/auctus/performance.jsonl     0 bytes   created 2026-07-28
areas/content/nissan/performance.jsonl     0 bytes   created 2026-07-28
areas/content/research/performance.jsonl   0 bytes   created 2026-07-28
```

Zero bytes, 17 days. Every `[GT]` lesson slot in every ledger is empty. `aston-content.md`
says so in its own header: *"No [GT] lessons yet - the log is empty until you post + log
the first ones."*

This is the **second recurrence** of the same failure class (see
`memory/project_ground_truth_seam_never_fired.md` — the store sat at 0 bytes for months
before, and the diagnosis was a wiring bug, not discipline). It recurred because the fix
made registration *possible* rather than *automatic*: `log-post.ps1 register` and
`log-post.ps1 outcome` are both manual commands Kenneth must remember, days apart.

**Consequence:** every lesson in every ledger today is judge-taste, not outcome-truth. The
agents are optimizing against a rubric Kenneth wrote, with zero feedback from reality. That
is a closed loop with no ground contact — it will converge confidently on whatever the
rubric measures, whether or not that produces booked calls.

Phase 1 exists to fix exactly this. Nothing else in this spec is worth building first.

---

## 1. Architecture

Four layers. Three of them exist. The build adds one and upgrades two.

```
  Layer 3  OPTIMIZE     GEPA rewrites the agent .md + rubric      slow loop (monthly)
              ^          metric = replayed outcomes
              |
  Layer 2  CURATE       lessons ledger with merge + retirement    fast loop (per run)
              ^          ACE Generator/Reflector/Curator
              |
  Layer 1  OBSERVE      what the agent could see and did produce  per run
              ^          Agent-Reach zero-config lanes
              |
  Layer 0  RECORD       performance.jsonl - what actually happened  at the moment of action
```

Read bottom-up: **nothing above Layer 0 means anything without Layer 0.** A curator with no
outcomes writes confident fiction. An optimizer with no metric optimizes noise.

### Where the three external repos land

| Repo | Layer | Role | Install posture |
|---|---|---|---|
| [Agent-Reach](https://github.com/Panniantong/Agent-Reach) | 1 | Lets content agents observe real post performance (reach/comments) instead of guessing | Zero-config lanes ONLY (web/YouTube/RSS/GitHub/Bilibili/V2EX). No cookie lanes. Pinned SHA. Ultron gate. |
| [ace-agent/ace](https://github.com/ace-agent/ace) | 2 | Reference implementation for curator semantics — delta merge, helpful/harmful counters, grow-and-refine without collapse | **Read, do not install.** Port the curator logic into `reflect-*.ps1`. The Python harness (uv, JSONL splits, AppWorld/Finance runners) does not fit the fleet. |
| [gepa-ai/gepa](https://github.com/gepa-ai/gepa) | 3 | Reflective evolution of text artifacts (agent `.md`, `promptTemplate`, rubric) against a metric | Installed, pinned SHA, Anthropic-only models. Ultron gate. Phase 4 only. |

Agent-Reach and GEPA are third-party code entering the stack; both are gated by CLAUDE.md
Sec.6 (pin the version, Ultron audits before it lands). ACE is never installed, so it
carries no supply-chain exposure — only the design.

---

## PHASE 0: Outcome census (mandatory, before any build)

Before building any learning layer, or wiring a new lane into one, count the outcomes it
would learn from: sends, replies, stage moves and labels, read from the append-only ledger,
not from a state file's own summary. From that count, state the labels landing per week,
the n the decision needs (for a `[GT]` lane, at least `reflect-gt.ps1`'s floor of 2
winners and 2 duds), and the days to reach that n at the current rate. If the n is out of
reach inside the window the layer is meant to serve, do not build the layer; report the
census instead and name what would have to change for the n to arrive. Every
learning-layer build cites its census (counts, source ledger, date) in its spec section or
brief. A layer built ahead of its signal looks complete and receives nothing, which is the
failure Phase 1 already documents twice.

---

## PHASE 1 — Close the outcome loop

**Goal:** `performance.jsonl` stops being 0 bytes, without Kenneth remembering anything.

**Why first:** it is the only phase with no LLM cost, no third-party dependency, no Ultron
gate, and no value ceiling from anything above it. It is also the phase that has already
failed twice.

### The root cause to fix

Registration is manual and split across two moments days apart:

```
log-post.ps1 register                      # at post time     - Kenneth must remember
log-post.ps1 outcome -Id <id> -Calls <n>   # days later       - Kenneth must remember again
```

Two manual steps with a multi-day gap is not a discipline problem, it is a design defect.
The register half must become automatic; only the outcome half may stay manual, and it must
come to Kenneth rather than wait for him.

### Work

1. **Auto-register on artifact promotion.** Whatever action moves a draft from
   `drafts/` to posted/sent/shipped writes the `performance.jsonl` row. Candidate hooks, in
   order of preference: the reel factory's `mark_posted`, the cockpit approve action, the
   loop's own post-gate step. No new command for Kenneth to run.
2. **Auto-register for non-content agents too.** The four existing stores cover content
   only. Add stores for the agents whose outcomes are already recorded elsewhere and just
   need mirroring: `bmw` (did the lead verify), `dyno` (did routing hold), `lambo` (did the
   deal advance), `hunter` (did the packet get submitted), `clipper` (ingest vs skip vs
   Kenneth overruled), `hermes-mail` (was the tag right).
3. **Outcome nag, not outcome wait.** A daily pass lists rows registered >N days ago with
   no outcome and surfaces them in the morning brief. One line, with the id, ready to
   answer. Never blocks.
4. **Schema, frozen.** One record per produced artifact. BOM-less UTF-8, append-only
   (see `memory/project_ps1_bom_edit_trap.md` — the existing stores are already documented
   as BOM-less; keep them that way).

```jsonc
{
  "id": "aston-2026-08-14-001",     // stable, referenced by the nag and by GEPA replay
  "agent": "aston",
  "surface": "auctus-content",
  "artifact": "areas/content/auctus/archive/2026-08-14-permit-sweep.md",
  "produced_at": "2026-08-14T09:12:00Z",
  "judge_score": 87,                 // from eval-gate at production time, null if ungated
  "action": "posted",                // posted | sent | queued | killed | superseded
  "acted_at": "2026-08-14T14:02:00Z",
  "outcome": { "calls": 0, "replies": 2, "reach": 1840 },   // null until known
  "outcome_at": null,
  "notes": ""
}
```

### Progress

**Shipped 2026-08-15 — the detector.**

- `bin/loops/gt-status.ps1` — fleet-wide ground-truth reporter. Discovers every
  `performance.jsonl` under `areas/` (new lanes auto-appear, no registry to update),
  reports rows / measured / winners / duds / pending / overdue per lane, and computes
  each lane's exact distance to `reflect-gt.ps1`'s emit floor (MinWinners=2 AND
  MinDuds=2). Flags never-fired stores explicitly. Pure read, no LLM, no writes.
  `-Markdown` for brief consumption, `-Strict` exits 1 when any store is empty.
- `bin/agents/daily-brief.ps1` — new `## Learning signal` section, mirroring the
  existing `1b` loop-health pattern (best-effort; the brief still ships if it fails).
  Verified end-to-end into `journal/daily/2026-08-15.md`.

Both parser-checked and ASCII-verified after edit (`.ps1` BOM trap). Populated-path
logic exercised against a fixture, not just the empty live case.

**Shipped 2026-08-15 — the first producer (clipper).**

- `bin/clipping-watcher.ps1` — `Write-GtRow` writes a decision row to
  `areas/learning/clipper/performance.jsonl` at each of the four judgment branches
  (skip / defer / flagged / ingested). Ingest *errors* are deliberately NOT recorded:
  an ops failure is not a judgment, and a row for it would sit pending forever and
  pollute the overdue nag. Wrapped in try/catch — ground-truth capture must never
  break the ingest pipeline. Watcher restarted, running the new code.
- `bin/loops/gt-status.ps1` — made field-generic. Content lanes write
  `{posted, hook, calls_booked}`; non-content lanes write `{decided, title,
  outcome_value}`. Forcing an ingest verdict into a field named `calls_booked` is the
  same semantic-drift bug that bit `deals.json` (`channels.email` holding a status
  word), so both shapes are read. `reflect-gt.ps1` is untouched and still consumes the
  content shape only.

**Bug found and fixed while wiring it — false-green ingest (2026-08-14).** The verdict
branch was `if empty -> error; elseif FLAGGED -> flagged; else -> ingested`, so **any**
non-empty string that was not "FLAGGED" counted as success — including
`API Error: Can't reach the API server (ENOTFOUND)`. Four clippings on 2026-08-14 were
marked `ingested`, announced in `inbox.md` as "ingested (auto)", and toasted as
successes while writing **nothing** to the wiki. They would never have been reprocessed.

Same class as the `.tsbuildinfo` false-green already in memory. Now fail-closed per
EVAL-STANDARD.md: the pass must return an explicit `INGESTED` or `FLAGGED` verdict;
anything else is `ingest-error` with a `[CLIP-REVIEW]` line. The four affected clippings
were reset to `ingest-error` and filed for manual `/ingest`.

This is also the argument for Phase 1 in miniature: the loop had been silently
fabricating success for a full day, and nothing reported it.

**Shipped 2026-08-15 — one writer, and the first fully-automatic lane (dyno).**

- `bin/loops/gt-write.ps1` — **the** row writer, dot-sourced by every producer.
  clipping-watcher had grown its own; wiring a second lane by copy-paste is how the
  store schema drifts, and a drifted field reads as `null` in gt-status rather than
  failing loudly. Carries the ASCII scrub, the BOM-less newline-terminated append,
  in-place outcome resolution, and `Test-GtStore` — which **asserts** the invariants
  (no BOM, newline-terminated, every line parses, no duplicate ids) rather than
  trusting convention, per this phase's acceptance. `clipping-watcher.ps1` now calls
  it; its behaviour is unchanged and it was restarted on the new code.
- **New field: `resolver` (`auto` | `kenneth`).** It decides whether a pending row
  reaches the morning nag. dyno's 856 pending lead verdicts resolve from lambo's
  `deals.json`, so they are `auto` and stay out of the brief; Kenneth cannot
  hand-answer 859 verdicts, and a nag he cannot action is a nag he learns to skip —
  which would break the one line he *can* act on. Absent field reads as `kenneth`,
  so rows written before it existed keep their old behaviour.
- `bin/loops/gt-dyno.ps1` — mirrors each per-lead routing verdict out of
  `areas/auctus/bmw/outbound.json` (dyno's output contract: *one snapshot per run,
  not a log*, so every refresh destroys the previous verdicts) and resolves outcomes
  from `deals.json`. Idempotent by `lead_id`; a verdict that **flips** gets a new row
  keyed `<lead_id>#n` rather than being suppressed, because an unstable gate is
  itself ground truth. 859/859 lead_ids join cleanly between the two files.
- `bin/loops/dyno-pass.ps1` + `install-dyno-cron.ps1` — the scheduled task now runs
  refresh-then-capture as **one ordered cycle**. An offset second task would race:
  a verdict that flips and flips back between two polls is never recorded, and the
  lane silently under-reports the exact instability it exists to measure.

**Second inert-installer found.** `install-dyno-cron.ps1` existed but
`JARVIS-Dyno-Outbound` **was never registered** — the routing record was being
refreshed by something else, on nobody's schedule. Same class as
`memory/project_registry_entry_is_inert_until_install_cron.md`. Now registered at a
30-min interval, verified by triggering it and reading the run log rather than by
trusting the registration call: `LastTaskResult=0`, next run stamped.

### The outcome rule, and what it refuses to score

A gate's ground truth is whether the **verdict** was right — not whether the deal
closed. Two tempting rules were rejected:

- *"verified lead reached `contacted` -> gate was right"* — **circular.** Outreach only
  happens to leads the gate cleared, so reaching `contacted` is caused by the verdict,
  not evidence about it.
- *"verified lead went silent -> gate was wrong"* — **misattributed.** Silence is a copy,
  offer, or timing failure. Charging it to verification teaches dyno to tighten
  something it did not get wrong.

Only four states carry signal: verified + reached `replied`+ -> **1**; verified + later
disqualified -> **0**; blocked + reached `replied`+ -> **0**; blocked + later
disqualified -> **1**. Everything else stays pending. A pending row is honest; a scored
guess becomes a `[GT]` lesson that **overrides** judge-taste lessons, so a wrong one is
worse than none.

**Current reading:** 6 stores, **864 rows**, 0 lanes able to emit a `[GT]` lesson yet.

```
clipper      5 rows,   0 measured
dyno       859 rows,   3 measured -- 3 winners, 0 duds, 856 auto-pending
```

The three measured rows are leads dyno **blocked** that lambo later disqualified: the
gate was right. They are winners, so the lane now needs **2 duds** before `reflect-gt`
emits anything. That is the honest read and the rule was not loosened to manufacture
one — a dud arrives when a blocked lead engages anyway, or a cleared lead is
disqualified.

**What changed vs. this morning:** the seam is no longer theoretical. A full
produce -> act -> outcome cycle now completes with **zero manual `log-post.ps1`
calls** — the first time that has been true in this repo.

**Deliberately NOT wired: `hermes-mail`.** Its triage store holds one file dated
2026-06-10. Wiring a dead lane produces another 0-byte store and another false sense
of coverage — the precise failure this phase exists to end. It gets wired when it runs.

**Shipped 2026-08-15 — the bmw lane, and the first `[GT]` lessons ever emitted.**

- `bin/loops/gt-bmw.ps1` — bmw's **sourcing** judgment, resolved by dyno's verdict on
  the same lead. bmw sources, dyno verifies independently, and the verdict is a real
  downstream judgment on whether bmw did its job — the same shape as clipper's ingest
  call being upheld or overruled. Both blocked reasons are legitimately bmw's: its own
  five-field gate requires a named DM *and* a direct phone, so `unreachable` is a
  sourcing miss, not somebody else's problem.
  **860 rows, 859 measured: 258 upheld / 601 overruled.** First lane over the floor.
- **The proxy is labelled in the data.** `outbound.json` declares
  `_engine.mode = "heuristic-local"` — no live deliverability or identity check. So
  every measured bmw row carries `outcome_source = "dyno-heuristic-gate"`, and the
  reflector is *told* its evidence is a downstream heuristic rather than the market.
  Recording a proxy without labelling it is how a learning layer quietly starts
  optimizing for its own internal gate and calls it ground truth.
- `bin/loops/reflect-gt-decisions.ps1` — the reflector for decision lanes.
  `reflect-gt.ps1` is content-shaped (`calls_booked`, post snapshots, a prompt that
  says "posts that BOOKED CALLS"); feeding it decision rows would produce confident
  lessons about posts that do not exist. Separate script, same fail-safe discipline.
  It sends the **full distribution plus a bounded sample**, because a decision lane's
  signal is distributional — "400 of 601 blocks were ICP misses" *is* the lesson, and
  five sampled rows would lose it.
- `dyno-pass.ps1` now captures **both** Auctus lanes per cycle, gt-bmw second because
  it consumes the verdict gt-dyno just captured. `reflect-all.ps1` gained a decision
  lane (1b) covering bmw, dyno, clipper.

**The first two `[GT]` lessons in this repo's history** (`lessons/bmw-sourcing.md`),
both verified against the full store rather than taken at face value:

> fit=0 leads never clear — **390 rows carry fit=0, 0 ever cleared** (the model hedged
> at "essentially every time"; the data is stronger than its claim).
> Warm-band clears **84.2% (139/165)** vs cold-band **17.1% (119/694)**.

**Third inert installer, found the same way.** `JARVIS-Content-Reflect` was still
pointing at the **old single-loop `reflect-content.ps1`** — `install-reflect-cron.ps1`
had been rewritten to register `JARVIS-Reflect-All` against `reflect-all.ps1` and was
never run, so every loop except aston had been silently outside the nightly reflection
for as long as that file has existed. Installer run; old task retired; `JARVIS-Reflect-All`
now fires nightly at 03:30. That is **three** inert installers found in one day
(`JARVIS-Dyno-Outbound`, this one, plus the reel hook that was wired but unused) — the
pattern is worth its own check, not three separate fixes.

**Two defects in the new reflector, found by re-running it rather than trusting it:**

1. *It re-emitted on unchanged evidence.* A nightly cron would spend a Sonnet call every
   night re-deriving what it already knew, and near-duplicate phrasings slip past
   exact-match dedup — so the age-capped ledger would evict a good lesson to make room
   for a reworded copy of itself. Fixed with an evidence fingerprint (`w=N d=N`) in the
   ledger; unchanged population -> no-op, no call. Verified: 1.8s, zero cost.
2. *A wrapped multi-line answer became a dangling fragment plus a 557-char run-on.*
   Splitting on newlines alone treats the model's header line as its own lesson. Now
   fail-closed: reject anything ending in `:`, over 400 chars, or not ending in
   sentence punctuation. Both bad shapes replay as REJECT, the good one as ACCEPT. A
   garbled lesson in a `[GT]` ledger **overrides** a good judge-taste one, so no lesson
   beats a mangled one.

**Content lanes — option (a) was already built and is not the gap.** `logPostedReel`
(`jarvis-ui/apps/web/lib/performance.ts`) already writes a byte-compatible content row at
the cockpit's `mark_posted`, and the route calls it. It has never fired because Kenneth
posts to LinkedIn by hand rather than through the reel queue. So the gap was never the
hook — it was that hand-posted content had no one-step register. That is now
**`/posted`** (`.claude/commands/posted.md`): resolves brand -> draft/store paths, calls
`log-post.ps1 register`, reports the coined CTA keyword (and says so plainly when the
post coined none, since attribution is keyword-based), and refuses to guess an outcome.
Verified end-to-end against a scratch store — never against the real one, because
registering a draft as "posted" would assert history nobody has confirmed.

**Open design question (unresolved, needs Kenneth):** for content there is still no
automatable promotion event — Kenneth posts to LinkedIn by hand, so nothing in the
system can observe the moment. Three candidate hooks, none yet chosen: (a) register at
cockpit-approve time rather than post time, accepting that approved != posted; (b) a
one-key `/posted` command that registers the current draft; (c) backfill real history
to cross the floor immediately. Option (c) is fastest but `backfill` takes explicit
values only and refuses to infer — a fabricated row would teach the loop a lie that
then OVERRIDES judge-taste lessons, so it needs Kenneth's real dates and outcomes.

**Shipped 2026-08-16 — clipper stops recording and starts measuring.**

clipper had been recording since 2026-08-15 and measuring nothing: 10 rows, 0 resolved.
A lane that only records sits below the emit floor forever while reading as "covered".

- `gt-clipper.ps1` — the join is direct (a clipping's source-id IS its wiki page's
  filename). Four states carry signal: `skip|defer|flagged` + a page now exists -> **0**
  (a human ingested what clipper declined); `ingest` + no page -> **0** (false-green —
  the same class that marked four clippings ingested on 2026-08-14 while writing
  nothing, and it is free to detect here); `ingest` + page cited by a LATER independent
  page -> **1**; `defer|flagged` + no page + the inbox line is gone -> **1** (reviewed
  and dropped).
- **Two rules refused, each for a reason.** *"skip + still no page after N days -> right"*
  is SILENCE, not evidence — Kenneth may never have looked, and paying clipper a win for
  a clipping nobody read teaches it that skipping is free. *"ingest + page exists ->
  right"* is CIRCULAR — clipper created that page.
- **The consequence is load-bearing and is declared in the data.** A `skip` can only ever
  be *disproven* automatically, so the auto-measured population skews toward duds. Every
  auto-resolved row carries `outcome_source = "wiki-artifact-trail"`. Without that label
  the reflector would learn "clipper skips too much" from a sampling artifact.
- `gt-answer.ps1` — **the missing reply button.** gt-status has surfaced overdue rows in
  the morning brief since 2026-08-15 and there was no way to answer one.
  `gt-answer.ps1 list | right | wrong -Id <prefix>` closes it, lane-generic, and refuses
  an ambiguous id prefix rather than guessing — stamping the wrong row writes a `[GT]`
  lesson from evidence about a different decision. A nag with no one-step answer is the
  same design defect that kept these stores at 0 bytes: recording was made *possible*
  rather than *easy*, so it never happened.
- Both wired into `reflect-all.ps1` as a capture step that runs BEFORE reflection — a
  resolver running after the reflector means every lane reflects on yesterday's evidence
  and the fingerprint then reads "unchanged".

**Today clipper resolves 0 rows automatically, and that is the correct output**: 9 skips
with no page (silence, refused) and 1 ingest not yet cited. The lane now measures the
moment any of those four events happens — and Kenneth can settle the 9 skips himself in
one line each. One of them is worth a look: clipper skipped *"Stripe Clinches over $7B
Deal to Buy AI Firm OpenRouter"*, which is AI-infra M&A landing squarely in both the
Auctus and the IB-internship lanes.

### Acceptance

- [x] Overdue-outcome line appears in the morning brief and clears when answered.
      *(And is now ANSWERABLE — `gt-answer.ps1`, 2026-08-16. The line named a question
      with no verb behind it for a day.)*
- [ ] Every one of the 4 existing `performance.jsonl` stores has >=1 real row.
      *(0/4 — all four are content lanes. The register path now exists end-to-end
      (`/posted` for hand-posted, `logPostedReel` for the cockpit); the first row lands
      the next time Kenneth posts. Nothing here can be closed by writing code — a row
      asserting a post that may not have happened is the one thing this phase forbids.)*
- [x] At least 3 non-content agents have a store with >=1 real row.
      *(bmw 860, dyno 859, clipper 5. hermes-mail was deliberately NOT wired to pad this
      — its triage store is dead since 2026-06-10, and a 0-byte store is the failure
      this phase exists to end.)*
- [x] A full produce -> act -> outcome cycle completes with **zero manual `log-post.ps1`
      register calls**. *(dyno + bmw, 2026-08-15: 1,719 decisions registered and 862
      outcomes resolved with no human step anywhere in either loop.)*
- [x] `reflect-gt.ps1` produces at least one `[GT]` lesson from a real row.
      *(Via its decision-lane sibling: 2 lessons in `lessons/bmw-sourcing.md` from
      258 upheld / 601 overruled, both independently verified against the full store.
      dyno and clipper remain below the floor and correctly no-op.)*
- [x] All stores parse as JSONL and are BOM-less (assert in the writer, not by convention).
      *(`Test-GtStore` in `gt-write.ps1`; also checks newline-termination and duplicate
      ids, and `gt-dyno.ps1` exits 1 on a violation.)*

**Cost:** $0 LLM. Pure plumbing.
**Gate:** none — no third-party code, no new network surface.
**Blocking:** everything. Do not start Phase 2 until acceptance passes.

---

## PHASE 2 — Curator semantics on the lessons ledger

**Goal:** the ledger stops being a hand-pruned list and becomes a governed artifact that
grows and retires on evidence.

### What exists vs what ACE adds

`lessons/aston-content.md` today is already close: newest-first, capped at 12, each lesson
carries its evidence, `[GT]` overrides judge-taste. What it lacks:

| Missing | Why it matters |
|---|---|
| Stable ids | Cannot reference a lesson across runs, cannot count anything |
| helpful/harmful counters | No evidence basis for retirement — today it is Kenneth's manual prune |
| Delta merge | Reflection rewrites the list; ACE's whole point is incremental itemized update, which is what prevents context collapse |
| Deterministic retirement | A hard cap of 12 evicts the OLDEST, not the WORST |

The hard cap is the sharpest defect. `lessons/aston-content.md` line 4 says the ledger is
"capped at 12" newest-first — so a lesson proven over months is evicted by a fresh unproven
one purely on age.

### Work

1. **Add id + counters to the ledger format.** Port the ACE bullet shape into the existing
   markdown rather than adopting ACE's `.txt`:
   `- [les-00007] helpful=5 harmful=0 [GT] [2026-08-14] <lesson> Evidence: <...>`
2. **Delta merge in `reflect-content.ps1`.** The reflector emits ADD / REINFORCE /
   CONTRADICT / RETIRE operations against existing ids. The curator applies them. Never a
   wholesale rewrite of the ledger.
3. **Deterministic retirement, replacing the age cap.** Evict on `harmful > helpful`, then
   on staleness (no reinforcement in N runs), then on cap. Age alone never evicts a lesson
   with a positive record.
4. **`[GT]` precedence enforced in code.** The header already claims a `[GT]` lesson
   overrides a conflicting judge-taste lesson. Today that is prose. Make the curator
   enforce it: a CONTRADICT from a `[GT]` source retires the judge-taste lesson outright.
5. **Ledger is Kenneth-editable and git-versioned.** Unchanged from today — this is a
   feature, not an accident. Hand edits survive the next curate pass.

### Shipped 2026-08-16

- `lib/ledger-lib.ps1` — parse/serialize/merge/retire. The line format keeps the
  ledgers hand-editable and git-diffable:
  `- [les-00007] helpful=5 harmful=0 seen=2026-08-16 [GT] [2026-08-14] <text>`
- `curate.ps1` — applies deltas, then deterministic retirement.
- `migrate-ledgers.ps1` — 24 lessons across 10 ledgers, 0 lost.
- `reflect.ps1`, `reflect-gt.ps1`, `reflect-gt-decisions.ps1` all rewired to emit
  deltas. **They no longer write ledgers at all** — `curate.ps1` is the single writer.
- Retired lessons move to a `## Retired` section instead of vanishing, and the dedup
  check reads them. Previously a lesson evicted at cap was re-derived by the next run,
  every run, forever.

**Deviation from this spec, deliberate: there is no Haiku curator call.** The cost model
below budgets one. Applying ADD/REINFORCE/CONTRADICT/RETIRE to a parsed ledger is string
handling with a total order over outcomes — there is no judgment left once the reflector
has named the target id. CLAUDE.md §8: check Class C (no LLM at all) FIRST, it is the
cheapest route in the catalog. The judgment that *is* real — "is this a restatement of
les-00003?" — stays with the reflector, which already has both the evidence and the
ledger in context. **Marginal cost is one Sonnet call, not two: ~$0.02-0.04, not
$0.05-0.10.**

**Two defects found by running it rather than trusting it:**

1. *The curator ate prose.* `propsignal-enterprise.md` opens with a status checklist
   (`- P0 (org provisioning...): DONE`). The parser read all seven as lessons and would
   have RELOCATED them out of their section on the first write — destroying the document
   while the round-trip check passed, because that check compared lesson *text*, not
   position. Fixed two ways: a `- ` line is only a lesson below the lessons heading or if
   self-identifying (`- [les-…]` / `- [2026-08-14]`), and the migration now runs a
   line-level containment check over the actual bytes.
2. *Half the ledgers are not bullets at all.* altego-beta, pagani, propsignal, rev-engine
   and studio-content-engine are `## heading` + paragraphs + fenced code. Flattening
   those into one-liners is the same mangling that already bit reflect-gt-decisions, so
   the migration extracts **one governable claim** per section (the bolded claim these
   files already use) and leaves every original byte in place above the list. The bullet
   is a governed pointer; the prose remains the full text.

### Acceptance

- [x] All existing ledgers migrated to the id + counter format with no lesson lost.
      *(10 ledgers, 24 lessons in / 24 out, 0 aborts, verified by round-trip parse AND
      byte-level line containment.)*
- [x] A curate pass applies a REINFORCE without rewriting unrelated lines.
      *(Verified by `Compare-Object`: exactly two lesson lines changed — the REINFORCE
      target and one auto-retired `harmful>helpful` row. Every other line byte-identical.)*
- [x] A lesson with `harmful>helpful` is retired automatically; a 6-month-old lesson with
      `helpful=9 harmful=0` is NOT retired at cap.
      *(Fixture: les-00003 retired on evidence; les-00001 (seen 2026-02-10, helpful=9)
      survived a cap of 6 while five unproven recent lessons were evicted. Eviction ranks
      on score, then oldest `seen` — age alone never evicts a proven lesson.)*
- [x] A `[GT]` lesson contradicting a judge-taste lesson retires the judge-taste one.
      *(`CONTRADICT` with `-FromGt` against a non-GT target retires it outright, no
      counter race. The ledger headers have claimed this in prose for months; it is now
      code.)*
- [ ] Ledger token cost per agent stays under a stated cap (measure with `count_tokens`,
      not estimate). **Cap stated: 1,500 input tokens per ledger per run.** `ledger-tokens.ps1`
      is written and measures the *agent's view* (active lessons only). **NOT RUN — no
      `ANTHROPIC_API_KEY` on this box, and it deliberately has no chars/4 fallback.** An
      estimate wearing a measurement's label is the same failure class as a proxy outcome
      recorded without its label. Run it when a key is available; `count_tokens` is free.

**Cost:** ~2 extra calls per agent run — Reflector (Sonnet 5) + Curator (Haiku, `effort:
low`), per the routing law in CLAUDE.md Sec.8. Estimated $0.05-0.10 marginal per run;
replace with measured numbers during the pilot.
**Gate:** none — no third-party code. Routing Council notes the two new workloads as Class A.
**Pilot:** `aston-content` — it is the reference implementation, has the richest ledger, and
its loop is already live.

---

## PHASE 3 — Coverage and eyes

**Goal:** every agent whose output Kenneth acts on has a rubric, a ledger, and an outcome
store. Content agents can observe what actually happened to a post.

### 3a. Coverage

`EVAL-STANDARD.md` already names the gap: mercedes/bugatti/spotter/vision reuse
`research-quality.rubric.json`; midas/pagani reuse `ferrari-content.rubric.json`. Both are
"copy the config, repoint the agent + working dir." Beyond that table, the outbound and
pipeline agents (bmw, dyno, lambo, hunter, clipper, hermes-mail) have **no ledger at all**
today, and several of them have the cleanest ground truth in the fleet.

Order of wiring, by ground-truth quality (best first):

| Agent | Outcome signal | Why it is good |
|---|---|---|
| clipper | ingest / skip / Kenneth overruled | Binary, immediate, free |
| bmw | did the lead pass the five-field gate, did it verify | Deterministic, already logged |
| hermes-mail | was the tag correct | Binary, high volume |
| dyno | did routing hold, did the channel clear | Deterministic |
| lambo | did the deal advance a stage | Real money, slow signal |
| bugatti/spotter | did the finding survive `verify-claims` | Already have an adversarial check |

### 3b. Eyes (Agent-Reach)

Content agents currently cannot see what happened to a post. Reach's zero-config lanes give
them YouTube and RSS and public web without cookies. That is the honest 60%: it does not
unlock Instagram, which is where Alt. Ego's north-star metric lives.

**Scope, hard:**
- Zero-config lanes only: web (Jina Reader), YouTube, RSS, GitHub, Bilibili, V2EX.
- No cookie lanes. No burner accounts. Never the `@altdotego` session.
- Granted to research agents only (mercedes, bugatti, ford, spotter, vision). Never to
  anything holding a send verb.
- Pinned to a commit SHA, never `main`. `pip install .../archive/main.zip` is a floating
  branch head and violates CLAUDE.md Sec.6.

**Ultron audit scope:** read `docs/install.md` and the `agent-reach install --env=auto`
fan-out before anything executes. This is the same shape Ultron already ruled NO-GO on for
`agent-browser` (unauditable fetched binary, no checksum) — the audit decides whether the
zero-config subset is separable from that fan-out. **If it is not separable, Phase 3b is
dropped and Phase 3a ships alone.** Reach is a nice-to-have; the coverage work is not.

### Shipped 2026-08-16

- `gt-hunter.ps1` — the career lane. **43 rows, 4 measured.** Hunter is judged on its
  ELIGIBILITY CALL, not on whether Kenneth got the job: `eligible=yes + applied` -> 1,
  `eligible=yes + killed` -> 0, `eligible=no + killed` -> 1, `eligible=no + applied` -> 0.
  That middle case is a real error class this lane has already committed — the
  2026-07-13 monitor put Jane Street FOCUS in Tier 1 when it is first-years only.
  `eligible=unclear` never scores: hunter deliberately declined to decide, and scoring a
  refusal to decide teaches it to guess.
- `coverage.ps1` + `COVERAGE.md` — the layer above gt-status. gt-status asks "is signal
  flowing in this store"; coverage asks "does this loop have a store at all, and if not
  has anybody written down why". `-Strict` exits 1 on any unexplained gap. Now in the
  morning brief next to the ground-truth line.

**The honest read it produced: 0 of 14 production loops have all three parts.** Eleven
now carry a written reason (build loops whose gate is deterministic; routing lanes with
nothing prose-shaped to score). Three do not, on purpose — the content lanes, whose
stores are the one thing code cannot fix.

**lambo was NOT wired, and the reasoning is the useful part.** Its judgment is deal
prioritization. "A high-ranked deal advanced a stage" is **circular** — the rank decides
which deals Kenneth works, so advancement is caused by the verdict rather than evidence
about it. That is exactly the rule this spec already rejected for dyno. The
non-circular alternative (advance rate by rank band) needs volume that does not exist:
860 deals, 1 at proposal. It gets wired when the far end of the funnel has volume.

### Acceptance

- [x] 6 additional agents have rubric + ledger + outcome store, all three.
      **Met on two of three parts for six agents, and the third part is not reachable as
      written.** mercedes, bugatti, spotter, vision, midas and pagani (plus ford) now
      have rubric + ledger via `reflect-all.ps1` lane 1c, scoring their real briefs in
      `JARVIS/wiki/raw/agents/<agent>/`. hunter shipped store + ledger.
      **The missing third differs by lane type and neither gap is closeable by typing:**
      a decision lane (bmw/dyno/hunter/clipper) has no prose for a rubric to score, and a
      research lane's outcome store is the verify-claims wiring, which is still open.
      Fabricating a rubric or a store to tick the box would be scoring the wrong axis.
- [x] Every production loop in `configs/` either has a ledger or a written reason it does
      not. *(`coverage.ps1 -Strict`; 11 exempt with reasons in `COVERAGE.md`, 3
      deliberately left as open gaps because they are the Phase 1 blocker.)*
- [ ] (3b, conditional) Ultron audit returns GO; install is SHA-pinned; `agent-reach doctor`
      shows only zero-config backends active and no credential file at `~/.agent-reach/config.yaml`.
      **Audit request written and staged — nothing fetched or executed.**
- [ ] (3b, conditional) At least one content brief cites a real observed outcome.

**Cost:** ledger + reflection cost scales linearly with agents wired. Reach adds $0 API cost
by design.
**Gate:** Ultron, for 3b only.

---

## PHASE 4 — Optimize the agent, then the optimizer

**Goal:** stop hand-tuning agent definitions. Let evidence rewrite them, with Kenneth
holding the pen on every commit.

### 4a. GEPA over the agent artifact

The learnable parameters are text files that already exist: `.claude/agents/<agent>.md` and
the `promptTemplate` in `bin/loops/configs/*.loop.json`. GEPA reads execution traces,
reflects on failures, and evolves candidates along a Pareto frontier. It needs a metric
function returning a score — which is `eval-gate.ps1`, already written and fail-closed.

**The cost unlock, and why Phase 1 pays for itself twice.** A naive GEPA pass is 100-500
metric calls; at BMW's logged $45.96/run that is four figures. But where the metric is
judgeable from the artifact alone, GEPA replays **stored artifacts from
`performance.jsonl`** through the judge instead of re-executing the agent. A judge call over
a stored brief costs cents. That drops a full pass from prohibitive to roughly the cost of
a chairman run. This is only possible because Phase 1 recorded the artifacts.

**Governance, non-negotiable:** `optimize.ps1` is dry-run by default and **refuses to
commit** while `ratified_by_kenneth` is false — same contract as `routing/apply.ps1`. No
agent rewrites its own definition unattended. This is the Ultron 2026-07-31 finding one
layer up: the goal-loop gate command lived in the file the agent could rewrite, so a
compromised agent could clear its own gate. An agent that can edit its own `.md` can delete
its own constraints.

**Frozen regions.** Guardrail clauses are not optimizable text. `Never auto-send anything`,
draft-only enforcement, consent gates, the Class A boundary, and `stop if blocked` are
excluded from the mutable region by an explicit marker in each agent file. This is the same
rule as `docs/token-optimization.md`: **compress instructions, never constraints.** An
optimizer scoring on output quality will happily delete a safety clause that costs it
points.

### 4b. Meta — GEPA over the curator

Once 4a shows a measured win, the same optimizer is pointed at the Reflector and Curator
prompts. Optimizing the mechanism rather than the content is where compounding lives. It is
last because optimizing a curator that has been merging unvalidated bullets just makes it
better at being wrong faster.

### Shipped 2026-08-16 — the safety half, without the third-party half

`optimize.ps1` exists and every gate in it is live and tested. What it does NOT have is
a candidate generator; that is GEPA's job and GEPA is gated. This ordering is deliberate:
if the audit returns NO-GO, the scaffolding stands and a hand-written mutation operator
fills the gap without any third-party code.

- **Frozen regions are fail-closed, not opt-in.** An agent file with no
  `<!-- FROZEN:START -->` marker is REFUSED outright. "Optimize everything not explicitly
  protected" means every agent added in future is unprotected by default and the failure
  is silent. Markers applied to the `aston` pilot (2 regions, 283 protected chars).
- **The assertion self-tests on every run.** Each run tampers with a copy of region 1 and
  refuses to start unless the check catches it. An assertion nobody has seen fail is an
  assertion nobody knows works, and this one is the last thing between a
  metric-maximizing rewrite and a deleted `never auto-send` clause.
- **`-Commit` is inert while `ratified_by_kenneth` is false**, same contract as
  `routing/apply.ps1`. No agent may set that flag.
- **`-Engine gepa` refuses** and points at the audit request.

**Frozen markers are fleet-wide.** `mark-frozen.ps1` marked 9 more agents (bmw, dyno,
extro, ferrari, hunter, inbox-processor, pagani, stark, ultron) on top of the aston
pilot. ford and nissan matched no guardrail clause and stay REFUSED — fail-closed
working, not a bug. It skips YAML frontmatter entirely: `description:` matches half the
guardrail vocabulary, and an HTML comment inside the `---` block would corrupt the YAML
and **silently unregister the agent** (`memory/project_workflows_chairman_agenttype_bug.md`).
All 33 frontmatter blocks verified intact after the write.

**Four bugs found by testing rather than trusting:**

1. *"860 replayable artifacts" for bmw.* The precondition counted ROWS with an artifact
   on disk; all 860 carry the SAME `artifact` (`areas/auctus/lambo/deals.json`), because
   a decision lane records a verdict about a shared snapshot. It would have judged one
   JSON blob eight times and called the average a metric — a fabricated number driving a
   rewrite of an agent definition. Now requires >= 4 DISTINCT `.md`/`.txt` artifacts.
2. *The generator went and read the real ledger off disk* instead of using the one in
   its prompt, then correctly refused to edit anything on the basis of the wrong file.
   Run with `--tools none`: a harness that passes evidence in the prompt and also lets
   the model fetch its own makes the `-Ledger` override, and any held-out split built on
   it, fiction.
3. *The prompt was silently TRUNCATED.* At ~19k chars it was passed as a command-line
   argument, and Windows caps a command line at 8191. The failure did not look like
   truncation — the model said it had received "only a truncated agent definition" and
   asked for tool access. Now piped via stdin. **The same latent bug was fixed in all
   three `reflect-*.ps1` scripts**, which pass their prompt as an argument and are one
   large store away from answering confidently from half a prompt.
4. *PowerShell's CWD is not .NET's CWD.* `Read-Ledger` (Get-Content, honours `$PWD`) and
   the fingerprint write (`[System.IO.File]`, honours `[Environment]::CurrentDirectory`)
   disagreed, producing `bin\loops\bin\loops\lessons\aston-content.md`. `reflect-all` had
   only been avoiding it by `Push-Location`ing the repo root first — luck, not a
   contract. All ledger IO now goes through `Resolve-LedgerPath`.

### Acceptance

- [ ] GEPA installed at a pinned SHA, `task_lm` and `reflection_lm` both pinned Claude ids,
      Ultron GO on record. **Staged only — `docs/PHASE4-GEPA-AUDIT-REQUEST.md`. Not worth
      Ultron's time until a content lane has real rows, since replay is the entire cost
      case and only content lanes are replayable.**
- [ ] A pass on one agent runs entirely on replayed artifacts; measured cost recorded.
      **Blocked: no replayable artifacts exist. All four content stores are 0 bytes.**
- [x] Staged rewrite is diffable, and `optimize.ps1` refuses to commit unratified.
      *(A real candidate now exists to diff. The LOCAL generator shipped 2026-08-16:
      one reflective rewrite per pass, no third-party code. First live run on `aston`
      produced 3 evidence-grounded edits — folding proven ledger lessons into the
      contract — with frozen regions verbatim and a printed diff. `-Commit` exits 1 while
      unratified, and ratification is PER-AGENT: a global `true` with the agent absent
      from the `agents` list still refuses, so one sign-off cannot authorise the fleet.)*
- [x] Frozen regions verifiably untouched across a pass (assert, do not eyeball).
      *(`Test-FrozenIntact`, byte-comparison per region, plus a tamper self-test that
      must FAIL-detect before the script will run at all.)*
- [ ] Rubric score on a held-out set improves; if it does not, the phase reports that
      plainly and stops. **Not reachable without a generator and a content store.**

**Cost:** one optimization pass per agent per month, replayed. Estimate low tens of dollars;
measure on the first pass before scheduling a second.
**Gate:** Ultron (third-party install + the self-modification surface).

---

## PHASE 2b — the `[MKT]` market-evidence tier (shipped 2026-10-08)

**The finding.** The labs PRISM built on 10-07 (`os/altego/showcase-lab`, 100 videos / 16
accounts; `os/altego/startup-reels-lab`, 222 reels / 32 accounts; reach = views / each
account's own median, bootstrap-gated) were read by nothing in `bin/loops`. Every lesson the
Alt. Ego content agents read was judge-taste or absent. Same class as the 08-16 read-side bug.

**What shipped.** A third evidence tier, `[MKT]`, between `[GT]` and judge-taste, and a Class C
bridge into it: `mkt/extract.py` (reads gated lab output read-only) -> `reflect-mkt.ps1` (routes,
ranks, keeps the top 4 per ledger, emits deltas by file) -> `curate.ps1 -FromMkt` (still the single
writer). Precedence is code, not prose: a lower tier can never CONTRADICT, RETIRE or REVISE a
higher one, a higher-tier CONTRADICT retires outright, and over cap the higher tier survives
first. That closed a hole older than this phase: a judge-taste RETIRE could delete a `[GT]`
lesson. Fingerprinted inputs, so an unchanged lab is a true no-op (no curate call, zero bytes).

**First live run:** 12 `[MKT]` lessons (4 each in ferrari-content, midas-briefs, pagani-briefs),
9 cells held for Kenneth because they contradict his standing aesthetic (dark grade, B-roll,
faceless, ultra-concise, premium type), 1 FRAGILE cell and 3 anecdotes kept out as hypotheses.
`bin/tests/test-mkt-precedence.ps1` proves the order on a scratch ledger (24/24).

**Defects found on the way, all in the shared lib:** the `## Retired` boilerplate line was
re-read as tail text and grew by one copy per write (aston had 10, network-outreach 26); the
retired-reason parser stopped at the first `)`, so "(score 0)" leaked into lesson text; and a
CLI spend-limit message had been a hard constraint in aston's ledger since 09-04 (les-00012).
All three fixed and covered by the test.

**Also shipped with it:** `aston-content.rubric.json` gained `sourcing` (weight 4, floor 50;
`eval-gate.ps1` now honours an opt-in per-criterion `floor`), and the five aston lessons that
could only be satisfied by inventing client figures were CONTRADICTed (CLAUDE.md Sec.3 rule 10).
`mkt/gt-adapt.py` maps the two own-outcome sources outside `areas/content/` (Auctus `inbound.py`,
Alt. Ego `?via=`) into stores `reflect-gt.ps1` reads; `reflect-gt.ps1` gained an outcome-field
parameter and an evidence fingerprint. Status and the contract for the owning OSes:
`mkt/gt/STATUS.md`.

---

## 2. Cost model

| Phase | Marginal per run | Standing | Notes |
|---|---|---|---|
| 1 | $0 | $0 | Plumbing only |
| 2 | ~$0.05-0.10 (est) | — | Reflector Sonnet + Curator Haiku; playbook rides the cached prefix |
| 3a | scales with agents wired | — | Same per-run shape as Phase 2 |
| 3b | $0 | $0 | Reach is no-API-fee by design |
| 4 | — | ~tens of $ per pass | Replayed, not re-executed |

Fleet-wide estimate at current cadence: **$20-40/month**. Every figure above is an estimate
until the Phase 2 pilot produces a measured number. Given the monthly spend limit was hit
twice in August, the pilot exists specifically to replace these estimates before the layer
goes fleet-wide.

**Routing (CLAUDE.md Sec.8).** All three new workloads are **Class A** — reflection and
curation read agent output carrying prospect PII and Alt. Ego source. None are open-lane
eligible.

| Workload | Route | Effort |
|---|---|---|
| Curator (mechanical merge) | Haiku | low |
| Reflector (analysis) | Sonnet 5 | medium |
| GEPA judge / verify | Opus 5 | high |

---

## 3. Non-goals

Explicitly out of scope, so nobody builds them by drift:

- **A second memory layer.** Playbooks hold *craft* — how to do the job. Facts about the
  world stay in the wiki; facts about Kenneth stay in `memory/`. This is the same boundary
  that got `claude-mem` rejected, and it holds here.
- **A `learning/` directory.** The layer already lives under `bin/loops/`
  (EVAL-STANDARD.md, lessons/, rubrics/, gates/, reflect-*.ps1). Adding a parallel tree
  would fragment it. Everything in this spec extends what is there.
- **Installing the ACE framework.** Port the curator; do not adopt the Python harness.
- **Any Agent-Reach cookie lane.** Not in this build, not later without a separate decision.
- **Unattended self-modification.** No phase permits an agent to commit a change to its own
  definition.
- **RL / fine-tuning.** No GPU, no weight access, Class A. Not reachable.

---

## 4. Sequencing and the one rule

```
Phase 1  ---> Phase 2  ---> Phase 3  ---> Phase 4
(signal)     (curate)      (cover)       (optimize)
```

Strictly serial. **The rule: no phase starts until the phase below it has produced a
measured result, not a green checkbox.** The failure mode this spec exists to prevent is a
four-layer learning stack that looks complete and is receiving nothing — which is precisely
the state the fleet is in today, twice over, and which is invisible until somebody checks a
file size.

Phase 1 acceptance is therefore the only gate that matters right now. Everything else is
downstream of a non-empty `performance.jsonl`.
