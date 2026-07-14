---
description: Audit a target (prompt, agent config, API call site, CLAUDE.md, or loop) for token waste and return ranked, concrete cuts — grounded in docs/token-optimization.md.
---

# /token [target]

Point this at anything that spends tokens and get back a ranked list of concrete cuts, each with the estimated saving and the exact change. This is the operational front door to `docs/token-optimization.md` — the playbook holds the theory, this command applies it to one target and produces edits.

If the argument is empty, ask once: "What am I auditing — a system prompt / API call site, an agent config, CLAUDE.md, or a loop/pipeline?"

## Read

- `docs/token-optimization.md` — the playbook. Every finding maps to a lever in it (caching, batch, routing, effort, context editing, CLI hygiene).
- The target itself — the file, call site, agent config, or command in scope.
- If the target is an API call site, load the `claude-api` skill for current pricing, caching mechanics, and tokenizer facts before quoting numbers.

## Steps

1. **Classify the surface.** One of: `api-call` (a `messages.create` / batch call site), `system-prompt` (a large reusable prefix), `agent-config` (a fleet agent's tools + prompt), `claude-md` (CLAUDE.md / a memory file resent every turn), or `loop` (an autonomous loop / pipeline). The levers differ by surface — see the playbook's Parts A–F.
2. **Measure first.** Where a token count is load-bearing, run `count_tokens` (or the `ant messages count-tokens` CLI) — never estimate with tiktoken. For a file diff, count each version and subtract. State the current token weight before proposing cuts.
3. **Walk the lever checklist for that surface:**
   - **api-call** → model right-sized? (output is ~5× input) · prompt caching present and *hitting* (`cache_read_input_tokens` > 0)? · silent invalidators (timestamp/UUID/unsorted JSON/varying tools in the prefix)? · batchable (latency-insensitive → 50% off)? · `effort` matched to stage? · `max_tokens` not lowballed?
   - **system-prompt** → frozen (no interpolated volatile values)? · stable-first / volatile-last ordering? · above the cacheable floor (4096 Opus / 2048 Sonnet)? · breakpoint at the end of the *shared* portion?
   - **agent-config** → tool scope trimmed (every unused tool is permanent prefix tax)? · prompt terse? · dispatched read-only where it should write, or over-tooled?
   - **claude-md** → tight (it's the cache prefix + resent every turn)? · duplicated facts the repo/git already records? · RTK guidance intact?
   - **loop** → finders cheap / judges dear? · iteration cap? · context editing or compaction on long runs? · task budget set? · `/clear`-equivalent state reset between unrelated units?
4. **Rank findings by tokens saved**, not by ease. Each finding: where · current cost · the exact change · estimated saving (absolute tokens or %) · the playbook lever it maps to.
5. **Apply or propose.** If the cut is a safe mechanical edit (add `cache_control`, trim a tool from an agent, sort a JSON dump, drop a dead CLAUDE.md line), make it and show the diff. If it changes behavior (model swap, batch migration, restructuring a prompt), propose it and wait for Kenneth's go.
6. **Return inline:** the target's measured token weight, the top 3 cuts ranked by saving, total estimated reduction, and which cuts were applied vs. proposed.

## Rules

- **Measure, don't guess.** No token claim without `count_tokens` behind it. tiktoken is banned (15–20% wrong for Claude).
- **Correctness first.** Never propose a cut that risks output quality to save tokens — flag the tradeoff explicitly and let Kenneth decide. A truncated `max_tokens` that forces a retry is negative savings.
- **Verify caching claims.** "Add caching" is only a real finding if the prefix clears the cacheable floor and has a stable shared portion — otherwise say so.
- **Grounded, not invented.** Every finding maps to a named lever in `docs/token-optimization.md`. If a target has no meaningful waste, say so — don't pad.
- **Model choice is the biggest lever** — always check right-sizing before micro-optimizations.
- **Read-and-propose for anything behavior-changing.** Mechanical caching/trim edits can land directly; model routing, batch migration, and prompt restructuring wait for the go-ahead.
- New pricing/tokenizer facts come from the `claude-api` skill, not memory — re-check on model launches.
