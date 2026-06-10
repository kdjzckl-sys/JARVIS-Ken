---
agent: vision
query: Idempotency keys and safe retries for payment/state-changing API routes
date: 2026-06-10
mode: concept
domain: system-design
top_finding: An Idempotency-Key turns a non-idempotent POST into a safely-retryable operation by fingerprinting the request and replaying the first response; correctness depends on a DB-level unique constraint + lock so concurrent retries can't double-execute.
applies_to: [alt-ego, propsignal-ai, general]
connects_to: [supabase-rls, supabase-auth-model, supabase, alt-ego, propsignal-ai, jarvis]
---

# Idempotency Keys and Safe Retries for Payment / State-Changing API Routes

## Mode
**concept** — this is a foundational pattern Kenneth will need the moment Alt. Ego takes a payment or any POST that mutates state, so the brief is shaped for retention and stack-application, not a one-off lookup.

## Answer
HTTP defines some methods as **idempotent** (GET, PUT, DELETE, HEAD, OPTIONS, TRACE) — repeating them has the same effect as doing them once — and **POST/PATCH as not** [RFC 9110 §9.2.2, 1]. That's a problem, because networks fail *after* the server acted but *before* the client got the response: the client retries, and you charge a card twice or create two characters. An **idempotency key** is a client-generated unique token (a V4 UUID) sent in the `Idempotency-Key` request header [draft-07, 2; Stripe, 3]. The server stores the key the first time, executes once, caches the response, and on any retry with the same key **replays the stored response instead of re-executing** [2][3]. The load-bearing correctness detail most people miss: it only works if a **database-level unique constraint plus a lock** serializes concurrent retries — without that, two retries that arrive simultaneously both pass the "have I seen this key?" check and you double-charge anyway [4].

## How it works

**The vocabulary (RFC 9110 §9.2.2) [1].** *Idempotent* means "the intended effect on the server of multiple identical requests is the same as a single request." It is about server-side *effect*, not the response bytes (two DELETEs return 200 then 404 — different responses, same effect: the thing is gone). *Safe* (GET/HEAD) is stronger: read-only. POST is neither. RFC 9110 explicitly notes clients and proxies **automatically retry idempotent requests on connection failure** — which is exactly why making a POST falsely look idempotent (or wrapping it in a key) matters.

**The header (draft-ietf-httpapi-idempotency-key-header-07, expired Oct 15 2025 but the de-facto standard) [2].** `Idempotency-Key` is a Structured-Field string. The spec recommends a UUID or similar random identifier:
```
Idempotency-Key: "8e03978e-40d5-43e8-bc93-6894a57f9324"
```
Server processing has three jobs:
1. **Fingerprint the request.** Hash the relevant request content (body/params). On a repeat key, compare the new request's fingerprint to the stored one.
2. **Detect duplicates and replay.** Same key + same fingerprint → return the *original* stored response, don't re-execute [2][3].
3. **Manage concurrency.** A retry arriving while the first is still in flight must get a conflict signal, not a second execution.

The draft defines three error responses, all as RFC 7807 problem details:
- **400** — required key missing on an operation that documents it.
- **422 Unprocessable Content** — key **reused with a different request payload** (the fingerprint mismatch; this is the anti-footgun that stops a client accidentally reusing a key for a different operation) [2].
- **409 Conflict** — retry arrived **before the original completed** [2][4].

Retention is left to the server but **MUST be documented** [2]. Stripe retains keys **at least 24 hours**, then prunes; a key reused after pruning starts a fresh request [3].

**Stripe's concrete behavior (the reference implementation) [3].** Keys go on **POST only** — never GET/DELETE, which are already idempotent. Stripe saves the **status code and body of the first request, including 500s**, and returns them identically on retry. It **compares incoming parameters to the original and errors on mismatch**. Critically: results are saved only *after endpoint execution begins*, so a request that fails validation or loses a concurrency race saves nothing and is freely retryable. Keys: V4 UUID or random string, ≤255 chars, **no sensitive data** (the key may be logged/cached, so no emails or PII) [3].

