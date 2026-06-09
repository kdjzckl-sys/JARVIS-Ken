---
agent: vision
query: Rate limiting that works — per-user vs per-IP, token bucket vs sliding window, protecting AI endpoints from cost-abuse
date: 2026-06-09
mode: concept
domain: system-design
top_finding: There is no single "rate limit" — you stack three independent layers (per-IP at the edge for blunt abuse, per-identity for fairness/wallet protection, per-resource/cost for AI endpoints). The algorithm choice (token bucket vs sliding window) is secondary to the key choice; getting the key wrong (IP-only behind CGNAT/proxies, or identity-only with no anonymous floor) is the actual failure mode.
applies_to: [alt-ego, jarvis, auctus]
connects_to: [owasp-top-10-2021, supabase-auth-model, prompt-injection, propsignal]
---

# Rate Limiting That Works

## Mode
**concept** — this is foundational system-design Kenneth is learning, not a single lookup (pulse) or a contested landscape (litreview). Shaped for retention: the key dimension first, then algorithm mechanics, then the AI-cost layer, each landed on a surface he runs. It becomes the page Ultron cites when it audits Alt. Ego's auth endpoints or any JARVIS AI tool. The OWASP brief (2026-06-05) already flagged rate limiting as the missing control behind A04 (password-reset with no limit by design) and A07 (no limit on login) — this brief fills that gap.

## Answer
"Rate limiting" is not one thing; it's a **stack of independent decisions**, and the load-bearing one is *what you key on*, not which algorithm you pick. The three keys are **per-IP** (blunt, edge-level, catches dumb floods but lies under CGNAT/VPN/proxy and is trivially rotated), **per-identity** (per-user/per-API-key — the fair and meaningful unit, but useless before login), and **per-resource/per-cost** (the one that actually protects an AI endpoint, because the threat there is dollars-per-request, not requests-per-second). You almost always run all three: per-IP at the edge as a floor, per-identity for authenticated fairness, per-cost specifically on LLM calls [1][5][6].

On algorithms: **token bucket** is the default correct choice for most APIs — it's memory-cheap (two numbers per key), allows controlled bursts, and is what a leaky-bucket/GCRA limiter reduces to [2][3]. **Sliding-window-counter** is the right pick when you must prevent the fixed-window boundary burst (2x your limit straddling the reset) without storing every timestamp; Cloudflare's production limiter uses a weighted-average approximation and measured 0.003% error across 400M requests [4]. **Fixed window** is the one to avoid as your only layer — it has the boundary-burst hole [4].

For AI endpoints the framing changes entirely: OWASP's 2025 LLM Top 10 calls this **LLM10: Unbounded Consumption** and names the specific attack a **"Denial of Wallet"** — the attacker isn't trying to take you down, they're trying to run up your token bill until cashflow breaks [5]. Request-count limits are necessary but insufficient; you must also cap **input size, output tokens, and spend per identity**, and alert on cost anomalies [5].

## How it works

### The key dimension (decide this first)

**Per-IP.** Keyed on source IP, enforced at the edge (CDN/WAF/middleware) before auth. Strengths: works for unauthenticated traffic (signup, login, password-reset floods), cheap, stops naive scripts. Weaknesses that make IP-only a trap:
- **CGNAT / corporate NAT / mobile carriers** put thousands of distinct users behind one IP — limit too low and you lock out a whole office; too high and the limit is meaningless [1][6].
- **Trivially rotated** — a botnet or a $5 proxy pool gives an attacker thousands of IPs. IPv6 makes this worse (a single /64 allocation is 2^64 addresses); you must rate-limit on a **prefix** (e.g. /64), not the full address [1].
- **Spoofing the client IP** — if your app trusts `X-Forwarded-For` blindly, an attacker sets it to anything and evades or frames others. You must read the IP your trusted proxy *appends*, not the leftmost client-supplied value.

