# Token Optimization Playbook (Claude)

The standing reference for spending fewer tokens per unit of work across everything Kenneth runs on Claude — Claude Code CLI, the 15-agent fleet, the autonomous loops, and the API-backed apps (Rev Engine, PropSignal, Alt. Ego, Wall Street OS). Two surfaces, different levers. Read the surface that matches what you're touching.

**North star:** tokens are the budget. Every optimization is one of three moves — (1) **send fewer tokens** (compress input, trim context), (2) **pay less per token** (caching, batch, right-sized model), or (3) **generate fewer wasted tokens** (verify-once, no re-derivation, terse output). Facts here are grounded in the `claude-api` skill (models, pricing, caching mechanics current as of 2026-07).

---

## Part A — Model pricing & routing (the biggest single lever)

Model choice dominates cost. Getting this right is worth more than every micro-optimization combined.

| Model | Input $/1M | Output $/1M | Context | Use for |
|---|---|---|---|---|
| Claude Fable 5 | $10.00 | $50.00 | 1M | Only when explicitly chosen — hardest long-horizon work. Not the default upgrade. |
| Opus 4.8 | $5.00 | $25.00 | 1M | Default for hard reasoning, agentic coding, judge/verify stages |
| Sonnet 5 | $3.00 ($2 intro→2026-08-31) | $15.00 ($10 intro) | 1M | High-volume production, most app inference, near-Opus quality on coding/agentic |
| Haiku 4.5 | $1.00 | $5.00 | 200K | Classification, extraction, routing, cheap mechanical passes, speed-critical |

**Routing rules:**
- **Output tokens cost ~5× input.** The expensive half of any request is what the model *writes*. Terse-output instructions and low `effort` on cheap stages save more than trimming input.
- **Right-size per stage, not per app.** A fan-out pipeline should run finders on Sonnet/Haiku and reserve Opus for the judge/verify stage. In workflows, set `effort: 'low'` on mechanical stages, `high`/`xhigh` only on the hard ones.
- **Don't switch models mid-conversation** — it invalidates the entire prompt cache (caches are model-scoped). If a sub-task needs a cheaper model, spawn a subagent for it and keep the main loop on one model.
- **`effort` is a token dial.** `output_config: {effort: "low"|"medium"|"high"|"xhigh"|"max"}` (default `high`). Lower effort → fewer/consolidated tool calls, less preamble, terser confirmations. Sweep `medium`/`high`/`xhigh` on real evals; higher isn't always better and often *costs more for equal quality*. Reserve `max` for correctness-over-cost.

---

## Part B — Prompt caching (the biggest API-side lever)

Cache reads cost **~0.1×** base input price; writes cost **1.25×** (5-min TTL) or **2×** (1-hour TTL). For any repeated large prefix (system prompt, tool list, shared document, few-shot examples), this is up to **90% off** the cached portion.

### The one invariant
**Caching is a prefix match. Any byte change anywhere in the prefix invalidates everything after it.** Render order is `tools` → `system` → `messages`.

### Design rules
- **Freeze the system prompt.** Never interpolate `datetime.now()`, a session ID, a UUID, or a per-request flag into `system` — it sits at the front and invalidates everything downstream. Inject volatile context *later* in `messages`.
- **Stable content first, volatile last.** Put the frozen preamble before the last `cache_control` breakpoint; put the varying question after it.
- **Deterministic serialization.** `json.dumps(d, sort_keys=True)`; never iterate a `set` into a prompt.
- **Don't change the tool set mid-session** — tools render at position 0; add/remove/reorder invalidates the whole cache. Use tool-search (appends schemas) for dynamic discovery.
- **Place the breakpoint at the end of the *shared* portion,** not the end of the whole prompt — otherwise every request writes a distinct entry and nothing is ever read.

### Syntax (Python)
```python
client.messages.create(
    model="claude-opus-4-8", max_tokens=16000,
    system=[{"type": "text", "text": LARGE_STABLE_PROMPT,
             "cache_control": {"type": "ephemeral"}}],   # or {"ttl": "1h"}
    messages=[{"role": "user", "content": question}],
)
```
Top-level `cache_control={"type":"ephemeral"}` auto-caches the last cacheable block — simplest when you don't need fine placement.

### Verify it's working
Check `usage.cache_read_input_tokens`. If it's **zero across repeated identical-prefix requests, a silent invalidator is at work** — diff the rendered prompt bytes between two requests. Total prompt size = `input_tokens + cache_creation_input_tokens + cache_read_input_tokens`; `input_tokens` is the *uncached remainder only*.

