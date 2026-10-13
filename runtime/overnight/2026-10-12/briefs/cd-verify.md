# Worker: cd-verify (make the cyber and defense posts publish-ready: a timely DoD tape plus primary-source checks)

Progress file: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\progress\cd-verify.md`
Rules: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\RULES.md` (read first).
Deadline: 04:45 ET 10-13. The box is short on RAM: no headless browser, no renders, and keep at most one Python process at a time.

## Context
MUSTER (`os/forge/ventures/defense-intel/`) runs on USAspending, which posts DoD data about 90 days late, so its content describes May awards. DoD publishes daily contract announcements (≥$7.5M) on defense.gov. That is the timely source. Several drafted posts also lean on numbers that were only secondary-sourced.

## Do (checkpoint after each)
1. **Timely tape.** Write `prototype/defensegov.py` (stdlib, `py -I`, every HTTP call with a timeout and a real User-Agent). It pulls the last 10 business days of defense.gov contract announcements, parses each award (date, recipient, $, branch, contract number, text) and maps recipients to tickers using the existing `ticker_map.py` (unmapped recipients are counted, never guessed). Output: `data/defensegov.json` and `tape-live.html` (same style as `tape.html`, with "Source: defense.gov contract announcements" and an as-of date). Spot-check 5 parsed awards against the page text. If defense.gov blocks automated fetches (403 or a challenge page), stop, record exactly what came back, and don't try to get around it.
2. **Primary-source checks.** Write `C:\Users\lionelke\Downloads\JARVIS\os\forge\distribution\2026-10-13\VERIFY.md`, a table of claim, file(s) using it, primary source URL, verdict (CONFIRMED / CORRECTED / UNVERIFIABLE) and the exact quote. Claims to check:
   - DBIR 2026 "43 days median to fix a known-exploited vulnerability, up from 32" (WARRANT post 04, reel R2 frame 3);
   - ENISA SRP "1 primary + up to 20 secondary representatives" and "no API" (reel R2);
   - CRA Art. 14 24h/72h/14d and Art. 71 dates (try EUR-Lex again; else the Official Journal PDF);
   - Drone Dominance Gauntlet I "24,320 ordered / 13,360 accepted as of 10 Sep" and Phase II "20% less in months 5-8" (SEND-PACK post);
   - HighGround "$6.5M seed, June 2026" and the ForcedAlpha description (MUSTER POSITIONING).
3. **Fix the drafts.** For any CORRECTED or UNVERIFIABLE claim, edit the affected draft in place (posts, captions, SEND-PACK, POSITIONING) and log each edit in VERIFY.md. Don't touch rendered MP4s; list any that need a re-render.
4. If step 1 worked: add 3 LinkedIn post drafts built on real rows from `data/defensegov.json` to `defense-intel/content/linkedin-live.md`, as Kenneth, in the same style as `content/linkedin.md`. Run `bin/slop/score.py` on them.

## Hard limits
- Public pages only. No sends, posts or publishes. No invented numbers. Never cd; use absolute paths.
