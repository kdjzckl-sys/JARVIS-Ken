# Lessons - bmw (ground truth)

Written by bin/loops/reflect-gt-decisions.ps1 from areas/learning/bmw/performance.jsonl.
[GT] lessons come from what actually happened to a decision and OVERRIDE judge-taste lessons.
Newest first, capped at 12.

Outcome source for every lesson below: `dyno-heuristic-gate` — a deterministic downstream
check, NOT market truth. Better than an internal rubric, weaker than a booked call.

## Lessons (newest first)
<!-- gt-fingerprint: w=547 d=1050 -->
- [les-00011] helpful=2 harmful=0 seen=2026-11-18 [GT] [2026-11-15] Across the full store of 1468 sourced-lead decisions, 925 (63%) are overruled by dyno vs 543 (37%) upheld, so treat roughly 2-in-3 sourced leads as likely blocked rather than assuming even odds before running fit/reachability checks.
- [les-00010] helpful=7 harmful=0 seen=2026-11-18 [GT] [2026-11-01] les-00010 | Unreachable has overtaken ICP mismatch as the single largest overrule cause for the first time (435 vs 402 of 840, versus icp leading in prior snapshots) - when triaging before sourcing, check email/phone/social reachability ahead of ICP fit.
- [les-00009] helpful=13 harmful=0 seen=2026-11-17 [GT] [2026-10-09] Of 757 overruled decisions, 96 (13%) carried a warm band yet were still blocked (84 unreachable + ~12 icp by proportion), so warm band reduces but does not eliminate block risk - verify reachability even on warm leads before sourcing.
- [les-00008] helpful=0 harmful=0 seen=2026-10-02 [GT] [2026-10-02] Among the 12 sampled overruled leads, 3 carried fit scores 26 (Corporate Realty fit=26, KeyVest LLC fit=50/warm, NJ Realty Center fit=36) and all 3 were blocked by dyno:unreachable, not icp, confirming a decent-or-warm fit score is not sufficient without a verified email/social channel.
- [les-00007] helpful=9 harmful=5 seen=2026-11-18 [GT] [2026-09-30] ICP-blocked overrules have been frozen at exactly 402 since 2026-09-14 while unreachable-blocked overrules grew from 275 to 326 (+51, 100% of new overrule volume in that window) - recent overrule growth is entirely reachability failures, not new ICP mismatches, so re-check email/phone/social even on leads that already pass ICP screening.
- [les-00006] helpful=22 harmful=0 seen=2026-11-18 [GT] [2026-09-14] Compliance blocks only 2 of 679 overrules (0.3%) versus 402 ICP and 275 unreachable, so triage ICP fit and reachability before worrying about compliance risk in this heuristic gate.
- [les-00005] helpful=1 harmful=0 seen=2026-09-29 [GT] [2026-09-11] Among leads with fit scores in the 30-48 range, the split between upheld (402, avg includes many 34-48 fit cold/warm) and overruled (68 warm, plus higher-fit cold like TCS Management fit=38, Inserra fit=34) is driven by reachability (email/social presence), not band label - check email/social presence for any fit>=30 lead regardless of cold/warm before sourcing, since band mislabels reachability risk in this heuristic gate.
- [les-00004] helpful=7 harmful=4 seen=2026-11-07 [GT] [2026-09-05] les-00004 | Of 667 overrules, ICP mismatch (402, 60%) outnumbers unreachable (265, 40%) as the block reason - check ICP fit criteria first, since a reachable but poor-fit account still gets blocked and wastes the reachability-verification step.
- [les-00003] helpful=15 harmful=0 seen=2026-10-26 [GT] [2026-08-28] les-00003 | Unreachable (missing email/phone/social) accounts for 237/639 overrules (37%) and hits warm-band leads too (e.g. Fox and Foxx Realty fit=42/warm still blocked by dyno:unreachable) - confirm email or social presence before sourcing even a warm, decent-fit lead, since band/fit alone doesn't guarantee a reachable contact channel.
- [les-00001] helpful=14 harmful=0 seen=2026-10-11 [GT] [2026-08-15] Sourcing a lead with fit=0 gets blocked by dyno's ICP check under this heuristic gate essentially every time - all sampled icp-blocks show fit=0, accounting for 400 of the 601 overrules; stop sourcing fit=0 leads. Evidence: verified across the full store - 390 rows carry fit=0 and 0 of them ever cleared.
- [les-00002] helpful=20 harmful=15 seen=2026-11-18 [GT] [2026-08-15] Warm-band leads clear the heuristic gate ~84% of the time (139/165) vs ~17% for cold-band (119/694) - prioritize warm-band candidates, since cold band is disproportionately killed by unreachable/icp checks in this proxy, not by real market response.
