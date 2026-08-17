---
agent: vision
query: Distributed rate limiting — why in-memory counters silently multiply by instance count, and the atomic token-bucket/sliding-window designs that survive horizontal scale
date: 2026-08-12
mode: concept
domain: system-design
top_finding: An in-process limiter's effective ceiling is limit × instances, and on Vercel "instances" is not a number you control — the docs cap autoscaling at 30,000 concurrent functions with no setting to pin it to 1, so the mitigation written into the leadsignal ledger entry ("pin deployment to 1 instance") is not an available control on the platform that surface actually deploys to.
applies_to: [alt-ego, auctus, jarvis, general]
connects_to: [rate-limiting-per-user-per-ip-ai-cost-abuse, supabase-rls, postgres-security-definer-search-path-postgrest, atomic-writes-lost-update-toctou-file-state, owasp-top-10-2021, fail-closed-gates-over-llm-written-data, supabase-service-role-vs-rls-client-split]
---

# Distributed Rate Limiting: Instance Multiplication, Atomicity, and Where the Counter Belongs

`VERIFY: (1) Rev Engine / leadsignal deploys to Vercel (VERCEL_DEPLOY.md confirms), and Vercel offers no per-project control to pin concurrency to 1 instance on Hobby/Pro — meaning the ledger's stated mitigation for P2-1 does not exist. (2) @upstash/ratelimit defaults to timeout: 5000 and returns success: true on timeout — i.e. the named fix in two ledger entries ships fail-OPEN by default, which is backwards for a cost-abuse limiter. (3) The 2026-06-24 PropSignal ledger entry is stale — api/rate_limit.py already contains an atomic Redis Lua token bucket gated on REDIS_URL.`

## Mode

**concept** — Kenneth has hit this exact class five times in seven weeks (2026-06-24, 2026-07-14, 2026-07-29, 2026-08-06 ×2). That is not five bugs; it is one missing mental model reproducing itself. So this is shaped for retention rather than as a one-off lookup: the counting model first, then why it's silent, then the algorithm and atomicity mechanics, then a per-surface disposition table. It is the sequel to [[rate-limiting-per-user-per-ip-ai-cost-abuse]] (2026-06-09), which settled *what to key on* and *which algorithm*. That brief assumed one process. This one removes the assumption.

## Answer

A rate limiter is a **shared-state** problem wearing a **local-variable** costume. The moment your counter lives in process memory, your configured limit `L` stops being a limit and becomes a *per-instance* limit: the real ceiling is `L × instances`. Under a threaded server it's `L × workers`; under serverless it's `L × (however many instances the platform decided to spin up)`, and Vercel documents that ceiling as **30,000 concurrent functions on Hobby/Pro** [1]. The perverse part: serverless scales *because* of concurrency, and concurrency is exactly the shape of the attack — so the limiter degrades precisely when it's needed, and every new cold-start instance begins with an empty map and a zero count.

It fails **silently**. There is no error, no log, no exception. `checkRateLimit()` returns `true` and the code path is indistinguishable from correct. It passes every test, because your test suite runs one process. It works perfectly in `next dev`, because that's one process. The first observable signal is your invoice or a partner API's own 429s — detection is downstream, lagged, and expensive.

