---
agent: vision
query: Shared-state rate limiters — why a prune/sweep must use a fixed retention horizon rather than the calling request's window, and how one short-window caller becomes a reset switch for every control sharing the table
date: 2026-08-23
mode: concept
domain: secure-coding
top_finding: A limiter has two independent time constants — the decision window W (per bucket, caller-supplied) and the store's retention horizon H (per table, must be fixed) — and every instance of this bug class is the same substitution of W for H; the degradation factor is exactly W_control / W_shortest_reachable, which means whoever adds the shortest-window route silently sets the retention horizon for every other control in the app, and that route is almost always the unauthenticated machine-to-machine one.
applies_to: [auctus, alt-ego, jarvis, general]
connects_to: [distributed-rate-limiting-instance-multiplication, rate-limiting-per-user-per-ip-ai-cost-abuse, trusted-hop-client-ip-derivation, app-level-multi-tenancy-fail-closed-tenant-resolution, atomic-writes-lost-update-toctou-file-state, transaction-isolation-levels-postgres-write-skew, fail-closed-gates-over-llm-written-data, entitlement-vs-authorization-two-tier-gates, auctus-systems-and-ops]
---

# Shared-State Rate Limiters: Window vs. Retention Horizon, and the Reset-Switch Class

`VERIFY: (1) auctus-portal's Postgres limiter (lib/store-pg.ts:170) is NOT atomic — the count and the conditional INSERT execute under one Read Committed snapshot with no lock on the counted rows, so C concurrent statements starting at count k all see k and all insert; worst case admitted per window ≈ max + (C−1), where C ≤ PORTAL_DB_MAX_CLIENTS (default 3) × instances. Derived from the docs + the exact SQL; NOT empirically reproduced. (2) SWEEP_HORIZON_MS in lib/deliver.ts is 3,600,000 ms and the longest window in the app (notify, 12/hr) is also 3,600,000 ms — the comment says "Longer than the longest window any caller uses"; it is EQUAL. Safe today only because the sweep test is >= and a timestamp at exactly H is already outside its own window. Nothing enforces the invariant if a longer window is ever added. (3) Off Vercel with default config, clientIpFrom returns the constant "local" for every caller, so the fail-CLOSED admin lockout is one globally shared 10-per-15-min bucket — 40 wrong guesses an hour from a stranger permanently locks Kenneth out of /admin on the self-hosted path the README supports. ASVS 5.0.0 §6.1.1 names exactly this ("prevent malicious account lockout").`

## Mode

**concept** — shaped for retention, not lookup. This is the sequel to [[distributed-rate-limiting-instance-multiplication]] (2026-08-12), which removed the single-process assumption and settled atomicity and fail direction. That brief assumed each limiter owned its state. This one removes *that* assumption: what happens when many controls of different privilege share one table. The originating P1 is Kenneth's own (auctus-portal, 2026-08-22), so the mechanics are checked against the code that had the bug and the code that fixed it, not against a hypothetical.

## Answer

A rate limiter has **two independent time constants that look like one variable**, and virtually every bug in this class is the substitution of one for the other:

- **W — the decision window.** "How far back do I count events for *this* bucket?" It is per-control, supplied by the caller, and legitimately varies by three orders of magnitude across an app (60 s webhook, 15 min login, 60 min notify budget).
- **H — the retention horizon.** "How long does the *store* keep a row before it is garbage?" It is a property of the **table**, not of any request. Its only correctness requirement is `H ≥ max(W_i)` over every control sharing the store, and it must not be a function of any request.

When a sweep uses `W` where it means `H`, retention becomes caller-controlled, and eviction becomes an **attacker-triggerable primitive**. The degradation is not subtle and it is exactly computable: a control with window `W_c` sharing a table whose prune is driven by the shortest reachable window `W_min` degrades by a factor of `W_c / W_min`. In auctus-portal that was 15× on the admin brute-force lockout (15 min / 60 s → 10 guesses per minute, 600/hour, against a control designed to permit 40/hour) and 60× on the operator notification budget (12/hr → 12/min). Re-derived here from the windows in source rather than inherited from the ledger's "~590/hr", which is the same number with prune-timing slack.

The structural fix is not a bigger number. It is that **the shortest-window route sets the effective retention horizon for every other control**, and that route is almost always the highest-volume, least-authenticated one — machine-to-machine endpoints need short windows *and* tend to sit in front of authentication. That correlation is why this bug is latent for months and then arms itself in a single unrelated commit. The general rule, stated as an invariant worth memorizing: **a housekeeping sweep never uses a horizon the caller chose, and never touches a tenant the caller doesn't own.**

## How it works

### 1. The two constants, and why they get conflated

They get conflated because in a **sliding-window-log** limiter they *appear* interchangeable. The counting predicate and the garbage predicate are complements of the same expression:

```sql
-- counting:  keep these
where bucket = $1 and at > now() - W
-- garbage:   drop these
where            at < now() - W     -- ← the bug: no bucket, and W not H
```

For a single-control store the two really are the same number, and the code is correct. The moment a second control with a different window shares the table, they diverge — and nothing in the type system, the tests, or the SQL says so. `windowMs` is a `number` in both positions.

Two independent defects are riding in that one line:

1. **`W` used as `H`** — retention is now a caller-supplied parameter.
2. **No tenant predicate** — the DELETE spans every bucket in the table.

Either alone is survivable. (1) alone with a `bucket = $1` scope means a short-window caller only shortens *its own* retention, which is harmless-to-correct. (2) alone with a fixed `H` means a global sweep on a horizon nobody can influence, which is exactly the right design. It is the **conjunction** that creates the primitive: a caller-chosen horizon applied across a tenancy boundary.

