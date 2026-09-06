# Lessons - bmw (ground truth)

Written by bin/loops/reflect-gt-decisions.ps1 from areas/learning/bmw/performance.jsonl.
[GT] lessons come from what actually happened to a decision and OVERRIDE judge-taste lessons.
Newest first, capped at 12.

Outcome source for every lesson below: `dyno-heuristic-gate` — a deterministic downstream
check, NOT market truth. Better than an internal rubric, weaker than a booked call.

## Lessons (newest first)
<!-- gt-fingerprint: w=329 d=667 -->
- [les-00004] helpful=0 harmful=0 seen=2026-09-05 [GT] [2026-09-05] les-00004 | Of 667 overrules, ICP mismatch (402, 60%) outnumbers unreachable (265, 40%) as the block reason - check ICP fit criteria first, since a reachable but poor-fit account still gets blocked and wastes the reachability-verification step.
- [les-00003] helpful=5 harmful=0 seen=2026-09-05 [GT] [2026-08-28] les-00003 | Unreachable (missing email/phone/social) accounts for 237/639 overrules (37%) and hits warm-band leads too (e.g. Fox and Foxx Realty fit=42/warm still blocked by dyno:unreachable) - confirm email or social presence before sourcing even a warm, decent-fit lead, since band/fit alone doesn't guarantee a reachable contact channel.
- [les-00001] helpful=7 harmful=0 seen=2026-09-05 [GT] [2026-08-15] Sourcing a lead with fit=0 gets blocked by dyno's ICP check under this heuristic gate essentially every time - all sampled icp-blocks show fit=0, accounting for 400 of the 601 overrules; stop sourcing fit=0 leads. Evidence: verified across the full store - 390 rows carry fit=0 and 0 of them ever cleared.
- [les-00002] helpful=5 harmful=2 seen=2026-09-05 [GT] [2026-08-15] Warm-band leads clear the heuristic gate ~84% of the time (139/165) vs ~17% for cold-band (119/694) - prioritize warm-band candidates, since cold band is disproportionately killed by unreachable/icp checks in this proxy, not by real market response.
