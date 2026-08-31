---
agent: vision
query: Sizing layered rate limits against a hard external quota — when individually-correct per-kind buckets sum above the provider ceiling they were meant to protect, and why exemption from an internal budget is not exemption from the vendor's
date: 2026-08-31
mode: concept
domain: system-design
top_finding: The P2-1 fix landed but did not close the class — auctus-portal's notify budget is now 20/hr per client, while `lib/deliver.ts` sends magic links on the SAME `RESEND_API_KEY` under a completely separate 20/hr-per-address limit that no notification budget counts, so one known client address still drives ~40 emails/hr into a documented 100/day free tier (exhausted in ~2.5 hours); the sustainable whole-deployment rate on that tier is 4.17 emails/hour and not one limit in the app is expressed on that axis.
applies_to: [auctus, alt-ego, jarvis, general]
connects_to: [rate-limiting-per-user-per-ip-ai-cost-abuse, distributed-rate-limiting-instance-multiplication, rate-limiter-retention-horizon-shared-state, trusted-hop-client-ip-derivation, idempotency-keys-safe-retries, hitl-approval-queue-trust-contract, entitlement-vs-authorization-two-tier-gates, atomic-writes-lost-update-toctou-file-state, auctus-systems-and-ops, alt-ego, jarvis]
---

# Sizing Layered Limits Against a Hard External Quota

`VERIFY: (1) The P2-1 fix is IN the working tree (notify.ts:151, a global notify:<client>:all at 20/hr) but the class is NOT closed — lib/deliver.ts:64 sends magic links through the same api.resend.com endpoint with the same RESEND_API_KEY, governed only by app/api/auth/request/route.ts:30 (email:<addr>, 5 per 15 min = 20/hr), which no notification budget counts. Per known client address the two paths sum to ~40 emails/hr = the documented 100/day free tier in ~2.5 hours; at three known addresses, ~50 minutes. (2) Resend documents x-resend-daily-quota, x-resend-monthly-quota, ratelimit-limit/remaining/reset and retry-after on every response, and BOTH portal senders discard the whole Response object and keep only res.status — so the "which plan is the live key on?" question Ultron marked NOT VERIFIED is answerable by one real send: x-resend-daily-quota is documented as "Only sent to free plan users." (3) The portal emits 429 in eight route handlers and reads a 429 in zero — a repo-wide grep for Retry-After / ratelimit- returns no read sites — while Resend returns 429 for three distinct conditions (rate_limit_exceeded, daily_quota_exceeded, monthly_quota_exceeded) that the `if (!res.ok) throw` in notify.ts:233 and deliver.ts:75 collapse into one console.error string.`

## Mode

**concept** — this is the fourth entry in one series and it is the one that changes the unit of analysis. [[rate-limiting-per-user-per-ip-ai-cost-abuse]] (2026-06-09) settled *what to key on*. [[distributed-rate-limiting-instance-multiplication]] (2026-08-12) removed the single-process assumption. [[rate-limiter-retention-horizon-shared-state]] (2026-08-23) removed the assumption that each limiter owns its state. All three still assume the limit's job is to bound **a caller**. This one removes that: when a hard external ceiling exists, the limit's job is to bound **a resource**, and every per-caller limit in the app is then a term in a sum nobody is computing. Shaped for retention because Kenneth has now hit this family five times in seven weeks and the recurrence is a missing model, not five bugs.

## Answer

Per-caller limits do not compose. Each one answers "how much may *this* identity consume," and they are individually correct precisely because they were each sized in isolation. But a provider quota is a **single global scalar**, and the thing that hits it is the **sum over every caller, every kind, and every subsystem that shares the credential**. Nothing in the type system, the tests, or the code review connects those two facts — `rateLimit(key, max, window)` takes a key and a number and has no idea another call site exists.

The correct reframe: with a hard external ceiling `Q` per window `W`, the app's total admissible rate is `Q/W`, and **every internal limit is a partition of that budget, not an independent control.** Auctus Portal's free-tier `Q/W` is 100 emails/day = **4.17 emails/hour for the entire deployment**. The app's per-caller limits are 20/hr (notify) + 20/hr (magic link), *per client*. The gap is not 2× or 5×; it is roughly an order of magnitude per client and it scales linearly with the client list, which is the direction the business is supposed to grow.

