# Training — living plan & log

Owner area: **health** · Coach agent: **bolt** (`/dispatch bolt`)
Current block: `JARVIS/wiki/raw/agents/bolt/2026-07-13-recomp-aesthetic-power-variants.md`
Superseded: `JARVIS/wiki/raw/agents/bolt/2026-07-11-recomp-aesthetic-power-revision.md` (same block, pre-variant format — history); `JARVIS/wiki/raw/agents/bolt/2026-07-11-recomp-hybrid-baseline.md` (baseline — history)

This file is JARVIS attention state — the *living* view bolt programs against. bolt writes the durable program briefs to the wiki; this file holds current stats, the block at a glance, and the log Kenneth updates. bolt reads it every run for continuity.

---

## Current state (update as it moves)

| Field | Value | As of |
|---|---|---|
| Bodyweight | 170 lb | 2026-07-11 |
| Bodyfat | ~15–20% | 2026-07-11 (estimate) |
| Target | 160 lb @ 10–12% BF | — |
| Phase | **cut / recomp** — maintain power, don't chase vertical PR | 2026-07-11 |
| Block | Recomp — aesthetic-power revision (V-taper bias on the athletic base) | started 2026-07-11 |

## Weekly template at a glance

| Day | CNS | Gym | Court / Speed / Jumps |
|---|---|---|---|
| Mon | HIGH | Heavy lower (after jumps) — no added volume | Dunk/jump session (fresh) + light shooting |
| Tue | MOD | Upper strength (incline-tilt, wide pull) + delt/arm finisher | Sprints (accel) + heavy handles / arsenal |
| Wed | LOW | Lower hypertrophy (light — valve) + **core block** | Court-heavy skill: P&R, traffic finishing, floaters, rip-through pull-up |
| Thu | HIGH | Lower power/plyo (after sprints) — no added volume | Sprints (max-velocity) + catch-shoot / off-ball |
| Fri | MOD | **V-taper hypertrophy** (delts priority, upper chest, lat width, traps/carry, arms) | Defense + finishing + rebounding |
| Sat | LOW | Optional light upper pump (delts/arms — only if fresh) | 5v5 live application + IQ + film |
| Sun | OFF | — | Mobility (incl. thoracic) + optional shooting + sleep |

**Tally:** gym 5 (+ optional Sat pump) · court 6 · sprints 2 (Tue/Thu) · dunk 1 (Mon).
**Physique bias:** shoulder-to-waist V-taper — lateral delts 3×/wk, upper chest, lat width, upper-back density/traps for presence, anti-extension core (no waist-widening side work). Legs/posterior chain unchanged. The cut reveals it; ~50% of the outcome is nutrition.

## Nutrition targets (cut phase)

~2,600–2,700 kcal · protein 180–200 g · carbs ~300 g+ · fat ~70 g · ~0.5 lb/wk loss.
Adjustment: losing >0.75 lb/wk → +150 kcal carbs; stalled 2+ wk → −150.

---

## Log

<!-- Kenneth logs here: date | bodyweight | session | key loads / notes. bolt reads this on /dispatch bolt progress. Do not fabricate entries. -->

_(empty — first entries go here)_

### Readiness-variant log (auto)

The cockpit **/train** tab writes which High/Moderate/Low variant Kenneth picked each day to `training-log.csv` (`date,day,intensity,block`). bolt reads that CSV on `progress` mode for autoregulation (a run of Low days = under-recovering; Highs holding = room to progress). The tab does the logging; bolt only reads it. For the three tap-to-pick options to appear, the current block must be programmed in the variant format (each training day carries `### High` / `### Moderate` / `### Low`) — re-run `/dispatch bolt program` to regenerate this block in that format.
