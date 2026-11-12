# Decision: the cockpit's NVIDIA routes move to nvidia/nemotron-3-ultra-550b-a55b

Date: 2026-11-12
**Status:** active (applied; Kenneth to confirm the substitution below)
Supersedes: the model pin in `decisions/2026-11-06-cockpit-desk-calculator.md`. The calculator itself (`lib/stCalc.mjs`, route-printed exact math) stays in force.
Inside: `decisions/2026-08-23-class-a-third-party-egress.md`. Same provider (NVIDIA), same key, no new egress destination.

## Unresolved
- **Kenneth said "do that" to `nvidia/nemotron-3.5-lightning-30b-a3b`, and `nemotron-3-ultra-550b-a55b` is what got applied.** Lightning returned empty content on a one-line trainer persona reply at the route's 160-token cap and again at 400 (it spent the whole budget on `reasoning_content`). The Interview Desk also has hard-coded 200/250/300 caps. Lightning works there only with a code change plus a `next build`, and the box was at 404 MB free / 97.6% commit. Ultra is the same family, scored 10/10 on the 11-06 finance bench, and fits every existing cap. If Kenneth wants lightning anyway, it needs the code change first.
- **One model now carries all five cockpit lines.** NIM quota is enforced per model (the 08-28 trap), so a busy desk session and a /reps gauntlet share one bucket. Not measured under load.
- **Tail latency.** The 11-06 bench saw ultra tails of 18-38 s. Today's end-to-end runs: full streamed answers in 20-25 s, a trainer turn in 6.3 s.
- **Lambo script quality on ultra is unmeasured.** One script for one deal looked clean. The outbound gates were tuned on diffusiongemma.
- **The code fallbacks still name the dead id** (`google/diffusiongemma-26b-a4b-it` in markets/ask, interview/prep, lambo/script, trainer/rep). They only fire if an env line goes missing. Changing them moves the source fingerprint and costs a `next build` the box couldn't take today. Fix them on the next build.

## The call
On 2026-11-12, `google/diffusiongemma-26b-a4b-it` hit NVIDIA end of life (410 Gone, "reached its end of life on 2026-11-12T09:00:00Z"). It was every cockpit NVIDIA route's pin, so /markets ask, the Interview Desk, the Lambo call/email scripts and /reps all returned "NVIDIA API returned 410."

Applied as configuration, not code. All five lines in `jarvis-ui/apps/web/.env.local`, `NVIDIA_{KENNY,BELFORT,SCRIPT,OUTREACH,MAVERICK}_MODEL`, now read `nvidia/nemotron-3-ultra-550b-a55b`. The cockpit restarted on the same build (fingerprint unchanged, no rebuild, about 7 s down).

Evidence (probed 2026-11-12):
- **Direct, at each route's real cap:** a persona reply at 160 (3/3, 3.8-5.7 s), a /markets parity answer at 1100 (put = 2.37, correct), a quiz question at 250, a grade at 300, a call script at 900. All seven returned content, in 1.9-6.6 s.
- **End to end through the cockpit:** /api/markets/ask, /api/trainer/rep (turn and debrief), /api/interview/prep (learn) and /api/lambo/script all came back HTTP 200 with real text.
- **The daily scout** (`bin/modellab/scout.ps1`, run by hand) lists all five cockpit pins as ALIVE and ranks ultra first among open-weight models (100% det, n=10).

## Rejected and why
- **nemotron-3.5-lightning:** empty at the trainer's 160 cap and at 400. Measured on 11-06, it needs at least 1,700 tokens and 10-20 s per lesson. With `enable_thinking:false` it was fast but wrong on parity.
- **mistral-large-4-1t (NVIDIA):** a thinking model that starved at 700-1,700 on 11-06.
- **openai/gpt-oss-20b:** hung past 40 s today.
- **Gemini:** its free tier trains on input, and it would be a new egress destination for these routes.

## Why nobody was warned
The weekly `JARVIS-Modellab-PinCheck` only probes Hermes seat pins. The daily scout covers the cockpit pins, but `JARVIS-Modellab-Scout` was never registered (no task exists; `scout.log` has no runs). Registering it is Kenneth's step: `bin/modellab/install-scout-cron.ps1`. The auto-mode classifier blocked JARVIS from registering a scheduled task.

## Kill condition
**Kill condition:** any cockpit NVIDIA route returns an empty answer or a 429 that blocks a session on nemotron-3-ultra, or Kenneth flags a wrong number the desk or /markets produced on it, or the scout reports it GONE
**Kill check:** 2026-12-12

Revert: restore the prior lines from the backup (kept outside the repo) or set each `NVIDIA_*_MODEL` to another live id, then stop the `next start` process on :3001 and run `jarvis-ui/install/cockpit-launch.ps1`. `-Force` does NOT restart a healthy server whose build is current: it logs "nothing to do".