**Exemption from an internal budget is not exemption from the provider's**, and that is not a subtlety — it is the whole failure. `payment` and `signature` skip the notify budget so they "can never be dropped." What that buys is *priority against other Auctus Portal traffic*. What it does not buy is a single unit of Resend quota. Once `daily_quota_exceeded` fires, the exempt kinds fail at exactly the same place as everything else, and they fail *because* the non-exempt kinds spent the budget first. **Exemption without reservation is a promise nobody enforces.** The mechanism that actually keeps a promise is a reservation: partition the ceiling, spend the low-priority class out of a strictly smaller partition, and shed it early — because shedding the cheap class before the ceiling is reached is the only thing that leaves headroom for the expensive one.

## How it works

### 1. The composition argument: limits sum, they don't intersect

The intuition that fails is set-like — "I added a stricter limit, so the system is stricter." Rate limits on **different keys** don't intersect; they union. Two limits on the same key intersect (the binding one wins, which is why `notify:<client>:all` at 20/hr correctly dominates 3 × `notify:<client>:<kind>` at 12/hr). Two limits on *different* keys — different clients, different kinds, different subsystems — add.

Formally, for a resource consumed by call sites `i` with per-key limits `L_i` over key spaces of size `K_i`, worst-case consumption over window `W` is `Σ_i (L_i × K_i)`. Ultron's original finding computed one term of that sum (three kinds × 12/hr = 36/hr) and correctly flagged it against 100/day. The fix collapsed that term to 20/hr. But `K` for the notify term is *the number of clients*, not 1, and there is a whole second term — `deliverMagicLink` — that was never in the sum because it lives in a different file, was written for a different reason, and reads as an authentication concern rather than a mail concern.

That is the generalizable shape and it is why this recurs: **the sum is taken over call sites, and call sites are distributed across the codebase by feature, while the resource is centralized at one credential.** No file is the natural home for the total. This is the same structural blindness as [[distributed-rate-limiting-instance-multiplication]] — there the multiplier was `instances`, here it is `clients × subsystems` — and the same one as [[rate-limiter-retention-horizon-shared-state]], where the shared thing was a table rather than a quota. One family: **locally correct, globally wrong.**

### 2. The admission-control view

The useful mental flip is to stop calling this rate limiting and call it **admission control**. A rate limiter answers *"has this caller been greedy?"* An admission controller answers *"do I have capacity for this unit of work, and if not, which unit do I refuse?"* The second question cannot be answered from a per-caller key, because capacity is not a property of the caller.

Google's SRE book makes this exact distinction and names the reason per-customer quotas overcommit safely in the normal case: *"The service owner is relying on the fact that it's unlikely for all of their customers to hit their resource limits simultaneously"* [5]. That reliance is a statistical bet on independent, well-behaved callers. It is void the moment a caller is adversarial, and it is void for Auctus Portal at N=1 client, because a single client already exceeds the whole ceiling by ~10×. **When one caller's individual limit alone exceeds the global ceiling, you don't have overcommit — you have no ceiling.**

The book also argues that request-count is the wrong capacity metric: *"Different queries can have vastly different resource requirements,"* and it recommends modelling *"actual resources"* directly [5]. Applied here: the scarce resource is not HTTP requests to the portal, it is **emails**, and no route-level limit is denominated in emails. `deliv` at 40/10min and `msg` at 30/10min are request budgets that happen to emit mail as a side effect. The budget has to live where the sends converge — which is what `notify.ts:101` already says in a comment, correctly, and then implements one layer too shallow, because `deliver.ts` also converges there and isn't invited.

### 3. What exemption buys, and where it stops

An exemption is a **priority assertion inside one scheduler**. It is meaningful only over the resource that scheduler owns. `EXEMPT: ["payment", "signature"]` owns exactly one resource: the `notify:*` bucket space. Over the Resend quota it owns nothing, because it never issues a claim there.

Two consequences worth memorizing:

- **Priority without a reservation is priority in the wrong queue.** The exempt kinds are first-class in a queue that isn't the bottleneck, and unranked in the queue that is. If the low-priority class can drive the shared resource to zero, the high-priority class's exemption converts into *nothing at all* — and worse, converts silently, because it still "passes" every internal check right up until the HTTP call fails.
- **The exemption's own safety argument is sound and irrelevant.** notify.ts:123-126 argues correctly that neither exempt kind is spammable: `payment` is Stripe-driven, and the OpenSign webhook is signature-verified and idempotency-claimed (`verifyOpenSignWebhook` + `claimEvent`, verified in `app/api/webhooks/opensign/route.ts:79,102`), so a document really can only notify once. That argument establishes that the *exempt* kinds can't drain the quota. It says nothing about whether the *non-exempt* kinds can drain it out from under them, which is the actual attack. **A non-spammability proof for class A is not a delivery guarantee for class A.**

