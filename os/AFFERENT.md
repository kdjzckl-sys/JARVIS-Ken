# The afferent layer — constitution

What separates an AI-native OS from a Claude wrapper, how this repo measures the
difference, and what each of the five has to do to cross the line.

Instrument: `os/afferent.py` (Class C). Companions: `os/registry.py`,
`os/health.py`. Upstream spec: `bin/loops/LEARNING-SPEC.md`.

---

## The distinction

A fleet generates two kinds of data.

**Efferent** — what it produced. Dispatches, briefs, drafts, scored leads,
decision rows, rendered reels. This repo is rich in it: 2,489 dispatches in the
last 30 days (`os/health.py`).

**Afferent** — what came back. Did the lead reply. Did the post get seen. Did the
gate hold. Did the call book. This is the only data that can teach an agent
anything, because it is the only data whose causal origin is outside the system
being trained.

First pass, 2026-09-17, 30-day window: **1,586 decision rows. 329 carried a
label. 64 of those came from outside this repo — all 64 from a single store, and
that store was mined out of old prose rather than collected.** Run the instrument
for the current numbers rather than trusting this paragraph.

A stack with abundant efferent data and no afferent data is a wrapper. Not
because it calls Claude — because no information about the world enters it. The
model is then the entire product, the product is exactly as good as the model,
and it does not improve with use. **Wrapper is a data property, not a model
property.** You cannot prompt your way out of it and you cannot buy your way out
of it with a better model.

The three tests an OS has to pass:

1. **A private dataset** that grows with use and that no model has.
2. **A closed loop** where outcomes change future behaviour *mechanically* —
   weights, ranks, gates — not merely as prose pasted into the next prompt.
3. **Model-independence.** Swap the model and the accumulated data still carries
   more of the quality than the swap costs.

---

## Why the instrument counts provenance, not fill rate

A `status: measured` column answers *was a label written*. Everyone then reads it
as *did we learn something true*. Those are different questions and in this repo
they gave opposite answers.

The healthiest-looking store in the fleet — `areas/learning/bmw/performance.jsonl`
— is 99.9% measured, 1,104 of 1,105 rows. Every one of those labels has
`outcome_source: dyno-heuristic-gate`: a sibling agent's verification gate, in
this repo, deciding whether it liked the lead. bmw is being graded on whether
dyno approved of it, not on whether the lead ever booked a call. That is one
model checking another and filing the result as ground truth.

So `afferent.py` splits every count by provenance, and **a proxy label is never
added to an external one.** The provenance table at the top of the script is the
load-bearing declaration in the file. Adding a source to `EXTERNAL` is a claim
about causality; make it deliberately.

## Why it counts class balance

A resolved set that is 100% one class carries zero bits no matter how large it
is. Outside bmw, every resolved label in the fleet is a `1`.

The reason is structural, not lazy. A winner leaves an artifact to point at — a
wiki page, a role file, a cleared gate. A dud leaves silence. Silence has to be
collected on purpose or the dataset teaches that everything works.

This is also why the reflection loops have never fired. `reflect-gt.ps1` requires
at least 2 winners **and** 2 duds before it will emit a `[GT]` lesson. Every lane
but one hits the winner bar and never the dud bar, so the scripts run on schedule,
find a single-class set, and silently no-op. `bin/loops/lessons/hunter-sourcing.md`
does not exist on disk — the loop that would create it has no-opped every run
since it was wired.

## The gate asymmetry

Every loop gate in this repo thresholds on production: minimum roles sourced,
minimum drafts written, minimum contacts added, minimum reels rendered. **Not one
gate anywhere requires that something came back.**

A fleet gated on volume runs green forever and learns nothing. The gates are
measuring the efferent side because the efferent side is the side that is easy to
count.

---

## The one loop that is genuinely closed

Worth naming before the rest of this reads as an indictment. `bin/loops/lessons/`
is a real AI-native loop and it is the template for everything else here: the
agent acts, `eval-gate.ps1` judges the artifact against a rubric, `reflect.ps1`
distils what won into a lesson file, and the next iteration's prompt template
reads that file **as a hard constraint** before writing a word. Act → judge →
reflect → constrain → act. Nothing about that design is missing.

Two caveats keep it honest. The judge is an LLM grading an LLM, so it measures
consistency against a rubric, never reception — it is `judge-rubric` in the
provenance table, a proxy, and it cannot tell you a post landed. And 18 of the 20
lesson ledgers have never received a single usefulness vote: of 29 `helpful` marks
across all 83 lessons, 28 are in `bmw-sourcing.md`. The loop that decides whether
a lesson was worth keeping is itself only running in one lane.

So the architecture is not the problem anywhere in this repo. Input is.

## The verdict scale

`afferent.py` scores each OS over a trailing window:

