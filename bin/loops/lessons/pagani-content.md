# pagani-content — lessons ledger

## 2026-07-30

**Goal "studio-content-engine" dispatches pagani when gate is FAIL — but pagani's job is
video production, not code/gate maintenance.** When dispatched to this goal: check all
checklist items first. If ALL are [x] and gate is FAIL, the failure is likely operational
(server down, timing issue) — investigate the gate script before assuming code is missing.

**Route checks that require a live server will always fail at 02:00 when goal-runner sweeps.**
If you see a gate failing only on "route unreachable" with all code files present and typecheck
clean, the fix is to make the route check a warning, not to keep re-dispatching.

**No lesson for video production work exists yet.** The studio-content-engine goal was about
BUILDING the studio, not running pagani's normal video pipeline. When pagani gets called for
actual video/reel work (cutting a Midas brief), that will generate separate lessons.

## Lessons (newest first)
- [les-00001] helpful=0 harmful=0 seen=2026-08-16 [2026-08-16] Goal "studio-content-engine" dispatches pagani when gate is FAIL - but pagani's job is video production, not code/gate maintenance. (full note: section '2026-07-30' below)