### 4. Reservation and quota partitioning — the designs that actually keep the promise

The SRE book's mechanism is **criticality**, a first-class attribute on every request, with four values: `CRITICAL_PLUS` (*"the most critical requests, those that will result in serious user-visible impact if they fail"*), `CRITICAL`, `SHEDDABLE_PLUS`, and `SHEDDABLE` (*"traffic for which frequent partial unavailability and occasional full unavailability is expected"*). Under overload, *"backends reject lower-criticality requests first"* [5]. The load-bearing word is **first** — before the ceiling, not at it. Shedding at the ceiling is not shedding, it's failing.

Three composable designs, in increasing cost:

**(a) Hard partition / reserved headroom.** Split `Q` into a critical reserve `R` and a shared pool `Q−R`. Low-priority work checks a bucket capped at `Q−R`; high-priority work checks a bucket capped at `Q`. The critical class can therefore never be starved by more than the shared pool's size, and the reserve is guaranteed by construction rather than by intent. This is one extra `rateLimit` call per sender and it needs no new infrastructure — the portal's Postgres limiter already supports arbitrary keys and windows.

**(b) Priority-aware shedding with a soft threshold.** Instead of a fixed split, shed low-priority work as a function of measured remaining quota: refuse `SHEDDABLE` at 60% consumed, `SHEDDABLE_PLUS` at 80%, never `CRITICAL_PLUS`. Strictly better than (a) when traffic is bursty, and it requires the telemetry in §5 to exist first — which is why observability is a precondition for this design, not an add-on.

**(c) Client-side adaptive throttling.** The SRE book's version: clients track accepts vs. attempts over a rolling window and *"start self-regulating and cap the amount of outgoing traffic"* so that *"requests above the cap fail locally without even reaching the network"* [5]. Stripe recommends the same shape from the provider side: *"A more sophisticated approach is to control traffic to Stripe at a global level, and throttle it back if you detect substantial rate limiting"* [4]. Note the word **global** in Stripe's own advice — the provider is telling you the control belongs at the credential, not at the caller.

**On queue discipline, if a queue ever appears.** Two results are worth carrying. RFC 8289 (CoDel) argues that queue *length* is the wrong signal because *"a high-speed arrival link to a buffer serviced at a much lower rate can rapidly build up a queue that might disperse completely... before a round-trip time has elapsed"*; the right signal is **sojourn time**, which distinguishes a good (transient) queue from a *"standing queue"* that *"contributes only unnecessary delay"* [7]. And under overload, FIFO is actively wrong: the SRE book recommends switching to *"last-in, first-out (LIFO)"* or CoDel *"to discard requests unlikely to complete"* [6], because the oldest queued item is the one whose recipient has most likely stopped caring. Facebook's adaptive-LIFO is the canonical production write-up of this pairing (ACM Queue returned **403** to me; I could not read the original and am not citing it as load-bearing — see Uncertainty) [8].

### 5. How you would even know you were near the ceiling

This is the part that makes the whole class detectable, and it is the cheapest fix on the list.

**The provider already tells you, on every single response.** Resend documents, verbatim [2]:

| Header | Meaning |
|---|---|
| `ratelimit-limit` | Max requests in the window |
| `ratelimit-remaining` | Requests left in the current window |
| `ratelimit-reset` | Seconds until reset |
| `retry-after` | Seconds to wait before retrying |
| `x-resend-daily-quota` | **Used** daily quota — *"Only sent to free plan users"* |
| `x-resend-monthly-quota` | **Used** monthly quota |

Two things follow immediately. First, the daily-quota signal — the exact number Ultron's finding needed and could not get — arrives free with every send Kenneth already makes. Second, **the presence of `x-resend-daily-quota` is itself the plan indicator**, since Resend documents it as free-plan-only. The "which plan is the live key on?" question is one live send away from answered, deterministically, without touching the dashboard.

