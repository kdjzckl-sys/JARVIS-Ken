# Lessons - hunter (ground truth)

Written by bin/loops/reflect-gt-decisions.ps1 from areas/learning/hunter/performance.jsonl.
[GT] lessons come from what actually happened to a decision and OVERRIDE judge-taste lessons.
Governed by curate.ps1: each lesson carries helpful/harmful counters and is retired on
evidence, never on age. Capped at 12 active.

## Lessons (newest first)
<!-- gt-fingerprint: w=75 d=30 -->
- [les-00006] helpful=0 harmful=0 seen=2026-11-04 [GT] [2026-11-04] Of the 8 upheld cleared-and-submitted rows in this evidence, the sampled ones (Jane Street Bridge, State Street Rising Junior Summer, TD Securities First Look) are all named early-career/diversity-pipeline programs rather than generic open postings - when hunter clears a role carrying a named pipeline/diversity-program title, treat it as higher-confidence-to-submit than a generic clear.
- [les-00005] helpful=0 harmful=0 seen=2026-10-30 [GT] [2026-10-30] Of the 7 upheld rows where hunter's decision was "cleared"/"undecided" and Kenneth submitted, TD Securities First Look was the only undecided-then-submitted case in this sample - treat "undecided" on a named, dated program (vs. a generic/TBD posting) as a signal to resolve to cleared rather than letting it sit, since sitting is what feeds the 29-row overruled bucket.
- [les-00004] helpful=10 harmful=0 seen=2026-11-07 [GT] [2026-10-17] Evidence shows 69 of 93 rows are role-file-verdict proxy outcomes, not submission or employer results, and 42 of 45 "upheld" rows are declines later confirmed killed rather than cleared successes - so a high upheld-count should not be read as hunter's clears being validated, since clears are rarely the upheld path (only 3/45).
- [les-00002] helpful=8 harmful=2 seen=2026-11-07 [GT] [2026-10-12] hunter_sophomore_insight_day_fast_kill | All 11 overruled clears in this evidence were sophomore-year insight-days/discovery-series/coffee-chat programs (Moelis, Point72 Academy, BNY Sophomore Summit, PGIM Externship, BCG Launch, Bain BEL, Houlihan Lokey, Scotiabank, William Blair) - this program type should trigger same-day packet completion, not standard-cadence follow-up, since the evidence shows they close fastest.
- [les-00001] helpful=15 harmful=0 seen=2026-11-07 [GT] [2026-10-12] hunter_clear_then_kill_speed | In this evidence, 11 of 13 roles hunter cleared were later killed before Kenneth submitted (only 2/13 cleared roles reached submission) - once hunter clears a role, finish the ready-to-submit packet same-run instead of queuing it for a later pass, since the role-file-verdict gate kills the window fast.

## Retired

Kept for audit and to stop the reflector re-deriving what was already ruled out.

- [les-00003] helpful=2 harmful=3 seen=2026-11-04 [GT] [2026-10-14] (retired: harmful=3 > helpful=2 - This evidence's correctly-declined-and-killed bucket now includes finance-track roles (Maven Securities Trader, TransMarket Algorithmic Trader, Jane Street FOCUS, Old Mission Quant Trader) - the claim of "zero finance-track roles among correctly-declined roles" no longer holds.) les-00003 | Of 32 upheld declines in this evidence, the correctly-declined sample is almost entirely AI/SWE/data-science new-grad or intern roles (Figma, Robinhood, Perplexity, Scale AI, IMC, Cursor, Notion) with zero finance-track roles among them - treat a decline on an AI/SWE/data-science-labeled posting as low-regret since the role-file-verdict gate kills these before Kenneth would ever reach them.