### 2. The tenancy framing is the useful one — this is CWE-653, not CWE-770

`portal_rate_events` is a multi-tenant table where the tenant column is `bucket`. Every mature instinct Kenneth already has about multi-tenant reads — *never issue a query without the tenant predicate* — applies identically here, and nobody applies it, because the rows are not user data. They are **security-control state**, which feels like plumbing.

CWE-653, "Improper Isolation or Compartmentalization": *"The product does not properly compartmentalize or isolate functionality, processes, or resources that require different privilege levels, rights, or permissions... When a weakness occurs in functionality that is accessible by lower-privileged users, then without strong boundaries, an attack might extend the scope of the damage to higher-privileged users."* [1] That is a verbatim description of the portal's P1: the lowest-privilege bucket in the app (`stripe-webhook`, reachable with no cookie, no signature, no body) shared a namespace with the highest-privilege control in the app (`admin-login:*`, the gate on every client record), and the DELETE path let the low tenant reach the high one.

The downstream weakness is CWE-799 Improper Control of Interaction Frequency [2] — *"the product does not properly limit the number or frequency of interactions"* — and its child CWE-307 for the login case specifically. CWE-770 [3] covers the resource-consumption side. But **CWE-653 is the one that tells you where to look**, because it names the missing boundary rather than the symptom. If you audit for CWE-799 you check whether limiters exist; if you audit for CWE-653 you check whether one limiter's state can reach another's. Only the second finds this.

### 3. Why the standard gives you no help

RFC 6585 §4, which defines 429, contains an explicit non-specification:

> *"Note that this specification does not define how the origin server identifies the user, nor how it counts requests. For example, an origin server that is limiting request rates can do so based upon counts of requests on a per-resource basis, across the entire server, or even among a set of servers. Likewise, it might identify the user by its authentication credentials, or a stateful cookie."* [4]

The bucket — its identity, its scope, its isolation from other buckets, its retention — is **entirely the implementer's design surface**, with no normative guidance anywhere in the HTTP specs. The IETF's `RateLimit` header work is still `draft-ietf-httpapi-ratelimit-headers-11`, dated 2026-05-23, state "I-D Exists," no telechat, no responsible AD — **re-checked 2026-08-23, unchanged from three months ago** [5]. It standardizes how you *advertise* a policy, not how you store one. `Retry-After` (RFC 9110 §10.2.3) remains the only stable, load-bearing signal.

OWASP is where the actual requirements live, and they are thinner than people assume:
- **ASVS 5.0.0 §6.1.1 (L1):** *"Verify that application documentation defines how controls such as rate limiting, anti-automation, and adaptive response, are used to defend against attacks such as credential stuffing and password brute force. The documentation must make clear how these controls are configured and prevent malicious account lockout."* [6] — note the last clause; it is the one people skip, and it is the one that bites shared buckets.
- **ASVS 5.0.0 §2.4.1 (L2):** anti-automation against *"data exfiltration, garbage-data creation, quota exhaustion, rate-limit breaches, denial-of-service, or overuse of costly resources."* [7]
- **ASVS 5.0.0 §16.3.3 (L2):** *"logs attempts to bypass the security controls, such as input validation, business logic, and anti-automation."* [8]
- **API4:2023** gives the operational controls, including *"Limit/throttle how many times or how often a single API client/user can execute a single operation"* and *"Configure spending limits for all service providers/API integrations."* [9]

None of them says "your limiter's storage is itself a multi-tenant surface." That gap is why this class recurs.

### 4. The algorithm choice *determines whether this bug can exist at all*

This is the load-bearing insight and it is not in the usual algorithm comparison table. Sort the algorithms by **the shape of the state**, not by accuracy:

| Algorithm | State per bucket | Shape | Needs eviction? | Can the reset-switch bug exist? |
|---|---|---|---|---|
| Sliding window log | N timestamps (N = requests in W) | **log** | **Yes — entries must be dropped** | **Yes.** Eviction is a separate operation with its own predicate, and that predicate is where W leaks in. |
| Fixed window | 1 counter + window start | scalar | No — self-supersedes on rollover | No. Nothing to delete; the next write overwrites. |
| Sliding window counter | 2 counters | scalar | No — same | No. |
| Token bucket | 2 numbers (`tokens`, `ts`) | scalar | No — refill is computed from `ts` | No. |
| GCRA | **1 int64** (the TAT) | scalar | No — the TAT *is* the retention | No. |

**The retention-horizon bug class only exists for log-shaped state.** Scalar-shaped limiters have no eviction operation in the hot path, therefore no horizon parameter, therefore nowhere for `W` to be substituted for `H`. Choosing a sliding-window log buys you exact counting and pays for it with an eviction problem — and the eviction problem is where the security bug lives, not the counting.

GCRA is the extreme and worth studying precisely because of it. In `throttled`'s reference implementation, the entire per-key state is one `int64` — the *theoretical arrival time* — read by `GetWithTime(ctx, key) (int64, time.Time, error)` [10]. Two properties fall directly out of that:

```go
ttl = newTat.Sub(now)
...
updated, err = g.store.CompareAndSwapWithTTL(ctx, key, tatVal, newTat.UnixNano(), ttl)
```

1. **Retention is computed from the key's own state** (`ttl = newTat - now`) and attached to that key. There is no global horizon, so there is no horizon to poison. This is the structural expression of the invariant, not a discipline applied on top of it.
2. **Atomicity is CAS, not a lock** — a bounded optimistic retry loop (`SetMaxCASAttemptsLimit`), no Lua required.