**The 429 is overloaded, and status code alone is not enough to act on.** RFC 6585 §4 defines 429 as *"the user has sent too many requests in a given amount of time"* and adds that *"this specification does not define how the origin server identifies the user, nor how it counts requests"* [1] — so 429 is a family, not a fact. Resend puts three different conditions in it: `rate_limit_exceeded` (10 req/sec per team — *transient*, retry in a second), `daily_quota_exceeded` and `monthly_quota_exceeded` (*not* transient — retrying is pure waste, and the fix is a plan upgrade or the passage of a day) [2][3]. Stripe solves the same disambiguation problem with an explicit `Stripe-Rate-Limited-Reason` header (`global-rate` / `endpoint-rate` / `global-concurrency` / `endpoint-concurrency` / `resource-specific`) and states the converse plainly: *"If a request returns a 429 status code without these headers, it wasn't the result of a rate limit"* — it may be a `lock_timeout` [4]. **Both providers are telling you that the status code is a category and the reason is in the metadata.** Code that branches on `res.ok` alone has discarded the only information that determines whether retrying is correct.

**Retry semantics.** RFC 9110 §10.2.3 defines `Retry-After` for 503, 429, and 3xx, as either an HTTP-date or non-negative delay-seconds [9]. The IETF RateLimit draft adds the precedence rule directly: *"If a response contains both Retry-After and RateLimit fields, the Retry-After field MUST take precedence and the effective window MAY be ignored"* [10]. And the SRE book's retry discipline is non-optional if you build a retry at all: *"Always use randomized exponential backoff,"* keep a retry budget (*"only allow 60 retries per minute in a process"*), *"limit retries per request,"* and above all avoid *"amplifying retries by issuing retries at multiple levels"* [6].

**Version drift to watch.** Resend's docs state conformance with **draft-ietf-httpapi-ratelimit-headers-06**, which defines three separate fields — `RateLimit-Limit`, `RateLimit-Remaining`, `RateLimit-Reset` (verified directly against the draft-06 text, §3.1/3.3/3.4) [11]. The current draft is **-11 (23 May 2026)**, which replaced those with a *single* structured `RateLimit` field carrying `r=` (remaining) and `t=` (reset), plus a `RateLimit-Policy` field carrying `q=`/`w=`/`pk=` [10]. A parser written against the current spec will silently find nothing in a Resend response. Write the reader against the headers you actually observe, not against the spec's latest shape.

**The swallow is what makes all of this unreachable.** `notify.ts:172-178` does `Promise.allSettled` and, on rejection, `console.error(String(r.reason).slice(0,300))`. The `Response` object — every header above — was already discarded upstream at `notify.ts:233`, which reduces it to `Resend ${res.status}: ${text}`. So the daily-quota counter, the `retry-after`, and the error `name` that distinguishes transient from terminal are all destroyed *before* the error handling that swallows what's left. The design intent at notify.ts:16-19 (*"NEVER FAIL THE CLIENT'S REQUEST"*) is correct and should not change. **Not failing the caller and not recording the failure are two different decisions, and the code currently makes one choice for both.**

### 6. What a notification system should do when it can't deliver

Three postures, and the choice is a business decision, not a technical one:

- **Fire-and-forget** (current). Correct for genuinely advisory signals. Its cost is that the channel's health is unobservable, so an outage is discovered by its absence — and absence of email is indistinguishable from absence of client activity, which for a portal with a handful of clients is a very plausible day.
- **Durable outbox.** Persist the intent, deliver asynchronously with backoff, retry on transient 429 honoring `retry-after`, park on terminal `daily_quota_exceeded` until the window rolls. The portal already has every primitive: a store, and claim/complete/release lease semantics proven in the OpenSign path (`claimEvent`/`completeEvent`/`releaseEvent`). Real cost: a new table, a runner, and a poison-message policy.
- **Redundant channel.** Fire a second, independent transport that does not share the failing resource. The portal *already has this* — `PORTAL_NOTIFY_WEBHOOK`, fired in parallel via `allSettled` (notify.ts:159-160). It costs zero Resend quota and it is the only path that survives `daily_quota_exceeded`.

**Is an unsent ESIGN/payment alert a compliance problem?** No — it is operational, and the reason is worth stating precisely because it also tells you what would make it legal. ESIGN, 15 U.S.C. §7001(d), requires retention of *"an electronic record of the information in the contract"* that *"accurately reflects the information"* and remains *"capable of being accurately reproduced for later reference."* It contains **no notification provision** [12]. The compliance artifact is the record in the store plus the provider's audit trail, neither of which touches Resend. What preserves that separation is an ordering invariant the portal already honors: in all three exempt paths the store write completes *before* `notifyOperator` is called (`completeEvent` at opensign:113, `mutate` before notify in the sign and Stripe routes). **Record first, notify second — that ordering is exactly what downgrades a mail failure from a compliance problem to an operational one.** Invert it — notify inside the transaction, or treat the email as the record — and the same outage becomes a retention gap.