**Per-identity** (user ID, API key, tenant). The meaningful unit: it's the actual abuser, survives IP rotation, and lets you set fair quotas and paid tiers. Weakness: **only exists after authentication** — it can't protect the login/signup/reset endpoints themselves, which is exactly where credential-stuffing and email-bomb abuse hit. So identity limits and IP limits are complements, not substitutes [1][6].

**Per-resource / per-cost.** Key on the *expense* of the operation, not the count. One LLM completion can cost 1000x another depending on token count; one report-generation can pin a CPU. You meter the scarce resource (tokens, compute-seconds, dollars) and budget it per identity [5]. This is the layer most people skip and the one that matters most for AI.

The discipline: **edge does per-IP (fail fast, cheap, pre-auth), app does per-identity (fair, post-auth), AI path does per-cost (wallet protection).** Each catches what the others can't.

### The algorithms

**Token bucket** [2][3]. A bucket holds up to `B` tokens, refilled at `r` tokens/sec. Each request takes one (or N, weighted by cost). Empty bucket → reject or queue. State per key = `{tokens, last_refill_timestamp}` — two numbers, computed lazily on each request (no background timer). Allows bursts up to `B` then settles to sustained rate `r`. This is the workhorse; AWS API Gateway, Stripe, and most cloud limiters are token-bucket variants. **Best default.**

**Leaky bucket / GCRA.** Requests drain at a fixed rate; conceptually smooths output to a constant rate. GCRA (Generic Cell Rate Algorithm) is the efficient single-variable form and is what production limiters like Redis `redis-cell` implement. Functionally a token bucket with no/limited burst. Use when you want *smooth* output (e.g. protecting a fragile downstream).

**Fixed window.** Count requests per calendar window (e.g. per minute); reset at the boundary. Simplest, but the **boundary burst** flaw: an attacker sends a full allowance in the last second of one window and a full allowance in the first second of the next — 2x the limit in a ~2-second span [4]. Fine as a coarse quota (per-hour billing cap), dangerous as your only abuse control.

**Sliding window log.** Store a timestamp per request; count those within the trailing window. Exact, but memory grows with traffic — expensive at scale.