| verdict | rule | meaning |
|---|---|---|
| **WRAPPER** | 0 external labels in window | nothing about the world reached this OS; nothing it does can improve with use |
| **INSTRUMENTED** | external labels arrive, but single-class | reality gets in; there is still nothing to fit |
| **LEARNING** | external labels, both classes present | the loop can close |

A proxy label's class balance never rescues an `INSTRUMENTED` score. Padding one
side with a sibling agent's verdicts is not a negative class.

---

## The north-star precondition

Checked before any store is, because it is upstream of all of them: **can the OS
read its own metric off a machine-readable file today?**

| OS | north star | state |
|---|---|---|
| auctus | qualified calls / week | **COMPUTABLE** — `deals.json` + `log.csv` |
| altego | Instagram reach | STATED — the manifest names a number, no file holds a series |
| career | live recruiting conversations / week | PROSE |
| forge | verified increments · zero P0/P1 escapes | PROSE |
| self | non-negotiables held / week | PROSE |

Three of five manifests carry `"current": null` — the OS cannot state its own
number. **An OS that cannot state its metric has nothing a loop could optimize
against**, so no feedback loop is even definable for it. This is a prerequisite,
not a nice-to-have.

---

## The ownership bug this surfaced

`areas/learning/` is declared, wholesale, to **Self OS** — the one OS with a
vacant-then-acting chief of staff and **zero autonomous loops**. Its contents are
the decision logs of four other OSes: bmw/dyno/intent are Auctus's, hunter is
Career's, reels is Alt. Ego's, clipper is the kernel's.

`registry.py check` passes on this, because the path is declared exactly once and
nothing is orphaned or double-claimed. The check is correct and the arrangement
is still wrong: the fleet's entire learning layer is parked in the OS that runs
nothing on its own. Nobody owns making it fire, and it does not fire.

`afferent.py` carries an `OWNER_OVERRIDE` table recording the real owner of each
store. That table is a bug report, not a fix. The fix is to move the declaration.

---

## What each OS needs

The finding that matters most: **for three of the five, the blocker is not
engineering.** The machinery is built, wired, tested, and starved. What is
missing is an act — post the thing, send the thing, answer six questions.

**auctus — LEARNING, barely.** The only OS over the line, on the strength of one
store: `areas/sales-trainer/ground-truth/calls.jsonl`, 99 real call dispositions
with a genuine negative class (44 voicemail, 29 gatekeeper, 2 not-interested, 1
conversation). It is also the only store in the fleet that was *mined out of
prose* rather than collected — 98 of 99 rows recovered archaeologically from
pipeline notes. Which proves the signal is being generated and thrown away at the
point of production. Capture dispositions at dial time (`/api/dial/disposition`
already exists) and stage transitions as typed rows, and Auctus compounds.

**forge — the cheapest fix in the fleet, and the only one with no human
dependency.** A gate either passed or it did not. That is external reality, it is
free, and it is already produced on every loop iteration — `.loops/` holds **203
gate runs, 96 of them in the last 30 days**, each writing its verdict as prose
into a `.log` and into no store at all. The negative class already exists: stark's
smoke gate alone is 8 GO / 3 NO-GO. Nothing parses any of it.

Three formats, no shared schema — the same failure class `os/README.md` already
names for the seven writers of `runtime/agent-usage.log`:

```
stark   SMOKE GATE: GO   (all loopable code green)      <- reality, free
aston   eval-gate: PASS - score=83.2/82 [hook=78 ...]   <- judge rubric, proxy
extro   people=339/20 draftsToday=0/2                   <- volume, efferent
dyno    106 verified-dialable / target 100 [OK]         <- volume, efferent
```

Read that block as the whole audit in four lines. One gate measures reality. One
measures an LLM's opinion of an LLM. Two count output and call it health. Forge is
the proof case: if Forge is not AI-native, it is neglect, because nothing here is
waiting on Kenneth. Normalize the verdict line, parse the 203 runs into rows, and
Forge crosses to LEARNING today.

Two things make Forge's position worse than the table suggests, and both are
one-line fixes.

**The eval-gate computes a quality score and throws it away.** 56 scored runs on
`auctus-content-quality`, 2026-07-30 to 2026-09-16, each producing
`score=83.2/82 [hook=78 specificity=92 psychology=80 voice=85 cta=75]` — five
dimensions, seven weeks, into a UTF-16 log and nowhere else. `eval-gate.ps1` never
writes the score back to `runtime/agent-usage.log`; the ledger records that a judge
call happened, what it cost, and `status=ok`, and not what it decided. Of 2,848
ledger lines across 27 schema shapes and 16 writers, **no row anywhere carries a
quality or outcome field.** `status` means the process exited 0, never that the
output was any good.

