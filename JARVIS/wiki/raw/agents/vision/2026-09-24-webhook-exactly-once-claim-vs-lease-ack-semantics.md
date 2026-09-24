---
agent: vision
query: Exactly-once processing for at-least-once webhook delivery — why an insert-based claim is not idempotency, how a claim differs from a lease, and why the ack on a duplicate must depend on whether the original attempt completed
date: 2026-09-24
mode: concept
domain: system-design
top_finding: Delivery can never be exactly-once; only the effect can, and only if the "done" marker is committed in the SAME transaction as the effect. A claim records "someone started", a lease adds "…and gave up by T", and neither records "it happened". So a 2xx is only honest once the effect has committed. auctus-portal still commits them separately (the effect in mutate's transaction, completeEvent after it), so its safety rests on a single-slot lastEventId guard and on a 5-minute lease. That lease equals Vercel's Fluid-compute Hobby max duration (300s), so the margin is close to zero.
applies_to: [auctus, jarvis, alt-ego, general]
connects_to: [2026-06-10-idempotency-keys-safe-retries, 2026-08-24-postgres-data-modifying-ctes-and-atomic-upserts, 2026-08-27-schema-code-drift-startup-assertions, 2026-09-10-signature-attestation-claim-provenance-credentials, 2026-09-14-postgres-connection-management-serverless-pooling, 2026-08-07-atomic-writes-lost-update-toctou-file-state, stateful-authorization-effects, agentic-transaction-processing, auctus-systems-and-ops, jarvis]
---

VERIFY: (1) the auctus-portal Vercel project runs Fluid compute, which makes the webhook's effective max duration 300s, equal to `LEASE_MS`. Check the dashboard: Settings → Functions. (2) A `charge.refunded` processed before its payment is recorded gets a 200 with no effect, so the refund is permanently dropped (`route.ts:378-413`). (3) In `bin/agents/_runner.ps1` the per-agent mutex is checked (~L293) up to 900s before the lock file is written (L374), so a catch-up stampede can start the same agent twice.

# Exactly-once processing over at-least-once webhooks: claims, leases, fences, and honest acks

## Mode
**concept.** Shaped for retention and for your stack. It carries dossier density on auctus-portal because you hit this bug for real (Ultron P1-1, 2026-08-22; P0-1, 2026-08-23). It builds on the 08-24 brief, which already proved from Postgres source that the `on conflict do update … where` takeover can't race. This brief doesn't re-derive that; it covers the layer above: what the takeover promises, what it doesn't, and what the HTTP status should mean.

## Answer
No network protocol delivers a message exactly once. The acknowledgement itself can be lost, so every serious provider (Stripe, SQS, any outbox relay) delivers at least once and tells you to dedupe [1][5][7]. "Exactly-once" can only mean **exactly-once effect**: an at-least-once delivery plus a dedupe record that is committed **atomically with the effect**.

An `insert … on conflict do nothing` claim committed *before* the effect, in its own transaction, is not that. It is a mutual-exclusion flag that says "someone started". Treating "started" as "done" is exactly the P1 you shipped.

A **lease** is a claim with an expiry. It buys liveness (a dead holder can't block forever) and gives up safety (a slow holder can overlap with its successor). So a lease is only correct when paired with a **fencing token** or an effect that is idempotent by construction [4].

The ack follows from that. A 2xx means "the effect is durable, stop retrying"; it does not mean "I received your bytes". A duplicate of a completed event gets 2xx. A duplicate of an in-flight or stranded one must get a non-2xx, or you have told the only retry engine in the system to stop.

## How it works

**1. Three properties, three mechanisms.** People blur these together; keeping them apart is the whole skill.

| Property | Question it answers | Mechanism | Fails how |
|---|---|---|---|
| Mutual exclusion (an efficiency property in Kleppmann's sense [4]) | Do two workers do the same work at once? | Atomic claim: unique index + `ON CONFLICT` [3] | Without it: duplicate work, racing writes |
| Liveness | Can a dead worker block the event forever? | Lease expiry [8], visibility timeout [5] | Permanent flag: the P1-1 stranded event |
| Safety (correctness) | Can the effect apply twice, or get lost? | Dedupe marker committed in the same transaction as the effect, or a fencing token checked by the storage [4], or an idempotent effect | Lease without a fence: a zombie holder overwrites its successor |

Kleppmann's distinction is the key one. A lock used for **efficiency** can fail occasionally and just cost some duplicate work. A lock used for **correctness** has to be backed by storage that "reject[s] any writes on which the token has gone backwards" [4]. A payment record is a correctness case.

**2. Why a claim isn't idempotency.** Idempotency is a property of the *effect*: applying it twice leaves the same state as applying it once [2 via the 06-10 brief]. The claim is a separate write, committed before the effect. That gives four crash points:

- **Before the claim.** Nothing recorded; the retry proceeds. Safe.
- **After the claim, before the effect.** The row says "taken", the effect never happened. With `do nothing`, that row is permanent and every retry is told "duplicate". **This is P1-1.**
- **After the effect commits, before the done-mark.** The effect happened but the row says incomplete. A retry that re-runs the effect double-applies, unless something else stops it.
- **After the done-mark.** Correct.

Only an atomic effect-plus-marker collapses the middle two into "both or neither". That is the transactional-inbox shape and the mirror image of the outbox: "messages are guaranteed to be sent if and only if the database transaction commits" [7].

**3. A lease is a claim with a clock, and the clock creates the zombie.** Gray & Cheriton define a lease as a time-bounded grant: when a holder fails, you wait out the term instead of waiting forever [8]. SQS's visibility timeout is the production version of the same thing. It "ensures that other consumers cannot process the same message while you are working on it". If you don't delete the message before it expires, it "becomes visible again … and can be retrieved by another consumer". AWS still warns there is "no absolute guarantee that a message won't be delivered more than once during the visibility timeout period" [5].

The hazard is Kleppmann's GC-pause scenario. Client 1's lease expires mid-pause, client 2 acquires it, and "Clients 1 and 2 now both believe they hold the lock" [4]. Two rules follow:

- **Size the lease above the holder's maximum possible lifetime, not its typical one.** SQS says to match "the maximum time your application typically needs" and to heartbeat with `ChangeMessageVisibility` for longer work [5]. On serverless, the hard upper bound is the platform's kill time (`maxDuration`), plus a commit that was already in flight, plus clock skew.
- **Never trust the lease alone for correctness.** A fencing token is "a number that increases … every time a client acquires the lock", and the storage rejects stale tokens [4]. If the lease and the effect live in the same Postgres, the fence can be a conditional `update … where claim_seq = $mine` inside the effect's transaction. Zero rows means rollback.

**4. Postgres gives you the pieces.** `ON CONFLICT DO UPDATE` "guarantees an atomic INSERT or UPDATE outcome … even under high concurrency". The DO UPDATE `WHERE` "is evaluated last, after a conflict has been identified". Rows that are locked but not updated are not returned by `RETURNING` [3]. The 08-24 brief traced the lock-then-test ordering in `nodeModifyTable.c`. That is what makes a lease takeover a compare-and-swap.

There is a stronger option: run the claim and the effect in **one transaction holding the row lock**. Then Postgres's own transaction is the lease, and a holder that disconnects rolls back and can't commit late. That's a fence for free. The catch is that a *frozen* holder keeps its locks until the session dies, and `idle_in_transaction_session_timeout` defaults to 0, which disables it [9]. Set it per session if you go this way.

**5. Stripe's actual contract** (Stripe docs, accessed 2026-09-24) [1][6]:

- **Retries.** In live mode, "up to three days with an exponential back off". In a sandbox, only "three times over the course of a few hours". So testing the retry behaviour in a sandbox under-samples live behaviour.
- **What counts as success.** Only 2xx. Stripe treats 3xx as failure too.
- **Duplicates come in two kinds.** Normal ones are handled by "logging the event IDs you've processed". But "In some cases, two separate Event objects are generated and sent. To identify these duplicates, use the ID of the object in `data.object` along with the `event.type`." **An event-id ledger alone does not catch that second kind.**
- **Ordering.** "Stripe doesn't guarantee the delivery of events in the order that they're generated." And: "Don't use `created` to determine event order or whether you've already processed an event". It has one-second resolution and ties. The recommended fix is to fetch the current object from the API.
- **Manual resend.** The Dashboard can resend for 15 days, the CLI for 30. A manual resend "doesn't dismiss Stripe's automatic retry behavior, even if it results in a 2xx". The List Events API only returns events from the last 30 days [6].
- **"Quickly return a 2xx before any complex logic"** [1]. This sounds like it contradicts ack-after-commit, but it doesn't. Stripe's advice assumes you durably enqueue first ("Configure your handler to process incoming events with an asynchronous queue"). A 2xx sent before the event is durable anywhere turns at-least-once into at-most-once. The honest rule: **ack after durable receipt into a system that itself retries.** A committed inbox row counts. A promise in a function about to be frozen does not.
- **Stripe's own reconciliation guide** marks "processing" and "processed" as separate states and tells you to return success only for already-*processed* events [6]. That is the completed-versus-in-flight split, in Stripe's words.

**6. The ack decision table** (the part to memorize):

| Situation | Status | Why |
|---|---|---|
| Signature or timestamp fails | 400 | Retrying can't fix it; stop |
| Event type you don't handle | 200 | Acknowledged; retrying helps nobody |
| Claim won → effect + done-mark commit | 200 | The effect is durable |
| Claim won → handler threw | 500, release the claim (fenced) | The retry is the recovery path |
| Claim lost, event **completed** | 200 | An honest duplicate |
| Claim lost, event **in flight or stranded** | non-2xx (500/503) | 200 here is P1-1: it ends retries on work that never happened |
| Ledger unreachable | 500 + page someone | P0-1: the payment is real and must land |
| **Precondition not met yet** (refund for a payment you haven't recorded) | non-2xx within a bound, or park it | "Not yet" is not "not ours". Out-of-order delivery makes this case normal |

**7. Side effects outside the transaction: the outbox.** Email and webhooks can't join a Postgres transaction. Calling them inside the claimed window stretches the window (the P1-1 trigger). Calling them after the commit makes them at-most-once, because a crash between commit and send loses them. The outbox inserts the message row in the same transaction as the effect, and a relay sends it later. Its stated costs: the relay "might publish a message more than once", so "a message consumer must be idempotent" [7]. Resend supports an `Idempotency-Key` header on `POST /emails`, keeps it 24 hours, returns the original email id for the same key and payload, and returns 409 for a mismatched payload or a concurrent request [10]. So email can be made effectively-once over an outbox, within that 24-hour window.

## How this applies to Kenneth's stack

### auctus-portal: what the 08-22 remediation got right

All of the following was read directly from the working tree at `1d3e749`.

- The takeover lives inside one statement (`lib/events.ts:103-111`).
- The branch that loses the claim asks `isCompleted()` and answers 500 unless the event finished (`route.ts:182`). That is row 6 of the ack table, and `isCompleted` fails closed.
- `notifyPaid` runs after `completeEvent` (`route.ts:217`), so a slow Resend call can no longer hold the lease open.
- `claimEvent` has a try/catch that pages you before returning 500 (`route.ts:161`). That closes P0-1's silent path. The missing table itself is the schema-drift class from `[[2026-08-27-schema-code-drift-startup-assertions]]`.
- The inner guard `doc.payment?.lastEventId === event.id` runs under the store's advisory lock (`route.ts:289`). It is what currently stops a lease takeover from double-applying.

### What is still open

Ranked by what I'd fix first. None of it is exploitable by an outsider; this is about whether payments are recorded correctly.

**1. The lease may be the same length as the platform's kill time.**
- `LEASE_MS` defaults to 300,000 ms (`events.ts:70`). The route exports no `maxDuration`, and there is no `vercel.json`.
- Fluid compute has been the default for new Vercel projects since 2025-04-23. On Hobby its default *and* maximum duration are both **300s** [11][12].
- The ledger's "10s Vercel Hobby budget" is the legacy non-Fluid number. If the portal (created 2026) is on Fluid, which is likely but not confirmed from the dashboard, a hung handler can live about as long as the lease. The only margin is the tens of milliseconds between invocation start and the claim.
- Fluid also runs many invocations in one shared Node process [12]. Vercel's docs say an over-duration invocation is "terminated" but don't say whether its pending promises die with it (unverified).
- **Fix:** add `export const maxDuration = 30` in `app/api/webhooks/stripe/route.ts`. The handler does one `mutate` and no network calls. That gives the lease a 10× margin, and it's a one-line change. Also add a startup assertion that `LEASE_MS > 2 × maxDuration`, in the house style of the fail-closed configuration brief.

**2. The effect and the done-mark are two transactions.**
- `handle()` commits inside `mutate` (`withStoreLock`: begin, advisory lock, persist, commit). `completeEvent` then runs as a separate statement. It **swallows its own errors** (`events.ts:161-165`) and has no ownership predicate (`events.ts:154`).
- A Neon blip after the commit therefore gives: payment recorded, row incomplete, route returns **200**, Stripe stops retrying, and `strandedEvents()` raises a **false** red band.
- The natural reaction to that band is to click **Resend** in Stripe. That replays the paid event through a lease takeover. If a full refund was applied in between, `lastEventId` now holds the refund's id, `succeeded` bypasses the `status === "paid"` guard, and **the replay flips a refunded invoice back to paid**. It's an operator-triggered path, narrow but real (inference from source; not reproduced).
- **Fix:** give `mutate` a variant that runs `update portal_events set completed_at = now() where id = $1 and claim_seq = $2 and completed_at is null` on the **same client `c`**, inside the same transaction. Throw on zero rows.
  - The effect and the marker then commit together or not at all, so crash point 3 from section 2 disappears.
  - `claim_seq` is the fencing token: bump it in the takeover (`set claim_seq = portal_events.claim_seq + 1 … returning claim_seq`).
  - A zombie holder whose lease was taken over matches zero rows, rolls back, and can't commit late.
  - Give `releaseEvent` the same `claim_seq` predicate. Today, a zombie that throws can delete its successor's live claim (`events.ts:181`, which only checks `completed_at is null`).

**3. `lastEventId` is a single slot, not a version.** It catches "same event again". It doesn't catch "an older event after a newer one". Stripe says don't order by `created` [1], so the cure is not a timestamp comparison. Once item 2 lands, the per-document guard is defence in depth. For the payment status itself, either keep a small per-document set of applied event ids, or have the refund and paid handlers retrieve the PaymentIntent from Stripe and write *its current state* (Stripe's own recommendation [1]).

**4. A refund that arrives before its payment is recorded is dropped with a 200.**
- `applyRefund` finds the document by `payment.intentId`, and that field is only set once the paid event has been applied (`route.ts:378-413`). If `charge.refunded` is processed first, nothing matches, `handle` returns null, `completeEvent` runs, and the route returns **200**. The refund is gone for good.
- How this happens: any delivery outage, including P0-1's three-day window, where both events retry in arbitrary order, and you refund during it.
- This is event semantics, the same family as the 08-23 P3 partial-refund finding.
- **Fix:** if no document matches, retrieve the charge's Checkout Session via the Stripe API and resolve `client_reference_id`. If that still fails, return 500 until a bound is reached (for example, event age over 72h), then park it for the operator. "Not found" should never be a silent 200 on a money event.

**5. Duplicates that arrive as a second Event object.** For Stripe's "two separate Event objects" case [1], the portal's key (`event.id`) sees two events. The paid handler writes absolute state, which is naturally idempotent, so the harm is a rewritten `paidAt` and a **second "Paid" email**. `applyRefund` writes `amount_refunded` as an absolute value too; good, keep it that way and never switch to incrementing. The cheap fix: key the notification on `(data.object.id, event.type)`, which is Stripe's own recommended dedupe key.

**6. Notifications are at-most-once today.** That's defensible for "Paid", because the portal is the record of truth. It's weaker for the **UNDERPAID** warning, which is the alert you'd least want to lose.
- Outbox version: insert a `portal_outbox` row inside the fenced transaction from item 2. After commit, try to send it with Resend `Idempotency-Key: portal-notify/<object.id>/<type>` [10], then mark it sent.
- Sweep unsent rows from the admin console load, or from a cron.
- Hobby's cron frequency limits are unverified; check them before relying on cron as the relay.

**7. Recommended target, not urgent.** Collapse items 1–3 into one transaction: `insert … on conflict do nothing`, then `select … for update nowait` on the `portal_events` row, then the effect, then `completed_at`, then the outbox row, then commit. All on one client, with `set idle_in_transaction_session_timeout = '30s'` for that session [9].
- Postgres then provides the exclusion, the lease (a lost connection means rollback), and the fence (a dead holder can't commit). There's no separate `LEASE_MS` to mis-size.
- A holder that is still running keeps the row lock, so the takeover waits instead of overlapping. For money, that's the right trade: safety first, liveness bounded by the timeout.
- Stay on the pooled connection as the 09-14 pooling brief recommends; this is a single transaction, so transaction-mode pooling is fine. (Inference: I haven't tested it against Neon's pooler.)

### JARVIS: the same shape, found in two places

- **`jarvis-voice/jarvis_voice/agent_bus.py` `_drain_bus`.** It processes every new line, then writes the cursor after the loop. A crash mid-batch replays the whole batch: at-least-once delivery. The code itself notes that chain dispatches have **no dedup**, and the 12-hour staleness guard is a time bound, not a dedupe. The fix has the same shape as the portal's: give each bus message an id, and claim it in a processed-ids set before dispatching. Or advance the cursor per message after a durable result is written.
- **`bin/agents/_runner.ps1` per-agent mutex.**
  - The expiry rule is: lock ignored if its PID is gone or it is older than 4h. The 4h equals the task cap, the same zero-margin lease/`maxDuration` coupling as portal item 1. The PID check also carries a Windows PID-reuse caveat (inference).
  - The bigger problem: the per-agent check runs at ~L293, then the fleet-cap/commit-pressure loop waits up to **900s**, and only then is the lock file written (L374).
  - Two triggers of the same agent in a catch-up stampede, the scenario this mutex was built for on 2026-07-31 ($21 for one usable brief), both pass the check and both run. That's the pre-P1 portal "read then claim" race, with a window up to 15 minutes wide.
  - **Fix:** create a single `runtime\locks\<Agent>.lock` atomically with `[IO.File]::Open(path, 'CreateNew')`, before the wait loop. That's the filesystem equivalent of `insert … on conflict`. Keep the PID and age debris rules for takeover. This one is worth an Ultron pass.

### Alt. Ego
This is the template for the day Alt. Ego takes money or accepts any webhook. It's on Neon too, with no RLS (per the 08-24 brief), so a single-transaction fence is the only gate. Build the table from section 6 into the first webhook route, not the second.

## How this connects to the wiki
- **Strengthens:** `[[2026-06-10-idempotency-keys-safe-retries]]`. That brief's "unique constraint plus a lock" is the mutual-exclusion row here. It left out the lease/fence layer and ack semantics, and this adds them. Its "save the result only after execution begins" point from Stripe is the processing-versus-processed split.
- **Strengthens:** `[[2026-08-24-postgres-data-modifying-ctes-and-atomic-upserts]]`. That brief proves the takeover is a compare-and-swap. This one shows a compare-and-swap on the *claim* still isn't a fence on the *effect* unless the token is re-checked inside the effect's transaction.
- **Strengthens:** `[[2026-08-27-schema-code-drift-startup-assertions]]`. P0-1 is that class, and "`LEASE_MS` > 2× `maxDuration`" is a new startup assertion for it to enforce.
- **Strengthens:** `[[2026-09-14-postgres-connection-management-serverless-pooling]]`. The single-transaction design needs the claim and the effect on one client.
- **Strengthens:** `[[2026-08-07-atomic-writes-lost-update-toctou-file-state]]`. The `_runner.ps1` check-wait-lock gap is its TOCTOU class, stretched to a 900s window.
- **Strengthens:** `[[stateful-authorization-effects]]`. AID-Guard's "one reservation yields at most one effect across retry and recovery" is this pattern applied to agent tool calls; `claim_seq` is the reservation.
- **Strengthens:** `[[agentic-transaction-processing]]`, `[[auctus-systems-and-ops]]`, `[[jarvis]]`.
- **Loosely connected:** `[[2026-09-10-signature-attestation-claim-provenance-credentials]]`. Both are about a record asserting more than was proven: there, a certificate field; here, a "duplicate" 200.
- **Contradicts (premise):** the security ledger's 2026-08-22 P1-1 entry sizes the risk against "a 10s Vercel Hobby budget". Under Fluid compute the budget is 300s. The failure class stands; the stated timing is probably stale.
- **New page worth writing:** `[[effectively-once-processing]]`. A concept page covering the three-property table, the four crash points, and the ack decision table. This is what Ultron should cite.
- **New page worth writing:** `[[fencing-tokens]]`. Kleppmann's fence and its Postgres form (`claim_seq` re-checked inside the effect's transaction).
- **New page worth writing:** `[[transactional-outbox]]`. The outbox and inbox pair, relay semantics, and the Resend idempotency window.

## Where we're uncertain
- **Whether auctus-portal runs Fluid compute** is inferred from its 2026 creation date and Vercel's default [12], not seen in the dashboard. If it's on legacy mode, the Hobby default is lower (10s per the ledger, not re-verified), and item 1 becomes a hardening note rather than a finding.
- **What "terminated" means for an over-duration invocation in a shared Fluid process** (does the process die, or just the response?) is not documented on the pages I read (unverified). The fenced design makes it irrelevant, which is why I recommend it.
- **Stripe's per-attempt response timeout and exact retry intervals** aren't published on the webhooks page; only "up to three days, exponential" [1]. Stripe may also disable an endpoint that fails persistently. That isn't on the current page, so don't rely on it either way (unverified).
- **Items 2 and 4 are derived from source, not reproduced.** A two-connection test would settle them. First, commit `mutate`, kill the process before `completeEvent`, apply a refund, resend the paid event, and assert the invoice still reads refunded. Second, deliver `charge.refunded` before `checkout.session.completed` and assert it returns non-2xx.
- **Gray & Cheriton [8]** is cited for the lease definition only. I couldn't extract the PDF text to quote their clock-drift assumptions directly (TLS and extraction failures).
- **Hobby cron limits**, which matter for an outbox relay, are unverified.

## If Kenneth wants to push further
1. **Write the regression test before the fix.** Build a harness that runs N concurrent `claimEvent` calls, including a "zombie holder" that commits after its lease was taken over. Today that test should show the zombie's `mutate` committing. After adding `claim_seq`, the zombie's commit should be refused. That converts this brief and the 08-24 brief from derived to measured, per `[[2026-08-25-regression-tests-that-can-fail]]`.
2. **Do a dossier on out-of-order event state machines.** Model the portal's invoice as a state machine over `{completed, async_succeeded, async_failed, expired, refunded(partial|full)}` with arbitrary arrival order. Prove which transitions each guard blocks. The partial-refund P3 and item 4 here suggest the event semantics layer is where the next real payment bug lives.

## Sources

Accessed 2026-09-24. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **Stripe Docs, "Receive Stripe events in your webhook endpoint."** https://docs.stripe.com/webhooks — live 3-day exponential retries versus 3 sandbox retries; 2xx-only success; duplicate events and the two-separate-Event-objects case keyed on `data.object.id` + `event.type`; no ordering guarantee; don't use `created`; manual resend windows of 15/30 days that don't cancel auto-retry; "return 2xx quickly" alongside the async-queue advice. Tier: **primary**.
2. **Vision, 2026-06-10 idempotency-keys brief** (RFC 9110 §9.2.2 definition of idempotent). `JARVIS/wiki/raw/agents/vision/2026-06-10-idempotency-keys-safe-retries.md`. Tier: **primary** (via the cited RFC).
3. **PostgreSQL 18 docs, `INSERT` (18.6).** https://www.postgresql.org/docs/current/sql-insert.html — the atomic upsert guarantee; the DO UPDATE `WHERE` "evaluated last … all rows will be locked"; locked-but-not-updated rows are not returned. Tier: **primary**.
4. **Martin Kleppmann, "How to do distributed locking" (2016-02-08).** https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html — the lease-expiry/GC-pause double holder; fencing tokens checked by storage; efficiency versus correctness locks. Tier: **trade** (author of DDIA; widely cited).
5. **AWS, "Amazon SQS visibility timeout."** https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html — the canonical production lease: re-visible on expiry, `ChangeMessageVisibility` heartbeat, sizing to maximum processing time, a 12h cap, and no guarantee against duplicates even within the timeout. Tier: **primary**.
6. **Stripe Docs, "Process undelivered webhook events."** https://docs.stripe.com/webhooks/process-undelivered-events — separate processing/processed states; return success only for already-processed events; `delivery_success=false` listing; 30-day event window. Tier: **primary**.
7. **Chris Richardson, "Pattern: Transactional outbox," microservices.io.** https://microservices.io/patterns/data/transactional-outbox.html — outbox row in the business transaction; "if and only if the database transaction commits"; the relay may publish twice, so consumers must be idempotent. Tier: **trade**.
8. **Gray & Cheriton, "Leases: An Efficient Fault-Tolerant Mechanism for Distributed File Cache Consistency," SOSP '89.** https://dl.acm.org/doi/10.1145/74850.74870 — origin of the lease as a time-bounded grant. Tier: **primary** (paper; definition-level use only, full text not extracted).
9. **PostgreSQL docs, client connection defaults: `idle_in_transaction_session_timeout`.** https://www.postgresql.org/docs/current/runtime-config-client.html — "A value of zero (the default) disables the timeout"; it terminates the session so locks are released. Tier: **primary**.
10. **Resend Docs, "Idempotency keys."** https://resend.com/docs/dashboard/emails/idempotency-keys — `Idempotency-Key` on `POST /emails` and `/emails/batch`, 24h retention, 409 on payload mismatch or concurrent use. Tier: **primary**.
11. **Vercel Docs, "Configuring Maximum Duration for Vercel Functions"** (last updated 2026-08-24). https://vercel.com/docs/functions/configuring-functions/duration — Fluid Hobby default and maximum both 300s; per-route `export const maxDuration`; "Vercel will terminate it". Tier: **primary**.
12. **Vercel Docs, "Fluid compute"** (last updated 2026-08-24). https://vercel.com/docs/fluid-compute — default for new projects since 2025-04-23; multiple invocations share one process; uncaught errors let current requests finish. Tier: **primary**.
13. **auctus-portal source, working tree at `1d3e749`.** `C:\Users\lionelke\Downloads\auctus-portal\lib\events.ts`, `app\api\webhooks\stripe\route.ts`, `lib\db.ts` (`withStoreLock`), `lib\store-pg.ts` (`mutate`), `db\schema.sql`. Tier: **primary** (own code, read directly).
14. **JARVIS source.** `C:\Users\lionelke\Downloads\JARVIS\bin\agents\_runner.ps1` (L274-374), `C:\Users\lionelke\Downloads\JARVIS\jarvis-voice\jarvis_voice\agent_bus.py` (`_drain_bus`). Tier: **primary** (own code).
15. **Security ledger.** `C:\Users\lionelke\Downloads\JARVIS\areas\learning\security-ledger.md` (2026-08-22 P1-1 and remediation; 2026-08-23 P0-1 and P3-1). Tier: **primary** (internal audit record).

### Triangulation notes
- **"Delivery is at-least-once; exactly-once is an effect property that needs consumer-side dedupe."** Stripe [1] says duplicates happen and to log event ids. SQS [5] gives no guarantee even inside the visibility timeout. The outbox [7] says the relay may publish twice. Three independent vendors or authors converge, with no dissent.
- **"A lease needs a fence or an idempotent effect for correctness."** Kleppmann [4] states it directly. SQS [5] shows it from the other side: a lease that expires re-delivers to another consumer while the first may still be working. Gray & Cheriton [8] define the lease as time-bounded, which implies the overlap. Two readable sources converge, and the third is consistent at definition level.
- **"Ack only what has been processed, not what is merely claimed."** Stripe's reconciliation guide [6] separates processing from processed and returns success only for processed events. The outbox's "if and only if the transaction commits" [7] is the same rule on the sending side. The portal's `isCompleted` branch [13] implements it. They agree.
- **"The lease is roughly equal to the platform kill bound."** Vercel's duration docs [11] and Fluid docs [12] agree on 300s/300s for Hobby and on Fluid as the default since 2025-04-23. The portal source [13] confirms no `maxDuration` override. What is *not* triangulated is whether this specific project has Fluid enabled; that's VERIFY item 1.

Save to: JARVIS/wiki/raw/agents/vision/2026-09-24-webhook-exactly-once-claim-vs-lease-ack-semantics.md