**The storage + concurrency mechanics — where correctness actually lives (Brandur, canonical Postgres pattern) [4].** A naive "SELECT, if-absent INSERT, then do the work" has a race: two retries both SELECT-miss and both execute. The fix is database-enforced:
- An `idempotency_keys` table with a **`UNIQUE (user_id, idempotency_key)`** constraint. The first INSERT wins; the second hits the constraint and must wait/replay rather than proceed.
- A **lock** (`locked_at` timestamp, or `SELECT ... FOR UPDATE`, or `SERIALIZABLE` isolation that aborts the loser with a serialization failure) so only one request body executes at a time per key [4].
- A **`recovery_point`** column so a request that crashes mid-way (after charging the card, before sending email) resumes from the right phase instead of re-charging. Work is split into **atomic phases** between each foreign side-effect (each external API call), each committed in its own transaction.
- In-progress requests return **409** until the original finishes; finished requests replay `response_code` + `response_body` [4].

The non-obvious lesson: an idempotency key is only as strong as the database constraint behind it. App-layer "check then act" is a TOCTOU bug. The unique index *is* the serialization primitive.

## How this applies to Kenneth's stack

**Alt. Ego — the one that will actually take money.** Beta launch summer/fall 2026; a gamified app monetizes via subscriptions or one-time purchases. The day Alt. Ego wires Stripe, every `POST /api/checkout` or `POST /api/subscribe` needs an idempotency key, because mobile networks drop and users double-tap. Concretely on his Next.js + Supabase stack:
- The Stripe SDK already supports `{ idempotencyKey }` on create calls — pass a client-generated UUID through. That covers the Stripe side.
- But the **app-side write must be idempotent too.** If the route is "charge via Stripe, then INSERT a `purchases`/`entitlements` row in Supabase," a retry that re-runs the INSERT grants two entitlements even if Stripe de-duped the charge. Put a `UNIQUE` constraint on `(user_id, idempotency_key)` in the Postgres table and `INSERT ... ON CONFLICT DO NOTHING` (Postgres upsert). That unique index is the lock. This is the exact same "the constraint is the security boundary" lesson as [[supabase-rls]] — don't enforce in app code what the database can enforce structurally.
- **RLS interaction (watch this):** an idempotency-keys table read/written from a Server Action runs as the user's JWT, so it must have RLS policies that let the user see *only their own* keys — otherwise one user's retry could collide with or read another's key. Authorize on `auth.uid()`, same pattern as the [[supabase-auth-model]] brief. If you do idempotency from an Edge Function with `service_role`, remember service_role **bypasses RLS** — the recurring [[supabase]] footgun — so you own the user-scoping yourself.

**PropSignal AI — state-changing routes even without payments.** The FastAPI (`:8000`) layer has POST routes that trigger the RentCast exclusion gate / signal generation. Those cost money per external API call and mutate Supabase. A retried "generate signals for this address" should not re-bill RentCast or duplicate-write. Same pattern: idempotency key → unique constraint → replay. This is a P2-class hardening item that fits naturally on top of the auth rebuild already on PropSignal's gate-to-customer-#2 list ([[propsignal-ai]]).

**JARVIS — the agent dispatch + webhook surface.** The not-yet-on SMS/email/Slack channels (memory: Twilio, IMAP, Socket Mode) all receive **provider retries**: Twilio re-POSTs a webhook if your endpoint doesn't 200 fast enough; so does most webhook infra. Without idempotency, one inbound SMS could fire the orchestrator twice → double vault-writes or double agent dispatch. Providers usually send a stable message ID (Twilio `MessageSid`) — use *that* as the idempotency key against a `processed_messages` unique constraint before acting. This is the defensive framing of why webhook handlers must dedupe.

**General rule worth internalizing:** never put an idempotency key on GET/DELETE (already idempotent — Stripe rejects the pattern). Put it on POST/PATCH. Generate it **client-side, once per logical operation**, and reuse the *same* key across retries of that operation — generating a fresh key per retry defeats the entire mechanism.