The library also states the one caveat honestly: *"GCRA assumes that all instances sharing the same Store also share the same clock. Using separate clocks will work if the skew is small"* [11] — the same clock-skew hazard flagged in PropSignal's Lua in the prior brief.

### 5. Redis makes the bug inexpressible; Postgres makes it the default

This is the real reason "just use Redis" is repeated, and it is usually justified badly. The correct justification is about **who owns retention**:

- **Redis:** the timeout is a property of the key, set by whoever wrote that key, enforced by the server. *"Set a timeout on key. After the timeout has expired, the key will automatically be deleted."* Expiry runs passively on access and actively via random sampling; *"periodically, Redis tests a few keys at random amongst the set of keys with an expiration"* [12]. **There is no API by which one caller's parameters set another key's TTL.** The reset-switch bug is not something you have to avoid — it is not expressible.
  - Counting is atomic by construction: *"it will never happen that client 1 reads '10', client 2 reads '10' at the same time, both increment to 11... The final value will always be 12"* [13].
  - And the pairing is safe: *"incrementing the value of a key with INCR... will leave the timeout untouched"* [12]. So `INCR` then `EXPIRE` only when the reply is 1 gives you a correct fixed window. Redis 8.8+ collapses this to a single `INCREX` (*"Increments the numeric value of a key by a number and sets its expiration time"*) [14] — newer than most tutorials, worth knowing, version-gate it.

- **Postgres:** rows have no TTL. There is no expiry mechanism. Retention is therefore **application code you must write**, and the natural place to put it is the request path, and the natural predicate to reach for is the one already in scope — `windowMs`. **Postgres doesn't have this bug; it has no opinion, which is worse, because the default is whatever the developer types.**

Two further Postgres-specific costs of doing retention by `DELETE` in the request path:

- **Dead tuples.** *"An UPDATE or DELETE of a row does not immediately remove the old version of the row... eventually, an outdated or deleted row version is no longer of interest to any transaction. The space it occupies must then be reclaimed for reuse by new rows, to avoid unbounded growth of disk space requirements"* [15]. A limiter that inserts one row per request and deletes it later generates two tuple versions per request, all of which autovacuum must chase. On a Neon free tier that is a real budget.
- **Index shape.** `portal_rate_events` is indexed `(bucket, at desc)`. The scoped per-bucket prune uses it. The global fixed-horizon sweep (`where at < now() - interval '1 day'`) **cannot** — `at` is not the leading column. That sweep is a full scan, fired on 1% of requests, inside the request path. Correct for security, quietly expensive.

The cheap structural answers, in order of preference:

1. **Collapse the log to a counter row.** One row per bucket, `INSERT ... ON CONFLICT (bucket) DO UPDATE ... RETURNING`. Postgres documents the guarantee: *"ON CONFLICT DO UPDATE guarantees an atomic INSERT or UPDATE outcome; provided there is no independent error, one of those two outcomes is guaranteed, even under high concurrency"* [16], and *"when an ON CONFLICT DO UPDATE action is taken, all rows are locked."* This fixes three things at once — atomicity, eviction (a counter self-supersedes; nothing to delete in the hot path), and row count (O(buckets), not O(requests)). Cost: it's a fixed window, so you accept the 2× boundary burst.
2. **Partition by time and drop partitions.** Retention becomes a DDL operation on a fixed schedule with zero dead tuples, and it is structurally impossible to parameterize from a request.
3. **Keep the log, but move the sweep off the request path entirely** — a cron/scheduled job owning a constant `H`. This is the strongest form of the invariant: if the sweep isn't reachable from a request, no request can influence it.
4. **If the sweep must stay in-path**, then: fixed `H` defined once at module scope, per-bucket scoping on anything driven by `W`, and — the piece that's missing everywhere — a **boot assertion that `H ≥ max(W)`**.

### 6. Shared storage is not an atomic decision — the second half of the P1's surface

Moving limiter state from a `Map` to Postgres fixes instance multiplication of the **counter**. It does not, by itself, fix instance multiplication of the **decision**.

auctus-portal's limiter counts and then conditionally inserts inside one statement:

```sql
recent as (select count(*) from portal_rate_events where bucket=$1 and at > now()-W),
ins    as (insert into portal_rate_events (bucket) select $1 where (select n from recent) < $2 ...)
```

Two documented facts combine badly:

- Within the statement: *"All the statements are executed with the same snapshot... so they cannot 'see' one another's effects on the target tables"* [17]. Harmless here — the prune and count use complementary predicates.
- **Across statements:** *"a SELECT query... sees only data committed before the query began; it never sees either uncommitted data or changes committed by concurrent transactions during the query's execution"* [18], and Read Committed is the default. Nothing locks a row that doesn't exist yet, and there's no unique index on `bucket`.

So C concurrent invocations that all start while the count is `k < max` all read `k`, all pass the test, and all insert. Worst-case admitted per window ≈ `max + (C − 1)`. With `PORTAL_DB_MAX_CLIENTS` defaulting to 3 and Vercel spinning up N instances, `C ≈ 3N`. Against a 10-per-15-minute fail-closed admin lockout, that is the same class of degradation as the original P1 arriving by a different road.

**(inference, but forced by [16] [17] [18]:)** the counter-row upsert in §5 fixes this for free, because `ON CONFLICT DO UPDATE` takes the row lock the current design never acquires. Kenneth also already owns the heavier tool — `withStoreLock` uses `pg_advisory_xact_lock` — so `pg_advisory_xact_lock(hashtext(bucket))` is a two-line stopgap if the schema change is deferred.

