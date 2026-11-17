# Lessons - dyno (ground truth)

Written by bin/loops/reflect-gt-decisions.ps1 from areas/learning/dyno/performance.jsonl.
[GT] lessons come from what actually happened to a decision and OVERRIDE judge-taste lessons.
Governed by curate.ps1: each lesson carries helpful/harmful counters and is retired on
evidence, never on age. Capped at 12 active.

## Lessons (newest first)
<!-- gt-fingerprint: w=70 d=3 -->
- [les-00005] helpful=0 harmful=0 seen=2026-11-17 [GT] [2026-11-17] When the ICP block fires on a real-estate brokerage lead based on segment alone, flag it for review rather than hard-block, since brown-harris-stevens-nj-hoboken reached stage 'proposal' despite being ICP-blocked, confirming les-00003's finding that segment-only ICP blocking misfires on RE brokerage.
- [les-00004] helpful=0 harmful=0 seen=2026-11-17 [GT] [2026-11-17] Before clearing a lead, check for an explicit removal/do-not-contact request in the most recent call or contact note (any channel) and block immediately regardless of other signals - cb-title-group-llc cleared a lead that had asked to be removed on an 11/16 call.
- [les-00003] helpful=0 harmful=0 seen=2026-11-12 [GT] [2026-11-12] Before ICP-blocking a real-estate brokerage lead, weigh against the fact RE brokerage is Auctus's dominant fit segment (~61% of pipeline) - brown-harris-stevens-nj-hoboken was ICP-blocked yet still reached stage 'proposal', indicating ICP block logic is misfiring on this segment and needs a stronger signal than segment alone before blocking.
- [les-00002] helpful=2 harmful=0 seen=2026-11-17 [GT] [2026-11-07] staleness-cold-threshold | Before clearing a lead, check days-since-last-contact against Kenneth's cold-threshold decision; a lead silent 39+ days since its last meeting should not clear even if other checks pass, per the efk-group overrule.
- [les-00001] helpful=1 harmful=0 seen=2026-11-12 [GT] [2026-11-07] icp-bulge-bracket-block | Block ICP by default for bulge-bracket banks and large diversified financial institutions (Goldman/Wells-Fargo/JPMorgan/BofA/Citi/Morgan-Stanley-class) - build-not-buy posture plus unclearable TPRM disqualified 6 of 6 such leads this run.
