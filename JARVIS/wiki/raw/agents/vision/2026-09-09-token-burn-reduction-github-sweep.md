---
agent: vision
query: Open-source (GitHub) techniques for lowering Claude / Claude Code token burn, evaluated against the JARVIS headless fleet
date: 2026-09-09
mode: litreview
domain: devsecops
top_finding: The three biggest levers are not GitHub tools at all — they are four unset Claude Code flags/env vars (`--max-budget-usd`, `CLAUDE_CODE_PROMPT_CACHE_TTL=1h`, `--exclude-dynamic-system-prompt-sections`, `CLAUDE_CODE_SIMPLE_SYSTEM_PROMPT=1`); measured on this box, every headless run rewrites a median 57,894-token cache prefix that no other run ever reads.
applies_to: [jarvis, auctus, general]
connects_to: [jarvis, agent-config-governance, llm-agent-isolation-taxonomy, chain-of-thought-compression, llm-parsimony]
---

# Token burn reduction for the JARVIS headless fleet — GitHub sweep + official-lever audit

`VERIFY: (1) the 57,894-token median cold-start cache write is per-run unshared waste, not a mismeasurement of interactive sessions; (2) --exclude-dynamic-system-prompt-sections actually removes the git-commit snapshot from the prefix, not just cwd/platform; (3) --max-budget-usd terminates a `-p` run cleanly enough that _runner logs a partial rather than a corrupt brief.`

## Mode

**litreview** — the request was a landscape sweep across seven technique families with per-candidate verification. 14 repos checked against the GitHub API, 6 official doc pages read, 1 upstream issue verified, and 4 measurements taken on this machine.

## Answer

The open-source ecosystem has almost nothing to offer this stack that it doesn't already have. RTK, tokenlab, modellab and the Routing Council already occupy the tool-output-filtering, measurement, quality-benchmarking and routing lanes, and every GitHub tool that would beat them either wants an `ANTHROPIC_BASE_URL` proxy (disqualified) or duplicates what's built. **The real finding is that four documented, zero-dependency Claude Code controls are unset across the entire fleet**, and one of them — the prompt-cache TTL — silently got *worse* the moment Kenneth hit the spend cap on 09-08, because Claude Code drops the main conversation from a 1-hour to a 5-minute cache TTL the instant you start drawing on usage credits [1]. Measured on this box: the median session in the JARVIS project writes **57,894 tokens** to cache on its first API call and reads only **19,653** — meaning roughly 58k tokens of standing preamble are billed at the *write* rate on every single one of ~40 daily headless runs, and no other run ever reads them. The one genuinely useful GitHub category is enforced tool-output filtering via `PreToolUse` hooks (ecotokens, token-goat), which is strictly better than RTK's advisory model because a hook can't be forgotten.

## The three highest-leverage moves

Ranked by (estimated $ saved here) ÷ (implementation effort), not by stars. Fleet baseline is measured, not assumed: `runtime/agent-usage.log`, Sept 1–8, **365 `_runner` dispatches, $805.20, mean $100.65/day, range $48.40–$166.69**.

### 1. `--max-budget-usd` on every `_runner` dispatch — effort: one line, saving: $10–30/day plus a hard guarantee

`bin/agents/_runner.ps1:439` builds `$claudeArgs` with `-p`, `--output-format json`, `--max-turns`, `--dangerously-skip-permissions`. There is **no dollar cap**, and `--max-budget-usd` is documented, print-mode-only, and counts subagent spend toward the cap [2]. `--max-turns` bounds turn *count*, not spend — and turns get monotonically more expensive as context grows, which is exactly the failure mode behind extro-loop's three `api_error_max_turns` burns on 09-07.

The spend is brutally skewed and the cap lands right on it. September, from the log:

| agent | runs | total | $/run |
|---|---|---|---|
| bmw | 6 | $182.25 | **$30.38** |
| hunter | 2 | $74.68 | **$37.34** |
| wow-source-automotive | 7 | $104.86 | $14.98 |
| extro | 4 | $42.41 | $10.60 |
| wow-source-services | 6 | $59.79 | $9.96 |

**19 runs — 5% of dispatches — account for $404.20, half the 8-day fleet bill.** A per-agent cap set near each agent's historical median (bmw $12, hunter $12, wow-source-* $8, everything else $4) bounds that tail without touching the ~300 cheap runs. This is the only lever on the list that is a *guarantee* rather than an optimization: it makes the 11:36 cap blowout structurally impossible rather than unlikely. Registry already carries per-agent `MaxTurns`; add a `MaxBudgetUsd` field beside it.

Caveat worth measuring before rollout: a budget-terminated run exits with an error, and `_runner`'s retry loop treats non-JSON stdout as transient and **retries once** — so a cap that's too tight buys you the run twice. Set caps at the 60th–75th percentile of each agent's history, not the median, and make the runner treat `Budget limit reached` as terminal-no-retry.