**I have not reproduced this empirically.** Ultron's prune-fix proof was excellent and discriminating (10 planted rows survived the new statement, were wiped by the old one) but it was single-threaded and therefore silent on this. A parallel driver against the same fixture would settle it in minutes.

### 7. Where the limiter goes relative to authentication — the question is misframed

"Before or after auth" is the wrong axis. Both horns have a named failure and Kenneth has hit **both, on the same file, six days apart**:

- **Before auth with a *forgeable* key → the limiter is evaded.** 2026-08-17 P2-1: `clientIp()` took the leftmost `X-Forwarded-For` entry, so bucket keys were attacker-supplied. 26/26 requests allowed with a rotating header, and `portal_rate_events` grew distinct rows at request rate.
- **Before auth with a *shared* key → the limiter becomes the DoS.** 2026-08-22 P2: one 300/min bucket for `stripe-webhook` sitting above `verifyWebhook`, so a stranger could saturate it and 429 every genuine Stripe delivery — and since no claim is taken on a 429, the stranded-events band stays clean while money goes unrecorded.

The right axis is **identity trustworthiness × bucket partitioning**:

> Place the limiter at the earliest point where the key is *both* unforgeable *and* partitioned. Everything upstream of that point gets a cheaper, stateless bound instead — body-size cap, connection limits, edge/WAF.

That resolves the webhook cleanly, and the portal's fix is right: the limiter belongs **below** `verifyWebhook`, because only there is the caller's identity established, and the pre-auth cost it exposes is bounded and cheap — an HMAC over a stream-counted ≤1 MB body. Trading "attacker can burn CPU on HMACs" for "attacker can 429 Stripe" is the correct trade by a wide margin.

The residual gap, worth naming: **there is now no pre-auth bound on that route at all.** On Vercel the platform absorbs it. Self-hosted it does not. The right shape is a second, *generous*, IP-keyed limiter whose bucket is shared with nothing else — never the same bucket as the post-verification budget, because that reintroduces the coupling this whole brief is about.

### 8. Fail-open vs fail-closed — a mechanical test that beats "auth endpoints fail closed"

The prior brief's table ("cost abuse → closed, availability → open, auth → closed") is directionally right but requires judgment about what counts as an "auth endpoint." Here is a version you can check without judgment:

> **Ask what stands behind the limiter if the limiter vanishes.**
> - ≥128 bits of unguessable entropy (an HMAC-signed token, a Stripe signature, a random session id) → the limiter is a **budget** control → **fail open**. The secret is doing the security work; the limiter is protecting cost and quota.
> - A guessable or low-entropy secret (a shared admin key, a 6-digit OTP, a password) → the limiter **is** the auth control (CWE-307) → **fail closed**. There is nothing else.

Checked against auctus-portal, which gets all three right:

| Surface | Behind it | Fail direction | Correct? |
|---|---|---|---|
| `adminLogin`, 10/15 min | `PORTAL_ADMIN_KEY` — one shared secret | `failClosed: true`, counted **before** the comparison | **Yes.** The limiter is the control. |
| `/api/auth/verify`, 30/15 min | HMAC-SHA256-signed magic token, single-use `jti` | fail open | **Yes.** Forging needs the HMAC key; the limiter is a budget. |
| `notify:*`, 12/hr | operator inbox / Resend quota | fail open | **Yes.** Budget control. `payment` and `signature` exempt because neither is spammable. |

One asymmetry the rule surfaces that the table doesn't: **a fail-closed limiter on a shared bucket is a self-inflicted outage vector**, and it doesn't need the store to fail. See below.

## How this applies to Kenneth's stack

### auctus-portal — the fix is committed and correct; three things remain

The P1 fix is in `master` (commit `8ac53a0`, working tree clean as of 2026-08-23). `lib/store-pg.ts:170` now scopes the prune to `bucket = $1` and runs a separate global sweep on a fixed `interval '1 day'`; `lib/deliver.ts` replaced `windowMs` with `SWEEP_HORIZON_MS` in the in-process sweep. Both carry long comments stating the invariant. That is the right fix and the right documentation of it. Also worth closing out: the `Math.max(0, parts.length - HOPS)` clamp from lesson `les-00007` is **gone** — `clientIpFrom` now fails closed to `"untrusted-chain"` when the chain is shorter than the claimed hops. That lesson is remediated in code.

Three residuals, in priority order:

**(a) The shared-bucket admin lockout is a live operator-DoS on the self-hosted path.** Off Vercel with `PORTAL_TRUSTED_PROXY_HOPS` unset, `clientIpFrom` returns the literal constant `"local"` for every caller. So `admin-login:local` is **one bucket for the entire internet**, at 10 per 15 minutes, fail-closed. A stranger sending 40 wrong guesses an hour permanently locks Kenneth out of `/admin` — the console that is the only way to service a client. The code comment acknowledges the cost as "slow sign-in for everyone"; for the fail-closed admin control it is not slow sign-in, it is indefinite lockout at trivial attacker cost. ASVS 5.0.0 §6.1.1 (**L1**) requires the documented controls to "prevent malicious account lockout" [6]. Two fixes, both cheap, and they compose:
  - **Boot assertion:** if `PORTAL_ADMIN_KEY` is set and neither `VERCEL` nor `PORTAL_TRUSTED_PROXY_HOPS >= 1` is true, refuse to boot. This is the pattern Kenneth already invented in Alt. Ego's `server/server.js` for the Supabase check — turn a deploy-config constraint into code.
  - **Progressive delay instead of hard deny** on the admin path specifically, which is one of OWASP's named anti-automation options and preserves the guess-rate property without the lockout. Caveat with a real cost: on Vercel, holding a function open to delay burns billed compute against a 10 s budget, so prefer deny-with-`Retry-After` there and reserve the delay for the self-hosted path.

