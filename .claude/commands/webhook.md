---
description: Stark builds an inbound webhook handler — signature verification, idempotency, fail-closed — then hands it to Ultron. Untrusted input from the internet, treated as such.
---

# /webhook [provider]

A webhook is an unauthenticated POST from the internet — anyone can hit the URL, so the security is the whole job. Point this at a provider (Stripe, Supabase, Twilio, a partner API) and Stark builds the handler: verify the signature before reading the body, fail closed on a bad signature, dedupe on the event ID for idempotency, then process. This pairs tightly with Ultron — signature validation and fail-closed behavior are exactly what gets audited.

## Read

- The provider's signing scheme (the header it sends, the algorithm, where the secret lives).
- Any existing webhook handler in the repo (e.g. the Twilio/SMS pattern in JARVIS) — match its signature-verification and allowlist approach.
- Where the signing secret is stored (env, server-side only).

## Steps

1. Dispatch `stark` (`[build]`) with the provider and what the webhook should trigger.
2. Stark builds, in this order: (a) read the raw body, (b) verify the signature against the secret — reject with the right status on mismatch, **fail closed**, (c) dedupe on event ID (idempotency — providers retry), (d) validate the payload shape, (e) process. No side effects before the signature check passes.
3. Secret stays server-side; never logged, never in a `NEXT_PUBLIC_*`.
4. Stark runs it — sends a valid signed request and a tampered one, shows accept + reject.
5. Stark routes the handler to Ultron `/audit` (signature verification, replay/idempotency, fail-closed are the review points).

## Rules

- Signature check before any read of the payload's meaning; fail closed, never fail open.
- Idempotent — the same event delivered twice does the work once.
- Required Ultron gate — a webhook is a public attack surface; it doesn't ship un-audited.
- No fabrication — show the signed-accept and tampered-reject behavior, not a claim.
- Don't point a live webhook at production data without Kenneth's go-ahead.
