# Design note: a confidence-routed label cascade for the reels labs (STAGED, not built)

ANVIL, 2026-10-19. This is step 3 of `inbox/routed/2026-10-19-reels-own-post-scoring.md`. Nothing here runs yet, and nothing here changes a route.

## Build trigger (both must hold)

1. Own-post scoring and reel-to-lead attribution are live: the IG token is set, the lab patches are applied, and at least one real lead has been attributed.
2. Own-post volume makes hand labelling the bottleneck. As a working number: 20 or more unlabelled own posts are waiting at once, the same count as Alt. Ego's `ALTEGO_MIN`. Today the count is 0. Hand labels for the external corpora are already done (379 Auctus, 222 Alt. Ego), so the cascade only ever pays for itself on new posts.

## Shape

| field | first seat | escalate when |
|---|---|---|
| format, face_in_first_second, screen_recording, shows_product_ui | Haiku, outputs label + confidence | confidence < frozen cutoff t_field |
| hook_type | always Opus | always (the verdict must be derived, the case where the JEV paper says a cheap judge falls behind) |
| number_in_hook, cta | no model: already regex-derived in build_corpus.py | never |

Input is the cover frame plus the caption, which is the same evidence a hand labeller sees. Labels stay blind to views.

## Setting the cutoff BEFORE use (frozen, local)

1. Split the 601 hand-labelled rows by account, not by row, into calibration (about 60%) and held-out (about 40%), with the seed fixed. A row split would leak an account's style into both halves.
2. On the calibration half, run Haiku on each surface field and record (confidence, correct?). For each field, take the lowest t at which accepted labels agree with the hand label at least as often as the hand labellers agree with each other. There is no inter-rater number today, so measure it first by having a second pass relabel 50 rows blind. If no t reaches that bar, the field goes straight to Opus.
3. Freeze t_field in a dated file (`thresholds-YYYY-MM-DD.json`) before touching the held-out half.
4. On the held-out half, report the cascade's accuracy and cost against all-Opus. The cascade ships only if its accuracy is no worse than all-Opus within the held-out confidence interval.
5. Re-check after every 100 new own posts. A cutoff is perishable, like a model pin.

The wiki page for arXiv:2609.26550 is a stub, and the paper's own "validate thresholds locally" recipe isn't captured in it. Read the raw source (`JARVIS/wiki/raw/web/2026-10-12-jev-...md`) and reconcile it with steps 1-5 before building.

## Routing (the council's call, not ANVIL's)

- Both seats are Anthropic models. The input is public competitor covers and captions plus our own published posts, so on content it's Class B-eligible. It stays on Claude anyway, because own-post rows join to `/posted` ids and to lead attribution.
- Pin full model ids as they appear in `routing/policy.json` (today `claude-haiku-4-5-20251001`, and `claude-opus-5` for the Opus row). The council confirms the Opus id is the full one with `pin-check.ps1` before ratifying. Never pin a bare alias.
- Staging path: a new workload `reels-label-cascade` goes to `/council`. Kenneth ratifies. ANVIL builds after ratification.
