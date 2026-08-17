# The Routing Council

The body that decides **which model or provider runs each workload** across JARVIS — every loop, goal, project, and agent — so quality stays high and Claude tokens aren't spent where a cheaper route would do.

It exists because model choice is the single biggest cost lever in the stack (`docs/token-optimization.md` Part A), and right now that choice is scattered across 13 loop configs, a goal-runner default, and per-agent Hermes profiles that nobody reviews.

The council produces exactly one artifact: **`routing/policy.json`** — the standing workload→route table. Everything else in this directory serves that file.

**The Routing Council is a standing committee of the Decision Board** (`board/BOARD.md`). It keeps its own seats, cadence, and artifact, and `/council` is unchanged. The seam: a routing **table** edit is config and stays here; a change to a routing **hard rule** — the sensitivity gate, the no-global-base-URL rule — is a decision and goes to `/board`. This is §6 of this document read from the other side.

---

## 1. Seats

Four seats. Each reads a different slice of reality and answers a different question.

| Seat | Agent | Question it answers | Reads |
|---|---|---|---|
| **Chair** | `chairman` | Where is the fleet vs. the ramp, and which workloads actually move the north stars? | goals/, area KPIs, the bus, loop-health |
| **Auctus** | `rolls` | Which Auctus workloads earn their spend, and what breaks if one gets cheaper? | Auctus loops, pipeline KPIs, mercedes/bmw/aston/lambo output quality |
| **Alt. Ego** | `maybach` | Same, for Alt. Ego. | Alt. Ego loops, bugatti/ferrari/midas/pagani output quality |
| **Operator** | JARVIS (main thread) | What does the token math say, and does the route violate a hard rule? | `docs/token-optimization.md`, `routing/catalog.json`, loop configs, spend logs |

**The Operator holds the pen.** The three agents advise and score; JARVIS writes `policy.json` and is the only seat that can veto on a hard-rule violation. A domain chief can block a downgrade *inside their own domain* — Rolls can veto a cheaper route for an Auctus workload, Maybach for Alt. Ego. Neither can veto the other's, and neither can override the sensitivity gate.

Kenneth ratifies. The council never applies a route change on its own — `routing/apply.ps1` is a manual step.

---

## 2. The sensitivity gate (not up for a vote)

Routing off Anthropic means the prompt body reaches a third-party inference provider. OmniRoute itself is local and telemetry-free, but the **downstream providers are not** — the free tier is free because your tokens are the product, and the catalog includes PRC-jurisdiction providers (Z.AI GLM, Baidu ERNIE) and free tiers with no contractual bar on training.

So every workload carries a class, assigned before any cost discussion:

- **Class A — Claude only.** The prompt or output can contain client/prospect PII, Kenneth-identifying personal data, credentials or auth surfaces, or proprietary Alt. Ego / PropSignal source. **Never leaves Anthropic. No exceptions, no cost argument.**
- **Class B — Open lane eligible.** Input and output contain none of the above: public-web research, generic drafting from a sanitized brief, mechanical classification of public text. Eligible for OmniRoute once Ultron has audited the lane.
- **Class C — No LLM.** Deterministic work an LLM is being wasted on. The cheapest route is a script.

Assigning a workload to Class B requires naming, in `policy.json`, what makes its input non-sensitive. "Probably fine" is Class A.

**Class A is the default.** A workload with no explicit class is Class A.

---

## 3. Decision procedure

Per workload, in order. Stop at the first rule that binds.

1. **Class.** Assign A/B/C per §2. Class C exits here — write the script, delete the LLM call.
2. **Hard rules.** Does the route break one? (§4) If yes, it's dead regardless of cost.
3. **Stage-fit** (`token-optimization.md` Part A). Match the route to what the workload actually does:
   - mechanical / classify / extract / route → **Haiku 4.5**, `effort: low`
   - high-volume production, most agent execution → **Sonnet 5**
   - judge, verify, security, hard reasoning → **Opus 5**, `effort: high`
   - Never reach for Fable 5 or `effort: max` reflexively — sweep and measure first.
4. **Output-token discipline.** Output costs ~5× input. Before downgrading a model, check whether the win is actually available from a terser output instruction or a lower `effort` — it usually is, and it costs no quality.
5. **Prompt compression.** Does the dispatch prompt run through `jarvis-voice/prompt-optimizer/prompt-optimizer.md`? Loop `promptTemplate` fields are resent every iteration — they are the highest-leverage text in the loop. Set `optimize: true` and record the compressed template.
6. **Cache shape.** Is the prefix frozen and above the cache floor? A loop that interpolates a timestamp or a varying gate result into its *prefix* never gets a cache hit. Volatile content goes last.
7. **Caps.** `maxIters` and `maxUsd` are the blast radius. A cheaper model with a loose cap is not a saving.
8. **Only now, cost.** With 1–7 satisfied, take the cheapest route that holds quality. If two routes tie, take the Claude one — fewer moving parts.

A downgrade needs evidence, not a hunch: name the eval, the rubric under `bin/loops/rubrics/`, or the run comparison that says quality held.

---

## 4. Hard rules

- **The sensitivity gate is absolute.** Class A never routes off Anthropic.
- **The main Claude Code CLI session stays on Anthropic.** No global `ANTHROPIC_BASE_URL`. Repointing it breaks subscription auth for every headless `claude -p` dispatch and scheduled task at once, and a custom base URL is reported to drop the 1M context window. The open lane is per-workload and opt-in, never global.
- **Ultron audits the lane before it carries traffic** — same gate as any new MCP or plugin (`CLAUDE.md` §6). Pin the version; never float `@latest` in a scheduled dispatch.
- **The council routes; it does not send.** Draft-only and never-send rules are properties of the agents, not the route, and survive every routing decision unchanged.
- **No model switching mid-conversation.** Caches are model-scoped; switching rebuilds the whole prefix. Route at dispatch, then hold.
- **The council never edits** `compass.md`, `memory.md`, or `decisions/`.
- **A route change is staged, never live.** The council writes `policy.json`; Kenneth runs `routing/apply.ps1`.

---

## 5. Cadence

- **Monthly**, and on any of these triggers:
  - a new Claude model ships (re-baseline — tokenizers differ across families, so old counts don't transfer)
  - a loop blows `maxUsd` or trips its halt breaker
  - Ultron clears a new OmniRoute lane
  - a workload's output quality visibly drops
- Chairman raises it when a loop's spend and its contribution to a north star diverge.

---

## 6. Output

Every session writes:

1. **`routing/policy.json`** — the updated table. The only artifact that matters.
2. **A one-page brief** to `JARVIS/wiki/raw/agents/council/YYYY-MM-DD-routing.md`: what changed, what evidence, what was rejected and why. Rejections matter more than approvals — they're what stops the same bad idea coming back.
3. **A `decisions/` entry** only when a hard rule changes. Routing table edits are not decisions; they're config.

Never fabricate a spend number. If the cost of a workload isn't measured, the council says so and routes conservatively.
