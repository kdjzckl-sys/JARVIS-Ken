# Worker: cd-defense (the AI-native defense venture: idea, working prototype on real data, brand, distribution)

Progress file: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\progress\cd-defense.md`
Rules: `C:\Users\lionelke\Downloads\JARVIS\runtime\overnight\2026-10-12\RULES.md` (read first; they outrank anything looser here).
Deadline: 05:00 ET 10-13.

## Kenneth's ask (10-12, ~23:50 ET)
"Build the AI-native cybersecurity and defense companies we were working on, from the ground up, idea to distribution.
Separate from Auctus. If it needs my input, answer it for me."

## The call JARVIS made for him (record it in your notes)
The defense idea "we were working on", drone supply-chain compliance, died 0-7 at the Pitch Council: Altana gives away
the moat, the program pays SpiderOak, and the AI step is the cheap one (`os/forge/ventures/drone-compliance/council/2026-10-09/VERDICT.md`).
Don't rebuild it. Build the wedge the chair named as the better fit: the scout's #2, a **defense contract tape**. It takes
every DoD obligation, maps it to the public company it moves, and sells to hedge-fund PMs and analysts, S&T desks covering
A&D, and defense-tech investors. It needs no clearance, no ITAR and no CMMC, it runs on public data, and it fits Kenneth's
Math Finance and S&T story. Source: `JARVIS/wiki/raw/agents/berkshire/2026-10-09-ai-native-defense.md` (wedge 2: incumbents,
bear case, kill test). The folder id is `defense-intel` (fixed; siblings read it). You pick the brand name.

## Build (outputs in `C:\Users\lionelke\Downloads\JARVIS\os\forge\ventures\defense-intel\`; checkpoint after each)
1. `POSITIONING.md` (first, within 30 min): the name (3 options; check each for an existing defense, fintech or data
   company of the same name via web search; pick one and say why), one-liner, ICP, the problem, why now (sourced),
   incumbents (HighGround, Govini and any others you verify), the moat honestly stated as moderate, offer ladder (free daily
   tape, then a paid feed or API, with prices labeled ASSUMPTION), the kill test, and 3 open risks.
2. `prototype/`: a stdlib-Python pipeline (`py`, not `python`) that pulls real DoD award obligations from the
   USAspending.gov public API (no key) for a recent window. It maps recipient parents to tickers through a hand-built map
   with a source per row (start with LMT, RTX, NOC, GD, LHX, HII, BA, LDOS, BAH, CACI, SAIC, KTOS, AVAV, PLTR, TXT, CW,
   MRCY, BWXT, PSN, AXON if they hold DoD awards) and writes `data/*.json` plus a static `tape.html` (dark, mobile-legible):
   top awards, $ obligated by ticker over 7/30/90 days, newest first, each row linking to its USAspending award page.
   Unmapped recipients are counted, never guessed. Each ticker's 30-day obligations are also shown against its last fiscal
   year revenue (cite the 10-K figure), labelled "context, not a signal". Run it, then spot-check 5 rows against the live
   API by hand. Any number you can't reproduce gets cut.
3. `TEST-PLAN.md`: the pre-registered kill test (do obligations lead revenue revisions or returns for 20 tickers?).
   Hypothesis, data sources and their cost (consensus revisions are NOT free; say so), metric, threshold and window,
   written BEFORE any result. Run nothing that would need paid data. If you run a free-data proxy (e.g. obligations vs.
   next-quarter reported revenue from SEC XBRL), label it a proxy and report it exactly, even if it's null.
4. `brand/`: a wordmark SVG, color and type tokens (dark and cinematic, distinct from WARRANT), a 1080x1080 avatar SVG.
5. `site/index.html`: the landing page (local file, not published), with the live tape embedded or linked as a
   screenshot. Use `[CONTACT TBD]` for any contact path.
6. `channels.md`: LinkedIn company page copy, Instagram handle options (marked unverified if unsure), bio, X handle options.
7. `content/`: the content engine is the tape itself. Write 10 LinkedIn posts and 6 Instagram captions as Kenneth, each
   built from a real row in `data/` (date, award id, $), plus a 14-day calendar. Run the slop scorer (`/slop`; find its
   script under `bin/`) on each draft.
8. `registry-entry.json`: a proposed `os/forge/ventures/registry.json` entry (stage `prototype`, a status fact with its
   source, kill_check from TEST-PLAN, `council: null`, note "needs /greenlight"). Don't edit the registry; JARVIS merges it.

## Hard limits
- Public data only. No CUI or classified material, and nothing about any person's private life.
- No invented customers, backtest results, prices or traction. Label assumptions.
- No sends, posts, comments, DMs, artifact publishes, or LinkedIn/Instagram browsing.
- Heavy work (headless Chrome screenshots) follows RULES.md §3, with the build lock and its own user-data-dir.