### Economics / gotchas
- Min cacheable prefix: **4096 tokens** on Opus 4.8/4.7/Haiku 4.5; **2048** on Fable 5/Sonnet 4.6; **1024** on Sonnet 4.5. Below the floor it silently won't cache (`cache_creation_input_tokens: 0`).
- Break-even: 5-min TTL pays off at **2 requests**; 1-hour TTL needs **3+**. Use 1h only for bursty traffic with gaps > 5 min.
- **20-block lookback:** a breakpoint walks back at most 20 content blocks. Long agentic turns (many tool_use/result pairs) blow past this — place an intermediate breakpoint every ~15 blocks.
- **Concurrent fan-out:** N parallel requests with the same prefix all pay full price (none can read what the others are still writing). Send 1, await first streamed token, then fire the rest.
- **Pre-warm** with `max_tokens: 0` at startup only when first-request latency is user-visible AND the prefix is large AND there's a quiet moment before traffic. Skip it for continuous traffic (real requests keep it warm) or per-user-varying prefixes.

---

## Part C — Batch API (50% off, non-latency-sensitive)

`client.messages.batches.create(...)` processes up to 100k requests async at **half price** on all tokens. Most complete within 1 hour (max 24h). All features work inside a batch — vision, tools, **prompt caching** (shared system prompt across all requests).

**Use it for:** overnight enrichment (Rev Engine nightly), bulk classification/extraction, any queue where "within the hour" is fine. Results arrive in **any order** — key by `custom_id`, never by position.

```python
batch = client.messages.batches.create(requests=[
    Request(custom_id=f"lead-{i}", params=MessageCreateParamsNonStreaming(
        model="claude-haiku-4-5", max_tokens=256,
        system=shared_cached_system,      # cache_control on the shared block
        messages=[{"role":"user","content": item}]))
    for i, item in enumerate(items)])
# poll retrieve(batch.id).processing_status == "ended", then stream results()
```
Batch + Haiku + prompt caching stacks all three levers — this is the cheapest possible way to run a large qualification/extraction job. (Note: Batch API is not available on Bedrock/Vertex, and the Fable-5 `fallbacks` param is rejected inside a batch.)

---

## Part D — Token counting (measure before you optimize)

**Never estimate Claude tokens with `tiktoken`** — it's OpenAI's tokenizer and undercounts Claude by ~15–20% (worse on code). Use the real endpoint, which is free and model-specific:

```python
n = client.messages.count_tokens(model="claude-opus-4-8",
        system=system, messages=messages).input_tokens
```
CLI: `ant messages count-tokens --model claude-opus-4-8 --message '{role: user, content: "@./CLAUDE.md"}' --transform input_tokens -r`

Use it to: cost a prompt before sending, diff a file's token weight across versions (count each, subtract), and re-baseline when changing models — **Opus 4.7/4.8 and Sonnet 5 use a newer tokenizer that produces ~30% more tokens than Sonnet 4.6 for the same text.** Don't reuse counts across tokenizer families.

---

## Part E — Context management for long-running agents & loops

For the autonomous loops and long agent runs, context bloat is the silent token drain — every turn resends the full history.

