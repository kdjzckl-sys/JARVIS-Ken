# The [MKT] market-evidence bridge

Built 2026-10-08 by ANVIL (forge), on the brief `inbox/routed/2026-10-08-mkt-learning-bridge.md`.
Class C: **no model call anywhere in this folder or in `reflect-mkt.ps1`.**

## Why

The marketing agents (ferrari, midas, pagani, aston) learn from `bin/loops/lessons/<agent>*.md`,
which they read as HARD CONSTRAINTS. Until today every lesson there was judge-taste: what an
LLM judge liked, not what worked. Meanwhile PRISM's labs measured what actually wins on other
accounts and wrote it to files no agent opens. That is the LEARNING-SPEC 08-16 read-side bug
again: signal in files nobody reads.

## Three evidence tiers, enforced in code (`lib/ledger-lib.ps1`)

| tier | tag | source | writer |
|---|---|---|---|
| 2 | `[GT]` | our own outcomes: booked calls, signed-in beta starts | `reflect-gt*.ps1` via `curate.ps1 -FromGt` |
| 1 | `[MKT]` | gated market labs: other accounts' posts, reach vs each account's own median | `reflect-mkt.ps1` via `curate.ps1 -FromMkt` |
| 0 | (none) | judge-taste: what the rubric rewarded | `reflect.ps1` via `curate.ps1` |

- A higher-tier CONTRADICT retires a lower-tier lesson outright: `[GT]` retires `[MKT]` and
  judge-taste; `[MKT]` retires judge-taste.
- A lower tier can never CONTRADICT, RETIRE or REVISE a higher one. Before 2026-10-08 a
  judge-taste RETIRE could silently delete a `[GT]` lesson; it is now refused.
- Over the 12-lesson cap the higher tier survives first. The `[MKT]` slot budget
  (`mkt_max_per_ledger`, 4) keeps market lessons from evicting all the craft.
- A lesson ground truth retired is never re-added by a lab re-run. A lesson the bridge itself
  parked (held, below gate, outranked) comes back with its old id when its cell is admitted again.

Proof: `bin/tests/test-mkt-precedence.ps1` (scratch ledger, 24 assertions, never touches a live one).

## The pipeline

```
os/altego/showcase-lab/lessons.json ----\
os/altego/startup-reels-lab/hypotheses.json --> mkt/extract.py --> reflect-mkt.ps1 --> curate.ps1 -FromMkt --> lessons/{ferrari-content,midas-briefs,pagani-briefs}.md
   (+ the lab's own evaluate(), >100x dropped)     (gate, holds,      (route, rank,        (single writer,
                                                    exclusions)        top 4, deltas)        budget, precedence)
```

A cell becomes `[MKT]` only if it passes the lab's own gate AND the bridge gate
(`mkt-bridge.json` `gate`): n >= 5, >= 3 accounts, comparison side n >= 5, P(direction) >= 0.90,
and the drop->100x sensitivity check holds (P(direction) >= 0.80 and n >= 5 with >100x posts
dropped). The showcase lab runs that check itself and says FRAGILE; the startup-reels lab does
not, so `extract.py` imports the lab's OWN `analyze.py` read-only (bytecode off) and re-runs its
`evaluate()` with >100x posts dropped. A re-implementation would drift the first time PRISM
touches the lab.

Never `[MKT]`: FRAGILE cells, anecdotes (n < 5), cells below either gate, config exclusions,
cells judged on our own posts (that is `[GT]`), and anything that conflicts with a standing
Kenneth preference. Those are **held** and listed in `REPORT.md` and the morning brief.

Each `[MKT]` lesson carries its evidence inline and a stable key (`mkt-key=srl:H01`), so a lab
re-run REVISEs (new numbers, same id) and REINFORCEs (n grew) instead of duplicating; a flipped
cell is RETIREd and re-ADDed. Phrases are keyed `<key>|<direction>`, so a flipped cell can never
inherit a sentence that states the opposite of its evidence.

**No-op when unchanged.** `extract.py` fingerprints every input (lab outputs, the startup corpus +
analyzer, the config, both scripts). A ledger whose `<!-- mkt-fingerprint -->` matches is not
touched at all. A lab that errors moves none of its keys and the fingerprint is not stamped,
so the next pass retries.

## Files

| file | what |
|---|---|
| `mkt-bridge.json` | gate, budget, routing (`targets` -> fields), phrases, exclusions, **holds** |
| `extract.py` | read side; prints one JSON document; writes nothing |
| `../reflect-mkt.ps1` | deltas -> `curate.ps1 -FromMkt`; writes `REPORT.md` only when it changes |
| `REPORT.md` | held-for-Kenneth list, what is in each ledger, queued cells, hypotheses, source health |
| `gt-adapt.py` | read-only `[GT]` adapters for own outcomes outside `areas/content/` |
| `gt/*.jsonl` | derived `[GT]` stores (a regenerated VIEW, never a log; no prospect names) |
| `gt/STATUS.md` | per-source `[GT]` wiring status + the contract the owning OS must meet |

## Holds: how Kenneth rules

Edit the hold's `status` in `mkt-bridge.json`: `held` (default, surfaced) / `cleared` (the market
rule is written on the next nightly pass) / `upheld` (the preference wins and it stops being
surfaced). Editing the config changes the fingerprint, so the next pass re-applies with no other step.

## Runs

Nightly, inside the existing `JARVIS-Reflect-All` task (`reflect-all.ps1` lane 0): `gt-adapt.py`
first (capture before reflect), then `reflect-mkt.ps1`, then the `[GT]` reflectors, so ground
truth can overrule a market lesson the same night. No new scheduled task.

```
powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\reflect-mkt.ps1 [-WhatIf] [-Force]
python -I -B bin\loops\mkt\gt-adapt.py [--check]
powershell -NoProfile -ExecutionPolicy Bypass -File bin\tests\test-mkt-precedence.ps1
```

## Not here, on purpose

- **No Alt. Ego lab ever feeds aston.** `reflect-mkt.ps1` refuses any target named `aston*`,
  independent of config.
- **`os/auctus/inbound/market/` is not a source.** It measures how common a firm PRACTICE is
  ("5/8 buyer firms qualify on a free call"). Prevalence is not performance.
- **No `[MKT]` for aston yet.** No Auctus market lab measures post performance; one would need
  the same gate (own-median reach, n, accounts, sensitivity) before it could feed `[MKT]`.
