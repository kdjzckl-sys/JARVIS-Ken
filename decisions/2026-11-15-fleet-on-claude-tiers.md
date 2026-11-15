# Decision: The whole agent fleet runs on Claude, tiered by job, with homes and fan-out

Date: 2026-11-15
Status: active
Supersedes: `2026-08-23-class-a-third-party-egress.md` option 5 ("Hermes agents stay on NVIDIA / Gemini / Mistral"), **for agent dispatch only**. Extends `2026-10-09-midas-pagani-claude-lane.md` from two agents to all of them.
Called by: Kenneth, directly, in session: *"instead of the agents using models I want you to use the best suited models for thinking, coding, etc. and where agents can basically launch as many agents for tasks etc. I want the agents to have claude access on their own."*

## What could not be resolved

**Whether the Claude plan's usage limits absorb 14 agents that used to run on free lanes.** The Hermes fleet cost $0 in plan usage. It now draws on the same limits as Kenneth's interactive sessions and the 14 ratified loops. Nobody measured headroom before the move, so the first week of `runtime/agent-usage.log` is the measurement.

**Throughput on chained dispatch.** Hermes runs were parallel. The bus claude engine stays at one `claude -p` at a time (`tiers.json fanout.bus_claude_concurrency = 1`), because at ~90% commit two concurrent sessions are what produced WinError 1455. A Chairman pass that dispatches five agents now queues them. Real parallelism comes from in-process fan-out inside one session, not from more processes. That holds until the box has RAM headroom.

## The call

1. **Every agent runs on Claude, on the model its job needs** (`bin/agents/tiers.json`, the single source):
   `think` = `claude-opus-5-5` effort high (judgment, verification, security, synthesis, finance reasoning; 15 agents) ·
   `build` = `claude-opus-5-5` effort medium (stark) ·
   `produce` = `claude-sonnet-5-5` effort medium (research, drafting, content, lead-gen; 29) ·
   `fast` = `claude-haiku-5-5` effort low (inbox-processor, scout).
   Full model ids, never aliases (CLAUDE.md §8).
2. **The 14 remaining Hermes agents move to the Claude engine** by joining `_CLAUDE_ONLY_AGENTS` (aston, bmw, bolt, bugatti, extro, ferrari, ford, kenny, lambo, mercedes, nissan, structuro, ultron, vision). That's the same mechanism the 10-09 decision used. Hermes + `provider: anthropic` stays off the table: Anthropic bills third-party harnesses to extra usage, not to the plan (08-23, option 1, HTTP 400).
3. **Every agent has a home**: `os/<owner-os>/agents/<name>/` holds `MEMORY.md` (written by the agent under the SEAT-MEMORY open/close ritual) and `profile.json` (generated view). OS seats keep `os/<id>/`, and kernel agents live in `os/kernel/agents/`.
4. **Agents fan out.** Run as the main thread, an agent launches subagents in parallel through the Agent tool, in waves of up to 8, gated by the existing `ram-floor.py` PreToolUse hook. Three new forge leaves exist to be launched: `scout` (Haiku, lookups), `worker` (Sonnet, one piece of real work) and `checker` (Opus, refutes claims before they ship). Depth 2+ goes through `bin/agents/spawn.py`, which enforces the RAM floor, a 2-process slot cap, a depth cap of 2 and a ledger.
5. **Agents get Claude connectors of their own** on the headless engine: the jarvis vault MCP for everyone (read the second brain), Canva for the content agents (midas/pagani get back what the 10-09 move cost them), read-only Supabase/Neon/Vercel for stark/ultron/anvil, and read-only Calendar for chairman and the seats. `bin/lib/fleet-deny.json` still beats every grant.
6. **New agent `dean`** (career OS) for coursework under CLAUDE.md rule 11, with the ECON1403 hard block in its gate.

## Class A

This closes the residual the 08-23 decision named as unresolved. Those 14 agents' payloads (task plus inlined vault context, routinely Class A) no longer leave Anthropic, so the per-payload egress guard stops being the only wall for them.

## Not changed

- **Ratified loop routes.** `routing/policy.json` and `bin/loops/configs/*.loop.json` are the council's, so tiers.json governs agent dispatch only. Kenneth drew this same line on 11-06 (Opus for venture/build agents, not ratified loops).
- **Cron model pins in `bin/agents/registry.ps1`.** Three entries still pin `claude-sonnet-4-6`, and an explicit pin outranks the frontmatter. That's a `/council` item.
- **Hermes profiles stay on disk** as the rollback. Nothing was deleted.

## Rollback

Per agent: remove its name from `_CLAUDE_ONLY_AGENTS` (`jarvis-voice/jarvis_voice/subagent_client.py`) and `bin/agents/_message.ps1`, then restart the daemon. It falls back to its Hermes profile. Per tier: edit `bin/agents/tiers.json`, then run `python bin/agents/homes.py --apply`.

**Kill condition:** two or more nights in any 7-day window where agent dispatch is skipped or 429'd on plan limits, or any moved agent returns two empty or timed-out passes in a row on the Claude engine that it did not return on Hermes. Either one reverts the affected agents (or the whole move) and re-opens the tiering.
**Kill check:** 2026-11-29