Parsed out of the logs by hand, those 56 scores oscillate 80.0–89.1 against a
threshold of 82 with no improving slope. That is the most useful number in this
document: the one genuinely closed loop in the fleet has been running for seven
weeks and shows **no measurable learning curve.** Capture the score properly
before concluding anything from that — a series you had to reconstruct by hand is
not a series you were watching.

**Forge's north star cannot be computed at all.** "Zero P0/P1 escapes" has **715
severity findings — 303 P0, 412 P1 — living as prose in 45 ultron briefs**, zero
structured rows, and no `escaped_to_prod` field anywhere. There is no way to ask
"how many P1s this month" without re-reading 45 markdown files. And `/predeploy`,
the standing gate, has run at most twice on record.

**The ultron loop has never fired.** `bin/loops/configs/ultron.loop.json` is
declared and wired; no `.loops/ultron/` directory has ever existed. Forge's own
gate loop has zero recorded runs. The OS that owns the gate is the OS not running
it.

**altego — blocked upstream, twice.** The Instagram connector is built
(`jarvis-mcp-instagram/`, `instagram_media_insights` — its own tool description
calls itself "the ground truth the reels learning layer has been missing"). It is
called by nothing outside its own tests, and `INSTAGRAM_ACCESS_TOKEN` is not
configured. Behind that: **0 reels posted.** Meanwhile `bin/reels/shortlist.py` →
`post-order.py` is a genuinely closed loop whose only input is text metrics that
another script in this repo computed from the reel's own copy. A closed loop with
no external input is a closed loop around nothing.

**career — the most expensive wrapper.** 693 runs, 59% of imputed 30-day spend,
more than Auctus and Alt. Ego combined. 248 contacts, 0 first touches. ~77 alumni
asks, 0 sent. 109 role files, 1 applied. Zero replies, interviews or conversations
recorded as data, ever. The afferent channel for this OS is a reply, and a reply
requires a send. No instrumentation can be built ahead of that.

**self — the cheapest data in the fleet and the only one that cannot be
backfilled.** Six booleans a day. Zero of the six non-negotiables has ever been
recorded as a structured series. The north star has no data behind it at all.
Note the shape of the daily note over the last 28 days: the two sections a machine
writes are 28/28 full; the four Kenneth writes are 1-2 of 28. The
acting-CoS decision (`decisions/2026-09-17-chairman-acting-cos-career-self.md`)
knowingly left this open — "if Kenneth stops writing daily notes, this cover reads
as no data." It already does.

---

## The order to build in

Ordered by human dependency, not by importance. Everything that needs only code
goes first, because everything that needs an act can stall indefinitely and the
fleet should not be idle while it does.

0. **forge, one line.** `eval-gate.ps1` already calls `Invoke-ClaudeLedgered`
   (line ~155) and then parses the judge's score twenty lines later at step 5.
   The ledger gets cost, lane and `status=ok`; the score is never written back.
   Cost invisibility was fixed on 2026-08-17 and the fix stopped at spend. Write
   the score and the five dimensions onto the ledger row and you have a live
   quality series from the next run, instead of reconstructing one by hand.
1. **forge** — parse `.loops/` gate verdicts into rows. Code only, data already
   exists, 203 runs waiting, negative class present. No one is blocked on it.
   While you are there: `bin/loops/configs/ultron.loop.json` is declared and has
   never produced a run directory. Forge's own gate loop has never fired.
2. **auctus** — capture call dispositions at dial time rather than mining them
   out of prose later, and write stage transitions as typed rows. The proof that
   this works is already in the repo: 99 mined rows are the fleet's only real
   dataset. Mostly code; the act is small and already habitual.
3. **self** — six booleans a day. Lowest data cost in the fleet, highest
   discipline cost, and the only signal that cannot be reconstructed later. A
   call log can be mined out of old notes; a night's sleep cannot.
4. **altego** — configure `INSTAGRAM_ACCESS_TOKEN`, then post. The connector is
   built and the ingest path is one cron. Blocked on publishing, not on code.
5. **career** — blocked on sending. No instrumentation can be built ahead of a
   first touch, and there have been zero across 248 contacts.

The uncomfortable part, stated plainly: three of the five are not engineering
problems. The machinery is built, wired, tested and starved. Whether they become
AI-native is an operator question, not an architecture one.

## Using it

```bash
python os/afferent.py                # all five + kernel, 30-day window
python os/afferent.py --days 90
python os/afferent.py --os auctus    # one OS, every store listed with provenance
python os/afferent.py --stores       # the raw store table
python os/afferent.py --strict       # exit 1 if any OS scores WRAPPER
```

Class C throughout — no model, no key, no network, no cost.

---

## What this layer is not

It is not a second learning spec — `bin/loops/LEARNING-SPEC.md` still owns how an
agent gets better. It is not a place to put state. It does not judge model choice;
that is the Routing Council's.

It answers one question, on a cadence: **did reality reach this OS, or did we
spend a month talking to ourselves?**
