# COVERAGE — why each loop does or does not learn

Read by `coverage.ps1`. One `### <loop-or-agent>` section per exemption; the text
under it is the written reason that turns an unexplained **GAP** into a recorded
**exempt**.

The rule from LEARNING-SPEC Phase 3a: *every production loop in `configs/` either has
a ledger or a written reason it does not.* An exemption is fine. An unexamined gap is
not — an unexamined gap is how a learning layer reads as "covered" while receiving
nothing, which is the failure the whole spec exists to end.

Three parts are checked per loop:

| Part | What it is | Why a loop might not need it |
|---|---|---|
| **rubric** | `rubrics/*.rubric.json`, scores a judgment | The loop's gate is deterministic (build, typecheck, tests). There is no prose to score. |
| **ledger** | `lessons/*.md`, the craft playbook | Rare. Almost any repeated judgment accumulates craft. |
| **store** | `areas/**/performance.jsonl`, real outcomes | The lane has no independent downstream check yet, or it does not run. |

**Wiring a dead lane is worse than leaving it unwired.** A 0-byte store reads as
coverage in every report and teaches nothing. That is why `hermes-mail` is
deliberately absent (its triage store has held one file since 2026-06-10) and why
`lambo` is exempt below rather than wired to a circular signal.

## The three loops with NO section here, on purpose

`altego-content`, `auctus-content` and `auctus-content-quality` report a **GAP
(store(empty))** and are deliberately left un-exempted. All three have a rubric and a
ledger; all three write to a `performance.jsonl` that has been 0 bytes since
2026-07-28. That is the single open item in LEARNING-SPEC Phase 1, and it is the one
thing in this layer that **cannot be closed by writing code** — a row asserting a post
that may not have happened is the one thing the phase forbids.

Writing an exemption for them would make the report clean and make the blocker
invisible. The report is supposed to keep pointing at it until Kenneth posts and runs
`/posted`.

---

### altego-mobile

**stark build loop — rubric exempt, store exempt.** The gate is a build: it typechecks,
compiles and smoke-tests, and it is already fail-closed. A taste rubric would score
prose that does not exist, and `docs/token-optimization.md`'s cheapest-route rule says
a deterministic check beats an LLM judge whenever one exists. Ledger: `altego-beta.md`.
No outcome store because the outcome IS the gate result, already recorded by
`loop-health.ps1` — a second copy in `performance.jsonl` would be the same fact twice,
and two stores of one truth drift.

### propsignal-enterprise

Same as `altego-mobile`. stark build loop, deterministic gate, ledger
`propsignal-enterprise.md`.

### rev-engine

Same as `altego-mobile`. stark build loop, deterministic gate, ledger `rev-engine.md`.

### wall-street-os

Same as `altego-mobile`. stark build loop, deterministic gate. **Ledger genuinely
missing, and now explained rather than assumed:** it has no goal file in `goals/`, so
`reflect-all.ps1` lane 2 never sees it. It gets a ledger when it gets a goal with an
`artifact:` field. Recorded here so it is not mistaken for a deliberate exemption.

### reflect-all lane 2 was covering nothing (found 2026-08-16)

Not a loop, but it belongs here because it silently broke the whole operational lane.

`reflect-all.ps1` lane 2 iterates active goals and processes any that declare an
`artifact:` field. **Zero goals declared one.** The lane has therefore processed nothing
since it was written — the `for` loop ran, matched nothing, and printed nothing, so it
looked identical to a lane with no work. This is the fourth inert mechanism found in this
build, after three inert cron installers.

Fixed by adding `artifact:` to the two active goals that have a real prose artifact and
are not already covered elsewhere: `career-pipeline` -> `areas/career/apply-queue.md`,
`network-outreach` -> `JARVIS/wiki/raw/agents/extro`. The other four active goals are
deliberately left without one: `auctus-content` and `auctus-content-quality` are already
lane 1 (aston), `auctus-pipeline` is a dyno decision lane whose output is JSON with no
prose to distill, and `ultralearning`'s owner (ford) is covered by lane 1c.

### ultron

**Security-audit loop — rubric exempt.** Ultron's output is a ranked findings list
against OWASP/RLS/secrets criteria that are already enumerated and fail-closed; a
taste rubric scoring how well an audit reads would optimize the wrong axis, and per
CLAUDE.md Sec.8 a judge/verify workload is exactly where a rubric adds least.
**Store:** the honest ground truth is "did a finding Ultron raised turn out to be real,
and did a surface it cleared later break". That is genuinely valuable and not yet
wired — it needs a resolver reading deploy outcomes. Named as an open gap, not an
exemption.

### inbox

**inbox-processor routing loop — store is the real gap.** Its judgment (route this
item to X, or leave it for Kenneth) has clean binary ground truth: did Kenneth move it
afterwards. That is the same shape as clipper's ingest verdict and it should be wired
the same way, via `gt-write.ps1`. Open gap, not an exemption. No rubric: routing is a
classification, not a piece of writing.

### network-outreach