### 7. The precondition: a limit whose key is spoofable has no ceiling to size

Everything above assumes the buckets count what they claim to. [[trusted-hop-client-ip-derivation]] settled the rule: *a forwarding header is evidence about the caller only if something you control wrote it.* Sizing arguments are downstream of key integrity, because an unbounded key space means `K_i` in the summation is unbounded and the total is `∞` regardless of any `L_i`.

Honest scoping for this specific finding: the binding limiter on the magic-link amplifier is `email:<addr>` (the validated request-body address, `auth/request:30`), which is **not** IP-derived and therefore not affected by that class. The `ip:<clientIp>` arm is a secondary control. So key integrity is a real precondition in general and *not* the load-bearing weakness here — worth saying plainly rather than forcing the connection.

But there's a genuine irony worth keeping: off Vercel with `PORTAL_TRUSTED_PROXY_HOPS=0`, `clientIpFrom` returns the constant `"local"` (deliver.ts:249), so `ip:local` at 20/15min becomes **a single global mail limiter for the whole deployment**. The portal already has the shape of the correct control. It exists by accident, on the wrong axis, for the wrong reason, and it disappears the moment the deployment is configured properly.

## How this applies to Kenneth's stack

### auctus-portal — the originating surface, and the class is still open

**What landed.** Reading the working tree today: the global bucket `notify:<client>:all` at 20/hr is in at notify.ts:151. The route-level `signoff:<client>:<deliverable>` at 6/hr is in at `app/api/deliverables/[id]/route.ts:99`. The no-op guard's trailing `action === "accept"` conjunct is gone, and the comment at line 88-92 is admirably honest that the corrected predicate still cannot see the alternating flip — *"in an alternation, `acceptance` is never equal to `nextState`; that is what alternating means"* — which is why the rate bound was added instead. That is the right call: **when a predicate can't recognize the pattern, bound the rate; don't keep refining the predicate.** Note the second finding is the amplifier for the first, and the fix correctly put the bound on the *write*, not on the mail.

**What did not close.** The remaining picture, per **known client email address**, all drawing on one `RESEND_API_KEY`:

| Path | Limit | Per hour | Counted by notify budget? |
|---|---|---|---|
| `notify:<client>:all` (message, deliverable ×2) | 20/hr | 20 | yes |
| `notify` exempt (payment, signature) | none | externally bounded | no |
| `deliverMagicLink` via `email:<addr>` (auth/request:30) | 5 / 15 min | 20 | **no — different file, different subsystem** |
| **Total** | | **~40/hr** | |

Against a documented free tier of **100/day** [3], one address exhausts the day in **~2.5 hours**; three known addresses in **~50 minutes**. The pre-fix number was 36/hr from notify alone. The post-fix number is 40/hr including the sender that was never in the accounting. **The fix moved the term and left the sum unchanged.** That is the finding, and it is exactly the lesson Ultron wrote — *budget the resource, not just the caller* — recurring one file over, because the remediation was applied to the file where the bug was reported rather than to the resource.

The sustainable rate on the free tier is **4.17 emails/hour for the entire deployment**. Nothing in the app is expressed on that axis.

**Do, in this order:**

1. **One global mail budget at the Resend boundary, with a reservation.** Not per client. A helper in `lib/deliver.ts` that both senders call:
   - `SHEDDABLE` (`message`, `deliverable_accepted`, `deliverable_changes`) → check `mail:sheddable:day` at **50/day**, then `mail:all:day` at 100/day.
   - `CRITICAL` (`payment`, `signature`, `magic_link`) → check `mail:all:day` at **100/day** only.

   Magic link is `CRITICAL`: shedding it means no client can sign in, which is a worse outcome than a missed doorbell. That single split gives the exempt kinds a *reserved* 50/day that no amount of button-mashing can reach, which is the guarantee the `EXEMPT` array was written to make and cannot make on its own. Set the numbers from an env var so the paid-plan cutover is a config change, not a code change.

2. **Capture the quota headers.** In both `sendEmail` and `sendViaResend`, read `x-resend-daily-quota`, `ratelimit-remaining`, and `retry-after` off the `Response` *before* the `res.ok` branch, and persist the daily figure. This costs one line per sender and answers the plan question permanently.

