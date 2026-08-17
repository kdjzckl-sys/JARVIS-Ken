# Lessons: propsignal-enterprise goal loop

## LESSON 1 — Gate timeout vs real failure
**Rule:** `propsignal-smoke.ps1` runs `next build`, which takes 3–5 minutes. A gate-runner with a 2-minute timeout will time out and record FAIL even when all code is correct.

**How to apply:** Before diagnosing a FAIL status, re-run the gate with the full 600-second timeout:
```
powershell -NoProfile -ExecutionPolicy Bypass -File bin/loops/gates/propsignal-smoke.ps1
```
A timeout-induced FAIL looks like: typecheck/lint/vitest pass, then silence. Real failures print a `[FAIL]` line.

## LESSON 2 — All P2 objectives complete as of 2026-07-31
The full checklist was completed across multiple Stark rounds (2026-07-13 through 2026-07-31):
- P0 (org provisioning, email, Stripe billing, smoke gate, Ultron audit): DONE
- P1 (Redis rate limiting): DONE
- P2 (de-slop, enterprise reskin, search, planner, discover, map, CRM, activity bar, settings, free gov-data connector, seed purge, demo-mode retirement): ALL DONE

Gate confirmed GREEN 2026-07-31: 21/21 vitest, 9/9 offline Python security tests, /healthz 200, next build clean, parcel_gov + census_tract connectors live.

## LESSON 3 — Kenneth's-hands items that stop the loop
These are NOT code work — do not dispatch Stark here, it will HALT:
- Connector keys (RENTCAST_API_KEY, ATTOM_API_KEY, etc.) — 24 rounds confirmed, zero code gap
- Resend/Stripe keys
- Live Supabase RLS test run (`-LiveTests` flag) before deploy
- Final deploy per DEPLOY.md

## LESSON 4 — /leads/discover was a demo endpoint, now removed
The `/leads/discover` FastAPI endpoint returned LLM-hallucinated synthetic leads. It was removed in the "retire demo mode" sprint (2026-07-31). The web UI routes to `/leads/find` (real connectors). Do not re-add it.

## Lessons (newest first)
- [les-00001] helpful=0 harmful=0 seen=2026-08-16 [2026-08-16] Rule:** propsignal-smoke.ps1 runs next build, which takes 3-5 minutes. A gate-runner with a 2-minute timeout will time out and record FAIL even when all code is correct. (full note: section 'LESSON 1 - Gate timeout vs real failure' below)
- [les-00002] helpful=0 harmful=0 seen=2026-08-16 [2026-08-16] LESSON 2 - All P2 objectives complete as of 2026-07-31. (full note: section 'LESSON 2 - All P2 objectives complete as of 2026-07-31' below)
- [les-00003] helpful=0 harmful=0 seen=2026-08-16 [2026-08-16] LESSON 3 - Kenneth's-hands items that stop the loop. (full note: section 'LESSON 3 - Kenneth's-hands items that stop the loop' below)
- [les-00004] helpful=0 harmful=0 seen=2026-08-16 [2026-08-16] LESSON 4 - /leads/discover was a demo endpoint, now removed. (full note: section 'LESSON 4 - /leads/discover was a demo endpoint, now removed' below)