## How this connects to the wiki
- **Strengthens:** `[[supabase-rls]]` — same core lesson (the DB constraint, not app code, is the enforcement boundary); idempotency's unique index is structurally the same move as RLS's planner-injected WHERE.
- **Strengthens:** `[[supabase-auth-model]]` — idempotency-key tables must be user-scoped via `auth.uid()`; reuses the JWT/RLS authorization model from that brief.
- **Strengthens:** `[[supabase]]` — adds another instance of the `service_role`-bypasses-RLS footgun (idempotency from an Edge Function).
- **Strengthens:** `[[alt-ego]]` and `[[propsignal-ai]]` — adds the payment/state-mutation safety brick both need before taking money or scaling external API calls.
- **New page worth writing:** `[[idempotency-keys]]` — concept page: idempotent vs safe (RFC 9110), the header (draft-07), the Postgres unique-constraint + recovery-point implementation, the webhook-dedup variant. Becomes the page Ultron cites when it audits Alt. Ego's checkout route.
- **New page worth writing:** `[[http-method-semantics]]` (stub) — safe/idempotent/cacheable method properties from RFC 9110; foundational, links out to caching and API-design topics.

## Where we're uncertain
- The IETF draft is **expired (07, Oct 15 2025)** and never reached RFC status. It documents existing practice rather than mandating it; the header name and 409/422 conventions are de-facto (Stripe, PayPal, Square all converge here) but not a normative standard. Treat the *pattern* as load-bearing, the *exact status codes* as a strong convention, not a guarantee.
- Stripe's "at least 24 hours" retention is **Stripe's policy**, not a universal — anyone building their own must pick and document a window. A retry after the window silently becomes a new operation, which is a real double-charge risk for long-delayed retries.
- The `SERIALIZABLE`-vs-`SELECT FOR UPDATE`-vs-`locked_at` choice (Brandur, trade-tier [4]) is one well-regarded pattern; Supabase/Postgres supports all three, but I have not verified the exact serialization behavior under Supabase's connection-pooler (PgBouncer in transaction mode can interact badly with session-level locks) — `(inference)` that advisory-lock or `ON CONFLICT` upsert is safer than session locks under the pooler; **needs verification against Supabase pooler docs before implementation.**

## If Kenneth wants to push further
1. A **dossier on webhook idempotency + signature verification together** — the Stripe/Twilio webhook handler is where idempotency, signature verification, and fail-closed validation all meet; it's the single highest-leverage hardening target across both Alt. Ego and JARVIS's channels, and Ultron's prior PropSignal audit already flagged unauthenticated surfaces.
2. A **focused check on Supabase's transaction pooler + locking** — resolve the uncertainty above so the Alt. Ego implementation pattern is concrete (advisory lock vs `ON CONFLICT` vs serializable) rather than theoretical.

## Sources

Accessed 2026-06-10. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering writing, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **RFC 9110, HTTP Semantics, §9.2.2 Idempotent Methods.** https://www.rfc-editor.org/rfc/rfc9110.html#name-idempotent-methods — normative definition of idempotent/safe methods and the automatic-retry property. Tier: **primary**.
2. **draft-ietf-httpapi-idempotency-key-header-07, "The Idempotency-Key HTTP Header Field"** (IETF HTTPAPI WG, expired Oct 15 2025). https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/ — header format, fingerprinting, 400/409/422 errors, retention, key-entropy security note. Tier: **primary** (IETF Internet-Draft).
3. **Stripe API Docs — Idempotent requests.** https://docs.stripe.com/api/idempotent_requests — the reference production implementation: 24h retention, param-mismatch error, POST-only, V4 UUID, replays including 500s, no-PII-in-key. Tier: **primary** (official vendor docs).
4. **Brandur Leach, "Implementing Stripe-like Idempotency Keys in Postgres."** https://brandur.org/idempotency-keys — canonical implementation: unique constraint, `locked_at`/`recovery_point`, atomic phases, 409 for in-progress, response replay. Tier: **trade** (recognized practitioner; ex-Stripe engineer).

### Triangulation notes
- **"POST is non-idempotent; the key makes it fault-tolerant"**: converges across RFC 9110 [1] (POST not idempotent), draft-07 [2] (header makes POST/PATCH fault-tolerant), Stripe [3] (keys on POST only). No disagreement.
- **"The DB unique constraint + lock is what prevents double-execution, not the app-layer check"**: stated explicitly by Brandur [4] and implied by Stripe's "compares parameters / saves only after execution begins" [3]; the draft [2] mandates the 409-on-concurrent behavior that requires such a lock. Three-way convergence on the mechanism even though only Brandur spells out the Postgres specifics.
- **Retention windows**: Stripe = "at least 24h" [3]; draft = "MUST document, implementation-defined" [2]. Consistent (Stripe is one valid instantiation of the draft's open policy).