### 2. `CLAUDE_CODE_PROMPT_CACHE_TTL=1h` — effort: one env var, saving: ~$3–4/day, rising to more now that you're past the cap

This is the finding with the sharpest timing. Claude Code picks the cache TTL per request from a two-bucket table [1]:

| Request bucket | Subscription, within plan usage | **Usage credits**, API key, or cloud provider |
|---|---|---|
| Main conversation (interactive, `-p`, SDK) | One hour | **Five minutes** |
| Everything else (subagents, workflows, compaction) | Five minutes | Five minutes |

> "Once you go over your plan's usage limit and Claude Code draws on usage credits, you are billed for that usage, so Claude Code drops the main conversation to the cheaper five-minute TTL." [1]

Kenneth hit the monthly cap on 2026-09-08 at 11:36. **From that moment every `claude -p` in the fleet has been running on a 5-minute cache TTL** — and tokenlab already measured that a 5m TTL simulates **$128 worse over 35 days** (~$3.66/day) on this corpus, because the 8.6% of calls arriving after a >5-minute gap re-write at 12.5× a read. Scheduled agents firing on cron with 15-minute-plus gaps are the *worst possible* shape for a 5m TTL.

I confirmed neither `CLAUDE_CODE_PROMPT_CACHE_TTL`, `promptCacheTtl`, nor `ENABLE_PROMPT_CACHING_1H` appears anywhere in `bin/` or `.claude/settings.json`. Measured on the 60 most recent session files (1,389 deduped calls): **4,508,958 tokens written at 1h TTL vs 2,757,231 at 5m** — 38% of cache writes already landing in the expensive-because-short bucket.

Requires v2.1.242+; this box runs **2.1.266**, so it's available today.

**Do not blanket-set the subagent bucket to 1h.** `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL` defaults to 5m for a reason — a 1h write bills at 2.0× input vs 1.25× for 5m, and a subagent that lives 90 seconds and is never resumed should never pay the 2.0× premium. Run tokenlab's lever #1 simulation against the subagent slice specifically before touching it. This is precisely the distinction the naive "just set 1h everywhere" advice gets wrong.

This lever is also independently corroborated by a real upstream issue: `anthropics/claude-code#46829`, "Cache TTL silently regressed from 1h to 5m around early March 2026" — closed, 56 comments, and backed by a **119,866-API-call, two-machine analysis of `~/.claude/projects/` JSONL** finding a 20–32% increase in cache-creation costs [3]. That is the single best third-party measurement in this entire sweep, and it uses the same methodology tokenlab does.

### 3. Kill the per-run cold-start cache rewrite — effort: medium, ceiling: $9–23/day

**The measurement, taken on this box today.** Across 398 sessions in `~/.claude/projects/C--Users-lionelke-Downloads-JARVIS/`, deduped on `requestId`:

- median first-call `cache_creation_input_tokens`: **57,894**
- median first-call `cache_read_input_tokens`: **19,653**
- total first-call cache-write across those 398 sessions: **20,627,102 tokens**

The read side clusters on a handful of discrete values (15,272 / 17,958 / 37,115) — that's the shared static CLI prefix doing its job. The ~58k write is the part that is *unique per session and shared with nothing*. At ~40 headless runs/day that is ~2.3M cache-write tokens/day: **$9.3/day at Sonnet 5's 1h write rate ($4/1M), $23.2/day at Opus 5's ($10/1M)**, blended ~$12–20/day for a mixed fleet.

Why it isn't shared, per the official cache-scope rules [1]:

> "In Claude Code, the cache is effectively scoped to one machine and directory. The system prompt embeds the working directory, platform, shell, OS version, and auto memory paths... **Sequential sessions share the prefix only when the git status snapshot at startup matches, since the system prompt also captures branch and recent commits.**"

**(inference — this is the claim to verify first)** JARVIS runs an auto-commit Stop hook that commits the working tree every turn. That means the git status snapshot is different at the start of essentially every scheduled run, so no two sequential headless dispatches can share a prefix — by construction. The cost-optimization layer and the auto-commit layer are fighting each other, and nobody has priced the fight.

Two official controls attack this, both unset here:

- **`--exclude-dynamic-system-prompt-sections`** [2] — "Move per-machine sections from the system prompt (working directory, environment info, memory paths, git-repo flag) into the first user message. Improves prompt-cache reuse across different users and machines running the same task... Use with `-p` for scripted, multi-user workloads." This is the CLI equivalent of the Agent SDK's `excludeDynamicSections`, and the SDK docs frame it exactly at this case: "a fleet of agents running from different directories can reuse the same cached system prompt" [4]. **Caveat:** the flag's listed contents say "git-repo flag," not "branch and recent commits." Whether it removes the commit snapshot is unproven — that's verification item (2).
- **`CLAUDE_CODE_SIMPLE_SYSTEM_PROMPT=1`** [5] — "use a shorter system prompt and abbreviated tool descriptions on any model. The full tool set, hooks, MCP servers, and CLAUDE.md discovery remain enabled." Costs nothing to try, attacks the static half.

