# JARVIS Voice

The voice daemon at `jarvis-voice/`. Wake word, TTS, orchestrator, AEC, mobile/text channels, outbound notifier. Distinct from `jarvis-ui` (which is the cockpit web UI).

## Current state
Multi-channel rework shipped 2026-05-22 (commits `5b02c13`, `0ff1a17`, `ec41b87`). Voice still works as before; Telegram + outbound notifier + AEC + CLI handle path all wired but most are flag-gated off pending one-time setup.

## Open threads

- **[2026-09-01, BOARD, staged — not applied]** Voice lanes carry unguarded Class A to third parties.
  `egress_guard` has exactly one call site (`subagent_client.py:506`); `briefs.py` and `orchestrator.py`
  never call it. Composer is hard-down (cerebras 402 account-wide). Recall (`_compose_grounded_answer`)
  and the classifier (`_classify_with_failover`) are LIVE on mistral, unguarded.
  **The guard cannot be reused here** — it blocks 8/8 real recall payloads (`identity.term` is
  non-allowlistable and contains `kenneth`/`jarvis`/`auctus`).
  Decision: `decisions/2026-09-01-voice-lane-egress-and-guard-reach.md`
  **Kill condition:** Kenneth reports reaching for /decide, /coach or recall and finding it unusable, OR retained voice logs show zero successful recall answers in the 30 days after the deterministic composer ships.
  **Kill check:** 2026-10-01

## Recent context

2026-09-10 — **C: drive hit 100% disk** (16-160MB free). Pirate's alumni sweep was blocked for ~1h; background sweeps died with `No space left on device`; ~150MB of week-old `%TEMP%` files cleared to finish the run. Scheduled sweeps will hit the same wall. Related: `memory/project_wsl_docker_sigbus.md` (I/O errors that look like corruption are usually C: full — check `Get-Volume C` first, not WSL `df`).
