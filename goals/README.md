# Goals layer

This is where Kenneth sets what the autonomous fleet grinds on. Each `*.md` file
(other than this one) is ONE goal-stream the nightly goal-runner drives until its
gate passes — or it stalls/caps and escalates. The HUD `/dash` front page reads
these files to show overnight progress.

**To change a goal:** edit the file (or tell JARVIS). That's the whole interface.

## File format

```
# Goal: <one line — the outcome>
owner: <agent codename>        # who the loop runs (must be a loopable agent)
verify: <agent codename>       # optional QA/gate agent (e.g. ultron)
gate: <how "done" is decided>  # a command that exits 0, OR "checklist" (all boxes checked)
status: active | paused | blocked | done
review: weekly | once          # weekly = re-opens its checklist each week
- [ ] concrete objective
- [x] done objective
```

## Retiring a done goal (check it off / remove it)

When a goal's loop is finished, retire it so it stops re-evaluating every night and
drops off the HUD. `bin\loops\goal-reap.ps1` does this — it stamps `status: done` +
`completed: <date>` and moves the file to `goals/done/` (both the goal-runner and the
HUD read `goals/` non-recursively, so archived goals vanish from the active set).

```
# see what's finished and would be retired (dry-run, no changes):
powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\goal-reap.ps1

# retire every goal whose gate is green:
powershell ... -File bin\loops\goal-reap.ps1 -Apply

# manually check one off even if its gate isn't green (parked on your hands, e.g. keys):
powershell ... -File bin\loops\goal-reap.ps1 -Only propsignal-enterprise -Force -Apply
```

Auto-retire only fires on `status: active` **`review: once`** goals whose gate is truly
green — `review: weekly` streams are recurring (they re-open weekly) and are NEVER
auto-reaped. It uses the SAME gate check as the runner (shared
`bin\loops\lib\goals-lib.ps1`), so the two never disagree. `-Force` (requires `-Only`)
is the manual override for goals that are "done" in your head but blocked on something
only you can do. Archived goals live in `goals/done/` if you ever need to reopen one
(move it back + set `status: active`).

**This runs nightly automatically.** The `JARVIS-Goal-Runner` task (daily 02:00) runs
`goal-runner.ps1 -Live -Reap` — it drives every active goal toward its gate, then reaps
any `review: once` goal that crossed the line in the same pass. You never have to run
`goal-reap` by hand unless you want to force-retire a parked goal early.

## The stuck-loop circuit breaker

A checklist item only Kenneth can finish (an API key, a paid account, a physical device)
can never be checked off by the loop. The agent does exactly what it's told — notes the
blocker and stops — but the box stays unchecked, so it is still the FIRST unchecked
objective tomorrow night, and the night after.

This actually happened: `propsignal-enterprise` logged **24 halt markers across 15
re-dispatches** (2026-06-30 → 07-04), each one re-reading the same secrets file, finding
the same nothing, and spending one of the goal's 8 nightly iterations to do it.

The runner now counts `HALT CONFIRMED` / `LOOP HALT` / `BLOCKED` markers written into a
goal file **within the last 14 days**. At 6 or more it refuses to drive that goal and says
so loudly. The window matters — halt history is append-only, so counting all of it would
condemn a goal that has since been unblocked.

When it trips, there are exactly two correct fixes:

1. **Supply what it's blocked on** (the key, the account) — then the markers age out of the
   window on their own and the goal resumes.
2. **Demote the box to a plain bullet** under a `## Kenneth's hands` heading — plain bullets
   don't gate, so the checklist can go green and the remaining loopable work gets the
   iterations. This is the same convention `altego-mobile.md` already uses.

Override for a single run with `-IgnoreHalt`. Tune with `-HaltThreshold` / `-HaltWindowDays`.

## The honest rule (why some goals are NOT here)

A loop can only "finish" a goal that has a machine-checkable **done**. Things only
Kenneth can do are NOT loop-goals — the fleet preps and tracks around them, but it
does not finish them. These live in Kenneth's task tool, not here:

- **Booked appointments / closes** (Auctus + D2D) — fleet keeps the pipeline full
  and drafts every touch; booking and closing are Kenneth's. Never auto-sends.
- **D2D doors / DMs met / closes** — field work. Fleet builds territory lists +
  scripts + funnel math; it cannot knock.
- **Basketball / athleticism / dunk** — physical. Structuro architects the system.
- **10% bodyfat / 160 lb** — training + nutrition execution is physical.
- **Actual posting + follower growth** — Kenneth posts; the market grows the count.
- **Actually learning the material** — loop builds the curriculum; mastery is his.
- **Actually buying the car** — loop builds the dossier; the purchase is his.

## Active goal-streams

| File | Owner | Gate real? |
|------|-------|-----------|
| `auctus-pipeline.md`  | bmw → dyno     | YES — countable from deals.json |
| `auctus-content.md`   | aston          | YES — N auctus reels in render queue/day |
| `altego-content.md`   | ferrari → midas| YES — N altego reels in render queue/day |
| `ultralearning.md`    | ford / vision  | YES — track checklist in wiki |
| `mercedes-sl.md`      | kenny + ford   | YES — dossier exists |
| `altego-beta.md`      | stark / ultron | **NO gate yet** — needs a smoke/lint check built before it can loop unattended |
| `propsignal-enterprise.md` | stark / ultron | YES once P0-1 builds `propsignal-smoke.ps1` — reviewed sprint (Stark+Ultron), NOT overnight loop; deadline Fri 2026-07-03 |