**extro outreach loop — store exempt for now.** Every extro message is sent BY HAND by
Kenneth; nothing in the system observes the send, so a store would sit pending forever
and nag him about messages he may never have sent. This is the same "no automatable
promotion event" problem the content lanes have, and it gets the same answer when one
exists: a one-step register at the moment of action, not a store that waits. Rubric:
drafting quality could use `nissan-draft.rubric.json`; not wired, low priority while
the outcome half is missing.

### auctus-pipeline

**dyno routing loop — rubric exempt.** A routing verdict is a deterministic gate, not
prose; there is nothing for a taste rubric to score. Ledger `dyno-routing.md` is
created by `reflect-gt-decisions.ps1` on its first emit — the lane is at 3 upheld /
0 overruled, correctly below the floor, so no ledger file exists yet. That is the
fail-safe working, not a gap.

### bmw

**Sourcing loop — rubric exempt**, same reason as `auctus-pipeline`: the five-field
sourcing gate is deterministic. Store 860 rows, ledger `bmw-sourcing.md` with the
first two `[GT]` lessons this repo has emitted. Fully covered on the two parts that
apply.

### career-pipeline

**hunter sourcing loop — rubric exempt**, same reason as `bmw`: the eligibility call is
a verification gate, not a piece of writing. Store wired 2026-08-16 by `gt-hunter.ps1`
(43 rows, 4 measured). Ledger `hunter-sourcing.md` is created by
`reflect-gt-decisions.ps1` on first emit; the lane is at 4 upheld / 0 overruled, below
the floor, so it correctly has not written one.

### studio-content-engine

**pagani loop — rubric reuse now WIRED (2026-08-16).** `ferrari-content.rubric.json` is
the declared reuse target (EVAL-STANDARD.md) and `reflect-all.ps1` lane 1c now runs it
against `JARVIS/wiki/raw/agents/pagani/`, writing `lessons/pagani-briefs.md`. Ledger
`studio-content-engine.md` also exists. Store is the shared `areas/content/altego` lane,
which is empty until Kenneth posts — same blocker as every content lane, not solvable in
code.

### the six rubric-reuse agents (mercedes / bugatti / spotter / vision / midas / pagani)

Wired 2026-08-16 into `reflect-all.ps1` lane 1c. All six write real briefs to
`JARVIS/wiki/raw/agents/<agent>/`, so the rubric has something to score. They get rubric
+ ledger (`lessons/<agent>-briefs.md`); the outcome-store third is the verify-claims
wiring and is still open.

**They are NOT given loop configs.** These agents are dispatched on demand, not looped,
and standing up six autonomous loops to satisfy a coverage checkbox would add scheduled
burn for nothing.

**Cost is ~$0 on an idle night.** `reflect.ps1` fingerprints the last artifact it
reflected (name + size + mtime) and no-ops without a model call when nothing is newer.
These six produce a brief every few days, so most nights all six skip for free. Without
that guard this would have been six standing Sonnet calls a night to re-read unchanged
files and correctly answer NONE.

**Every new brief is reflected, not just the newest (fixed 2026-08-19).** Until then the
pass took `Sort-Object LastWriteTime -Descending | Select-Object -First 1`, so an agent
that wrote two briefs between nightly passes had all but the newest **silently dropped
and unreachable forever** — vision lost its 08-17 shadcn dossier that way. The mtime tail
of the stored fingerprint is now a **watermark**: everything above it is reflected,
oldest-first, and the mark advances only as far as the last artifact actually processed.
`-MaxArtifacts` (default 3) caps spend per invocation and **defers** the remainder to the
next pass rather than jumping over it; deferred names are printed, never silently cut.
`-MaxArtifacts 0` is therefore a zero-cost dry run that lists exactly what would be taken.
The watermark deliberately does **not** reach backwards — briefs older than the mark that
were never reflected stay unreflected; point `-Artifact` at an exact path to pull one in.

### lambo

**Deliberately NOT wired, and this is the interesting one.** lambo's judgment is deal
prioritization (the 0-100 work-rank). The obvious outcome — "a high-ranked deal
advanced a stage" — is **circular**: the rank decides which deals Kenneth works, so
advancement is caused by the verdict rather than evidence about it. That is precisely
the rule LEARNING-SPEC already rejected for dyno ("verified lead reached contacted ->
gate was right"). The non-circular alternative needs volume that does not exist yet:
860 deals but only 1 at proposal. Wiring it today would produce a store that is either
circular or empty. It gets wired when the funnel has stage-change volume at the far
end, and the rule will be distributional (advance rate by rank band), not per-deal.

### the [MKT] market-evidence lanes (2026-10-08)

Not loops, so they get no row in the table; `coverage.ps1` prints them in their own section
and adds an `MKT` column per loop. Each lab output is checked for age only (no parse): older than
`lab_stale_days` (30) reads **STALE**, absent reads **MISSING**, so a lab that stops feeding is
visible instead of fossilising in the ledgers. The held-for-Kenneth count and the `[GT]` adapter
state go into the morning brief via `-Markdown`. Neither fails `-Strict`: a stale lab is a
prompt to re-run it, not a broken loop.

### hermes-mail

**Deliberately NOT wired**, carried over from Phase 1. Its triage store holds one file
dated 2026-06-10. The lane does not run; wiring it produces another 0-byte store and
another false sense of coverage. It gets wired when it runs.