And the file-size half, which is Kenneth's to fix:

| file | bytes |
|---|---|
| `CLAUDE.md` (project) | 17,674 |
| `MEMORY.md` | 27,906 |
| `~/.claude/CLAUDE.md` (RTK) | 5,080 |
| `JARVIS/wiki/CLAUDE.md` | 18,358 |

Official guidance is "**Aim to keep CLAUDE.md under 200 lines**" and "move instructions from CLAUDE.md to skills — skills load on-demand only when invoked" [6]. `CLAUDE.md` is ~440 lines. `MEMORY.md` is already over its own limit and the harness told me so this session: *"WARNING: MEMORY.md is 26.9KB (limit: 24.4KB) — Only part of it was loaded."* You are paying a cache write for an index that is being truncated before the model reads it. Sections 6–9 of `CLAUDE.md` (capability routing, plugins, routing law, Decision Board) are pure reference that a scheduled `bmw` sourcing run never needs — those are skills, not standing context.

**Do not estimate the saving by dividing bytes by four** (playbook Part D). The A/B is cheap and deterministic: fire the same one-word prompt with and without the flags, read `usage.cache_creation` off `--output-format json`, and diff. That is a 20-minute measurement against a $12–20/day line item.

---

## The rest of the field, by technique family

### Prompt caching — tooling to verify hit rate

Verification got materially better in versions this box already runs, and none of it needs a GitHub tool:

- **`/usage` now prints a `Prompt cache (main)` line** (v2.1.251+): request count, share of input tokens from cache, miss count, tokens re-cached, and whether the cache is warm. From v2.1.260 it also **names the likely cause of the last miss**, e.g. `likely cause: tool definitions changed` [1][6]. This box is on 2.1.266.
- Claude Code counts a request as a miss when it "re-processed more than 5% and at least 2,000 tokens of what it could have read from cache" [6] — a usable definition to port into tokenlab.
- `claude -p "hello" --output-format json` → `usage.cache_creation.ephemeral_1h_input_tokens` / `ephemeral_5m_input_tokens` is the authoritative TTL check [1].
- `FORCE_PROMPT_CACHING_5M=1` exists specifically for A/B-ing the two TTLs [1]. That's the honest way to settle the TTL question rather than simulating it.

**Cache-breaking mistakes that are live risks here**, all from the official invalidation list [1]: switching model mid-session; changing effort mid-session (each effort level has its own cache — and `~/.claude/settings.json` sets `effortLevel: high` globally); a stdio MCP server's process exiting and reconnecting mid-session; **upgrading Claude Code** (`autoUpdatesChannel: latest` is set, so the fleet eats a full prefix rebuild on the first run after every silent auto-update — consider `DISABLE_AUTOUPDATER=1` on the headless lane and updating on a schedule Kenneth picks).

**Verified repo, and a decisive rejection:** `yujiachen-y/claude-code-cache-keepalive` (17★, MIT, last push 2026-04-14) keeps the cache warm across idle gaps via a `Stop`-hook block. Its own README disqualifies it here: *"It is only useful on API-key / token-metered billing. On Pro/Max subscription plans, your quota is gated by request count, not token cost — every keepalive turn eats your 5-hour quota. On subscriptions, this plugin makes things worse. Disable it."* Credit where due — that is more intellectual honesty than most of this category shows. Its value to us is the citation trail to issue #46829, not the code.

### Tool-output filtering — the one family where GitHub beats what's installed

RTK is advisory in Claude Code (a CLAUDE.md convention an agent can forget) and enforced only for the Hermes fleet. A `PreToolUse` hook is enforced *structurally* — it rewrites the command before output ever reaches the model, and there is no path around it. Anthropic documents the exact pattern, with a worked `jq`-based example returning `hookSpecificOutput.updatedInput` [6]. **Even if Kenneth adopts neither repo below, porting RTK's filters into a `PreToolUse` hook converts a convention into an invariant.** That is a fail-closed-gate argument, not a token argument, and it's the same reasoning as `[[2026-07-31-fail-closed-gates-over-llm-written-data]]`.