3. **Alarm over the webhook, never over email.** When used-daily crosses ~70% of the ceiling, fire `PORTAL_NOTIFY_WEBHOOK` — into the JARVIS agent bus. **The alarm about the mail channel must not travel over the mail channel.** The portal already fires both channels in parallel through `allSettled`, so this is a configuration decision plus a threshold, not a new transport. If `PORTAL_NOTIFY_WEBHOOK` is unset in prod, that is currently the single highest-leverage env var in the deployment.

4. **Parse the error before swallowing it.** Keep `Promise.allSettled` — the design constraint at notify.ts:16 is right. But throw a typed error carrying `{status, name, retryAfter}` from the Resend `name` field, so `daily_quota_exceeded` logs as a distinct, greppable, alertable event rather than as a substring of a 300-char string. Not failing the caller and not recording the failure are separable, and today they aren't separated.

5. **Do not build the outbox yet.** With 3 documents armed and one invoice out, a durable queue is more moving parts than the problem justifies. Build it when telemetry from (2) shows real drops. The ordering invariant in §6 (record first, notify second) is what buys the time to wait.

**On the plan itself:** if the live key is on the free plan, steps 1–4 are the whole answer for now. If Stanton and one more client sign, 100/day stops being a limit worth engineering around and $20/mo for 50,000 [3] is the correct purchase. **Say the boring thing: sometimes the right fix for a quota is to buy quota.** But buy it *after* step 2 exists, or you will have replaced an invisible ceiling with a higher invisible ceiling.

### Alt. Ego

Alt. Ego is now off Supabase on self-hosted magic-link + Google auth, which means it has the *identical* shape: an auth path that emits mail on an external credential, keyed per-address, with no global sender budget. It is the same code pattern with a much larger `K` — at beta scale the client list is thousands, not units, and `40/hr × K` becomes an operationally serious number rather than a demo-scale one. Before beta, Alt. Ego needs the global sender budget *first*, because it never had the auctus-portal luxury of a small enough `K` to notice by accident. Related and still open per [[trusted-hop-client-ip-derivation]]: `server/routes/auth.js:50-52` still takes the leftmost `X-Forwarded-For`, which means the per-IP arm of Alt. Ego's magic-link limiter mints unlimited buckets. There, unlike in auctus-portal, key integrity *is* load-bearing for the sizing argument.

### JARVIS

Straight read-across to the fleet. The 16 Hermes profiles route across NVIDIA/Mistral/Gemini free tiers, and those are hard external quotas by exactly this definition. The per-loop caps in `bin/loops/configs/*.loop.json` are per-caller limits; the provider quota is per **key**, and multiple seats share keys. The same summation applies, and the same blindness: no file owns the total. `bin/modellab` already established that *a listing is not an entitlement and a key check is not a liveness check* — the version of that for this brief is **a key check is not a quota check.** A per-key daily budget in the runner, plus recording whatever rate-limit headers each provider returns, is the cheap instrumentation. It would also have caught the NVIDIA 410-Gone EOL faster, since the response-metadata read is the same code path.

## How this connects to the wiki

- **Strengthens:** `[[rate-limiting-per-user-per-ip-ai-cost-abuse]]` — that brief's third key, "per-resource / per-cost," is exactly this control, and it named the layer most people skip. This is the concrete case of skipping it: the portal implements per-IP and per-identity well and has no per-resource layer at all.
- **Strengthens:** `[[distributed-rate-limiting-instance-multiplication]]` — same family, different multiplier. There the ceiling was `L × instances`; here it is `Σ(L_i × K_i)` over call sites. Both are "locally correct, globally wrong," both are invisible in single-caller tests.
- **Strengthens:** `[[rate-limiter-retention-horizon-shared-state]]` — that brief's rule was that a shared table makes independent controls interdependent. A shared *credential* does the same thing across subsystem boundaries, with no table to inspect and no SQL to review.
- **Strengthens:** `[[idempotency-keys-safe-retries]]` — the retry discipline in §5 is unsafe without it; and the OpenSign `claimEvent`/`completeEvent` pattern is the primitive a durable outbox would reuse.
- **Qualifies (does not contradict):** `[[trusted-hop-client-ip-derivation]]` — key integrity is a precondition for sizing in general, but is *not* the binding weakness in this specific finding, because the mail amplifier keys on the validated body email. Worth recording so the connection isn't over-claimed later.
- **New page worth writing:** `[[provider-quota-budgeting-and-priority-shedding]]` — the reservation pattern (critical reserve + sheddable pool at the credential boundary), the summation model, and the provider-header telemetry table. This is the page Ultron should cite on every future audit of a surface that talks to a metered third party, and it generalizes past email to LLM tokens, SMS, and storage.
- **New page worth writing:** `[[reading-provider-rate-limit-metadata]]` — a short reference table: Resend (`x-resend-daily-quota`, draft-06 field names), Stripe (`Stripe-Rate-Limited-Reason`, and 429-without-headers means lock timeout), the IETF draft-11 shape, and `Retry-After` precedence. Pure lookup value, cheap to maintain, and directly reusable.