The fix is not "add Redis." It is **atomic check-and-decrement in a store shared by every instance** — `INCR`+`EXPIRE` inside `MULTI` for counters, a Lua script for anything with conditional logic (token buckets need read-compute-write, which `INCR` can't express). Redis guarantees Lua atomicity by blocking the server for the script's runtime: "all of the script's effects either have yet to happen or had already happened" [2]. And you must make one explicit decision most people never make: **fail-open or fail-closed when the store is unreachable.** For a cost-abuse limiter the answer is fail-closed — an unreachable Redis must not silently convert into unlimited free LLM spend. `@upstash/ratelimit`, the named fix in two of Kenneth's ledger entries, **defaults to fail-open** [3][4].

## How it works

### 1. The counting model: why `L` becomes `L × N`

Take leadsignal's actual limiter (`app/api/enrich/prompt/route.ts`, read 2026-08-12): fixed window, `RATE_MAX = 6`, `RATE_WINDOW_MS = 60_000`, state in `const rateMap = new Map()`. Three multipliers stack:

| Layer | Multiplier | Mechanism |
|---|---|---|
| Horizontal replicas | `× instances` | Each container/pod holds a private `Map`. A round-robin LB spreads one client's requests across all of them; each independently allows 6. |
| Process workers | `× workers` | `uvicorn --workers 4` forks 4 processes. Module-level state is **not** shared across a `fork()`. This is PropSignal's documented case. |
| Serverless instances | `× unbounded` | Vercel "scale[s] to a maximum of **30,000** on Hobby and Pro," bursting at "1000 concurrent executions per 10 seconds, per region" [1]. Nothing in that doc describes a control to pin it to 1. |
| Fixed-window boundary | `× 2` | Full allowance in the last second of window *k* plus a full allowance in the first second of *k+1* — 2L in ~2 seconds. Upstash names this: "Can cause high bursts at the window boundaries to leak through" [5]. |

So leadsignal's stated "6 searches per minute" has a theoretical worst case of `6 × N × 2`. At even N=50 that's 600/min of multi-provider LLM egress (NVIDIA + Cerebras + Mistral) against a control that reads, in the source comment, as budget protection.

The serverless case is qualitatively different from the others, not just numerically larger. (inference, but mechanically forced by [1]) A platform spins up a new instance *because existing instances are saturated with concurrent requests*. A burst attack saturates instances. Therefore the attack itself manufactures the fresh, zero-count instances that serve it. The limiter's effectiveness is **inversely correlated with attack intensity** — it works great against the traffic it doesn't need to stop. Cold starts and instance recycling compound this: even a "single logical deployment" resets counters at unpredictable intervals.

### 2. Why it's silent — the four places you'd expect to catch it, and don't

1. **No error path.** The function returns `true`. There is no failure to log because, locally, nothing failed.
2. **Tests prove the wrong property.** A test that spawns one process and fires 7 requests correctly sees the 7th rejected. It has verified per-process behavior and told you nothing about the deployed property. The test is not wrong; it's testing a different system.
3. **Dev is single-process.** `next dev`, `uvicorn` without `--workers`, `node server.js` — all one process. The bug is unobservable in the environment where you write the code.
4. **Monitoring looks healthy.** Aggregate 429 rate rises smoothly with traffic. Nothing spikes. You'd need to correlate per-instance 429 counts against the *global* limit to see it, which nobody instruments.

The only honest detector is a **cost/usage assertion** — compare actual provider spend or downstream partner call volume against `limit × expected_identities × window`, and alarm on divergence. That is the missing control across all of Kenneth's surfaces.

### 3. Why `--workers 1` / "pin to 1 instance" is a real but fragile control

It is real: it genuinely restores the property. It is fragile for reasons that have nothing to do with correctness and everything to do with organizational physics:

- **It's enforced nowhere in code.** It lives in a Dockerfile `CMD`, a process-manager config, or prose in `DEPLOY.md`. PropSignal's docstring and `DEPLOY.md §7` both document it. Neither *enforces* it.
- **It's an inverse control.** The security property depends on *not* doing the thing you do when you succeed. The day traffic justifies scaling is the day the limiter dies, and scaling is a config change made by whoever is on call — plausibly Kenneth in six months, with no memory of this.
- **Nothing fails when it's violated.** Set `--workers 4` and everything gets faster and passes health checks.
- **On some platforms it isn't even available.** Vercel's concurrency scaling is automatic [1]. "Pin to 1 instance" is not a knob there.

The correct upgrade is cheap and Kenneth **already wrote it in another repo**. Alt. Ego's `server/server.js` does exactly the right thing for a different control:

```js
if (process.env.NODE_ENV === 'production' && !supabaseEnabled) {
  throw new Error('SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY must both be set in production — refusing to boot on flat-file persistence.');
}
```

That is a **boot-time assertion turning an operational constraint into a code-enforced one.** Apply the identical pattern to the limiter: in production, if no shared store is configured *and* the worker/instance count isn't 1, refuse to boot. The constraint stops being a comment somebody has to read.

### 4. Algorithms — honest tradeoffs, and which to pick for which threat

| Algorithm | State per key | Boundary burst | Cost-weighting | Verdict |
|---|---|---|---|---|
| **Fixed window** | 1 counter | **Yes, 2×** [5] | No | Cheapest (one `INCR`). Correct for nuisance/availability limits where 2× doesn't matter. Kenneth's leadsignal + Alt. Ego guard both use this. |
| **Sliding window log** | Array of every timestamp | No (exact) | No | Exact but memory grows with traffic, and the key set is often attacker-controlled. **This is wall-street-os's implementation** and it has no eviction — see below. |
| **Sliding window counter** | 2 counters | No (approximated) | No | `rate = old × ((period − elapsed)/period) + current` [5]. Cloudflare measured ~0.003% error over 400M requests (trade-tier, from the prior brief). Best general-purpose accuracy/cost point. |
| **Token bucket** | 2 numbers (`tokens`, `ts`) | No | **Yes** — take *k* tokens | Best for cost-abuse. Upstash flags it "expensive in terms of computation" [5]; that's relative, it's still 2 numbers. **This is PropSignal's implementation.** |
| **Leaky bucket / GCRA** | 1 number | No | Awkward | Use when you need *smooth* output to protect a fragile downstream, not for fairness. |

**For cost-abuse on an LLM endpoint: token bucket, keyed per-identity, with cost-weighted takes.** The reason is not burst tolerance — it's that token bucket is the only one of these whose counting unit generalizes from *events* to *spend*. One completion can cost 100× another; a request counter cannot express that, but `take(k)` where `k ∝ estimated tokens` can. Pair it with a hard daily spend ledger, per OWASP API4:2023: "Configure spending limits for all service providers/API integrations" [6].

**For nuisance/availability protection: fixed window. Don't over-engineer.** Alt. Ego's `/api/geocode` proxies Open-Meteo — keyless, free, no cost amplification, and it already has a 120-char input bound, 6s abort, and a 1000-entry LRU. One `INCR` per IP is the whole correct fix. The one risk the ledger's P3 triage undersells: this is an *outbound proxy*, so unbounded volume risks getting Kenneth's server IP blocked by Open-Meteo — an availability failure caused by his own traffic, not an attacker's.

### 5. Atomicity — the lost update, and what actually fixes it

`GET`-then-`INCR` across instances is a textbook lost update:

```
t0  Instance A: GET count → 5   (limit 6, 5 < 6, allow)
t1  Instance B: GET count → 5   (limit 6, 5 < 6, allow)
t2  Instance A: SET count = 6
t3  Instance B: SET count = 6   ← A's increment is lost; 7 requests admitted, counter says 6
```

**Precision matters here, and it cuts in Kenneth's favor:** all three of his JavaScript limiters (`enrich/prompt/route.ts`, `wall-street-os/lib/net/rateLimit.ts`, `_llm-guard.js`) are **fully synchronous — no `await` between read and write.** Node's event loop therefore makes each one atomic *within* its process. PropSignal's Python uses `threading.Lock` per limiter, which is correct for a threaded worker. **None of these have an intra-process race.** The defect is purely cross-process. Don't let anyone tell him otherwise — it changes the fix.

The cross-process fixes, in ascending capability:

- **`INCR`** — atomic server-side; Redis is single-threaded. "INCR on a non-existent key will always be 1" [7].
- **`MULTI { INCR; EXPIRE }`** — Redis's own documented pattern, and the `EXPIRE` **must** be in the transaction: "EXPIRE is inside a MULTI transaction along with the INCR, which means form a single atomic operation" [7]. Skip the `MULTI` and a crash between the two leaves a key with no TTL — that user is rate-limited *forever*.
- **Lua (`EVALSHA`)** — required for anything with conditional logic, which includes every token bucket, because refill is read-compute-write. Redis guarantees it: "Redis guarantees the script's atomic execution. While executing the script, all server activities are blocked during its entire runtime" [2]. Use `EVALSHA` + `SCRIPT LOAD`, not `EVAL` with inline source — the doc calls dynamically-generated script bodies an anti-pattern that "will exhaust the host's memory resources for caching them" [2].

**A subtle bug worth knowing, because it's live in PropSignal's Lua:** the script takes `now` as an argument from the client (`time.time()`, wall clock, per worker). Under cross-worker clock skew, a worker whose clock runs behind writes `ts` *backwards*; the next worker with a correct clock then computes a large `elapsed` and over-refills the bucket. The fix is `redis.call('TIME')` inside the script, which is safe on modern Redis: effects replication became the default in 5.0 and "the restrictions on non-deterministic functions are removed. You can, for example, use the `TIME` or `SRANDMEMBER` commands inside your scripts freely at any place" [2]. Verbatim script replication was removed entirely in 7.0 [2].

### 6. `@upstash/ratelimit` specifically — it's the named fix in two ledger entries, so know its edges

- **Algorithms documented:** `fixedWindow`, `slidingWindow`, `tokenBucket` [5]. The sliding-window formula is the same weighted approximation as Cloudflare's: `rate = (old_requests × ((period − elapsed) / period)) + current_requests`, with the honest caveat that it is "only an approximation" assuming uniform request flow [5].
- **Ephemeral cache:** an in-process `Map` of blocked identifiers and their reset timestamps. A request arriving before reset "will be denied without having to call Redis," returning `reason: "cacheBlock"` [4]. Note the design principle, because it generalizes: **per-process memory may only ever *deny*, never *allow*.** In that direction the multiplication bug is harmless — N instances each independently denying is still denying. That asymmetry is the safe way to use local state in a distributed limiter, and it's worth internalizing as a rule.
- **`pending` / `waitUntil`:** `limit()` returns a `pending` promise covering async analytics/state sync. On edge runtimes you must call `context.waitUntil(pending)` or the function freezes and the write is dropped [4]. Silently losing your analytics is the failure here, not losing the limit decision.
- **Failure mode — the important one.** Default `timeout` is **5000 ms**, and on expiry it resolves `{ success: true, ..., reason: "timeout" }` [3][4]. **That is fail-open.** For Alt. Ego's or leadsignal's LLM endpoints this is exactly backwards: a Redis blip becomes a window of unmetered paid inference. If Kenneth adopts Upstash, he must set `timeout: false` and wrap the call in a `try/catch` that **denies**. (unverified, single source read via fetch summary) The same source read reports no `try/catch` around the Redis call itself, so a *hard* error (connection refused, auth failure) propagates and becomes a 500 — i.e. hard errors fail closed while timeouts fail open. That asymmetry is surprising enough that it deserves a direct source read before he relies on either half.
- **Multi-region:** CRDT-replicated, and Upstash states plainly "there is no way to guarantee the set ratelimit is not exceeded by a small margin" [4]. Acceptable for fairness; not acceptable as a hard spend cap.

### 7. Fail-open vs fail-closed — make this an explicit decision, per limiter

The rule: **fail in the direction where the failure is recoverable.** A denied request is recoverable — the user retries. Money spent and data exfiltrated are not.

| Limiter's purpose | Store unreachable → | Why |
|---|---|---|
| Cost abuse (LLM, paid partner API) | **Fail CLOSED** | An outage must not become free unlimited spend. The blast radius of denying is a bad ten minutes; of allowing, an uncapped invoice. |
| Availability / nuisance (geocode, scraping) | **Fail OPEN** | Your limiter's outage shouldn't take down a feature it only exists to keep tidy. |
| Auth endpoints (login, reset) | **Fail CLOSED** | Failing open during a Redis blip is an open invitation to credential stuffing, and the blip is observable to an attacker. |

There's a third option better than both, and it's the one PropSignal is one line away from: **fail closed to a *tighter* local limiter.** Fall back to in-process buckets set to `limit ÷ expected_instance_count`, so N instances × tight ≈ the intended global limit. PropSignal currently falls back to the in-process bucket at the *same* limits, which reintroduces the exact `L × N` bug it was built to fix — the fallback is a silent downgrade of the control.

Alt. Ego's `_llm-guard.js` already gets this right and is the model:

```js
} catch (_e) {
  // Fail closed: if the limiter itself throws, deny rather than pass
  // an unmetered request through to the paid model.
  return res.status(429).json({ ok: false, error: 'rate_limiter_error' });
}
```

### 8. Identity and keying — and the ordering question

**`x-forwarded-for` is caller-controllable** unless a trusted proxy overwrites it. Both misconfigurations are dangerous, in opposite directions:

- **Trust too much** (`app.set('trust proxy', true)`) → attacker forges XFF, gets an infinite supply of keys, limiter is decorative.
- **Trust too little** (hop count 0 while actually behind a proxy) → every request appears to come from the proxy's IP, all users collapse into **one key**, and one attacker denies service to everyone. This is the failure people forget.

Alt. Ego handles this correctly today (`server/server.js`): `TRUST_PROXY_HOPS` defaults to `0`, with the comment "NEVER set this to `true` — that trusts the whole XFF chain and lets a client forge their IP to evade the limiter." The default is the spoof-safe choice; the standing task is to set it to the *exact* hop count the day it goes behind a load balancer, or the second failure mode arrives.

**Ordering — before or after auth?**

- **Before auth:** protects the auth path itself (credential stuffing, magic-link/email-bomb drain, JWT-verification CPU). Can only key on IP, with all the CGNAT/rotation weakness from the prior brief.
- **After auth:** can key on user/org — the meaningful unit, survives IP rotation. But every request now pays for JWT verification and possibly a session DB lookup *before* being rejected, so an unauthenticated flood still reaches your database.

**The answer is both, and they're different limiters.** A cheap, generous IP limiter before auth as a floor; a tight, identity-keyed limiter after auth as the real control. PropSignal's docstring reasons this through explicitly and its dependency **fails closed with a 500 if it ever runs before authentication** — refusing rather than silently skipping. That defensive assertion is the right instinct and worth copying.

Note the flip side in wall-street-os: `checkRateLimit('sourcing-run:${ip}', 3, 60_000)` runs on a route where `requireAuth()` is the first statement, so a verified identity **is** available — and it keys on IP anyway. That's strictly worse than keying on user: it's rotatable, it collapses under NAT, and it makes the key set attacker-controlled (see the memory-growth finding below).

### 9. Where the limit belongs in the stack

| Layer | Sees | Strength | Blind spot |
|---|---|---|---|
| **Edge / WAF / CDN** | IP, headers, path | Cheapest; stops traffic before it costs compute | No app identity; no per-user fairness |
| **App middleware** | All routes, pre-handler | One place to enforce; catches routes you forget | Still per-instance; may run in a different runtime |
| **Route handler** | Everything, incl. cost estimate | Most precise per-endpoint tuning | Latest; easy to omit on a new route |
| **DB constraint / trigger** | Every writer, all entrypoints | **Cannot be bypassed**; transactional with the write | Fires at INSERT — after you've already paid for the LLM call |

**When the DB-enforced approach beats a Redis bucket** — Kenneth's own counter-example, `wow-cockpit`'s `lead_requests` (count 1–25 `CHECK` + a 3-pending/10-hour `BEFORE INSERT` trigger, holding on direct PostgREST):

1. **The data path has multiple entrypoints.** App, PostgREST, SQL console, a future mobile client. A limiter in a route handler is *not in the path* for any of them.
2. **The thing being limited is already a row.** You're capping created objects, not requests.
3. **The limit is business-semantic, not traffic-shaped.** "3 pending requests per 10 hours" is a domain rule, not a QPS budget.
4. **You need it transactional with the write it governs.** Counter and insert commit or roll back together. Redis cannot give you that — a Redis-approved request whose DB insert then fails has burned quota permanently.

**When Redis beats the DB:** you're limiting *requests*, most of which never produce a row (reads, rejected LLM calls); the path is high-QPS and you don't want a connection + row lock per request; or — decisively — **you need to reject before doing the expensive work.** A trigger fires at INSERT, which for an LLM endpoint is *after* the model call you were trying to avoid paying for. For cost abuse, the DB trigger is too late.

**This is the load-bearing point for Alt. Ego.** The anon key ships in the `www/` bundle (ledger, 2026-07-14). Any operation the browser can perform directly against PostgREST has **no app-layer limiter in its path at all** — not the Express guard, not a Next route handler, nothing. For those operations, a DB constraint or trigger is the *only* control that exists. This is the same structural insight as [[supabase-service-role-vs-rls-client-split]] and [[postgres-security-definer-search-path-postgrest]], applied to rate limiting: if the client can reach the database directly, the database is your enforcement boundary.

### 10. Postgres as the rate limiter (no Redis dependency)

Kenneth runs Supabase and Neon. Adding Upstash is a new vendor, a new secret, a new supply-chain surface ([[dependency-supply-chain-lockfile-scanners]]), and a new failure mode. Postgres can do this correctly.

**The good pattern — atomic `UPDATE ... RETURNING`:**

```sql
INSERT INTO rate_counters AS c (key, window_start, count)
VALUES ($1, date_trunc('minute', now()), 1)
ON CONFLICT (key, window_start)
  DO UPDATE SET count = c.count + 1
  WHERE c.count < $2          -- the limit
RETURNING count;
```

Zero rows returned = denied. **Why this is atomic** is worth understanding rather than trusting: under Read Committed, a second updater targeting the same row blocks until the first commits, and then — the load-bearing sentence — "The search condition of the command (the `WHERE` clause) is **re-evaluated** to see if the updated version of the row still matches the search condition" [8]. So `c.count < limit` is re-checked *against the post-block value*. No lost update. This is the same lost-update reasoning as [[atomic-writes-lost-update-toctou-file-state]], resolved by the engine instead of by hand.

**Honest costs:** one round trip (a few ms, more through Supabase's pooler) and one pool connection on the hot path; contention on a hot key **serializes** — all of one user's concurrent requests queue on that row, which is fine at single-digit QPS per user and bad at thousands; and you need a cleanup job (partition by window, or a periodic `DELETE`) or the table grows forever.

**Advisory locks are mostly the wrong tool here.** They give mutual exclusion, not counting — you'd still need the counter. Two real hazards if he reaches for them anyway: PG warns that lock memory is finite, "typically in the tens to hundreds of thousands," and "care must be taken not to exhaust this memory or the server will be unable to grant any locks at all" [9]; and **session-level** advisory locks "do not honor transaction semantics: a lock acquired during a transaction that is later rolled back will still be held" [9] — which, under Supabase's transaction-mode pooler, means a leaked lock survives onto the next tenant of that pooled connection. Use `pg_try_advisory_xact_lock` (transaction-scoped, auto-released) or don't use them. They're the right tool for "only one job runs at a time," not for rate limiting.

**Verdict for Kenneth:** for Alt. Ego pre-beta and for anything reachable via PostgREST, **Postgres wins** — no new vendor, and it's the only layer actually in the path. For leadsignal's per-request LLM gate on Vercel, **Redis/Upstash wins** — you must reject before the model call, and you don't want a DB round trip on every prompt.

### 11. Response semantics — stated accurately

- **`429 Too Many Requests`** — defined in **RFC 6585 §4**. (RFC 9110 obsoleted 7230–7235; it did not absorb 6585 — *low confidence, worth a 30-second check before he cites it.*)
- **`Retry-After`** — RFC 9110 §10.2.3. Stable, standard, unambiguous. **This is the load-bearing 429 signal.** Emit it always.
- **`RateLimit` / `RateLimit-Policy`** — IETF HTTPAPI working group, **`draft-ietf-httpapi-ratelimit-headers-11`, revision dated 2026-05-23, WG state "I-D Exists." Still an Internet-Draft, not an RFC**; the HTTPDIR early review of ‑10 marked it "Not ready" [10]. Syntax is **two** structured fields — `RateLimit-Policy: "burst";q=100;w=60` and `RateLimit: "default";r=50;t=30` [11] — **not** the three separate `RateLimit-Limit` / `-Remaining` / `-Reset` headers.

  That last detail lands directly: Alt. Ego's `_llm-guard.js` emits the **triple**, which is the de-facto convention inherited from early drafts and widely deployed, but is **not** what draft-11 specifies. Harmless today; just don't call it "the standard." If he wants to track the draft, it's one line: `RateLimit: "llm";r=<remaining>;t=<resetSec>`.

- **Don't over-share.** The draft is explicit that clients "MUST NOT consider the available quota parameter as a service level agreement" and that "the server MAY arbitrarily alter the available quota and effective window between subsequent requests" [11]. On a public cost-abuse endpoint, publishing exact remaining quota lets an attacker pace perfectly just under your limit. Emit `Retry-After` on the 429; consider omitting `remaining` on unauthenticated surfaces.

## How this applies to Kenneth's stack

Disposition per surface — what's actually in the code as of 2026-08-12, and the cheapest correct fix.

**1. Rev Engine / leadsignal — `/api/enrich/prompt`. This is the urgent one, and the ledger's mitigation doesn't exist.**
Code confirmed: fixed window, `Map`, 6/min, keyed on `auth.orgId ?? "local"` post-auth. The ledger says "Pin deployment to 1 instance until upgraded." But `VERCEL_DEPLOY.md` confirms this branch (`native-sourcing-engine`) targets **Vercel**, where concurrency scaling is automatic up to 30,000 [1] and I found no documented control to pin it to 1. **The stated mitigation is not an available control on the target platform.** Meanwhile this endpoint guards paid multi-provider LLM egress. Cheapest correct fix: `@upstash/ratelimit` with `tokenBucket`, keyed on `orgId`, **`timeout: false` plus a `try/catch` that denies** — do not ship the fail-open default on a spend gate. Add a boot assertion: production + no `UPSTASH_REDIS_REST_URL` → refuse to boot. (S effort, as the ledger estimated; the ledger just underestimated the urgency.)
*Caveat: if it's currently deployed to a single long-lived Node container rather than Vercel functions, the exposure is today's `× workers` only. Confirm the live deploy target first — that's the one fact that sets the priority.*

**2. PropSignal — the ledger entry is stale, and there are two real remaining defects.**
`api/rate_limit.py` already contains a correct atomic Redis Lua token bucket (`_take_redis`, `_REDIS_LUA`), with per-endpoint cost-asymmetric buckets, monotonic-clock refill, idle eviction, a 50k hard cap, and a fail-closed 500 if the limiter runs before auth. This is the best-engineered limiter in the portfolio. Update the ledger. Two things left:
- **The Redis path is gated on `REDIS_URL` with a silent fallback to in-process.** If that env var is missing in production, the control degrades to the exact bug it was built to fix, with no error. Fix: boot assertion, same shape as Alt. Ego's Supabase check.
- **The fallback keeps the same limits.** It should fall back to `limit ÷ expected_workers`, or deny.
- Bonus: swap the client-supplied `now` for `redis.call('TIME')` to eliminate cross-worker clock skew — safe under effects replication, default since Redis 5.0 [2].

**3. wall-street-os — a memory-exhaustion vector the audit didn't catch.**
`lib/net/rateLimit.ts` is a sliding-window **log** storing every timestamp in a module-level `Map`, keyed `sourcing-run:${ip}`. Two findings beyond the ledger's `× N` note:
- **The `Map` has no eviction.** Entries are pruned of stale *timestamps* but the *key* is never deleted, and the key contains an attacker-controlled IP. A rotating-IP client grows that map without bound → memory exhaustion in-process. Compare PropSignal (idle eviction + hard cap) and Alt. Ego's guard (periodic sweep) — both handle this; wall-street-os doesn't. This is a distinct bug from instance drift, and it's exploitable on a single instance today.
- **It keys on IP on a post-auth route.** `requireAuth()` runs first, so a user/org id is available. Key on that instead — it's non-rotatable and it makes the key set bounded, which incidentally fixes the memory issue too.

**4. Alt. Ego — the LLM guard is right; the Supabase-direct path is the gap.**
`server/routes/_llm-guard.js` is genuinely good work: layered per-IP + per-session limiters, the session key a **server-derived hash** of session id + IP (so a client can't rotate a body field to bypass it), input size caps **before** the model call so an abusive payload costs zero tokens, and **fail-closed** on limiter error. Keep it. Three notes: the `RateLimit-*` triple isn't draft-11 (cosmetic); `TRUST_PROXY_HOPS` must be set to the exact hop count the day it goes behind a load balancer (see §8); and it's in-process, which is correct today for a single Node server and becomes the bug the day it's containerized or moved to Vercel functions.
The real gap is structural: **the anon key is in the shipped bundle, so browser-to-PostgREST operations bypass the Express server entirely.** For those, the limit must be a DB constraint or `BEFORE INSERT` trigger — the wow-cockpit pattern. Before the summer/fall 2026 beta, enumerate every table the anon key can write and decide, per table, whether a DB-side rate constraint is needed. That's an Ultron audit scoped by this brief.
`/api/geocode`: add a loose fixed-window per-IP limiter. XS, and it protects Kenneth's own IP reputation with Open-Meteo as much as it protects the server.

**5. wow-cockpit — this is the reference implementation. Say so out loud.**
`lead_requests` with a `CHECK` constraint plus a `BEFORE INSERT` trigger holds on direct PostgREST. It's the only limit in the portfolio that survives both horizontal scale *and* a caller who bypasses the app. When Kenneth adds a limit to anything Supabase-backed, the first question should be "can this be the wow-cockpit pattern?" — and only if the answer is no (because it must reject before expensive work, or there's no row to attach to) does he reach for Redis.

**6. JARVIS cockpit — 54 route handlers, essentially no limiting.**
Only one file under `jarvis-ui/apps/web/app/api/**` matches a rate-limit pattern. (inference) External risk is low because the cockpit is Tailnet-scoped rather than internet-facing, so the threat model here isn't an attacker — it's a **runaway loop**. Routes that trigger `agent.dispatch` (`/api/flag-answer` and friends) can start paid agent runs; a stuck retry loop is unbounded consumption against Kenneth's own keys, which is the same failure the [[prompt-injection-tool-use-authorization]] brief flagged from the other direction. The right control here is a per-agent/per-run spend budget in the loop harness rather than an HTTP limiter — cheaper and it catches the actual failure mode.

**7. Auctus Streamlit deliverables — a distinct trap worth naming.**
Streamlit re-executes the entire script on every interaction. `st.session_state` is per-session; module globals are per-process. A naive module-global counter is therefore *both* per-process (the bug in this brief) and confusingly re-initialized. If a deliverable ever runs on Streamlit Community Cloud or multiple replicas, it's the same `× N`. For a client-facing deliverable, put the real limit where it can't be bypassed: a provider-side spend cap plus a DB-side counter. Use `st.cache_resource` only to get one limiter object per process, and never treat that as the enforcement boundary.

## How this connects to the wiki

- **Strengthens:** `[[rate-limiting-per-user-per-ip-ai-cost-abuse]]` — that brief settled *what to key on* and *which algorithm* under an unstated single-process assumption. This one removes the assumption and supplies the distributed-state, atomicity, and fail-direction layers. Read as one unit.
- **Strengthens:** `[[atomic-writes-lost-update-toctou-file-state]]` — same lost-update shape (read-modify-write without a lock), different substrate. The Postgres `UPDATE ... RETURNING` pattern here is the DB-engine resolution of that brief's file-level problem.
- **Strengthens:** `[[supabase-rls]]` and `[[supabase-service-role-vs-rls-client-split]]` — RLS governs *who may write*; it says nothing about *how fast*. A `BEFORE INSERT` trigger is the missing rate dimension, and it's the only one in the path when the browser talks to PostgREST directly.
- **Strengthens:** `[[postgres-security-definer-search-path-postgrest]]` — same structural lesson: with PostgREST exposed, app-layer controls are advisory and DB-layer controls are real.
- **Strengthens:** `[[fail-closed-gates-over-llm-written-data]]` — extends fail-closed reasoning from LLM *output* handling to LLM *access* gating, and supplies the per-limiter decision table.
- **Contradicts (partially):** the 2026-06-24 PropSignal ledger entry — its mitigation ("pin `--workers 1`, Redis when scaling") describes a state the code has already moved past; the atomic Redis Lua path exists and is gated on `REDIS_URL`.
- **Contradicts (partially):** the 2026-07-29 leadsignal ledger entry — "Pin deployment to 1 instance" is not an achievable control on Vercel, the platform `VERCEL_DEPLOY.md` targets. The mitigation needs replacing, not just the fix scheduling.
- **New page worth writing:** `[[distributed-rate-limiting]]` — promote this to a concept page: the `L × N` model, the algorithm table, the atomicity ladder (`INCR` → `MULTI` → Lua), the fail-direction table, and the four-layer placement table. This is the rubric Ultron should cite on every future audit so the class stops recurring.
- **New page worth writing:** `[[boot-time-security-assertions]]` — the generalizable pattern Kenneth already invented in Alt. Ego's `server.js`: any security property that depends on deploy configuration must be asserted at startup and refuse to boot when violated. This brief supplies three more instances (Redis URL, worker count, trust-proxy hops); the pattern is broader than rate limiting.
- **New page worth writing:** `[[denial-of-wallet]]` — still unwritten from the 2026-06-09 brief's recommendation, and now overdue given five ledger findings.

## Where we're uncertain

- **Vercel's lack of a "pin to 1 instance" control is an absence-of-evidence claim.** The concurrency-scaling doc [1] describes automatic scaling and documents no cap-to-one setting; I did not find a control, which is not the same as proving none exists. Vercel's Fluid Compute model (multiple concurrent invocations sharing one instance) also complicates the arithmetic — it makes in-memory limiters *partially* effective rather than useless, but does not restore an upper bound. **Verify before acting.**
- **Whether leadsignal's live deployment is Vercel functions or a single Node container.** `VERCEL_DEPLOY.md` shows intent, not current state. This single fact sets the priority between "urgent" and "latent."
- **The `@upstash/ratelimit` "no try/catch → hard errors propagate" claim** comes from one fetch-summarized read of `src/ratelimit.ts` on `main`, not a line-by-line read by me, and `main` is not a pinned release. The fail-open-on-timeout half is corroborated by the official feature docs [4]; the hard-error half is single-source. Pin a version and read it directly before designing around it.
- **RFC number for 429.** Stated as RFC 6585 §4 with low confidence on whether RFC 9110 changed anything. `Retry-After` = RFC 9110 §10.2.3 is solid.
- **Whether Vercel overwrites `x-forwarded-for`** — not verified. Don't assume the platform sanitizes it; verify per-platform before keying a limiter on it.
- **Cloudflare's sliding-window accuracy figures** (0.003% error over 400M requests) are inherited from the prior brief and are trade-tier, not spec.
- **The draft could still change.** draft-11 is dated 2026-05-23 and the ‑10 review said "Not ready." Field syntax has already changed once (triple → structured field); it can change again. Build on `Retry-After`.

## If Kenneth wants to push further

1. **Run the boot-assertion sweep — highest value per minute in this brief.** Grep every repo for module-level `new Map()` / dict used as security state, and for every hit either (a) add a production boot assertion that the shared store is configured, or (b) document it as intentionally single-instance *in code*, as a throwing check, not a comment. Alt. Ego's Supabase guard is the template. This converts five recurring ledger findings into one enforced invariant and is maybe two hours of work across all repos.
2. **Dispatch Ultron with this brief as the rubric, scoped to the Alt. Ego PostgREST surface specifically:** enumerate every table the shipped anon key can insert into, and decide per table whether a `BEFORE INSERT` rate constraint (wow-cockpit pattern) is required before the beta. That's the one gap here where no app-layer fix is even possible, and it's on the critical path to the summer/fall 2026 launch.

## Sources

Accessed 2026-08-12. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **Vercel — Concurrency scaling.** https://vercel.com/docs/functions/concurrency-scaling — "scale to a maximum of **30,000** on Hobby and Pro or **100,000** on Enterprise"; burst limit "1000 concurrent executions per 10 seconds, per region"; doc last updated 2026-06-09. The number that turns `× N` into effectively unbounded. Tier: primary.
2. **Redis — Scripting with Lua (EVAL intro).** https://redis.io/docs/latest/develop/programmability/eval-intro/ — "Redis guarantees the script's atomic execution. While executing the script, all server activities are blocked during its entire runtime"; effects replication default since 5.0, verbatim removed in 7.0; `TIME` permitted under effects replication; `EVALSHA`/`SCRIPT LOAD` and the dynamic-script anti-pattern. Tier: primary.
3. **Upstash — ratelimit-js source, `src/ratelimit.ts` (`main`).** https://raw.githubusercontent.com/upstash/ratelimit-js/main/src/ratelimit.ts — `this.timeout = config.timeout ?? 5000`; on timeout returns `{ success: true, ..., reason: "timeout" }`; `Promise.race` timeout application. The fail-open default. Tier: primary (source, unpinned branch).
4. **Upstash — @upstash/ratelimit features.** https://upstash.com/docs/redis/sdks/ratelimit-ts/features — ephemeral cache (`cacheBlock`), `pending` + `context.waitUntil(pending)`, timeout fail-open, multi-region CRDT caveat ("no way to guarantee the set ratelimit is not exceeded by a small margin"). Tier: primary (vendor docs).
5. **Upstash — @upstash/ratelimit algorithms.** https://upstash.com/docs/redis/sdks/ratelimit-ts/algorithms — fixed window / sliding window / token bucket, stated pros and cons, sliding-window approximation formula, boundary-burst admission. Tier: primary (vendor docs).
6. **OWASP API Security Top 10 (2023) — API4:2023 Unrestricted Resource Consumption.** https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/ — verbatim controls incl. "Implement a limit on how often a client can interact with the API within a defined timeframe," "Limit/throttle how many times or how often a single API client/user can execute a single operation," "Configure spending limits for all service providers/API integrations." Tier: primary.
7. **Redis — Rate limiting (official glossary/pattern page), updated 2025-12-08.** https://redis.io/glossary/rate-limiting/ — the canonical `MULTI { INCR; EXPIRE } EXEC` pattern; "EXPIRE is inside a MULTI transaction along with the INCR, which means form a single atomic operation"; "INCR on a non-existent key will always be 1"; the AOF/restart edge case. Tier: primary (vendor docs).
8. **PostgreSQL — Transaction Isolation (Read Committed).** https://www.postgresql.org/docs/current/transaction-iso.html — "The search condition of the command (the `WHERE` clause) is re-evaluated to see if the updated version of the row still matches the search condition." The correctness proof for the `UPDATE ... WHERE count < limit RETURNING` limiter. Tier: primary.
9. **PostgreSQL — Explicit Locking (Advisory Locks).** https://www.postgresql.org/docs/current/explicit-locking.html — session vs transaction-level semantics ("a lock acquired during a transaction that is later rolled back will still be held"); `max_locks_per_transaction` exhaustion warning ("tens to hundreds of thousands"); the `LIMIT`-evaluation-order footgun. Tier: primary.
10. **IETF Datatracker — draft-ietf-httpapi-ratelimit-headers.** https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/ — revision **-11**, dated **2026-05-23**, WG state "I-D Exists," no IESG telechat or responsible AD; HTTPDIR early review of -10 "Not ready." Confirms: still a draft, not an RFC. Tier: primary.
11. **IETF — draft-ietf-httpapi-ratelimit-headers-11 (full text).** https://www.ietf.org/archive/id/draft-ietf-httpapi-ratelimit-headers-11.html — two structured fields `RateLimit-Policy: "burst";q=100;w=60` and `RateLimit: "default";r=50;t=30` (params `q`, `qu`, `w`, `pk`, `r`, `t`); "Clients MUST NOT consider the available quota parameter as a service level agreement"; "the server MAY arbitrarily alter the available quota and effective window between subsequent requests." Establishes that the `RateLimit-Limit/Remaining/Reset` triple is *not* the draft's syntax. Tier: primary.
12. **Next.js — Route Handlers (`route.js`), v16.3.0, updated 2026-04-30.** https://nextjs.org/docs/app/api-reference/file-conventions/route — segment config (`runtime`, `dynamic`, `revalidate`); confirms the docs describe no per-instance state model, i.e. statelessness is a deployment property, not a framework guarantee. Tier: primary.
13. **Kenneth's source, read directly 2026-08-12** — `saas-lead-gen-enterprise/app/api/enrich/prompt/route.ts` (fixed window, `Map`, 6/min, post-auth orgId key) and `VERCEL_DEPLOY.md` (Vercel target, branch `native-sourcing-engine`); `wall-street-os/lib/net/rateLimit.ts` (sliding-window log, no key eviction, IP key on an authenticated route); `Prop-Signal-AI/api/rate_limit.py` (token bucket + atomic Redis Lua + `REDIS_URL` gate + fail-open fallback); `Alt.-Ego-/server/routes/_llm-guard.js` (layered fixed window, server-derived session hash, pre-model input caps, fail-closed catch) and `Alt.-Ego-/server/server.js` (`TRUST_PROXY_HOPS`, the Supabase boot assertion). Tier: primary (source).
14. **JARVIS security ledger** — `areas/learning/security-ledger.md`, entries 2026-06-24, 2026-07-14, 2026-07-29, 2026-08-06 (×3, incl. the false-positive and fixed pair on wall-street-os), 2026-07-09 (wow-cockpit DB-enforced counter-example). Tier: primary (internal record).

### Triangulation notes

- **Instance multiplication is real and platform-amplified**: triangulated across Vercel's documented 30,000-instance ceiling [1], PropSignal's own docstring describing the `× worker_count` case from the fork model [13], and the ledger recording the same class independently on four codebases [14]. All three converge; no source disputes it. The *serverless-scaling-is-triggered-by-the-attack-shape* inference is mine, forced by [1]'s burst-scaling description, and labelled as such.
- **Atomicity requires server-side execution**: Redis's `MULTI{INCR;EXPIRE}` pattern [7] and the Lua atomicity guarantee [2] agree and are complementary rather than redundant — [7] covers counters, [2] covers conditional logic. Postgres reaches the same guarantee by a different route via WHERE-clause re-evaluation under Read Committed [8]. Three independent engines, one property; this is the most solid claim in the brief.
- **Upstash defaults fail-open**: corroborated by the feature docs [4] and the source [3] — but both are Upstash artifacts, not independent parties. Treated as confirmed for the timeout path (two artifacts, one explicit prose statement plus matching code) and **unverified** for the hard-error path (source-summary only).
- **The draft is not an RFC and the header syntax is not the familiar triple**: [10] (status) and [11] (syntax) are independent documents from the same body and agree. This directly refutes the common assumption — visible in Alt. Ego's guard — that `RateLimit-Limit/Remaining/Reset` is "the standard." I attempted to refute my own claim by looking for a published RFC; none exists as of 2026-05-23.
- **Where the two ledger entries are wrong**: PropSignal's staleness is confirmed by direct source read [13] against the ledger text [14] — code contains the fix the ledger says is pending. leadsignal's mitigation-doesn't-exist claim rests on [1] + [13]; it is the weakest link in the brief because it depends on an absence-of-control finding and on the live deploy target, hence its place in the `VERIFY` line.