| repo | ★ | last push | license | mechanism | evidence quality |
|---|---|---|---|---|---|
| `hansipie/ecotokens` | 20 | 2026-07-29 | MIT | Rust; `PreToolUse` compresses shell output, `PostToolUse` compresses Read/Grep/Glob results | **Measured, methodology published.** 19,928 hook executions, 2026-03-06→05-27, 94,282,087 → 5,874,896 tokens. Single developer, self-reported, `docs/BENCHMARKS.md`. |
| `DFKHelper/token-goat` | 113 | 2026-09-09 | **PolyForm Noncommercial** | Node; re-read suppression (returns a diff), 97% image shrink, 180+ filter rules, compaction manifest, prompt-injection fencing. Explicitly supports Windows 10/11. | **Claimed.** "40–90%" appears as a headline with no linked methodology in the README. Treat as a claim. |

**Read the ecotokens number correctly.** "93.8% reduction" is a ratio over the bytes that flowed through the hook, and the same table says only **5,735 of 19,928 commands (28.8%) had any savings at all** — the headline is the ratio on the subset. It is a real measurement of a real thing, but it is not "your bill drops 93.8%." And per tokenlab's standing conclusion that 86% of this bill is prompt cache and 13.6% is output, tool-output filtering acts on the conversation layer — which compounds (every turn re-reads it) but is not where the bulk sits.

**Licensing gate on token-goat:** PolyForm Noncommercial. JARVIS runs Auctus client work and Alt. Ego. That is not obviously non-commercial use, and it is a licensing question before it is a technical one. ecotokens is MIT and has published methodology; if one of the two gets adopted, it should be that one — and it should go through **ultron** as a supply-chain review first, same as any new dependency (`CLAUDE.md` §6), since a `PreToolUse` hook sees every command the fleet runs. That is a broad read surface for a 20-star repo.

### MCP surface — the playbook is now partly stale

`docs/token-optimization.md` §F.10 records a 2026-08-17 measurement in which "MCP tool definitions" were the bulk of a $0.131 neutral-cwd floor, and notes `--tools none` failed to remove them. **That is no longer the mechanism.** MCP tool search is now on by default [7]:

> "Tool search keeps MCP context usage low by deferring tool definitions until Claude needs them. Only tool names and server instructions load at session start, so adding more MCP servers has minimal impact on your context window."

It requires Sonnet 4.5 / Haiku 4.5 / Opus 4.5 or later — the whole fleet qualifies — and it is **disabled when `ANTHROPIC_BASE_URL` points at a non-first-party host**, which is one more independent reason the OmniRoute/Headroom rejection in `CLAUDE.md` §7 was correct: a proxy doesn't just leak Class A, it silently re-inflates every prompt by un-deferring 10 servers' worth of tool schemas.

So the residual MCP tax is names + up to 2KB of server instructions each, across 10 servers — much smaller than §F.10 implies. `--strict-mcp-config --mcp-config <minimal.json>` still helps a headless run that needs no MCP at all (it also skips 10 stdio process spawns and the connect wait), but size it as a modest win, not the main event. The documented tuning knob is `ENABLE_TOOL_SEARCH=auto:N`, and `--disallowedTools "mcp__*"` is the *documented* way to remove every MCP tool from context — which is the thing `--tools none` failed to do [2].

### Turn/loop control — live here, and mostly already right

`--max-turns` is already set per-agent in `bin/agents/registry.ps1` (15–30), with a good comment on the bmw entry: *"capped 2026-06-12 (was 30) — bound runaway lead-gen cost (hit ~$9/run at 30)."* That instinct was right and it should be extended from turns to dollars — see move #1. Related official controls: `--json-schema` for validated structured output (output bills at ~5× input, so constraining the shape of what the model writes is a direct cut), and `--fallback-model`.

**One caution on `--fallback-model`:** it fires "when the primary model is overloaded or not available" [2]. A 429 from a *monthly spend cap* is not an overload, so do not expect it to have saved the four agents that died on 09-08. Fallback chains are an availability tool; `--max-budget-usd` is the spend tool. Don't confuse them.

### Retrieval instead of stuffing

Verified and real: `probelabs/probe` (701★, Apache-2.0, pushed 2026-09-09) — ripgrep speed plus tree-sitter extraction, returns whole functions rather than line fragments. `ast-grep/ast-grep` (15,818★, MIT, active) for structural search. `yamadashy/repomix` (28,262★, MIT, active) packs a repo with token counting — useful for *measuring* what a directory costs, less so for a fleet that reads narrowly already.

Honestly: Claude Code's own `Grep` + `Read(offset,limit)` + subagent isolation already implement this family, and `docs/token-optimization.md` §F.6 already says so. Anthropic's own current advice adds one thing not in the playbook — **code-intelligence plugins** for typed languages, where "a single 'go to definition' call replaces what might otherwise be a grep followed by reading multiple candidate files" [6]. Worth a look for Alt. Ego's TypeScript surface, not for the fleet.

### Prompt/context compression