## Where we're uncertain

- **The live plan is still unverified.** 100/day is Resend's documented free tier as of 2026-08-31 [3]. I did not probe the live key — I have no basis to send mail from Kenneth's production credential. Treat the plan as **unknown**; step 2 above resolves it deterministically.
- **`x-resend-daily-quota` on non-send endpoints is undocumented.** Resend documents the quota headers under "Email Quotas" without naming which endpoints emit them. Whether a cheap `GET /domains` also returns them is *(inference — unverified)*; the only certain probe is a real send, which costs one email.
- **The ~40/hr figure is a per-address worst case derived from source, not reproduced.** It assumes the limiter is accurate. Per [[distributed-rate-limiting-instance-multiplication]] and the still-open non-atomicity note in the retention brief (`store-pg.ts:170` counts and inserts under one Read Committed snapshot), the *real* number on Vercel is higher, not lower. Every number here is a floor.
- **ACM Queue returned 403.** I could not read Maurer's *Fail at Scale* directly. The adaptive-LIFO material is carried by the SRE book's independent recommendation [6] and RFC 8289 [7]; the ACM article is cited as orientation only and nothing rests on it.
- **The IETF RateLimit draft is a draft.** -11 expires 24 Nov 2026 and the field shape has already changed incompatibly once (three fields at -06 → one structured field at -07+). Any parser written against it is perishable. Read the headers you observe.
- **The exempt-kind non-spammability argument holds today** because signing clears `signable` and the OpenSign webhook is signature-verified and claim-gated. It is an invariant maintained by two files that don't reference each other. If a "re-send for signature" admin action is ever added, that argument silently becomes false. Worth a comment at the `EXEMPT` array naming what it depends on.

## If Kenneth wants to push further

1. **Generalize step 1 into a reusable `spendQuota(resource, class, cost)` helper** and apply it to every metered third party the stack touches — Resend, Stripe, OpenSign, and the Hermes provider keys. The interesting design question is whether cost should be denominated in *requests* or in *provider-specific units* (emails, tokens, dollars); the SRE book's argument against QPS says units, and the LLM lane is where that choice actually bites.
2. **A one-page adversarial worksheet for "what is the ceiling and who spends it,"** run as a standing item in `/predeploy`: enumerate every external credential, its documented quota, every call site that spends it, and `Σ(L_i × K_i)`. It is arithmetic, needs no model (Class C), and it is the deterministic check that would have caught both the original finding and this residual. That is probably the highest-value output of this whole brief.

## Sources

