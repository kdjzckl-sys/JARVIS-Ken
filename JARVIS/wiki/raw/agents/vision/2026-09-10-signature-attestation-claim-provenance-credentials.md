---
agent: vision
query: What a signature actually attests to — server-derived vs self-reported claims in a verifiable credential, and why an idempotency key must not be derived from a client-controlled field
date: 2026-09-10
mode: concept
domain: secure-coding
top_finding: An HMAC binds bytes to a key, not a claim to reality — so a credential's trustworthiness is entirely a function of where each field came from; Alt. Ego's Pathway Mark signs eight client-supplied fields as if they were issuer attestations, and its uniqueness constraint `(user_id, course_slug, completed_at)` uses an unvalidated client-supplied timestamp as the dedupe key.
applies_to: [alt-ego, auctus, jarvis, general]
connects_to: [alt-ego, supabase-auth-model, cryptographic-misuse, stateful-authorization-effects, 2026-06-10-idempotency-keys-safe-retries, 2026-06-16-public-key-crypto-signatures-vs-encryption-tls-handshake, 2026-07-30-shape-validation-at-trust-boundaries, 2026-09-08-fail-closed-configuration-design, 2026-08-24-postgres-data-modifying-ctes-and-atomic-upserts, 2026-08-25-regression-tests-that-can-fail]
---

# What a Signature Actually Attests To — Claim Provenance in a Verifiable Credential

`VERIFY: (1) Alt. Ego's credential uniqueness key `(user_id, course_slug, completed_at)` uses `String(body.completedAt)` with no validation, so an authenticated user who has genuinely completed a course can mint unbounded distinct signed credentials for it with arbitrary display content. (2) `GET /api/credentials/cert/:id` never calls `verifyToken()` — the HMAC is not in the trust path of the public artifact. (3) `hexagon_snapshot`, whose own schema comment says "NEVER expose publicly," is rendered as SVG on that unauthenticated route.`

## Mode