`microsoft/LLMLingua` (6,639★, MIT, last push 2026-04-08) is the serious academic entry — EMNLP'23 and ACL'24, and the only thing in this sweep with peer review behind it. It compresses a prompt with a small local LM before sending. **There is no insertion point.** Claude Code assembles its own context; you cannot interpose LLMLingua without a proxy, and a proxy is disqualified. Its ideas are relevant to the Python/API-backed apps (Rev Engine, PropSignal) — not to `claude -p`. Files under `[[chain-of-thought-compression]]`.

Claude Code's native equivalents are `CLAUDE_CODE_AUTO_COMPACT_WINDOW` (set the auto-compact window in tokens, 100000–1000000) and custom compaction instructions in CLAUDE.md [5][6].

### Model / effort routing

Already owned by `routing/policy.json` and modellab, already applied (12 loops on `claude-sonnet-5`, zero bare aliases). **Do not spend effort here.** tokenlab already measured that *effort's entire ceiling is 3.4%* of the bill. `MAX_THINKING_TOKENS` exists and is unset [5], but note the trap: "models with adaptive reasoning choose their own thinking depth" and ignore nonzero budgets, so on a modern pin this env var may do nothing. Effort is a quality dial that happens to cost money, not a cost dial. The playbook already says this; I'm confirming it rather than re-deriving it.

### Batch API and off-peak

**Not reachable from a subscription-auth CLI.** The Batch API is an SDK/HTTP surface (`client.messages.batches.create`) requiring an API key; `claude -p` under subscription auth has no flag that routes a run through it. The 50% discount is real and documented in the playbook Part C, but it applies to the API-backed apps (Rev Engine nightly enrichment, PropSignal scoring), not to the 30 scheduled agents. Anyone proposing "just batch the fleet" is proposing an API-key relay, which re-opens the Class A question that `CLAUDE.md` §7 already closed.

---

## Evaluated and REJECTED

| Candidate | Verified | Reason for rejection |
|---|---|---|
| `agiwhitelist/tokdiet` (33★, pushed 2026-06-18) | yes | "Local streaming **reverse proxy** between AI coding agents and models." Requires `ANTHROPIC_BASE_URL`. Same class as OmniRoute/Headroom — breaks subscription auth for the whole headless fleet, and per [7] a non-first-party base URL **also disables MCP tool search**, silently re-inflating every prompt. Rejected twice over. |
| OmniRoute / Headroom proxy mode | — | Already rejected in `CLAUDE.md` §7. Nothing found that changes that. |
| `BeehiveInnovations/pal-mcp-server` (11,737★, last push 2025-12-15) | yes | Routes Claude Code work to Gemini/OpenAI/OpenRouter/Grok. **Class A cannot leave Anthropic.** Also 9 months stale. |
| `ccusage/ccusage` (18,452★, active) | yes | Genuinely good, and **superseded**. It parses the same `~/.claude/projects/**/*.jsonl` corpus tokenlab already parses. tokenlab additionally does `requestId` dedupe (naive summing over-counts 2.4×), ET day boundaries, `--reprice`, and `pin-audit`. Adopting ccusage would be a downgrade with extra steps. |
| `yujiachen-y/claude-code-cache-keepalive` (17★) | yes | Author states it makes subscription plans *worse*. Correct call; keep the citation, drop the code. |
| `microsoft/LLMLingua` (6,639★) | yes | No insertion point into Claude Code without a proxy. Keep for the API-backed Python apps. |
| `ASK-Ai-Canada/ASK-Claude-Token-Optimizer` (23★) | yes | Claims "up to **98.9%**" reduction. **Proprietary binary**, no source, no methodology, freemium-with-revenue-threshold licensing. An unfalsifiable number attached to a closed binary that would sit in the tool path of a Class A fleet. Hard no. |
| `Aimaghsoodi/foveance` (21★, Apache-2.0) | yes | "Cut input tokens up to 82% — **losslessly**." A lossless codec cannot reduce what the *tokenizer* charges unless the model decodes it, and no methodology is linked from the README. Claim, not measurement. No Claude Code insertion point regardless. |
| `VibeCodingWithPhil/agentwise` (46★, last push 2025-11-24) | yes | "15–30% token optimization" in the description, README claim only, ~10 months stale. |
| `DFKHelper/token-goat` | yes | **Conditional reject on licensing**, not on technique. PolyForm Noncommercial vs. commercial use here. Revisit if the license changes or if Kenneth gets written clarity. |
| Claude Code **agent teams** | — | Documented at "**approximately 7× more tokens** than standard sessions when teammates run in plan mode" [6]. Disabled by default (`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS`). Leave off. Flagged so nobody enables it looking for a speedup. |
| Batch API for the fleet | — | Not reachable from subscription-auth `claude -p`. Would require an API-key relay. |