**(b) `SWEEP_HORIZON_MS` is equal to `max(W)`, not greater, and nothing enforces it.** `SWEEP_HORIZON_MS = 60 * 60_000` = 3,600,000 ms. The longest window in the app is `notify` at `60 * 60_000` — identical. It is safe today, and for a non-obvious reason worth writing down: the sweep test is `now - t >= SWEEP_HORIZON_MS`, and a timestamp at exactly `H` is already outside its own window (`now - t < windowMs` is false at equality), so it was never going to be counted. But the comment claims "Longer than the longest window any caller uses," which is not what the code does, and the day someone adds a 2-hour budget the identical bug returns silently via config drift. **The durable fix is not a bigger constant — it is a single exported `WINDOWS` table plus `console.assert`/throw at module load that `SWEEP_HORIZON_MS >= Math.max(...WINDOWS)`.** That converts a comment into an invariant, and it is maybe fifteen lines.

**(c) No `Retry-After`, no denial logging.** Grepped 2026-08-23: **zero** occurrences of `Retry-After` anywhere in `app/`, `lib/`, or `components/`, across seven 429-returning routes. And the only limiter log statement fires on *store failure* (`lib/deliver.ts:134`); a denial logs nothing. So a brute-force burst against `/admin` is currently invisible in the logs — ASVS 5.0.0 §16.3.3 asks for exactly the opposite [8]. Fixes: emit `Retry-After` on every 429 (RFC 9110 §10.2.3, and RFC 6585 §4 says the response "SHOULD include details explaining the condition" [4]); log a structured line on denial with bucket kind and key, never the guessed secret. One caveat with teeth — for the Stripe webhook, do **not** publish remaining quota; the IETF draft is explicit that a server "MAY arbitrarily alter the available quota," and on an unauthenticated surface exact remaining counts let an attacker pace perfectly under the limit.

**(d) The concurrency overshoot from §6**, once (a)–(c) land. The counter-row upsert kills it and simplifies retention at the same time.

The timing is favorable: per project memory the portal is **not deployed**, and Ultron has not audited payments/signing end-to-end. This is the cheapest hour these fixes will ever cost.

### Alt. Ego

Alt. Ego moved **off Supabase to self-hosted Neon on 2026-08-17**, with no RLS — the connection string is the boundary. That removes the PostgREST bypass path the prior brief worried about, and it puts every limiter squarely in app code where this brief's rules apply directly. Before the summer/fall 2026 beta, two things carry over:

- **Any table that stores limiter or quota state is a multi-tenant table.** Every write path against it needs the tenant predicate, and every sweep needs a constant. Same rule, no Supabase involved.
- **`_llm-guard.js` is the surface to re-read with §4 in mind.** It uses a periodic sweep over layered fixed windows. Fixed-window state is scalar, so it cannot have the reset-switch bug — but confirm the sweep horizon is a module constant and not derived from whichever layer's window is in scope at the call site. That's a five-minute read.
- The fail-direction test in §8 applies cleanly: `_llm-guard.js` already fails closed with an explicit comment, and that is right, because what stands behind it is paid inference, not a secret.

### The recurring in-process class (propsignal / leadsignal / wall-street-os)

All three remain open P2s, all documented as single-instance-safe. This brief doesn't change the diagnosis, but it does change the **cheapest remediation**. Rather than adding Redis to three repos, run the boot-assertion sweep the prior brief recommended and fold in this brief's second invariant:

> For every module-level `Map`/dict used as security state, assert at production boot that (1) a shared store is configured *or* the deployment is provably single-instance, and (2) any sweep horizon is a constant `≥ max(window)`.

wall-street-os specifically is a **sliding-window log with no key eviction** — the one shape that can carry both bugs, and the one where the counter-row/GCRA collapse in §4 is the actual fix rather than a mitigation.

### JARVIS

Not a live vulnerability, but the same shape is worth watching in two places: the **agent result cache** (prompt-hash → brief with an opt-in TTL) and the **agent-bus staleness guard** (expires entries >12h). Both are shared stores with time-based eviction across multiple writers of differing trust. The question to ask each: *is the eviction horizon a constant, or can any single caller's parameters shorten it for everyone else's entries?* If the answer is "constant," they're fine — but nobody has checked, and the 12h guard was itself built in response to a backlog-replay incident, so the code has been touched under pressure.

## How this connects to the wiki