- **Context editing** (beta `context-management-2025-06-27`): *clears* (deletes) stale content. `clear_tool_uses_20250919` drops old tool results (optionally their inputs too); `clear_thinking_20251015` drops thinking blocks. Use when old tool outputs are dead weight.
- **Compaction** (beta `compact-2026-01-12`): *summarizes* earlier context server-side when nearing the window. **Critical: append the full `response.content` (including the compaction block) back each turn** — extracting only the text silently loses the compaction state.
- **Task budgets** (beta `task-budgets-2026-03-13`, min 20k): give an agentic loop a token ceiling it *sees* and paces against — distinct from `max_tokens` (an enforced cap the model can't see). Counts what the model generates + tool results it reads this turn, not resent history.
- **Choose:** editing prunes stale turns; compaction summarizes near the limit; memory (a `.md` file the agent reads/writes) persists across sessions. Long loops often use all three.

---

## Part F — Claude Code CLI & the agent fleet (interactive/agentic side)

This is where Kenneth's day-to-day and the dispatched agents burn tokens. Levers here are behavioral, not API params.

1. **RTK is already the front-line lever** — every command prefixed `rtk` (60–90% off tool output). This is enforced auto-rewrite for the 15 agents and advisory in CLAUDE.md. Keep using it, including inside `&&` chains.
2. **`/clear` between unrelated tasks.** A stale long context is resent every turn. Clear when switching from one area to another — don't carry Rev Engine context into an Alt. Ego session.
3. **Subagents keep the main thread clean** (CLAUDE.md rule 4: >2 sources or >1 area → subagent). The subagent's context is discarded on return; only its conclusion re-enters the main thread. This is a token *containment* strategy, not just organization.
4. **Trim per-agent tool scope.** Fewer tools = fewer schemas in every request's prefix. The fleet already scoped 13/30 agents; unused tools are permanent prefix tax on every call.
5. **CLAUDE.md hygiene.** The system prompt is resent every turn and is the cache prefix — bloat here is paid continuously. Keep it tight; it's the highest-leverage file in the repo for token cost.
6. **Read narrowly.** Prefer targeted Grep/Read (offset+limit) over reading whole files; use `Explore`/`Task` agents for broad fan-out searches so the file dumps land in a subagent's context, not the main thread.
7. **Terse output by default** (already in `feedback_content_visual_defaults` / one-pass deliverables). Output tokens are 5× input — verbose narration is the single most wasteful habit.
8. **Verify-once, don't re-derive.** The harness tracks file state after edits; re-reading a just-edited file to "check" is pure waste. Facts established earlier in a conversation don't need re-deriving.
9. **Eval-gated loops** already exist — extend the same discipline: a loop that regenerates until a rubric passes should cap iterations and run finders cheap, judges dear.
10. **The headless per-call floor — measured 2026-08-17, and it dwarfs most other levers here.** A `claude -p` fired from the repo root pays for `CLAUDE.md` **plus every MCP tool definition** before it reads a word of the task. Measured: a prompt whose entire content was *"Reply with exactly the word: PONG"* returned `PONG` and cost **$0.299** on Sonnet. On Haiku the same trivial prompt measured **260,269 tokens against a 200k limit and hard-failed** — the model never even saw the task.

    That is a per-**call** floor, not per-task, so it scales with fleet chattiness, not with work done. At ~30 headless calls a night that is ~$9/night of pure preamble. It also means a "cheap" model is not cheap in this position: routing a mechanical job to Haiku from the repo root doesn't save money, it fails outright.

    **The floor has two components, and only one is reducible.** Same one-word prompt, same model, only `cwd` changed:

    | `cwd` | cost | what it carries |
    |---|---|---|
    | repo root | **$0.299** | CLI base + MCP tool definitions + `CLAUDE.md` + repo MCP scope |
    | neutral (`%TEMP%`) | **$0.131** | CLI base + MCP tool definitions |

    So **~$0.168/call (56%) is repo context and is recoverable by moving the `cwd`**; the remaining ~$0.131 is the CLI's own prefix and is not. `jarvis-voice/jarvis_voice/app_bridge.py` already banks this deliberately ("Neutral cwd so no stray CLAUDE.md is auto-injected"). Any headless call that does not need to read repo files should do the same — that is the single largest per-call lever in this document.

    Two more notes:
    - **Cutting the MCP surface** attacks the residual $0.131. This is §F.4's point about per-agent tool scope, except that the tool *definitions* are the tax and they load per call whether or not the agent uses them.
    - **`--tools none` did not remove them.** The failing Haiku measurement above was taken *with* `--tools none` set and the payload still reported tool definitions as the bulk. Treat the flag as unproven until measured.

    Re-measure on your own setup before optimizing anything else in Part F: send a one-word prompt from the target `cwd` and read `total_cost_usd` off the `--output-format json` envelope. Whatever that number is, you pay it on every single call. Per-lane costs are now visible in `runtime/agent-usage.log` (see `docs/jarvis-usage-control.md`).

---

## Quick decision table

| Situation | Move |
|---|---|
| Repeated large system prompt / shared doc | Prompt caching, breakpoint on last stable block |
| Bulk job, latency doesn't matter | Batch API (+ Haiku + caching) |
| "How big is this prompt/file?" | `count_tokens`, never tiktoken |
| Long agent run bloating context | Context editing → compaction → task budget |
| Cheap mechanical stage in a pipeline | Haiku/Sonnet + `effort: low` |
| Hard judge/verify stage | Opus 4.8 + `effort: high/xhigh` |
| Interactive session drifting to a new area | `/clear` |
| Broad search across many files | Subagent (Explore/Task), not main thread |
| Any shell/tool command | `rtk <cmd>` |
| Cache reads showing zero | Hunt the silent invalidator (timestamp/UUID/unsorted JSON/varying tools) |

---

## Anti-patterns (stop doing these)

- Interpolating a timestamp/session-ID/UUID into a cached system prompt → cache never hits.
- Switching models or tool sets mid-conversation → full cache rebuild.
- Estimating tokens with `tiktoken` → 15–20% wrong for Claude.
- Lowballing `max_tokens` → truncation mid-thought → a full retry (double spend).
- Reaching for Fable 5 or `effort: max` reflexively → pay premium for no gain; sweep and measure.
- Carrying dead context across unrelated tasks in one CLI session → every turn resends it.
- Verbose narration and re-derivation of known facts → output tokens at 5× input, wasted.

_Grounded in the `claude-api` skill (pricing/caching/batch/tokenizer facts current as of 2026-07). Re-check pricing and tokenizer deltas on model launches._

---

## Part G — The revolver (free-tier chambers, Class B only)

Parts A–F make Claude cheaper. This part is about **not calling Claude at all** when something free can do the job — and about why that lever is much smaller than it first looks.

The implementation is `bin/revolver/`; the constitution is `routing/REVOLVER.md`; the catalog is `bin/revolver/chambers.json`. A **chamber** is one free-tier OpenAI-compatible endpoint plus one model on it. A **route** (`rev-classify`, `rev-extract`, `rev-draft`, `rev-reason`, `rev-code`, `rev-long`) is a fit-shaped request with an ordered chamber list behind it. Firing a route walks the list until one answers, rotating within a tier to spread quota.

**It is not a gateway.** No `ANTHROPIC_BASE_URL`, no local proxy, no third party in the path — that is exactly why OmniRoute and Headroom were rejected (`CLAUDE.md` §7) and the constraint has not changed.

### The ceiling, stated first

**All 13 production loops are Class A. The revolver routes none of them.** A hosted free chamber can never carry Class A, so the spend that actually hurts — the goal-runner's ~$114/night — is untouched by this. The one free route that could ever carry a Class A loop is a **local model**, because nothing leaves the box. On a GPU-less machine that caps out near 8B. That is the honest shape of this lever; anything else is wishful arithmetic.

Where it does pay:

1. **New Class B work** — public-web research, generic drafting from a sanitized brief, mechanical classification of public text.
2. **Governing free lanes that already exist.** FRIDAY's fast lane and the voice intent classifier have been calling these same providers for months, off-budget and un-gated. See `routing/policy.json → revolver.live_unmanaged_lanes`.

### Two fail-closed gates

- **Class gate** — a Class A workload can only reach a chamber whose ceiling is A. Structural, not procedural.
- **Egress guard** (`lib/guard.mjs`) — scans the literal outbound bytes for PII, credentials, and identity terms and refuses to open a socket on a hit. Class is a claim about a *workload*; the guard is a fact about a *string*. Credential rules are never allowlistable.

### Measured on this box, 2026-08-17

- **Reasoning models return HTTP 200 with empty content when `max_tokens` is small.** The cap is spent on hidden reasoning before a word is written. `gpt-oss-120b` and the Nemotron reasoning variants both do it. Give them 512+. This is the free-tier analogue of the §"Anti-patterns" rule about lowballing `max_tokens`: you pay the call and get nothing.
- **Documented rpm is not the binding limit.** Cerebras returned `request_quota_exceeded` after 8 calls spaced 4s apart while nominally under rpm 30 — the real ceiling is probably tokens-per-minute. Free tiers enforce a *burst* window, so the revolver paces per chamber (`min_interval_ms`) instead of paying a 429 to discover it. **Open:** run a ramp probe to find the real limit.
- **Three of four chambers fabricate under extraction pressure.** Given text stating no price and instructed to use `null`, `mistral-small`, `nvidia llama-3.1-8b` and `nemotron-49b` all invented a value; only `cerebras gpt-oss-120b` left it null. **Standing rule: never take an unverified extracted field from this pool.** A free chamber is fine for extraction *only* behind a deterministic gate — which is precisely why Rev Engine's `applyEvidenceGate` exists.

### Picking a chamber costs almost nothing

`eval.mjs` grades most of the battery **deterministically** — string and JSON comparison, no judge, no Claude tokens. Only rubric tasks reach the judge, and that is **one** anonymized Opus call for the whole run (measured: $0.83 for 11 submissions), fired from a **neutral `cwd`** per §F.10. Judges dear, finders cheap — applied to the meta-problem of choosing the finders.

`rank.mjs` stages a proposed firing order; `--commit` is Kenneth's. Correctness 70%, reliability 20%, latency 10% — latency is a tiebreak, never a driver.

### Quick table addition

| Situation | Move |
|---|---|
| Mechanical pass on genuinely public text | `rev-classify` / `rev-extract` on the revolver — but gate the output |
| "Can free models cut my loop bill?" | No. All 13 loops are Class A. Install a local model or change nothing. |
| A free chamber suddenly "went down" | `node bin/revolver/cli.mjs doctor` — it is usually a drifted model id, not an outage |
| Free-tier call returned 200 and empty | Reasoning tokens ate `max_tokens`. Raise it; do not blame the chamber. |