**Families with no maintained implementation found:** enforced tool-output filtering *for Windows PowerShell specifically* — ecotokens and token-goat both target bash-ish hook scripts, and JARVIS's tool surface is PowerShell-first. The manual version is the one Anthropic documents: a `PreToolUse` hook on `matcher: "Bash"` that emits `hookSpecificOutput.updatedInput` with a rewritten command [6]. RTK's filter table is the content; the hook is the enforcement. That's a small in-repo build, not a dependency.

---

## How this applies to Kenneth's stack

Concretely, in dependency order:

1. **`bin/agents/registry.ps1` + `bin/agents/_runner.ps1:439`** — add `MaxBudgetUsd` per agent, append `--max-budget-usd` to `$claudeArgs`, and make `Budget limit reached` terminal-no-retry in the `$maxAttempts` loop. Start with bmw/hunter/wow-source-*/extro.
2. **The fleet's env** — `CLAUDE_CODE_PROMPT_CACHE_TTL=1h`. Leave `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL` alone until tokenlab's lever-1 simulation is run against the subagent slice. Consider `DISABLE_AUTOUPDATER=1` on the headless lane so auto-updates stop rebuilding the prefix at random.
3. **The A/B** — one-word prompt from `$RepoRoot`, four arms: baseline / `--exclude-dynamic-system-prompt-sections` / `CLAUDE_CODE_SIMPLE_SYSTEM_PROMPT=1` / both. Read `usage.cache_creation` off the JSON envelope. This settles the $9–23/day question with about $2 of measurement.
4. **`CLAUDE.md` and `MEMORY.md`** — §§6–9 of CLAUDE.md are reference, not standing instruction; they belong in skills. MEMORY.md is over its limit and being truncated, so trimming it costs nothing in capability and refunds a cache write on every run.
5. **`docs/token-optimization.md` §F.10 needs an amendment** — the MCP-tool-definition mechanism it describes was superseded by tool search being on by default. The *conclusion* (neutral `cwd` is the biggest per-call lever) may still hold; the *reason* changed. Per lesson `[les-00004]`, re-derive the $0.299 / $0.131 numbers on 2.1.266 before citing them again. An inherited measurement is a claim to verify, not a fact to build on — and this one is 23 days and many CLI versions old.
6. **`bin/tokenlab/analyze.py`** — add a fifth lever block: cold-start cache write per session, and a cache-miss classifier using Anthropic's own definition (>5% and ≥2,000 tokens re-processed). tokenlab is the right home for this; it's Class C and free.

**Where this does *not* help, stated plainly:** `runtime/agent-usage.log` covers `_runner` dispatches only, and tokenlab's standing conclusion is that **the interactive `cli` lane is 63% of spend and is governed by nothing.** Every lever in this brief acts on the 37%. Halving the fleet bill still leaves the larger, ungoverned half untouched. The highest-value *next* brief is about the interactive lane, not this one.

For **Auctus** and **Alt. Ego** specifically: the `PreToolUse` hook pattern is the transferable idea — it is the same fail-closed-gate shape as Alt. Ego's RLS policies and Rev Engine's `applyEvidenceGate`. A convention an agent can forget is not a control; a hook it cannot route around is.

## How this connects to the wiki

- **Strengthens** `[[jarvis]]` — adds a measured cost model for the headless lane: median 57,894-token cold-start cache write, $100.65/day mean over 365 dispatches, 5% of runs carrying 50% of spend.
- **Strengthens** `[[agent-config-governance]]` — `--max-budget-usd` and `MaxBudgetUsd` in the registry are config-level spend governance, the same shape as `MaxTurns`, and the same "stage, then Kenneth ratifies" contract as `routing/apply.ps1`.
- **Strengthens** `[[llm-agent-isolation-taxonomy]]` — subagents get their own system prompt, tool set and cache, and fall in the 5m TTL bucket regardless of plan [1]. Isolation has a measurable price, not just a security benefit.
- **Contradicts** `docs/token-optimization.md` §F.10 (not a wiki page, but the load-bearing internal doc) — MCP tool definitions are deferred by default as of current versions, so the mechanism behind the measured floor has changed. Also contradicts its implicit assumption that the 1h TTL is stable: it silently becomes 5m the moment you draw on usage credits.
- **Relates to** `[[chain-of-thought-compression]]` — LLMLingua and Claude Code's compaction are the same family, different insertion points.
- **New page worth writing:** `[[claude-code-prompt-cache-mechanics]]` — the layer model (system prompt / project context / conversation), the full invalidation list, the two TTL buckets and the usage-credit downgrade, and cache scope including the git-snapshot rule. This is the substrate several future briefs will cite.
- **New page worth writing:** `[[headless-fleet-cost-control]]` — the per-run budget cap, turn caps, retry interaction, and the "5% of runs carry 50% of spend" distribution as a general pattern for scheduled agent fleets.