- **Strengthens:** [[distributed-rate-limiting-instance-multiplication]] — that brief established `L × N` and the atomicity ladder under the assumption each limiter owns its state. This adds the second dimension (many controls, one store) and the second time constant (`H` vs `W`), and supplies the sharper fail-direction test (entropy behind the limiter) that replaces its "auth endpoints" heuristic. Read as one unit; this is the third panel.
- **Strengthens:** [[app-level-multi-tenancy-fail-closed-tenant-resolution]] — the strongest connection in this brief, and the non-obvious one. Limiter state *is* a multi-tenant table; `bucket` is the tenant column; the missing `where bucket = $1` on the DELETE is a missing tenant predicate on a write path. Kenneth's existing multi-tenancy instincts already solve this bug — they just weren't applied to control state because control state doesn't look like user data. Worth adding an explicit line to that page: **security-control state is tenanted data and gets tenanted queries.**
- **Strengthens:** [[trusted-hop-client-ip-derivation]] — the key side of the same compartmentalization problem. That brief covers making the bucket key unforgeable; this one covers keeping buckets isolated from each other once keyed. Together they close both halves. Also records that `les-00007`'s clamp finding is now remediated in `clientIpFrom`.
- **Strengthens:** [[transaction-isolation-levels-postgres-write-skew]] — §6 is a textbook read-then-write anomaly under Read Committed, now with a live instance in Kenneth's own code and the `ON CONFLICT DO UPDATE` resolution.
- **Strengthens:** [[atomic-writes-lost-update-toctou-file-state]] — same lost-update shape, third substrate (after files and in-memory maps): a Postgres table.
- **Strengthens:** [[fail-closed-gates-over-llm-written-data]] and [[entitlement-vs-authorization-two-tier-gates]] — §8's entropy test is a mechanical decision procedure for fail direction, usable by both.
- **Refines (does not contradict):** the prior brief's fail-direction table. "Auth endpoints → fail closed" is right but under-specified; the portal's `/api/auth/verify` is an auth endpoint that correctly fails **open** because a 256-bit HMAC stands behind it. Substitute the entropy test.
- **New page worth writing:** [[rate-limiter-state-isolation]] — the invariants in one place: `H ≥ max(W)` and `H` is never request-derived; every sweep carries the tenant predicate; log-shaped state has an eviction problem and scalar-shaped state does not; place the limiter where the key is unforgeable *and* partitioned. This is the rubric Ultron should cite on every future limiter audit.
- **New page worth writing, now third time proposed:** [[boot-time-security-assertions]] — this brief supplies three fresh instances (`H ≥ max(W)`; admin-key-set implies trustworthy-IP-config; shared-store-configured). The pattern keeps earning its page and hasn't got one.
- **Still unwritten from 2026-06-09:** [[denial-of-wallet]].

## Where we're uncertain

- **The §6 concurrency overshoot is derived, not reproduced.** It follows from [16] [17] [18] plus the exact SQL, and I tried to refute it by looking for a serializing lock — there is no unique index on `bucket`, and the prune's row locks don't cover the counted rows. But documented semantics and observed behavior are different evidence classes. Reproduce with a parallel driver before treating the number as real.
- **`PORTAL_DB_MAX_CLIENTS = 3` bounds concurrency per instance, not globally.** Whether the portal actually deploys to Vercel functions (N instances) or a single Node box sets whether §6 is urgent or latent. Same open question as leadsignal in the prior brief, still unanswered.
- **Whether Stripe honors `Retry-After` on a 429** — unverified. Stripe's documented behavior is its own exponential backoff schedule. Do not design the webhook's retry story around a header the sender may ignore.
- **The `INCREX` command** (Redis 8.8.0) is read from the Redis strings command table [14], not from a hands-on test. If Kenneth adopts it, pin the server version — it is far too new to assume in any managed Redis.
- **GCRA's canonical definition** lives in ITU-T I.371 / ATM Forum TM 4.0, which I did not read. The single-TAT state claim is grounded in the `throttled` reference implementation's source [10] [11], which is primary for *that implementation* but a secondary reading of the algorithm. Corroborated in shape by redis-cell's independent implementation [19]; treat "one int64" as confirmed for practical purposes, and the algorithm's formal definition as untriangulated against its own spec.
- **ASVS 5.0.0 is quoted from the `v5.0.0` tag on GitHub** [6] [7] [8], fetched 2026-08-23. The PDF release is authoritative; the markdown at that tag should match it, and I did not diff the two.
- **`SWEEP_HORIZON_MS` equality safety** rests on my reading of the `>=` in the sweep predicate and the `<` in the window filter. Cheap to confirm with a unit test; do that rather than trusting the argument.
- **The "short-window routes correlate with unauthenticated routes" claim is an inference**, drawn from three instances in one codebase. Directionally strong, not statistically established.

## If Kenneth wants to push further

1. **Fix (a) and (b) on auctus-portal before it deploys — under an hour, and (a) is a live L1 ASVS violation on the self-hosted path.** Add the boot assertion for `PORTAL_ADMIN_KEY` + trustworthy-IP-config, and replace the `SWEEP_HORIZON_MS` comment with a module-load assertion over a shared `WINDOWS` table. Then have Ultron re-audit — its own 2026-08-22 lesson was that "this is the THIRD consecutive pass where the remediation contained a defect at least as serious as the finding it replaced," and this brief proposes remediations.
2. **Settle §6 empirically, then collapse the log to a counter row.** Ultron already built the fixture that proved the prune fix; extend it to fire C concurrent statements against `admin-login:test` and count admissions. If it overshoots, the `INSERT ... ON CONFLICT (bucket) DO UPDATE ... RETURNING` rewrite fixes the atomicity, removes the hot-path DELETE, drops the table from O(requests) to O(buckets), and makes the whole retention question disappear. That single change retires three of the four residuals at once.

## Sources