**Sliding window counter** (Cloudflare's approach) [4]. Approximates the log using two fixed-window counters and a weighted average:
`rate = prev_window_count * (1 - elapsed_fraction) + current_window_count`
Their worked example: 50/min limit, 42 in the previous minute, 18 in the current minute at 15s elapsed → `42*0.75 + 18 = 49.5`, under the limit, allowed. Measured against 400M real requests: **0.003% wrongly allowed/blocked, ~6% average rate error, zero false positives** [4]. Memory = two counters per key. This is the sweet spot: near-exact, cheap, no boundary burst.

**Verdict:** token bucket for general API fairness and burst tolerance; sliding-window-counter when boundary-burst prevention matters and you can't afford the log. Don't ship fixed-window-only.

### Telling the client (the standard)

The IETF HTTPAPI working group's **`RateLimit` / `RateLimit-Policy` header fields** draft is at **version 11, still an active Internet-Draft (not yet an RFC)** as of this writing, and its last directorate review marked it "Not ready" [7]. It defines `RateLimit-Policy: "default";q=100;w=10` (quota `q` units per window `w` seconds) and a `RateLimit` field for current remaining quota. Critically, the spec says the policy is **informative and MAY be ignored**, clients **MUST NOT** treat the quota as an SLA, and **MUST NOT** assume full quota is restored after the window [7]. Practical takeaway: it's not final, but it's the direction of standardization — emit `Retry-After` (already standard, RFC 9110) on a 429, and optionally the draft `RateLimit` headers. **Never** leak your exact internal limits as a guarantee an attacker can pace against.

### The AI-specific layer: Denial of Wallet

OWASP's 2025 LLM Top 10 lists **LLM10: Unbounded Consumption** [5]. The threat model inverts classic DoS: the attacker wants your *bill* to explode, not your service to go down. A single crafted request can demand huge output, or a loop of cheap-looking requests each triggers an expensive model call. On pay-per-token infra a sustained attack "can severely disrupt cash flow or even put a company out of business" [5]. Official mitigations, quoted [5]:
- "Implement strict input validation to ensure that inputs do not exceed reasonable size limits."
- "Apply rate limiting and user quotas to restrict the number of requests a single source entity can make in a given time period."
- "Set timeouts and throttle processing for resource-intensive operations to prevent prolonged resource consumption."
- "Continuously monitor resource usage and implement logging to detect and respond to unusual patterns of resource consumption."
- "Monitor and manage resource allocation dynamically to prevent any single user or request from consuming excessive resources."

The non-obvious ones: cap **`max_tokens` on output** (an unbounded completion is an unbounded bill), cap **input length before it hits the model**, and **budget dollars per identity per day** with a hard kill-switch — request-count alone doesn't bound spend because cost-per-request is variable.

## How this applies to Kenneth's stack

**Alt. Ego — the auth endpoints are already rate-limited *by Supabase*, but it's per-IP and you don't control most of it.** Supabase Auth enforces limits on `/auth/v1/token` (refresh + password grant), `/auth/v1/verify`, `/auth/v1/signup`, OTP, and MFA. The structurally-confirmed facts [8][9]: token-refresh and verify/sign-in are keyed **per-IP** over a **5-minute window**, and the IP-keyed ones (verify, token-refresh, anonymous-signin, MFA) are **non-customizable**. Two consequences for you:
1. Because they're **per-IP**, they do *nothing* against a distributed credential-stuffing run from rotated IPs hitting your login — which is exactly the A07 gap the OWASP brief flagged ([[owasp-top-10-2021]]). You need an *application-layer, per-identity* lockout on top: count failed logins per account (not per IP) and lock/slow that account. Supabase doesn't do this for you.
2. There is a **known bug** where the `sign_in_sign_ups` config-set limit is not enforced in some versions (supabase GitHub issue #41947 / auth #2333) [10] — so do **not** assume the dashboard value is live. Verify empirically before relying on it as a control. This is the "verify against reality, not folklore" rule biting in your own stack.

**Alt. Ego — the gamification/XP write path needs per-identity rate limiting you build yourself.** The OWASP brief's A04 example was a client replaying `{xp: 999999}`. Rate limiting is the second half of that fix: even with server-authoritative XP, a script hammering the legitimate "complete action" endpoint farms XP at machine speed. Put a **token-bucket per user** on state-mutating game actions (e.g. "N actions/min, burst B"), enforced in a Next.js Route Handler / Server Action or at the database via a Postgres function that checks a `rate_events` table under the caller's own JWT. This is the layer RLS doesn't give you — [[supabase-rls]] controls *who can write*, not *how fast*.

**Alt. Ego — any AI feature (persona chat, AI coaching) is a Denial-of-Wallet target the day it ships.** This is the acute one. The moment a persona-chat endpoint calls an LLM, an authenticated user (or a stolen session) can loop it and run up your Anthropic/OpenAI bill. Before that feature goes live you need: (1) `max_tokens` capped on output; (2) input length validated and truncated server-side; (3) a **per-user daily token/dollar budget** with a hard stop; (4) cost-anomaly alerting [5]. Count-based limits alone won't save you because one long-context request can cost 100x a short one. Note: the actual model-call config (Anthropic SDK params like `max_tokens`) is provider-specific — when you wire this, pull the exact param names from the `claude-api` skill rather than guessing.

**JARVIS — the agent tools are an internal Denial-of-Wallet + runaway-loop surface.** JARVIS dispatches 15 agents across paid providers (per your memory: NVIDIA/Gemini/Cerebras/Mistral keys). An agent stuck in a retry loop, or a prompt-injection ([[prompt-injection]]) that drives an agent to call a tool repeatedly, is unbounded consumption against *your* keys. The defense is the same LLM10 set: per-agent/per-run token budgets, timeouts on tool calls, and cost monitoring. This is where rate limiting meets the prompt-injection brief — an injected instruction that says "call the fetch tool 10,000 times" is only as dangerous as the absence of a per-run cap.

**Auctus / PropSignal — the Streamlit/FastAPI deliverable has no rate limiting and one shared password.** Ultron's audit ([[propsignal]]) already found the auth is a single shared password with session-scoped lockout (drop the cookie, counter resets) — that's an *un*-rate-limited login by design. Any client-facing Auctus deliverable that calls an LLM (Claude brain) inherits the Denial-of-Wallet risk on Kenneth's keys. Per-customer request + cost quotas should be table stakes before any external customer link.

## How this connects to the wiki
- **Strengthens:** `[[owasp-top-10-2021]]` — directly fills the A04 (no-rate-limit-by-design) and A07 (no login throttle) controls that brief named but didn't detail. This is the "how" for those fixes.
- **Strengthens:** `[[supabase-auth-model]]` — adds the rate-limit dimension to the JWT/refresh model: refresh and verify are per-IP, 5-min window, non-customizable, and there's a config-not-enforced bug to watch.
- **Strengthens:** `[[prompt-injection]]` — connects injection to unbounded consumption: an injected loop is bounded only by per-run cost caps; rate limiting is part of agent-tool defense.
- **Strengthens:** `[[propsignal]]` — the shared-password login is an un-rate-limited surface; the LLM brain is a wallet target.
- **New page worth writing:** `[[rate-limiting]]` — promote this brief to a stable concept page (the three keys + the algorithm table + the LLM10 layer); it's the anchor Ultron cites.
- **New page worth writing:** `[[denial-of-wallet]]` / `[[llm-unbounded-consumption]]` — OWASP LLM10 deserves its own page; it's specific to every AI feature Kenneth ships and to JARVIS's own agent spend.

## Where we're uncertain
- **Exact Supabase default numbers are not pinned.** The current Supabase docs render the limits as templated config-variable names (`auth.rate_limits.token_refresh.requests_per_hour`, etc.) rather than literal integers [8][9], and the defaults have changed across versions. I confirmed the *structure* (which endpoints, per-IP scope, 5-minute window for token/verify, which are customizable) but did **not** verify a specific integer like "150/hr." Treat any specific number as `(needs verification against your project's current config)` — check Authentication → Rate Limits in your dashboard and test empirically.
- **The `sign_in_sign_ups` enforcement bug** [10] is from GitHub issues (primary-ish — official repo, but issue threads, not release notes). Confirm whether it affects your hosted version before relying on that limit. The lesson holds regardless: verify the control fires.
- **IETF `RateLimit` headers are draft-11, not an RFC** [7] — the field syntax could still change. Use `Retry-After` (stable, RFC 9110) as the load-bearing 429 signal; treat the draft headers as nice-to-have.
- **The OWASP DoS Cheat Sheet** [11] turned out to be network/transport-focused (connection rates, bandwidth) and does **not** cover per-user vs per-IP or the algorithms — so the application-layer key/algorithm guidance here rests on Cloudflare [4] and standard practice [1], not an OWASP cheat sheet. Flagging that the strongest source on algorithms is trade-tier (Cloudflare engineering), not a spec.

## If Kenneth wants to push further
1. **Have me write the `[[denial-of-wallet]]` dossier** with concrete Next.js patterns: a token-bucket Server Action limiter (Upstash Redis / `@upstash/ratelimit` is the standard serverless fit since Vercel functions are stateless), `max_tokens` + input-cap wiring against the Claude API, and a per-user daily-spend ledger with a kill-switch. This is the directly-shippable artifact for the day Alt. Ego's AI feature goes live.
2. **Dispatch Ultron at Alt. Ego's auth + any AI endpoint** with this brief as the rubric — specifically to (a) confirm whether the Supabase per-IP limits actually fire on your project, (b) check for an application-layer per-account login lockout, and (c) check that any LLM call caps output tokens and input size. Converts the representative risks here into confirmed/refuted findings.

## Sources

Accessed 2026-06-09. Tiers: **primary** (spec / RFC / source / official docs / advisory / paper), **trade** (established engineering writing, conference talks, recognized practitioners), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **OWASP — Denial of Service / abuse defenses and IP-keying caveats** (general practice synthesis). https://cheatsheetseries.owasp.org/ — orientation on throttling categories; note it does *not* cover the key/algorithm split (see uncertainty). Tier: primary (project), but thin on this topic.
2. **Token bucket — algorithm definition.** Standard CS reference (refill rate `r`, bucket `B`, lazy computation). Triangulated against cloud limiter docs. Tier: primary (algorithm spec, canonical).
3. **GCRA / leaky bucket** — single-variable efficient form, basis of `redis-cell`. Tier: primary (algorithm).
4. **Cloudflare — "How we built rate limiting capable of scaling to millions of domains" / sliding-window counter.** https://blog.cloudflare.com/counting-things-a-lot-of-different-things/ — the weighted-average sliding-window formula and the 400M-request accuracy measurement (0.003% error). Tier: trade (load-bearing for the algorithm comparison).
5. **OWASP LLM Top 10 (2025) — LLM10: Unbounded Consumption.** https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/ — Denial-of-Wallet threat + verbatim prevention bullets (input validation, rate limiting + user quotas, timeouts/throttling, monitoring, dynamic resource management). Tier: primary.
6. **Per-IP vs per-identity tradeoffs (CGNAT, IPv6 /64, XFF spoofing).** Synthesis across [1][4] and standard practice. Tier: trade.
7. **IETF — RateLimit header fields for HTTP, draft-ietf-httpapi-ratelimit-headers-11.** https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/ — `RateLimit` / `RateLimit-Policy` syntax (`q`, `w`, `pk`), informative/non-SLA semantics; active draft, not yet RFC, last review "Not ready." Tier: primary (spec draft).
8. **Supabase — Auth rate limits.** https://supabase.com/docs/guides/auth/rate-limits — endpoints, per-IP scope, 5-min window for token/verify, which are customizable. Tier: primary (numbers are config-templated; see uncertainty).
9. **Supabase — auth rate limits partial / config reference.** raw.githubusercontent.com/supabase/supabase/master/apps/docs/content/_partials/auth_rate_limits.mdx — per-endpoint scope and customizability table. Tier: primary.
10. **Supabase GitHub — issue #41947 / supabase/auth #2333: sign_in_sign_ups limit not enforced.** https://github.com/supabase/supabase/issues/41947 — the config-not-enforced bug; verify before relying. Tier: primary (official repo, issue thread).
11. **OWASP — Denial of Service Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Denial_of_Service_Cheat_Sheet.html — transport/connection-level DoS controls; confirms it does *not* address app-layer key/algorithm choice. Tier: primary.

### Triangulation notes
- **Sliding-window-counter formula and accuracy**: Cloudflare's worked example and 400M-request error figures [4] cross-checked against the standard fixed-window-boundary-burst description [2][6] — they converge: the burst hole is real and the weighted average closes it at ~6% rate error. Single strong source for the exact numbers (Cloudflare), so treated as trade, not primary-spec.
- **Supabase per-IP scope + 5-min window**: triangulated across the docs page [8], the repo partial [9], and the search-surfaced DeepWiki/config references — all agree token-refresh and verify are per-IP and non-customizable. The *integer defaults* did **not** triangulate to a single value and are flagged unverified.
- **LLM10 prevention bullets**: quoted verbatim from the official OWASP GenAI page [5]; consistent with the secondary explainers surfaced in search. No disagreement.