Accessed 2026-08-31. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **RFC 6585 §4, "429 Too Many Requests" (IETF, 2012).** https://www.rfc-editor.org/rfc/rfc6585.html — defines 429; establishes that the spec does not define how the server identifies the user or counts requests, i.e. 429 is a category, not a fact. Tier: primary.
2. **Resend — "Usage Limits" (official API docs).** https://resend.com/docs/api-reference/rate-limit — the three limit types (rate / email quota / contact quota), the full response-header table including `x-resend-daily-quota` ("Only sent to free plan users"), 10 req/sec per team, and stated draft-06 conformance. Read as raw markdown, not summarized HTML. Tier: primary.
3. **Resend — Error codes and Pricing (official).** https://resend.com/docs/api-reference/errors · https://resend.com/pricing — `rate_limit_exceeded` / `daily_quota_exceeded` / `monthly_quota_exceeded` all at HTTP 429; free plan "limited to 100 emails per day", 3,000/month; Pro $20/mo for 50,000. Tier: primary.
4. **Stripe — "Rate limits" (official docs).** https://docs.stripe.com/rate-limits — `Stripe-Rate-Limited-Reason` header values; "if a request returns a 429 status code without these headers, it wasn't the result of a rate limit"; recommends global client-side token-bucket control and randomized exponential backoff. Tier: primary.
5. **Google SRE Book, Ch. 21 "Handling Overload."** https://sre.google/sre-book/handling-overload/ — criticality levels (`CRITICAL_PLUS` … `SHEDDABLE`), reject-lowest-first, adaptive client throttling, the overcommit assumption, and the argument against QPS as a capacity metric. Tier: primary.
6. **Google SRE Book, Ch. 22 "Addressing Cascading Failures."** https://sre.google/sre-book/addressing-cascading-failures/ — load shedding vs. graceful degradation, retry budgets and multi-level retry amplification, queue length guidance, LIFO and CoDel for discarding requests unlikely to complete. Tier: primary.
7. **RFC 8289, "Controlled Delay Active Queue Management" (IETF, 2018).** https://www.rfc-editor.org/rfc/rfc8289.html — sojourn time over queue length, good queue vs. standing queue, TARGET 5 ms / INTERVAL 100 ms, and the no-knobs design goal. Tier: primary.
8. **Maurer, B., "Fail at Scale," ACM Queue 13(8), 2015.** https://queue.acm.org/detail.cfm?id=2839461 — the canonical adaptive-LIFO + CoDel production write-up. **Returned HTTP 403; not read.** Cited for provenance only; nothing in this brief rests on it. Tier: primary (inaccessible).
9. **RFC 9110 §10.2.3, "Retry-After" (IETF, 2022).** https://www.rfc-editor.org/rfc/rfc9110.html#name-retry-after — applies to 503, 429, and 3xx; HTTP-date or non-negative delay-seconds. Tier: primary.
10. **draft-ietf-httpapi-ratelimit-headers-11 (IETF, 23 May 2026).** https://datatracker.ietf.org/doc/html/draft-ietf-httpapi-ratelimit-headers — current shape: single structured `RateLimit` field (`r`, `t`, `pk`) plus `RateLimit-Policy` (`q`, `qu`, `w`, `pk`); Retry-After takes precedence; security considerations (quota is not an SLA; servers may lower values under saturation; don't disclose capacity to untrusted parties). Tier: primary.
11. **draft-ietf-httpapi-ratelimit-headers-06 (IETF).** https://www.ietf.org/archive/id/draft-ietf-httpapi-ratelimit-headers-06.txt — §3.1/3.3/3.4 define the three separate fields Resend implements. Fetched and grepped directly to confirm the incompatible shape change against -11. Tier: primary.
12. **15 U.S.C. §7001(d) — ESIGN, "Retention of contracts and records."** https://www.law.cornell.edu/uscode/text/15/7001 — retention is satisfied by an accurate, accessible, reproducible electronic record; the subsection contains no notification provision. Tier: primary.
13. **auctus-portal source, working tree @ 2026-08-31.** `lib/notify.ts` (98-178, 208-236), `lib/deliver.ts` (29-100, 123-175, 215-265), `app/api/auth/request/route.ts` (15-70), `app/api/deliverables/[id]/route.ts` (55-140), `app/api/webhooks/opensign/route.ts` (65-145), plus a repo-wide enumeration of all 14 `rateLimit(` call sites. Every number about the portal in this brief is re-derived from this read, not inherited from the ledger. Tier: primary.
14. **"Fail at Scale & Controlling Queue Delay," the morning paper (Adrian Colyer, 2015).** https://blog.acolyer.org/2015/11/19/fail-at-scale-controlling-queue-delay/ — used only to orient on adaptive-LIFO after the ACM 403. Tier: trade.

### Triangulation notes

- **"429 alone is insufficient to decide whether to retry."** Triangulated across [1], [2], [3], [4]. RFC 6585 declines to define counting semantics; Resend puts a transient condition and two terminal ones behind the same code, distinguishable only by the JSON `name`; Stripe adds a dedicated reason header and states that a 429 *without* it isn't a rate limit at all. Three independent sources converge on: the code is a category, the actionable fact is in the metadata.
- **"Shed the low-priority class before the ceiling, not at it."** Triangulated across [5] (criticality, reject-lowest-first), [6] (load shedding vs. degradation, retry budgets), [7] (standing queue detection so you shed on the right signal). They converge on mechanism and differ only in layer — application scheduler vs. network queue. No source found arguing for shedding uniformly under a hard ceiling.
- **"Resend free tier = 100/day."** Stated on the pricing page [3] and consistent with the daily-quota header being documented as free-plan-only [2]. Two Resend-owned sources, so **not independent** — this is vendor self-report, not triangulation. It is nonetheless the operative number until step 2 measures the live key.
- **The ~40/hr per-address figure** is single-source by construction: derived from [13], the source itself. It is arithmetic over read code, not a claim about the world, and it is a **floor** — non-atomic limiter increments and instance multiplication both push the real number up.