**concept** — this is a design principle Kenneth just hit for real (Ultron P1 on Alt. Ego's credential surface), and the goal is a mental model that survives contact with the next credential he builds, not a one-off fix list. It sits directly on top of [[2026-06-16-public-key-crypto-signatures-vs-encryption-tls-handshake]] (which established MAC ≠ signature) and extends it one layer up: what the verified thing *means*.

## Answer

An HMAC verification answers exactly one question — *did something holding this secret produce these bytes?* [RFC 2104 §1, 1]. It says nothing about whether the bytes are true, whether the authority they were minted under is still current, or whether the moment they describe ever happened. The W3C states this in normative terms: "Verifiability of a credential does not imply the truth of claims encoded therein," and verification "does not imply evaluation of the truth of claims encoded in the credential" [VCDM 2.0, §1.1 and §2 Terminology, 4]. So the trustworthiness of a credential is not a property of its crypto — it is a property of **where each field came from**, field by field.

That gives three provenance tiers, and every field in a credential belongs to exactly one:

1. **Server-derived** — computed by the issuer from state the subject cannot write (a completion row, a payment record, a server clock). This is the only tier a signature meaningfully upgrades.
2. **Verified-from-an-authoritative-source** — self-reported, then checked against an issuing source. NIST is unambiguous: "The CSP SHALL validate all core attributes, whether obtained from identity evidence or self-asserted by the applicant, with an authoritative or credible source" [SP 800-63A-4 §2.4.2.3, 5].
3. **Self-reported** — the subject said so. Legitimate, but it **must be labelled as such on the artifact**, because otherwise the issuer's signature launders it into an attestation. W3C's Acceptable Use section makes the point directly: cryptographic signatures "do not signify that all credentials are interchangeable for all contexts... a self-asserted credential carrying the necessary data might not suffice because it lacks validity from an authoritative medical source" [VCDM 2.0 §9.9, 4].

The idempotency half is the same principle applied to *operation identity* rather than *claim content*. The precise rule is narrower than "never contain a client-controlled field" — Stripe's `Idempotency-Key` is client-generated and that's correct [9]. The rule is: **a client may supply an opaque retry token; a client may never supply the semantic field that defines the equivalence class.** The IETF draft says the remedy explicitly — "implement a unique composite key as the idempotent cache lookup key... by combining the idempotency key sent by the client with other client specific attributes **known only to the resource**" [draft-ietf-httpapi-idempotency-key-header-07 §5, 7].

## How it works

### What each primitive actually attests

| Primitive | Attests | Does **not** attest |
|---|---|---|
| HMAC-SHA256 | someone holding the shared secret produced these bytes [1] | authorship (both sides hold the key → no non-repudiation), truth, freshness, currency |
| Digital signature | *this specific* private-key holder produced these bytes | that the claims are true, that the key is still authorized |
| Signature + `exp`/`nbf` | ...and the issuer bounded its validity window [RFC 7519 §4.1.4, 2] | that it hasn't been revoked inside that window |
| Signature + status check | "an authentic and **current** statement of the issuer" [VCDM 2.0 §2, 4] | truth of the claims — still the verifier's job [4] |

RFC 7519 defines a claim as "a piece of information **asserted** about a subject" [§2, 2] — asserted, not established. And §11.1 Trust Decisions puts the burden where it belongs: "The contents of a JWT cannot be relied upon in a trust decision unless its contents have been cryptographically secured **and bound to the context necessary for the trust decision**" [2]. Cryptographically secured is half. Bound to context is the half everybody skips.

RFC 8725 (BCP 225) operationalizes "bound to context" as a checklist the verifier must run *after* the signature checks out: validate `iss` and that the key belongs to it (§3.8), validate `aud` and **reject** if it isn't you (§3.9), and "Do Not Trust Received Claims" (§3.10) [3]. Note what §3.8–3.9 imply structurally: the spec assumes a signed token can be valid and still be the wrong token for this decision. Signature validity is a *precondition*, never a *conclusion*.

### The four failure modes, each with a real instance in Kenneth's ledger

**(a) Signing a client assertion makes it look server-attested.** `auctus-portal` P2-1 (2026-08-22): `viewedAt` was stamped by the *signer's browser* (`SignForm.tsx:32`, a `useRef` of `new Date()`), travelled in the JSON body, and was stored verbatim — the only validation was that `Date.parse` returned a finite number. It then rendered on the certificate as "Document opened" and drove a "Time under review" figure. Legally this is the exact hazard UETA §9 anticipates: attribution "is determined from the context and surrounding circumstances at the time of its creation" [Cal. Civ. Code §1633.9(b), 10] — a security procedure is *evidence* of attribution, not a substitute for it. The server HMAC proved the portal stored the record; it proved nothing about when the document was opened.

**(b) A signature attests minting, not the currency of the authority.** `auctus-portal` P1-1 (2026-08-17): the admin cookie was a valid HMAC under `PORTAL_SECRET` but carried no binding to `PORTAL_ADMIN_KEY` — so rotating the admin key revoked nothing. The fix was a `kf` claim = HMAC-SHA256 of `admin-key:<PORTAL_ADMIN_KEY>`, constant-time compared against the live key's fingerprint. This is the same requirement VCDM 2.0 encodes in "authentic **and current**" [4] and RFC 8725 §3.8 encodes as "validate that the cryptographic keys... belong to the issuer" [3].

**(c) Signature valid ≠ event fresh.** `auctus-portal` P3 (2026-08-22): `STRIPE_WEBHOOK_TOLERANCE_S` set to a non-numeric value made `Number()` → `NaN`, every comparison false, and a correctly-signed 10-year-old webhook was accepted. Stripe's own docs pre-warn this: "Don't use a tolerance value of `0`. Using a tolerance value of `0` disables the recency check entirely" [8]. `NaN` is the un-documented sibling of `0`. This is [[2026-09-08-fail-closed-configuration-design]] in one line — a config parse failure that silently removes a control instead of refusing to boot.

**(d) An insert-based claim is not idempotency.** `auctus-portal` P1-1 (2026-08-22): the Stripe webhook "claim" was taken via an insert *before* `handle()` and never released on abrupt process death; every subsequent retry then answered 200 "duplicate" and a real payment was permanently, silently unrecorded. Stripe retries "for up to three days with an exponential back off" [8], so the failure window is wide. The correct shape: the acknowledgement on a duplicate must depend on whether the **original attempt completed** — which means the claim record carries a terminal state, not just existence. Stripe's own layer does exactly this: it "save[s] results only after the execution of an endpoint begins," so a request that failed validation or lost a concurrency race saves nothing and is freely retryable [9].

### Why the dedupe key must be server-derived

Two distinct attacks fall out of a client-controlled equivalence class:

- **Evasion (undercount).** Vary any semantically-irrelevant field that participates in the key, and two identical operations look distinct. Dedupe never fires. Double effect.
- **Collision / disclosure (overcount).** Choose a key that collides with someone else's operation and receive their stored response. The draft names this in its Security Considerations: "When an idempotency implementation allows low entropy keys, attackers MAY determine other keys and use them to fetch existing idempotent cache entries, **belonging to other clients**" [7].

RFC 9110 §9.2.2 defines idempotency as being about "the intended effect on the server," and notes automatic retry is precisely why the property matters [6]. If the client picks the field that decides whether two requests have the same intended effect, the client owns the property, not the server.

Stripe's design is the reference for getting this right: the key is client-generated *and* opaque *and* scoped to the account/API key, with "another random string with enough entropy to avoid collisions," and — critically — the parameters are compared as a **separate fingerprint**: "The idempotency layer compares incoming parameters to those of the original request and errors if they're not the same" [9]. The key establishes *this is a retry*; the fingerprint establishes *of what*. Collapsing the two into one composite of business fields is where it breaks. Stripe repeats the same lesson on the webhook side: "Don't use `created` to determine event order or whether you've already processed an event. Track event IDs to identify duplicate deliveries instead" [8] — a payload timestamp is not an identity.

## How this applies to Kenneth's stack

### Alt. Ego — `server/routes/credentials.js`, the live surface

The architecture is already half-right, and the comments prove Kenneth knows the principle. `POST /mint` (line 236) is `requireAuth`, derives `userId` from `req.auth.sub` with the comment "Identity is SERVER-DERIVED from the verified token, never from the body," and gates on `hasCompletedCourse(userId, courseSlug)` — a service-role read of `public.course_completions` that fails closed on DB error. That closed the P0. The remaining P1 is that the *other* eight fields never got the same treatment.

**Provenance audit of the Pathway Mark payload (credentials.js:267–282), verified by reading the source:**

| Field | Source | Tier |
|---|---|---|
| `userId` | `req.auth.sub` | **server-derived** ✅ |
| `issuedAt` | `new Date().toISOString()` (server clock) | **server-derived** ✅ |
| `id` | `crypto.randomBytes` | **server-derived** ✅ |
| `courseSlug` | body — *but cross-checked* against `course_completions` | **verified** ✅ |
| `courseTitle` | `String(body.courseTitle)` | self-reported, unlabelled ❌ |
| `displayName` | `String(body.displayName)` | self-reported, unlabelled ❌ |
| `archetype` / `shadow` | `String(body.archetype)` / `body.shadow` | self-reported, unlabelled ❌ |
| `pathwayPhase` / `pathwayPhaseName` | `Number(...)` / `String(...)` from body | self-reported, unlabelled ❌ |
| `hexagonSnapshot` | `body.hexagonSnapshot` — validated only as "is an object, not an array" | self-reported, unlabelled ❌ |
| `externalCredentials` | `Array.isArray(...) ? ... : []` — arbitrary `{platform, title}` | self-reported, unlabelled ❌ |
| `completedAt` | `String(body.completedAt)`, line 280 — **zero validation** | self-reported ❌ **and it is the dedupe key** |

`signPayload()` HMACs all of it under `CREDENTIAL_SIGNING_SECRET`, and `/verify?token=` returns `{valid: true, payload}` with no distinction between the rows above. A third party reading that response has no way to tell "Alt. Ego confirmed you completed this course" (true) from "Coursera: Advanced Machine Learning" in `externalCredentials` (whatever the user typed).

Note that "read it from the profile instead of the body" does **not** fix this. `profile.js:42–45` lists `WRITABLE = ['displayName', 'email', 'archetype', ..., 'hexagon', ...]` and `profile.js:79` does `patch.email = strOrNull(b.email)`. The profile is a client-authored record. Reading a credential's subject identity or hexagon from it would move the field from *directly* self-reported to *laundered through a table* — provenance unchanged. **Server-derived means derived from state the subject cannot write.** `course_completions` qualifies (no client write policy, service-role only). `profiles` does not.

**The idempotency defect, concretely.** `migrations/20260630_credentials_completions_rls.sql:77` declares `unique (user_id, course_slug, completed_at)` with the comment `-- idempotency key`. Two of those three are server-controlled; `completed_at` is `String(body.completedAt)` with no validation whatsoever — the only filter is whether Postgres's `timestamptz` parser accepts it. A user who has *genuinely* completed a course (the P0 gate still holds — this is not forgery-from-nothing) can therefore POST `/mint` repeatedly with `completedAt` varying by a microsecond and receive unbounded distinct signed credentials, each with different `displayName`, `archetype`, and `hexagonSnapshot`. The `ON CONFLICT DO NOTHING` CTE at lines 300–330 is a correct atomic upsert ([[2026-08-24-postgres-data-modifying-ctes-and-atomic-upserts]]) — it is guarding the wrong key. **Fix:** make the dedupe key `(user_id, course_slug)` alone, or `(user_id, course_slug, completion_row_id)` sourced from `course_completions`; derive `completedAt` from that row's server-written timestamp and drop it from the request body entirely.

**Two further findings from the same read, both on-topic:**

- `verifyToken()` has exactly **two** call sites: its definition at line 135 and the `/verify` route at line 380. `GET /api/credentials/cert/:id` (line 495) does an unfiltered `select * from public.credentials where id = $1` and renders `courseTitle`, `displayName`, `archetype`, `pathwayPhase`, `completedAt`, `externalCredentials`, and `buildHexagonSvg(cred.hexagonSnapshot)` (line 533) straight from the row — **it never verifies the HMAC**. The signature is decorative on the one artifact that is actually shared. The public cert's trust chain is "trust our database," which is fine as an architecture but should be stated, not disguised behind a `{{VERIFY_URL}}` link. This is the ledger's durable lesson verbatim — *guards keep constraining the description of a thing rather than the thing*.
- The migration comment on `hexagon_snapshot` reads `-- PII: per-axis identity scores at completion. NEVER expose publicly.` Line 533 renders it as an SVG polygon on an unauthenticated route. The values are recoverable from the polygon coordinates by inverting the `r = R * v` mapping. Separately, that migration's safety argument ("No public/anon SELECT" via RLS) is written for Supabase; `routes/_db.js` is now plain Neon where, in its own words, "There is no Row Level Security on Neon and no anon role — the connection string IS the whole authorization boundary." The RLS policy in that file is documentation of an intent that the running system does not enforce — a [[spec-code-drift]] instance on a security control.
- `verifyToken()` checks the MAC and nothing else: no `exp`, no `jti`, no `kid`, no revocation lookup, no DB existence check. A token stays `valid: true` forever, including after the row is deleted. That is the gap VCDM 2.0 closes with status checks and the gap RFC 8725 §3.8 closes with issuer/key binding — and it's the same shape as the auctus `kf` finding, one surface over.

**The design that follows.** Split the credential into two sections and make the split visible in the payload, not just in a comment:

```
attested:  { userId, courseSlug, completedAt, issuedAt, issuer, exp }   ← server-derived only
declared:  { displayName, archetype, shadow, hexagon, externalCredentials }  ← subject-supplied
```

Render them differently on the cert ("Alt. Ego confirms" vs "As stated by the holder"), and have `/verify` return the two objects separately so a relying party cannot conflate them. That is precisely VCDM 2.0's issuer/holder split — self-asserted claims are legitimate, they just carry the holder as issuer so a verifier can see it [§ Presentations Including Holder Claims, 4]. Given "Prove Yourself" is the entire promise of Brotherhood, the honest artifact is *stronger*: a credential that says "we verified two things and the holder claims five" is more credible than one that silently asserts seven.

### Auctus — the portal, where three of the four failure modes already fired

The `viewedAt`, `kf`, tolerance-`NaN`, and webhook-claim findings are all instances of this one principle, which means one remediation pattern covers them: for every field on the signature certificate, write its provenance tier in a comment next to it, and make the render template refuse to display a tier-3 field without the "as stated by the signer" label. The portal is live at `portal.auctussystemsops.com` with Stripe in live mode — the webhook-claim defect (permanently unrecorded payments) is the one with money attached, and its fix is the terminal-state claim record, not a longer retry window.

### JARVIS — the bus and the loop ledger

Every inbound webhook and every agent-dispatch record has the same shape. The rule to carry across: **the field a handler dedupes on must be one the sender cannot vary freely.** Provider message IDs (Twilio `MessageSid`, Stripe `event.id`) qualify; payload timestamps do not [8]. Same for the ground-truth store — a `mark_posted` record whose identity comes from an agent-written field is an agent-controlled equivalence class.

## How this connects to the wiki

- **Strengthens:** [[2026-06-10-idempotency-keys-safe-retries]] — that brief established key + unique constraint + lock; this adds the missing axis, *who chooses the key's semantics*, with the draft's own composite-key remedy as the primary citation [7].
- **Strengthens:** [[2026-06-16-public-key-crypto-signatures-vs-encryption-tls-handshake]] — that brief settled MAC vs signature at the primitive level; this is the layer above: what a verified MAC *means* about the payload.
- **Strengthens:** [[2026-07-30-shape-validation-at-trust-boundaries]] — `hexagonSnapshot` passes shape validation (`typeof === 'object' && !Array.isArray`) and is still fully attacker-chosen. Shape validation is orthogonal to provenance; passing it is not evidence of anything.
- **Strengthens:** [[2026-09-08-fail-closed-configuration-design]] — the `NaN` tolerance is the canonical instance: a parse failure that deletes a control rather than refusing to start.
- **Strengthens:** [[stateful-authorization-effects]] — "one approved action → at most one real-world effect" is unachievable if the client picks the field that defines "one action."
- **Strengthens:** [[cryptographic-misuse]] — this is the misuse class that no scanner catches, because every crypto call is correct.
- **Updates:** [[2026-06-10-idempotency-keys-safe-retries]] said the `Idempotency-Key` draft "expired Oct 15 2025." Re-derived from the IETF datatracker on 2026-09-10: `-07` was *submitted* 2025-10-15 and expired 2026-04-18; it remains the current revision with no `-08` and no RFC number. Still de-facto, now formally lapsed. (Ledger lesson [les-00004] — re-derive inherited numbers.)
- **Contradicts:** the comment at `credentials.js:495` — "Safe because the response is a fixed HTML template rendering only display fields." Display fields include `hexagon_snapshot`, whose own schema comment forbids public exposure. The two comments disagree; the code sides with the weaker one.
- **New page worth writing:** [[claim-provenance-tiers]] — the three-tier taxonomy (server-derived / verified-from-authoritative-source / self-reported-and-labelled) as a reusable design gate for any credential, receipt, or certificate.
- **New page worth writing:** [[operation-identity-keys]] — how to choose the field that defines "the same operation," and why it must be server-owned even when the retry token is client-generated.

## Where we're uncertain

- **Exploitability of the mint defect is bounded and I want that stated precisely.** The P0 completion gate genuinely holds: `hasCompletedCourse()` is a service-role read that fails closed. The defect is *unbounded issuance with arbitrary display content, for a course the user actually completed* — not credential forgery from nothing. I tried to refute the finding by looking for a `completedAt` validator and found none; the only constraint is Postgres's `timestamptz` parser. Confirmed.
- **Live-schema drift.** I read `migrations/20260630_..._rls.sql`, which is Supabase-era. The system now runs Neon (`routes/_db.js`). Whether the live Neon table carries the same `unique (user_id, course_slug, completed_at)` constraint is **unverified** — I did not query the database. If the constraint wasn't carried over to `migrations/neon/`, the defect is worse (no dedupe at all), not better. Worth one `\d public.credentials`.
- **The public-cert exposure is a judgment call, not a bug per se.** Kenneth may intend the hexagon to be shareable. The finding is that the schema comment and the route disagree — one of them must change. Pick deliberately.
- **VCDM 2.0 is a W3C Recommendation (15 May 2025) and is the right conceptual frame, but adopting the full data model for Alt. Ego is almost certainly over-engineering.** Take the issuer/holder claim split; skip DIDs and Data Integrity proofs unless a third party ever needs to verify without calling Alt. Ego's API.
- **The `Idempotency-Key` draft is an expired Internet-Draft, not an RFC.** Its Security Considerations are the best primary statement of the composite-key rule I found, but it carries draft weight. Stripe's production behavior [9] is the independent corroboration.
- **UETA/ESIGN as cited is `(unverified on the exact model text)`.** I read Cal. Civ. Code §1633.9(a)-(b) directly [10]; California's enactment omits the ULC model act's sentence about "the efficacy of any security procedure." That sentence was confirmed only via search across secondary sources, so I have not made it load-bearing. The point stands on §1633.9(b) alone: legal effect comes from context, not from the crypto.

## If Kenneth wants to push further

1. **Write the provenance table into the code as a machine-checked artifact.** A `CLAIM_PROVENANCE` map in `credentials.js` keyed by field name → `'derived' | 'verified' | 'declared'`, with a test asserting that every key in the signed payload appears in the map and that no `'declared'` field participates in the uniqueness constraint. That converts a design principle into a gate that can fail — the whole point of [[2026-08-25-regression-tests-that-can-fail]]. Add the inverse test too: a fixture that mints twice with different `completedAt` and asserts one row.
2. **Second pass on revocation and key rotation for the Pathway Mark.** Adding `exp` + a `kid`/secret-fingerprint claim (the auctus `kf` pattern) + a status lookup in `/verify` turns the token from "we minted this once" into "this is an authentic and current statement," which is the VCDM bar. Worth a dedicated brief on offline-verifiable revocation (status lists vs. a DB round-trip) before Brotherhood ships, since the tradeoff — shareable-offline vs. revocable — is the actual product decision underneath.

## Sources

Accessed 2026-09-10. Tiers: **primary** (spec / RFC / source / official docs / statute), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **RFC 2104 — HMAC: Keyed-Hashing for Message Authentication** (Krawczyk et al., Feb 1997). https://www.rfc-editor.org/rfc/rfc2104.txt — §1: MACs "are used between two parties that **share a secret key**"; the shared-key symmetry is why an HMAC cannot attest authorship to a third party. Tier: primary.
2. **RFC 7519 — JSON Web Token** (Jones/Bradley/Sakimura, May 2015). https://www.rfc-editor.org/rfc/rfc7519.txt — §2 defines a claim as "information **asserted** about a subject"; §4.1 registered claims; §11.1 Trust Decisions ("cannot be relied upon... unless... bound to the context necessary for the trust decision"). Tier: primary.
3. **RFC 8725 / BCP 225 — JSON Web Token Best Current Practices** (Feb 2020). https://www.rfc-editor.org/rfc/rfc8725.txt — §3.8 validate issuer/key binding, §3.9 MUST reject on audience mismatch, §3.10 Do Not Trust Received Claims. The verifier-side checklist that runs *after* signature validation. Tier: primary.
4. **W3C Verifiable Credentials Data Model v2.0**, W3C Recommendation 15 May 2025. https://www.w3.org/TR/vc-data-model-2.0/ — §1.1 "Verifiability of a credential does not imply the truth of claims encoded therein"; §2 verification is of "an authentic and current statement"; §9.9 Acceptable Use on self-asserted vs authoritative sources; §9.4 Unsigned Claims; the holder-as-issuer construction for self-asserted claims. The load-bearing citation. Tier: primary.
5. **NIST SP 800-63A-4, Digital Identity Guidelines: Identity Proofing and Enrollment.** https://pages.nist.gov/800-63-4/sp800-63a.html — Attribute Validation: "The CSP SHALL validate all core attributes... whether obtained from identity evidence or self-asserted by the applicant, with an authoritative or credible source"; definitions of authoritative vs credible source. Tier: primary.
6. **RFC 9110 — HTTP Semantics**, §9.2.2 Idempotent Methods (June 2022). https://www.rfc-editor.org/rfc/rfc9110.txt — idempotency is about "the intended effect on the server"; automatic retry is the reason the property exists; "A proxy MUST NOT automatically retry non-idempotent requests." Tier: primary.
7. **draft-ietf-httpapi-idempotency-key-header-07** (Jena & Dalal, submitted 2025-10-15, expired 2026-04-18; current revision per IETF datatracker on 2026-09-10). https://www.ietf.org/archive/id/draft-ietf-httpapi-idempotency-key-header-07.txt — §2.2 uniqueness, §2.4 idempotency fingerprint as a *separate* mechanism, §5 Security Considerations: low-entropy keys → cross-client cache disclosure; remedy is a composite key using "client specific attributes known only to the resource." Tier: primary (expired draft — see uncertainty note).
8. **Stripe — Receive Stripe events in your webhook endpoint.** https://docs.stripe.com/webhooks — HMAC-SHA256 over `timestamp . payload`; 5-minute default tolerance and "Don't use a tolerance value of `0`... disables the recency check entirely"; "Don't use `created` to determine... whether you've already processed an event. Track event IDs"; three-day retry window; `fetchRelatedObject()` to read authoritative state instead of trusting the payload. Tier: primary.
9. **Stripe API — Idempotent requests.** https://docs.stripe.com/api/idempotent_requests — client-generated V4 UUID, "avoid using sensitive data... as idempotency keys," 24h retention, and the separate parameter-fingerprint comparison that errors on mismatch; results saved only after endpoint execution begins. Tier: primary.
10. **California Civil Code § 1633.9** (UETA §9 as enacted). https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1633.9 — (a) attribution requires that it "was the act of the person"; (b) effect "is determined from the context and surrounding circumstances." The legal mirror of the technical point. Tier: primary.
11. **Alt. Ego source** (read 2026-09-10): `C:\Users\lionelke\Downloads\Alt.-Ego-\server\routes\credentials.js` (mint 236–330, `verifyToken` 135/380, `/cert/:id` 495–560), `server\routes\profile.js` (WRITABLE 42–45, `patch.email` 79), `server\routes\_db.js` (Neon, no RLS), `server\migrations\20260630_credentials_completions_rls.sql` (schema 60–96). Tier: primary (own source).
12. **Ultron audit ledger** — auctus-portal 2026-08-17 P1-1 (`kf` key-fingerprint binding), 2026-08-22 P2-1 (`viewedAt`), P1-1 (webhook insert-claim), P3 (`NaN` tolerance); propsignal 2026-06-29 P3 (`token_hash` selectable by verifier's input); 2026-08-29 career audit durable lesson. Tier: primary (internal findings).

### Triangulation notes

- **"A verified signature does not establish claim truth"**: triangulated across [4] (normative, twice — §1.1 and §2 terminology), [2] §11.1 (context binding required), [3] §3.10 (do not trust received claims), and [1] (shared-key symmetry rules out even authorship). Four independent standards bodies converge; no dissent found.
- **"Self-reported attributes must be validated against an authoritative source or labelled"**: [5] states it normatively for identity proofing; [4] §9.9 states it for credentials generally; [4] §Presentations Including Holder Claims supplies the *mechanism* (holder-as-issuer) rather than a prohibition. They converge on labelling, not banning — which is why the Alt. Ego recommendation is a two-section payload, not a field deletion.
- **"The dedupe key must be server-owned"**: [7] §5 states the composite-key remedy explicitly; [9] shows the production implementation (opaque client key + server-side scope + *separate* parameter fingerprint); [8] states the negative case for webhooks ("don't use `created`... track event IDs"). All three converge on: client supplies opacity, server supplies semantics. The absolute framing "never contain a client-controlled field" is **stronger than the sources support** and I have not adopted it — Stripe's client-generated key is a counterexample, and the precise rule is about the *semantic* field, not the token.
