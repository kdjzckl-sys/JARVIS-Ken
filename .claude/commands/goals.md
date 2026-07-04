---
description: Your goals cockpit — view, retire finished goals, edit/improve, add, or reopen. The friendly front door to the goals/ layer.
---

# /goals [subcommand] [args]

The single human interface to `goals/` so Kenneth never runs raw PowerShell. Each
`goals/*.md` is one goal-stream the nightly goal-runner drives until its gate is
green. This command lets him keep that surface clean (retire what's finished) and
sharp (change/improve what's still live). Format + rules live in `goals/README.md`
— read it if unsure; never invent a gate a loop can't actually check.

Shared gate logic: `bin\loops\lib\goals-lib.ps1`. Retire engine: `bin\loops\goal-reap.ps1`.
The HUD `/dash` and the goal-runner both read `goals/` non-recursively (`.md` only),
so a file moved to `goals/done/` vanishes from both automatically.

**All destructive actions (retire / delete / move) are DRY-RUN first, then confirm.**
Never mutate the goals dir without showing Kenneth what will change.

---

## No argument → status board

Show him the state of the fleet's goals in one compact read:

1. Run the reap **dry-run** (no changes) to see what's finished:
   ```
   rtk powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\goal-reap.ps1
   ```
2. List active goal files (`goals/*.md`, minus `README.md`). For each, pull
   `owner`, `gate`, `status`, `review`, and count `- [ ]` vs `- [x]` boxes.
3. List what's already retired in `goals/done/`.

Present as a short table — one line per active goal: `slug · owner · status · gate green? · N/M boxes`.
Then flag, in one line each: which goals are **green and reap-able now**, and which
are **stalled** (active but gate short). No editorializing beyond that.

---

## `retire <slug>` (aka `done <slug>`, `finish <slug>`) → check one off

Retire a single finished goal so it stops re-evaluating nightly and drops off the HUD.

1. Dry-run it first: `... goal-reap.ps1 -Only <slug>`.
2. If its gate is **green**, show the WOULD-RETIRE line and confirm, then:
   ```
   rtk powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\goal-reap.ps1 -Only <slug> -Apply
   ```
3. If its gate is **NOT green** but Kenneth says it's done (parked on something only
   he can do — keys, a booking, a physical rep), that's the manual override. Confirm
   he means it, then add `-Force`:
   ```
   rtk powershell ... -File bin\loops\goal-reap.ps1 -Only <slug> -Force -Apply
   ```
   Use `-Force` only when he explicitly overrides — never to paper over a red gate silently.

Recurring goals (`review: weekly`) are NOT one-and-done; reap keeps them unless `-Force`.
If he asks to retire a weekly goal, confirm he wants it gone for good (not just this week).

---

## `sweep` / `retire` (no slug) → retire every finished goal at once

The declutter pass. Dry-run, show the full WOULD-RETIRE list, confirm, then:
```
rtk powershell -NoProfile -ExecutionPolicy Bypass -File bin\loops\goal-reap.ps1 -Apply
```
This only retires `active` + `review: once` + green goals — the same bar the runner uses.

---

## `edit <slug> <change>` / `improve <slug> <change>` → change or sharpen a goal

The "make it better" path. Read `goals/<slug>.md` fully, then apply Kenneth's change
with the Edit tool, preserving the file format (frontmatter fields + `- [ ]` / `- [x]`
checklist). Common changes:

- **Reword / add / remove objectives** — edit the `- [ ]` lines. Keep them concrete
  and checkable, not vibes.
- **Change the gate** — the `gate:` line (a `` `command` `` that exits 0, or `checklist`).
  If he wants a real gate but none exists yet, say what would have to be built (e.g. a
  smoke script) rather than faking one. Honesty rule from the README applies.
- **Reassign owner / verify** — must be a loopable agent codename (see the roster).
- **Change status** — `active | paused | blocked | done`. Paused/blocked drop it out
  of the nightly drive without retiring it.
- **Change cadence** — `review: once` (one-and-done) vs `weekly` (re-opens each week).

After editing, echo a tight before→after of exactly what changed. Don't rewrite the
whole file when a line will do.

---

## `pause <slug>` / `block <slug>` / `resume <slug>` → shelve without deleting

Set `status:` to `paused` / `blocked` / `active`. A paused goal stays in `goals/` but
the runner skips it (only `active` goals are driven). Use this when Kenneth wants a
goal off the nightly grind but not gone. One-line Edit, confirm the new status.

---

## `new <spec>` → add a goal-stream

Turn a short spec into a valid `goals/<slug>.md`. Slug = kebab-case of the outcome.
Write the file in the README format:

```
# Goal: <one line — the outcome>
owner: <loopable agent codename>
verify: <optional QA agent, e.g. ultron>
gate: <`command that exits 0` OR checklist>
status: active
review: once   # or weekly
- [ ] concrete objective
- [ ] concrete objective
```

Before writing, apply the **honest rule** (README §"why some goals are NOT here"): if
the outcome's "done" is something only Kenneth can do — book the call, knock the door,
post the content, hit 10% bodyfat, actually learn it, actually buy the car — it is NOT
a loop-goal. Say so, and offer to frame the loopable *prep* around it instead (list,
script, curriculum, dossier) with a real gate. Don't create a goal the fleet can never
finish. If there's genuinely no machine-checkable gate yet, use `gate: checklist` and
note it needs a real gate built before it can loop unattended.

---

## `reopen <slug>` → pull a goal back out of done/

Move `goals/done/<slug>.md` back to `goals/<slug>.md`, set `status: active`, and strip
the `completed:` stamp. Confirm first — this puts it back on the nightly grind.

---

## Notes

- Windows PowerShell 5.1 — ASCII, `-NoProfile -ExecutionPolicy Bypass`.
- The nightly runner auto-retires green `review: once` goals on its own (`-Reap`), so
  this command is for on-demand cleanup, overrides, and edits — not the only path.
- This is attention-hygiene, not a task manager (CLAUDE.md rule 8). Goals are outcome
  streams the fleet grinds; Kenneth's discrete tasks live in his task tool.