## Where we're uncertain

- **The git-snapshot hypothesis is an inference.** The docs say the system prompt "captures branch and recent commits" and that sequential sessions share a prefix only when the git status snapshot matches. That the auto-commit Stop hook is therefore the primary invalidator is reasoning, not measurement. The A/B settles it. If it's wrong, most of move #3's estimate evaporates and the ~58k is simply CLAUDE.md + memory, which is a different (and easier) fix.
- **`--exclude-dynamic-system-prompt-sections` lists "git-repo flag," not "recent commits."** These may be different things. Unverified.
- **The 398-session sample mixes interactive and headless.** Both run from the same project directory, so I could not cleanly separate them from the JSONL alone. The 57,894 median could skew either way for the headless-only lane. `_runner` could tag its sessions with `--session-id` or `--name` to make this separable going forward — a cheap instrumentation fix.
- **`prices.json` is stamped `as_of: 2026-06-24`.** Every dollar figure derived from it inherits that staleness. A price is a perishable fact, same as a model pin.
- **ecotokens' 93.8% is one developer's workstation over 12 weeks.** Published methodology, but n=1 machine and self-reported. Not independently replicated.
- **token-goat's 40–90% is a README claim.** No methodology found. Labeled as such throughout.
- **`DISABLE_NON_ESSENTIAL_MODEL_CALLS` does not appear** in the current env-vars reference. It may have been renamed or removed. I did not cite it, and neither should anything downstream. `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` is real and documented but governs telemetry/auto-update traffic, not model calls — it is a nice-to-have, not a cost lever.
- **I did not fire a live measurement run.** With the fleet at the spend cap I judged a `claude -p` probe unwise mid-brief. Everything above is from the existing transcript corpus and the official docs.

## If Kenneth wants to push further

1. **The interactive lane is 63% of spend and has no governance layer at all.** Every lever here fixes the smaller half. A follow-up brief on interactive-session cost — `/clear` discipline, session length distribution, the context tax curve tokenlab already computes, and what a `statusline` cost readout would change behaviorally — is worth more dollars than this one.
2. **Build the `PreToolUse` hook that makes RTK structural.** Small in-repo build, no dependency, no supply-chain review, and it converts the single most-cited convention in the playbook into an invariant the fleet cannot forget. Then measure it with tokenlab and find out whether ecotokens' 93.8% is anywhere near true on a PowerShell-first tool surface.

## Sources