Accessed 2026-08-23. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **CWE-653: Improper Isolation or Compartmentalization (4.20).** https://cwe.mitre.org/data/definitions/653.html — *"does not properly compartmentalize or isolate functionality, processes, or resources that require different privilege levels"*; *"an attack might extend the scope of the damage to higher-privileged users."* The correct classification for the shared-table prune. Tier: primary.
2. **CWE-799: Improper Control of Interaction Frequency (4.20).** https://cwe.mitre.org/data/definitions/799.html — *"does not properly limit the number or frequency of interactions that it has with an actor"*; children CWE-307 (excessive authentication attempts) and CWE-837. Tier: primary.
3. **CWE-770: Allocation of Resources Without Limits or Throttling (4.20).** https://cwe.mitre.org/data/definitions/770.html — *"Set per-user limits for resources"*; *"consider tracking the rate of requests received from users and blocking requests that exceed a defined rate threshold."* Tier: primary.
4. **RFC 6585 §4 — 429 Too Many Requests.** https://datatracker.ietf.org/doc/html/rfc6585 — *"this specification does not define how the origin server identifies the user, nor how it counts requests... on a per-resource basis, across the entire server, or even among a set of servers"*; responses "SHOULD include details explaining the condition, and MAY include a Retry-After header"; 429 responses "MUST NOT be stored by a cache." The non-specification that leaves bucket design entirely to the implementer. Tier: primary.
5. **IETF Datatracker — draft-ietf-httpapi-ratelimit-headers.** https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/ — revision **-11**, dated **2026-05-23**, state "I-D Exists," no telechat, no responsible AD. Re-verified 2026-08-23: unchanged since the 2026-08-12 brief. Still not an RFC. Tier: primary.
6. **OWASP ASVS 5.0.0 — V6 Authentication.** https://raw.githubusercontent.com/OWASP/ASVS/v5.0.0/5.0/en/0x15-V6-Authentication.md — §6.1.1 (L1) rate limiting / anti-automation documentation, *"must make clear how these controls are configured and prevent malicious account lockout"*; §6.3.1 (L1); §6.6.3, §6.6.4. Tier: primary.
7. **OWASP ASVS 5.0.0 — V2 Validation and Business Logic, §2.4 Anti-automation.** https://raw.githubusercontent.com/OWASP/ASVS/v5.0.0/5.0/en/0x11-V2-Validation-and-Business-Logic.md — §2.4.1 (L2), *"quota exhaustion, rate-limit breaches, denial-of-service, or overuse of costly resources."* Tier: primary.
8. **OWASP ASVS 5.0.0 — V16 Security Logging and Error Handling.** https://raw.githubusercontent.com/OWASP/ASVS/v5.0.0/5.0/en/0x25-V16-Security-Logging-and-Error-Handling.md — §16.3.3 (L2), log *"attempts to bypass the security controls, such as input validation, business logic, and anti-automation"*; chapter preamble: *"Applications must also fail securely."* Tier: primary.
9. **OWASP API Security Top 10 (2023) — API4:2023 Unrestricted Resource Consumption.** https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/ — *"Implement a limit on how often a client can interact with the API within a defined timeframe"*; *"Limit/throttle how many times or how often a single API client/user can execute a single operation"*; *"Configure spending limits for all service providers/API integrations."* Tier: primary.
10. **throttled/throttled — `rate.go` (GCRA implementation), `master`.** https://raw.githubusercontent.com/throttled/throttled/master/rate.go — `GCRARateLimiterCtx`; `tat` = *"the theoretical arrival time that would be expected"*; per-key state is one `int64`; `ttl = newTat.Sub(now)`; CAS loop with `SetMaxCASAttemptsLimit`. The cleanest primary evidence that retention can be derived from a key's own state. Tier: primary (source, unpinned branch).
11. **throttled/throttled — `store.go` (GCRAStoreCtx interface), `master`.** https://raw.githubusercontent.com/throttled/throttled/master/store.go — `GetWithTime` returns a single `int64`; `SetIfNotExistsWithTTL` / `CompareAndSwapWithTTL` carry a per-key `ttl`; *"GCRA assumes that all instances sharing the same Store also share the same clock."* Tier: primary (source, unpinned branch).
12. **Redis — EXPIRE command reference.** https://redis.io/docs/latest/commands/expire/ — *"Set a timeout on key. After the timeout has expired, the key will automatically be deleted"*; *"incrementing the value of a key with INCR... will leave the timeout untouched"*; passive + active expiry (*"periodically, Redis tests a few keys at random amongst the set of keys with an expiration"*); `MULTI { RPUSH; EXPIRE } EXEC` pattern. Establishes that TTL is per-key and not cross-key influenceable. Tier: primary (vendor docs).
13. **Redis — Strings / "Strings as counters".** https://redis.io/docs/latest/develop/data-types/strings/ — *"it will never happen that client 1 reads '10', client 2 reads '10' at the same time, both increment to 11, and set the new value to 11. The final value will always be 12."* The atomicity guarantee Postgres's snapshot read does not give you. Tier: primary (vendor docs).
14. **Redis — string command table (`INCREX`, since 8.8.0).** https://redis.io/docs/latest/develop/data-types/strings/ — *"Increments the numeric value of a key by a number and sets its expiration time."* Collapses `MULTI { INCR; EXPIRE }` to one command; version-gate it. Tier: primary (vendor docs), command table only — not hands-on verified.
15. **PostgreSQL — Routine Vacuuming (25.1).** https://www.postgresql.org/docs/current/routine-vacuuming.html — *"an UPDATE or DELETE of a row does not immediately remove the old version of the row... The space it occupies must then be reclaimed for reuse by new rows, to avoid unbounded growth of disk space requirements."* Why request-path DELETE retention is expensive. Tier: primary.
16. **PostgreSQL — INSERT (ON CONFLICT DO UPDATE).** https://www.postgresql.org/docs/current/sql-insert.html — *"ON CONFLICT DO UPDATE guarantees an atomic INSERT or UPDATE outcome; provided there is no independent error, one of those two outcomes is guaranteed, even under high concurrency"*; *"when an ON CONFLICT DO UPDATE action is taken, all rows are locked"*; a `conflict_target` must be provided. The Postgres route to an atomic limiter without Redis. Tier: primary.
17. **PostgreSQL — WITH Queries (data-modifying statements in WITH).** https://www.postgresql.org/docs/current/queries-with.html — *"The sub-statements in WITH are executed concurrently with each other and with the main query... All the statements are executed with the same snapshot... so they cannot 'see' one another's effects on the target tables"*; *"RETURNING data is the only way to communicate changes between different WITH sub-statements."* Tier: primary.
18. **PostgreSQL — Transaction Isolation (Read Committed).** https://www.postgresql.org/docs/current/transaction-iso.html — *"a SELECT query... sees only data committed before the query began; it never sees either uncommitted data or changes committed by concurrent transactions during the query's execution"*; *"Read Committed is the default isolation level in PostgreSQL."* The proof obligation behind §6. Tier: primary.
19. **brandur/redis-cell — README (GCRA as a Redis module).** https://github.com/brandur/redis-cell — GCRA described as providing *"a rolling time window"* that *"doesn't depend on a background drip process"*; `CL.THROTTLE <key> <max_burst> <count per period> <period> [<quantity>]` returning limited / limit / remaining / retry-after / reset. Independent corroboration of GCRA's minimal-state, no-background-sweep property. Tier: primary (source repo README).
20. **Kenneth's source, read directly 2026-08-23** — `auctus-portal` at commit `8ac53a0`, working tree clean: `lib/store-pg.ts:144-205` (scoped prune + fixed 1-day sweep + the non-atomic count/insert CTE), `lib/deliver.ts:100-290` (`rateLimit` + `failClosed`, `SWEEP_HORIZON_MS = 60 * 60_000`, `localRateLimit`, `TRUSTED_PROXY_HOPS`, `clientIpFrom` returning the constant `"local"` at hops<1), `lib/db.ts:42-63` (`Pool`, `max: PORTAL_DB_MAX_CLIENTS || 3`) and `:75-90` (`pg_advisory_xact_lock`), `app/admin/actions.ts:93-100` (`failClosed: true`, counted before comparison), `app/api/webhooks/stripe/route.ts:100-122` (limiter below `verifyWebhook`), `lib/notify.ts:105` (12/hr per client per kind), `lib/auth.ts` (HMAC-SHA256 magic token, `randomBytes(18)` jti), `db/schema.sql:40-46` (`portal_rate_events`, index on `(bucket, at desc)`) and `:126-137` (RLS + revokes). Greps: zero `Retry-After` in `app/`+`lib/`+`components/`; the only limiter log is on store failure. Tier: primary (source).
21. **JARVIS security ledger** — `areas/learning/security-ledger.md`, entries 2026-08-17 (P2-1 leftmost XFF, P2-2 admin lockout, P2-3 x-vercel-forwarded-for), 2026-08-22 (P3-3 webhook limiter added; the re-audit P1 prune + P2 webhook DoS + P2 notification starvation), plus the three open in-process entries 2026-06-24 / 2026-07-29 / 2026-08-06. Tier: primary (internal record).

