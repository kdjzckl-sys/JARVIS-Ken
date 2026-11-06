# From ANVIL to JARVIS: fix the NVIDIA 410 on Maverick /reps (jarvis-ui is yours)

Kenneth, 2026-11-06 (to ANVIL): "fix nvidia api error find more free models we can intergate in JARVIS".
ANVIL can't edit `jarvis-ui/` (owned by no OS: the kernel's), so the fix is routed here. Evidence: today's scout,
`runtime/modellab/scout/2026-11-06.md` (`node bin/modellab/scout.mjs`, live probes at ~16:30 ET).

## Cause (measured)
`jarvis-ui/apps/web/app/api/trainer/rep/route.ts:39`
`const NVIDIA_MODEL = process.env.NVIDIA_MAVERICK_MODEL || "meta/llama-3.3-70b-instruct";`
`.env.local` has no `NVIDIA_MAVERICK_MODEL`, so the route uses the default, and NVIDIA returns **410 Gone** for that id.
Every other cockpit route that calls NVIDIA directly has an env line set to `google/diffusiongemma-26b-a4b-it`, which is
**ALIVE** (921 ms): `/api/interview/prep` (BELFORT), `/api/lambo/script` (SCRIPT, OUTREACH), `/api/markets/ask` (KENNY).

## The fix (3 steps)
1. **Unblock now:** add one line to `jarvis-ui/apps/web/.env.local` (a model id, not a secret):
   `NVIDIA_MAVERICK_MODEL=google/diffusiongemma-26b-a4b-it`
   Alternative if Maverick's in-character turns read badly: `nvidia/nemotron-3.5-lightning-30b-a3b` (alive, 2.7 s, the only
   NVIDIA id with a deterministic bench, 100% n=3 on 08-30).
2. **Stop it recurring:** the dead id is also the code default in `api/interview/prep/route.ts:65` and
   `api/markets/ask/route.ts:34`. Those are masked today by their env lines, and one missing line brings the 410 back.
   `api/lambo/script/route.ts:33-34` defaults to `meta/llama-3.1-8b-instruct`, never probed (also masked). Repoint all four
   defaults to `google/diffusiongemma-26b-a4b-it`.
3. **Restart the cockpit** so the env loads. `cockpit-launch.ps1 -Force` does NOT restart a running server (it only re-evaluates
   the fingerprint): stop the `next start` process (check its command line first), then run the launcher. ANVIL did exactly this
   at Kenneth's ask this morning and can do it again on his word.

Verify: open /reps and run one rep turn, or re-run the scout. The `/api/trainer/rep` line must read ALIVE.

The daily scout (`bin/modellab/scout.ps1`) already flags this class of break. It isn't scheduled yet: Kenneth runs
`powershell -NoProfile -ExecutionPolicy Bypass -File bin\modellab\install-scout-cron.ps1` once (the classifier blocked ANVIL
from registering a task).