Accessed 2026-09-09. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **Anthropic — How Claude Code uses prompt caching.** https://code.claude.com/docs/en/prompt-caching — the TTL bucket table, the usage-credit downgrade, the full invalidation list, cache scope and the git-snapshot rule, `CLAUDE_CODE_PROMPT_CACHE_TTL`, `FORCE_PROMPT_CACHING_5M`. The load-bearing source for moves #2 and #3. Tier: **primary**.
2. **Anthropic — Claude Code CLI reference.** https://code.claude.com/docs/en/cli-reference — `--max-budget-usd`, `--exclude-dynamic-system-prompt-sections` (verified verbatim at line 88 of the raw `.md`), `--strict-mcp-config`, `--disallowedTools`, `--max-turns`, `--json-schema`, `--fallback-model`. Tier: **primary**.
3. **anthropics/claude-code issue #46829** — "Cache TTL silently regressed from 1h to 5m around early March 2026, causing quota and cost inflation." https://github.com/anthropics/claude-code/issues/46829 — closed, 56 comments, 119,866 API calls across two machines, 20–32% cache-creation cost increase. The best third-party measurement in the sweep, and it uses tokenlab's methodology. Tier: **primary** (vendor issue tracker with published data).
4. **Anthropic — Agent SDK, Modifying system prompts.** https://code.claude.com/docs/en/agent-sdk/modifying-system-prompts — "Improve prompt caching across users and machines," `excludeDynamicSections`, the explicit fleet-of-agents framing, and the stated tradeoff. Tier: **primary**.
5. **Anthropic — Environment variables reference.** https://code.claude.com/docs/en/env-vars — `CLAUDE_CODE_SIMPLE_SYSTEM_PROMPT`, `CLAUDE_CODE_PROMPT_CACHE_TTL`, `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL`, `MAX_THINKING_TOKENS`, `MAX_MCP_OUTPUT_TOKENS`, `BASH_MAX_OUTPUT_LENGTH`, `CLAUDE_CODE_AUTO_COMPACT_WINDOW`, `ENABLE_TOOL_SEARCH`. Tier: **primary**.
6. **Anthropic — Manage costs effectively.** https://code.claude.com/docs/en/costs — the `Prompt cache (main)` line and the 5%/2,000-token miss definition, the `PreToolUse` filtering hook with worked example, "keep CLAUDE.md under 200 lines," move-instructions-to-skills, agent teams at ~7×, background token usage. Tier: **primary**.
7. **Anthropic — Connect Claude Code to tools via MCP § Scale with MCP tool search.** https://code.claude.com/docs/en/mcp — tool deferral on by default, model requirements, `ENABLE_TOOL_SEARCH` value table, `alwaysLoad`, the non-first-party-base-URL disablement. The source that dates §F.10 of the internal playbook. Tier: **primary**.
8. **hansipie/ecotokens.** https://github.com/hansipie/ecotokens — 20★, MIT, Rust, last push 2026-07-29. PreToolUse/PostToolUse output compression; 19,928 hook executions, 93.8% reduction, methodology in `docs/BENCHMARKS.md`. Tier: **primary** (source + published methodology).
9. **DFKHelper/token-goat.** https://github.com/DFKHelper/token-goat — 113★, PolyForm Noncommercial, TypeScript, last push 2026-09-09. Re-read suppression, image shrink, 180+ filter rules, Windows-supported. 40–90% is a README claim. Tier: **scraped** (claim, not measurement).
10. **yujiachen-y/claude-code-cache-keepalive.** https://github.com/yujiachen-y/claude-code-cache-keepalive — 17★, MIT, last push 2026-04-14. Stop-hook cache keepalive; README states it harms subscription plans. Tier: **primary** (source).
11. **ccusage/ccusage.** https://github.com/ccusage/ccusage — 18,452★, active. JSONL usage analyzer; superseded here by `bin/tokenlab/`. Tier: **primary** (source).
12. **microsoft/LLMLingua.** https://github.com/microsoft/LLMLingua — 6,639★, MIT, last push 2026-04-08. EMNLP'23 / ACL'24 prompt compression. Tier: **primary** (source + peer-reviewed papers).
13. **probelabs/probe.** https://github.com/probelabs/probe — 701★, Apache-2.0, pushed 2026-09-09. ripgrep + tree-sitter semantic code search. Tier: **primary** (source).
14. **agiwhitelist/tokdiet.** https://github.com/agiwhitelist/tokdiet — 33★, pushed 2026-06-18. Local reverse proxy; disqualified on `ANTHROPIC_BASE_URL`. Tier: **primary** (source, for the rejection).
15. **ASK-Ai-Canada/ASK-Claude-Token-Optimizer.** https://github.com/ASK-Ai-Canada/ASK-Claude-Token-Optimizer — 23★, proprietary binary, "up to 98.9%" unfalsifiable. Tier: **scraped**.
16. **Aimaghsoodi/foveance.** https://github.com/Aimaghsoodi/foveance — 21★, Apache-2.0. "82% losslessly," no linked methodology. Tier: **scraped**.
17. **Local measurement, this box, 2026-09-09.** `~/.claude/projects/C--Users-lionelke-Downloads-JARVIS/*.jsonl`, 398 sessions, deduped on `requestId`: median first-call cache_create 57,894 / cache_read 19,653; and `runtime/agent-usage.log`, 365 `_runner` dispatches Sept 1–8, $805.20. Claude Code 2.1.266. Tier: **primary** (direct measurement).

### Triangulation notes

- **"Claude Code drops to a 5-minute cache TTL once you draw on usage credits."** Triangulated across [1] (the bucket table, stated explicitly), [3] (an independent 119,866-call two-machine measurement of the same phenomenon in March 2026, finding 20–32% higher cache-creation cost), and [17] (local: 2,757,231 of 7,266,189 recent cache-write tokens landed in the 5m bucket). Three independent lines converge. **Confirmed.**
- **"MCP tool definitions no longer dominate the headless per-call floor."** [7] states deferral is the default and names the model requirement; [1] independently confirms it from the cache side ("Deferred tools, the default on supported models: a server connecting... doesn't disturb anything already cached"); [2] documents `--disallowedTools "mcp__*"` as the removal path. Converges. **Confirmed as a mechanism change.** What it does to the *dollar* floor on 2.1.266 is **unverified** — the $0.299/$0.131 figures were measured on 2026-08-17 and have not been re-derived.
- **"Every headless run pays a ~58k-token cache write nothing else reads."** The 57,894 median is **measured** [17]. That it is *unshared* rests on [1]'s cache-scope rule plus the observation that first-call reads cluster on only three values while writes vary continuously — strong, but **the causal attribution to the auto-commit hook is inference**, and the sample does not separate interactive from headless. This is the claim most worth an adversarial pass.
- **Tool-output filtering effect size.** ecotokens [8] publishes 93.8% with methodology; token-goat [9] claims 40–90% without. They do not corroborate each other — they are one measurement and one claim in the same family, and the measurement's own table (28.8% of commands saved anything) undercuts the headline reading. **Directionally right, magnitude unverified for this stack.**