### Triangulation notes

- **`H` must be fixed and per-store, `W` is per-bucket and caller-supplied**: this is a design invariant rather than a quotable claim, so it is triangulated by *three independent systems that each enforce it structurally* — Redis attaches retention to the key it belongs to and offers no API to do otherwise [12]; GCRA computes `ttl` from the key's own TAT [10]; Postgres provides no TTL at all and therefore enforces nothing, which is why it is the only one of the three where the bug appeared [15]. The convergence is the argument: the two systems that make it inexpressible are the two where nobody hits it.
- **The tenancy framing**: CWE-653's extended description [1] and the portal's actual exploit path (anonymous webhook bucket → admin lockout bucket) match clause for clause, including the "extends damage to higher-privileged users" language. CWE-799 [2] and CWE-770 [3] describe the *effect* correctly but neither would direct an auditor to look at the eviction path. I tried to refute the CWE-653 choice by checking whether a resource-consumption CWE covered the cross-bucket reach; none does.
- **The Postgres limiter is non-atomic**: [17] (same snapshot within the statement) and [18] (no visibility of concurrent commits across statements) are independent sections of the same manual and converge; [16] supplies the resolution and confirms by contrast that the current design acquires no row lock. This is the strongest *documentary* claim in the brief and the weakest *empirical* one — no reproduction, hence the VERIFY line.
- **Fail direction by entropy-behind-the-limiter**: derived, not cited. Tested against three surfaces in Kenneth's own code, all of which independently arrived at the direction the rule predicts [20]. Three-for-three on one codebase is suggestive, not proof; ASVS §6.1.1 and §6.3.1 [6] are consistent with it but do not state it.
- **The degradation numbers**: re-derived from the windows in source (10 per 60 s = 600/hr vs 40/hr designed = 15×; 12 per 60 s = 720/hr vs 12/hr = 60×) rather than inherited from the ledger's "~590/hr" and "12/min," per lesson `les-00004`. The ledger and the re-derivation agree within prune-timing slack. The general form — degradation = `W_control / W_shortest_reachable` — is mine and follows arithmetically.
- **ASVS quotations** come from a single artifact (the `v5.0.0` git tag) rather than from the PDF release; the requirement IDs and levels should be treated as confirmed, the exact wording as one-source.

Save to: JARVIS/wiki/raw/agents/vision/2026-08-23-rate-limiter-retention-horizon-shared-state.md — ready to /ingest after save.
