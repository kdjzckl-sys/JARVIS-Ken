# STAGED for the Routing Council: midas + pagani to the Claude headless lane; aston's error rate (2026-10-09)

Diagnosis only. Nothing here is applied. Moving a seat's engine is a Routing Council call, and `routing/policy.json` is not touched. Source: JARVIS routed brief item 6.

## 1. aston: the "live-error rate" is one loop hitting its turn cap

Window 2026-10-02..10-09, from `runtime/agent-usage.log` (base=aston, ok+error only): 46 runs, 8 errors.

- 7 of the 8 are `aston-loop` iterations that ended with `api_error_max_turns` at 31 turns ($1.53-$1.83 each). 6 were on `auctus-content-quality`: 10-02 10:21 and 12:01, 10-09 07:22, 07:34 and 07:44. 1 was on `auctus-content` (10-07 13:41).
- The 8th is `aston-score` `envelope_unreadable` (10-02 16:51). There is also one odd `api_success`-labelled error at 5 turns (10-07 12:23).
- Plain `aston` runs: 11/11 ok in 14 days. The agent is healthy, and so is the judge (219/219 ok in 14 days).
- **Mechanism.** In 7 days the judge ran 93 times against about 14 loop iterations, so roughly 6-7 judge calls per iteration. Verdicts: 14 pass, 73 below_bar, 2 below_floor, 4 unscored. The agent re-scores `post.md` inside its own turns, rewrites, and scores again until the 30-turn cap kills the iteration. This is the 09-29 "volume gate vs backlog" shape. The bar is 82 on a judge that rarely clears it, and since 10-08 there is also a `sourcing` floor of 50. Scores today topped out in the low 80s, all below_bar.
- **Not a model or provider fault.** Moving engines would not fix it. The levers are the gate (ANVIL item 1: the backlog pause) and the judge pin (item 2: policy says opus-5, 4 iterations, $5; the live config ran sonnet-5, 8, $8). Both are being handled under JARVIS's items 1 and 2.

## 2. midas: silent 73 days, a dead loop and not a dead model

- Ledger: the only `agent=midas` line ever is 2026-07-28. `os/health.py` reports SILENT, last ran 73 days ago.
- **The autoresearch task is the only scheduled entry, and it deadlocks.** `JARVIS-Autoresearch-Midas` fires nightly with rc 0, then logs `skip agent=midas reason=brief_too_old hours=1735 cap=48` (runtime/autoresearch-loop.log, every night through 10-09 07:02). It only sharpens a midas brief from the last 48 h in `JARVIS/wiki/raw/agents/midas/`. The newest there is 2026-07-28, and only midas writes there, so it can never restart itself.
- **The bus path writes elsewhere and has stopped.** Ferrari->midas chain dispatches (agent_bus `_CHAINS["ferrari"]`) go to Hermes, and their briefs land in `areas/alt-ego/midas/` (last 2026-08-24). Bus history: 06-20 timed out at 420 s; 07-29..08-19 failed `Unknown agent: midas` (the config.yaml allowlist bug, fixed 08-17, then live after a daemon restart); 08-24 ran; 08-26 timed out at 720 s. Nothing has been dispatched since 08-26. Ferrari now runs from `_runner.ps1` (JARVIS-Agent-Ferrari), which never emits the bus chain.
- Hermes profile `%LOCALAPPDATA%\hermes\profiles\midas`: modellab repinned it on 2026-08-30 to `gemini-3.1-flash-lite` (provider gemini). The profile `.env` holds `GOOGLE_API_KEY`/`GEMINI_API_KEY` (presence checked, values not read). The repin has never been exercised. The Hermes root `logs/agent.log` and `errors.log` are 0 bytes, so the Hermes side leaves no evidence.

## 3. pagani: "never run" is a ledger blind spot plus a dead trigger

- No `agent=pagani` ledger line has ever been written. Hermes-engine runs do not write `runtime/agent-usage.log`. Pagani did run twice through the bus and Hermes: its briefs are in `areas/alt-ego/pagani/2026-08-22-*` and `2026-08-24-*`. Its other bus dispatches failed: 06-20 timed out at 420 s, 07-29..08-19 `Unknown agent`, 08-26 timed out at 720 s.
- **Its event trigger watches the wrong directory.** `JARVIS-Watcher-MidasPagani` (`bin/agents/midas-pagani-watcher.ps1`) polls `JARVIS/wiki/raw/agents/midas/` for a fresh midas brief, and midas has not written there since 07-28. Last fire: `queue/midas-pagani/.seen.log`, 07-29.
- Hermes profile: `mistral-medium-2604`, custom provider, `api_key: "${MISTRAL_API_KEY}"`, with the key present in the profile `.env`.
- Both profiles mount the Canva MCP through `npx -y mcp-remote https://mcp.canva.com/mcp`. It needs a one-time browser OAuth, and an OAuth prompt inside a headless dispatch would wait until the dispatch timeout. **This is a hypothesis, not measured.** It fits both 720 s timeouts on 08-26 and is worth one probe before any engine move.
- Both profiles carry a prepared `config.yaml.anthropic-2026-08-23.ready` (Hermes harness, provider anthropic, `anthropic/claude-sonnet-5`, keyed by the Claude subscription credentials). Someone staged the Anthropic move on 08-23 and never applied it.

## Proposal for /council (stage only; Kenneth ratifies)

**P1. Move midas and pagani to the Claude headless engine.** Add both to `_CLAUDE_ONLY_AGENTS` in subagent_client.py and its PowerShell twin in `_message.ps1` (the roster test `jarvis-voice/tests/test_agent_roster_consistency.py` must stay green). Give each a `_runner.ps1` registry lane so runs are ledgered. Route: sonnet-5, Class A, with the same rationale as `loop:altego-content` (pre-beta Alt. Ego positioning). Why move:
- Both have produced nothing scheduled in 6+ weeks.
- Every one of their bus dispatches that reached Hermes either timed out or produced an unledgered brief.
- The payloads carry vault context, which makes them Class A by COUNCIL.md section 2. Class A should not be on Mistral or Gemini at all. That is the argument the 08-23 `.ready` files already made.
- The Claude headless path now enforces the Higgsfield deny (`bin/lib/fleet-deny.json`). Hermes does not.

**P2 (no council needed; ANVIL can do it on a yes).** Fix the two dead triggers, whichever engine wins. Point the midas autoresearch freshness check and the pagani watcher at the directory midas actually writes (`areas/alt-ego/midas/`), or make midas write its brief to `JARVIS/wiki/raw/agents/midas/`. Until one of these changes, neither agent restarts on its own under any engine.

**Kill condition for P1:** if midas plus pagani on the Claude lane cost more than $10/week and no brief from them reaches a posted Alt. Ego reel within 21 days, demote them to on-demand only. **Kill check:** 2026-10-30.

Open question the council should answer first. Kenneth makes Alt. Ego reels by hand (memory `feedback_altego_reels_manual.md`). Before spending to revive midas/pagani, decide whether they should exist as scheduled seats at all.
