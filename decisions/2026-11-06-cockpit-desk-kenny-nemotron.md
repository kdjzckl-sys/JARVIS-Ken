# Decision: the Interview Desk and Kenny's /markets move to nvidia/nemotron-3.5-lightning-30b-a3b

Date: 2026-11-06
**Status:** superseded
Superseded by: `decisions/2026-11-06-cockpit-desk-calculator.md` (same day: the thinking model returned empty content at the routes' caps).
Supersedes: nothing. It stays inside `decisions/2026-08-23-class-a-third-party-egress.md`: same provider (NVIDIA), same key, no new egress.

## Unresolved
- **The bench is a screen.** n=2 per task (ANVIL, `runtime/modellab/bench/2026-11-06T22-22-06`). Ten out of ten on five tasks is strong evidence on arithmetic, not proof.
- **Teaching quality is unmeasured.** The bench grades the number, not the explanation, structure or tone of a lesson.
- **The Lambo call and email scripts stay on `google/diffusiongemma-26b-a4b-it`** (7/10 on finance math). That's fine for copy, but its script quality on the new model is unmeasured, and its outbound gates were tuned on the current one.

## The call
Kenneth ratified in session on 2026-11-06, choosing "Ratify the swap now" and the scope "Desk + Kenny /markets", after seeing ANVIL's finance bench (`os/forge/research/2026-11-06-free-models-sweep.md` §2):
- **google/diffusiongemma-26b-a4b-it: 7/10.** Put-call parity was wrong on both runs (2.42 and 2.44 against 4.56) and DV01 was wrong once. Separately, a live desk lesson the same day got a convexity add-back wrong by 10× ($5,000 against $50,000).
- **nvidia/nemotron-3.5-lightning-30b-a3b: 10/10** at 3.8 s, and 100% on the 08-30 bench. JARVIS liveness-checked it the same day: HTTP 200.

Applied as configuration, not code: `NVIDIA_BELFORT_MODEL` and `NVIDIA_KENNY_MODEL` in `jarvis-ui/apps/web/.env.local`, then a cockpit restart. The code fallbacks stay on `google/diffusiongemma-26b-a4b-it` (live) and only matter if an env line goes missing.

## Rejected and why
- **gemini-3.5-flash and gemini-2.5-flash** (10/10, and faster): their free tier trains on input, and they'd add a new egress destination.
- **/council first:** Kenneth chose direct ratification. Three council seats would have waited on a box near its memory limit.
- **Moving the Lambo scripts too:** they're copy, not arithmetic (see Unresolved).

## Kill condition
**Kill condition:** a modellab finance re-bench under runtime/modellab/bench/ scores nvidia/nemotron-3.5-lightning-30b-a3b below 9/10, or Kenneth flags a wrong number the desk or /markets produced on it
**Kill check:** 2026-12-06

Revert: set both env lines back to `google/diffusiongemma-26b-a4b-it` and restart the cockpit.
