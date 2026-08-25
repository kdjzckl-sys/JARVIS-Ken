---
agent: ultron
mode: audit
surface: other
date: 2026-08-22
scope: auctus-portal working tree (branch master, DIRTY/UNCOMMITTED) — the payments + e-signature + client-write surfaces added 2026-08-22
p0_count: 0
p1_count: 2
p2_count: 4
p3_count: 4
vision_topics: 3
top_finding: The Stripe webhook claims an event id before it applies it and never releases that claim if the process dies mid-handler, so every later retry answers 200 duplicate and a real payment is permanently, silently never recorded.
---

# auctus-portal payments + signing: security audit — 2026-08-22

## Scope

Audited on disk at `C:\Users\lionelke\Downloads\auctus-portal`, working tree as it stands (branch `master`, HEAD `401058f`, all new work untracked). Nothing committed, nothing deployed.

**In scope, read line by line:** `lib/sign.ts`, `lib/pay.ts`, `lib/events.ts`, `lib/notify.ts`, `app/api/sign/[docId]/route.ts`, `app/api/pay/[docId]/route.ts`, `app/api/webhooks/stripe/route.ts`, `app/api/deliverables/[id]/route.ts`, `app/api/deliverables/[id]/files/[fileId]/route.ts`, `app/portal/paperwork/[docId]/{sign,certificate}/page.tsx`, `components/{SignaturePad,SignForm,PayButton,DeliverableSignoff}.tsx`, and the diffs to `lib/{types,store-shape,view,urls,deliver}.ts`, `app/api/messages/route.ts`, `app/admin/actions.ts`, `app/admin/[clientId]/page.tsx`, `app/portal/*`, `components/SystemStatus.tsx`, `db/schema.sql`, `.env.example`, `scripts/smoke*.mjs`.

**Baseline taken as given** (from `areas/learning/security-ledger.md`, 2026-08-17): P0-1 layout-as-auth-gate, P1-1 admin-cookie key binding, P2-1 leftmost-XFF, P2-2 admin lockout, P2-3 unconditional `x-vercel-forwarded-for` — all CLOSED and re-verified. Magic-link core, gated file-download chain, upload validation, Server-Action gating and secrets hygiene were verified clean and were not re-derived. I re-checked only the parts of that baseline the new code touches.

**Access used:** local filesystem only. Isolated unit probes loaded the real TS modules through the repo's own `jiti`, run from a scratchpad, against a scratch `PORTAL_DATA_DIR`. **No Neon project was contacted**, `.env.local` was read for key *names* only (values redacted in every command), and **no repo file was modified**.

## Threat model

Three adversaries actually matter for a solo founder taking retainers from SMB clients on this code.

**1. The open internet at `/api/webhooks/stripe`.** No cookie, no session — anyone can POST. Their goal is to mark an invoice paid, replay a captured event, or wedge the endpoint. On the evidence below they cannot do the first two; the endpoint is genuinely well built. The realistic damage here is not an attacker at all — it is the endpoint losing a *legitimate* payment on its own (P1-1).

**2. A logged-in client acting against their own engagement.** They control the magic-link session, so they get to drive `/api/sign`, `/api/pay`, `/api/deliverables` and every field in those bodies. Their leverage is in what the server *defaults to allowing* and what it *takes on faith from the browser* — which is where both P1-2 and P2-1 live. Cross-client reach was tested and is closed.

**3. A client who later disputes a signature.** The hostile-but-legitimate case. They are not attacking the app; they are attacking the certificate in front of a third party, and their best line is "your own audit trail is a record of what my browser told you." That line currently works on two of the eight fields on the certificate.

Deliberately out of the threat model: nation-state, insider (Kenneth is the only operator), and physical.

## Findings

### P0 — fix before next deploy

None. Nothing on this surface is an active exposure: no secret reaches the client bundle, no route is missing its auth check, no client can reach another client's record, and the webhook cannot be forged. Both P1s below should still be closed before this ships, because the surface is money and signed agreements — but calling them P0 would be inflation, and I would rather the severity scale keep meaning something.

---

### P1 — fix this week (both gate the deploy)

#### [P1-1] A stranded webhook claim silently and permanently loses a real payment

- **Where:** `app/api/webhooks/stripe/route.ts:80-98`, `lib/events.ts:39-101`, `db/schema.sql` (`portal_events`)
- **What:** The route claims an event id (`claimEvent`) *before* running the handler, and marks it complete (`completeEvent`) *after*. A handler that throws calls `releaseEvent` and the retry recovers — that path is correct. But a handler that never returns at all (function timeout, OOM, instance recycle, a deploy landing mid-request) runs neither. The claim row stands with `completed_at = null` forever. Every subsequent Stripe delivery attempt hits `on conflict do nothing`, gets `false`, and the route returns `200 {duplicate: true}` — which tells Stripe the event was handled and ends the retry schedule. The invoice stays `due`, `notifyPaid` never fires, and the money is in the bank with nothing in the record pointing at it.

  The likelihood is not theoretical. `handle()` does its `mutate()` **and then awaits `notifyOperator`, which awaits a Resend POST with a 10 s timeout and a notify-webhook POST with a 10 s timeout — all inside the claimed window.** A Vercel Hobby function's default budget is 10 s. One slow Resend response is enough to kill the process between the claim and the complete.

  And nothing surfaces it. I grepped every `.ts`/`.tsx`/`.mjs` in the repo: **no code anywhere reads `portal_events` for `completed_at is null`.** `db/schema.sql` says that gap is "exactly what you want to be able to see when a client says the money left their account," and `lib/events.ts:60-63` repeats it. Both are describing a capability that does not exist — the same documented-invariant-vs-code drift already recorded against alt-ego on 2026-08-17.

- **Why it matters:** A client pays $3,000. The instance dies at second 10 while waiting on Resend. Stripe's next retry gets a cheerful 200. The portal shows the invoice as outstanding, Kenneth chases the client for money they already paid, and the only record that anything happened is a row nobody reads. This is the exact failure the module was written to prevent, arriving through the door the module left open.

- **Verified:** isolated file-driver probe, scratch data dir, real `lib/events.ts`:
  ```
  SCENARIO A — handler crashes AFTER claim:
    attempt 1 claim  -> true
    ...process dies. no completeEvent, no releaseEvent.
    attempt 2 claim  -> false     => route returns 200 {duplicate:true}
    attempt 3 claim  -> false
    ledger row: "evt_crash": { "kind": "checkout.session.completed",
                               "at": "...", "completedAt": null }
  ```
  Also confirmed a narrower concurrent variant: two overlapping deliveries of the same event — B gets `false` and answers 200 *while A is still running*; A then fails and releases. The claim frees up, but B already reported success for that delivery attempt.

  Control arm passes: `releaseEvent` correctly refuses to delete a *completed* claim (`and completed_at is null`), so it cannot free a claim another request legitimately finished.

- **Fix (S):** make the claim a **lease**, not a permanent flag, and never answer 200 on an incomplete claim.

  ```ts
  // lib/events.ts — claimEvent, pg branch
  const rows = await query<{ id: string }>(
    `insert into portal_events (id, kind) values ($1, $2)
     on conflict (id) do update
       set at = now(), kind = excluded.kind
       where portal_events.completed_at is null
         and portal_events.at < now() - interval '5 minutes'
     returning id`,
    [id, kind.slice(0, 80)],
  );
  return rows.length === 1;   // wins on a fresh id OR on a claim stale >5 min
  ```
  ```ts
  // route.ts — a duplicate that was never completed is NOT a success
  const claimed = await claimEvent(event.id, event.type);
  if (!claimed) {
    if (await isCompleted(event.id)) {
      return NextResponse.json({ received: true, duplicate: true });   // 200
    }
    // In flight, or stranded and not yet stale. Make Stripe come back.
    return new NextResponse("In progress", { status: 500 });
  }
  ```
  Two supporting changes, both cheap and both worth doing in the same pass:
  1. Move `notifyPaid` **outside** the claimed window — complete the event first, then notify. A notification is not part of the money record and must not be able to hold the lease open across two 10 s network timeouts.
  2. Add the reconciliation read the comments already promise — one query (`select id, kind, at from portal_events where completed_at is null and at < now() - interval '10 minutes'`) rendered in `SystemStatus` as a red band. That component already does exactly this job for the half-wired-Stripe case and does it well.
- **Effort:** S

---

#### [P1-2] `normalize()` grants signable/payable on every legacy document the operator never opted into — with no way to turn it off

- **Where:** `lib/store-shape.ts` (`normalizeDoc`), reachable from every read via `lib/store.ts:25`
- **What:**
  ```ts
  signable: raw.signable ?? (!legacySigned && ["agreement","sow","nda"].includes(raw.kind)),
  payable:  raw.payable  ?? (raw.kind === "invoice" && raw.amountUsd !== null),
  ```
  New documents are opt-in — `addDoc` requires an explicit checkbox (`!!fd.get("signable")`). Every document written *before* this build has `undefined` for both fields, so the `??` fallback decides for them, and it decides **allow**. This runs on read, so it takes effect for every existing record the instant the build ships, with no admin action.

  Walked the branch against a synthetic legacy set through the real `normalize()`:
  ```
  d1 agreement/shared              amountUsd=null  => signable=true  payable=false
  d2 sow/awaiting_signature (+externalUrl to DocuSign)  => signable=true  payable=false
  d3 nda/signed                    => signable=false payable=false   (correct)
  d4 invoice/shared                amountUsd=3000  => signable=false payable=true
  d5 invoice/paid                  amountUsd=3000  => signable=false payable=true
  d6 invoice/overdue               amountUsd=5000  => signable=false payable=true
  d7 agreement/awaiting_signature (+externalUrl)   => signable=true  payable=false
  ```
  And against the **real record on disk** (`data/clients.json`, 1 client, 2 docs):
  ```
  BEFORE:  invoice/due amountUsd=2000 signable=undefined payable=undefined
  AFTER:   invoice/due amountUsd=2000 signable=false     payable=true
           isPayable() = true  -> Pay button rendered: true
  ```
  `app/portal/paperwork/page.tsx:126` gates the Sign button on exactly `doc.signable && !doc.signature`, and `/api/sign` checks only `doc.signature` then `doc.signable` — never `doc.status`. So `d1` (a draft agreement sitting at status `shared`) renders a Sign button and the route accepts it.

  The part that turns this from a bad default into a P1: **there is no admin action anywhere that can clear either flag on an existing doc.** The full export list of `app/admin/actions.ts` has no `setDocFlags`; the `signable`/`payable` checkboxes exist only on the *add* form, and `app/admin/[clientId]/page.tsx:347-348` merely *prints* "· signable here". The only lever is `setDocStatus`, which clears `signable` when Kenneth sets the status to `signed` — i.e. the only way to stop a client signing a draft is to record a lie about it having been signed.

- **Why it matters:** Three concrete outcomes, all client-driven, all on the legal or money surface.
  1. A client opens a draft agreement Kenneth uploaded for review and executes it. The portal flips `status="signed"`, stamps `signedAt`, sets `onboarding.agreementSigned`, and mints a certificate of completion citing ESIGN and UETA — on terms Kenneth had not offered.
  2. An agreement or SOW countersigned in DocuSign (`externalUrl` set) can be signed *again* in-portal, producing a second, conflicting signature record for one instrument. That is worse than no record.
  3. A legacy invoice settled by wire but never re-marked `paid` (`d4`) keeps a live Pay button. `isPayable()` catches `status === "paid"` but nothing else — a client can pay it a second time by card.
- **Fix (XS):** default to deny for anything that grants a capability. Shape defaults and permission defaults are different risk classes and should not share a mechanism.
  ```ts
  // lib/store-shape.ts — normalizeDoc
  signable: raw.signable ?? false,
  payable:  raw.payable  ?? false,
  ```
  Everything else in `normalizeDoc`/`normalizeDeliverable`/`normalizeMessage` is correct as written — `signature: raw.signature ?? null`, `acceptance: ?? "not_requested"`, `notifiedAt: ?? raw.at` are all the right defaults, and the reasoning in those comments is sound. It is specifically the two capability flags that must fail closed.

  Then add the missing operator control so the flags are reachable at all (M, and required for this to be usable rather than merely safe):
  ```ts
  export async function setDocFlags(
    clientId: string, docId: string,
    flags: { signable?: boolean; payable?: boolean },
  ): Promise<void> {
    await withClient(clientId, (c) => {
      const d = c.docs.find((x) => x.id === docId);
      if (!d) return;
      if (flags.signable !== undefined) d.signable = flags.signable && (!!d.file || !!d.terms);
      if (flags.payable  !== undefined) d.payable  = flags.payable && d.amountUsd !== null && d.amountUsd > 0;
    });
  }
  ```
  (`withClient` calls `requireAdmin()` first — verified — so the new action is gated by construction, same as the other sixteen.)
- **Effort:** XS for the default; M with the admin toggle.

---

### P2 — fix this month

#### [P2-1] The certificate asserts two things we cannot prove, and one thing that is a placeholder

- **Where:** `components/SignForm.tsx:32,59` → `app/api/sign/[docId]/route.ts:92` → `lib/sign.ts:146,164` → `app/portal/paperwork/[docId]/certificate/page.tsx:46-49,111,115,117,147`
- **What:** `viewedAt` is stamped by the signer's browser (`useRef(new Date().toISOString())`), travels in the JSON body, and is stored verbatim. The only validation is `Number.isFinite(Date.parse(...))`. It then renders on the certificate as **"Document opened"** and drives **"Time under review"**.

  Verified against the real `buildSignature`:
  ```
  sent viewedAt="1970-01-01T00:00:00.000Z" -> stored 1970-01-01T00:00:00.000Z
       certificate prints "Time under review: 29790319 minutes"
  sent viewedAt="2099-01-01T00:00:00.000Z" -> stored 2099-01-01T00:00:00.000Z
       certificate prints "Time under review: 0 seconds"
  sent viewedAt="garbage" / ""             -> falls back to now  (correct)
  ```
  Separately, `audit.ip` comes from `clientIpFrom`, which returns the constant `"local"` for every caller when `PORTAL_TRUSTED_PROXY_HOPS` is 0 — the default off Vercel, and the README explicitly supports a self-hosted box. So on that deployment mode the certificate's **"IP address"** field is the same string for every signature ever taken, while the page copy underneath states the record shows "who signed, when, **from where**."

- **Why it matters:** This is the module whose stated job is evidence that survives a hostile reading. Three of its eight audit fields are either signer-authored or constant. A disputing client's strongest move is to point at the certificate and say the timestamps came from their own browser — which is true, and which taints the fields that *are* server-authoritative by association. The `docHash` work is genuinely good and this undercuts it for no benefit.
- **Fix (S):** issue `viewedAt` from the server at page render, signed, and require it back. The primitives already exist in `lib/auth.ts` (`sign`/`verify` over `PORTAL_SECRET`, with a `t` discriminator that was verified sound in the 2026-08-17 pass).
  ```ts
  // app/portal/paperwork/[docId]/sign/page.tsx
  const viewToken = sign({ t: "v", doc: doc.id, at: Date.now() });   // server time
  <SignForm docId={doc.id} docHash={payload.hash}
            defaultName={client.contactName} viewToken={viewToken} />
  ```
  ```ts
  // app/api/sign/[docId]/route.ts — replace the raw viewedAt
  const v = verify(payload.viewToken);            // null on tamper
  const viewedAt = v && v.t === "v" && v.doc === docId
    ? new Date(v.at).toISOString()
    : new Date().toISOString();                   // fail to "zero review time"
  ```
  That preserves the real review duration the current design was trying to capture (the comment at `SignForm.tsx:17-19` is right about *why* server-stamping at submit is wrong) while making the field ours.

  For the IP: when `TRUSTED_PROXY_HOPS < 1`, store `null` and render **"Not captured — this deployment has no trusted proxy"** rather than a constant that reads like an address. And add it to `SystemStatus` alongside the ephemeral-storage and half-wired-Stripe bands, which are the right pattern for exactly this.
- **Effort:** S

#### [P2-2] Both smoke suites report green on the Stripe webhook without ever executing signature verification

- **Where:** `scripts/smoke.mjs:404-427`, `scripts/smoke-flows.mjs:287-290`, against `app/api/webhooks/stripe/route.ts:43-48`
- **What:** `.env.local` currently has no `STRIPE_SECRET_KEY` and no `STRIPE_WEBHOOK_SECRET`. Consequently:
  - `hasWebhookSecret()` is false, so the route returns **500 "Webhook not configured" at line 47**, before `verifyWebhook` is reached.
  - smoke.mjs's two negative tests accept `400 || 500` — by design, and the comment says so — so **both pass on the 500 branch and never exercise the HMAC at all.**
  - smoke-flows.mjs's entire positive PAY block is inside `if (!secret) { console.log("skip") }` — so the accepted-webhook, marked-paid, replay-is-a-no-op and unreferenced-session checks are **all skipped** in Kenneth's environment.

  Net: the internet-facing, money-moving endpoint has **zero exercised coverage** in the environment where "25 checks / 22 checks / all green" was observed.
- **Why it matters:** Same class as the `.tsbuildinfo` false-green already in the ledger — a suite that passes for a reason unrelated to the property it claims to assert. Here the property is the only thing between an anonymous POST and an invoice marked paid.
- **Fix (S):** set `STRIPE_WEBHOOK_SECRET=whsec_test_local_only` in the smoke harness's own env (it is a test HMAC key, not a credential — no Stripe account is contacted for verification), so both suites run the real path. Then make the skip **loud**: `check("webhook suite actually ran", !!secret)` rather than a `console.log`, so a skipped block fails the gate instead of quietly counting as green. Independently, the fix I verified in isolation is correct — see "What is clean" — so this is a coverage gap, not a known defect.
- **Effort:** S

#### [P2-3] `x-real-ip` still bypasses the new fail-closed branch on any self-hosted deployment

- **Where:** `lib/deliver.ts:250-252`
- **What:** The `clientIpFrom` change audited here is **correct** — I re-verified it does not regress and genuinely closes the case it targets (see "What is clean"). But the function's last branch still returns `normalizeIp(h.get("x-real-ip"))` whenever `TRUSTED_PROXY_HOPS >= 1`, gated only on the hop count and not on knowing who wrote the header. So the new `"untrusted-chain"` fail-closed path is side-stepped by simply omitting `X-Forwarded-For`.

  Verified by unit-testing the committed function across six configurations:
  ```
  HOPS=2 VERCEL=false
    xff single forged   -> "untrusted-chain"   (the new fix working)
    xff garbage         -> "untrusted-chain"   (working)
    x-real-ip only      -> "8.8.8.8"           <- fresh bucket per request
  HOPS=3 VERCEL=false
    x-real-ip only      -> "8.8.8.8"           <- same
  ```
  Precondition is the same as for forging XFF: the caller must reach the origin without traversing the proxies. That is the deployment mode the README supports and the one the previous P2-3 was filed against. On Vercel this is moot — `x-vercel-forwarded-for` is always present and short-circuits first.
- **Why it matters:** The admin brute-force lockout (P2-2, closed 2026-08-17) keys on this same function and is fail-*closed*. A rotating `x-real-ip` restores a fresh 10-guess allowance per request against the key that opens every client record. The comment at `deliver.ts:120-127` claims "Fail closed to the shared bucket instead… not a bypass for anyone" — accurate for the branch it annotates, not for the function.
- **Fix (XS):** gate the header on the same knowledge the XFF branch requires — an explicit statement that a proxy we control writes it.
  ```ts
  const TRUST_REAL_IP = process.env.PORTAL_TRUST_X_REAL_IP === "1";
  // ...
  const real = TRUST_REAL_IP ? h.get("x-real-ip") : null;
  return real ? normalizeIp(real) : "local";
  ```
  Document it in `.env.example` next to `PORTAL_TRUSTED_PROXY_HOPS`, with the same honest cost note that entry already carries.
- **Effort:** XS

#### [P2-4] A client can take the operator notification channel dark, including the payment alert

- **Where:** `app/api/deliverables/[id]/route.ts:28,73-90`, `app/api/messages/route.ts:19,57`, `lib/notify.ts:122-151`
- **What:** Every client-side write now fires `notifyOperator`. `/api/deliverables` has **no re-accept guard** — a client can flip `accepted → changes_requested → accepted` indefinitely, and each flip sends an operator email. Its limit is 40 per 10 min; `/api/messages` adds 30 per 10 min. That is ~70 outbound Resend sends per 10 minutes per client, ~420/hour.
- **Why it matters:** Resend's free tier is 100/day. A bored or hostile client exhausts it inside 20 minutes, and from that point **every** notification fails — including `notifyPaid`, the only proactive signal that money arrived. `notifyOperator` swallows its own failures by design (correct, `lib/notify.ts:15-19`), so the channel goes dark with nothing but a `console.error` to show for it. Secondary cost is sending-domain reputation, which is the same asset the alt-ego P2-1 entry flagged in this ledger.
- **Fix (S):** two changes.
  1. Idempotence on the sign-off route — a no-op transition should not notify:
     ```ts
     const nextState = action === "accept" ? "accepted" : "changes_requested";
     if (deliverable.acceptance === nextState) {
       return NextResponse.json({ ok: true, unchanged: true });   // no notify
     }
     ```
  2. A notification budget independent of the per-route limits, since the resource being protected is the mail quota, not the route:
     ```ts
     // lib/notify.ts, top of notifyOperator
     if (!(await rateLimit(`notify:${event.client.id}`, 12, 60 * 60_000))) {
       console.warn(`[portal] notification suppressed (client budget): ${event.kind}`);
       return;
     }
     ```
     Exempt `kind === "payment"` from the budget — it is the one that must never be dropped.
- **Effort:** S

---

### P3 — backlog

#### [P3-1] A non-numeric `STRIPE_WEBHOOK_TOLERANCE_S` silently disables the replay window entirely
- **Where:** `lib/pay.ts:173,210`
- **What:** `Number("5m")` is `NaN`; `Math.abs(...) > NaN` is `false`; the timestamp check never fires. `.env.example` ships the variable as a documented knob with an empty value, and "300s" / "5m" / "five minutes" are all natural things to type into it.
- **Verified:** with `STRIPE_WEBHOOK_TOLERANCE_S=abc`, a correctly-signed webhook with a timestamp **ten years old** was ACCEPTED. With the default (unset) and with `0`, every out-of-window case was rejected in both directions.
- **Fix (XS):** `const t = Number(process.env.STRIPE_WEBHOOK_TOLERANCE_S); const TOLERANCE_S = Number.isFinite(t) && t > 0 ? t : 300;`
- **Effort:** XS

#### [P3-2] `pruneEvents()` is un-awaited on the one platform where that means it never runs
- **Where:** `app/api/webhooks/stripe/route.ts:102`
- **What:** `void pruneEvents()`. Four other call sites in this same changeset await their side effects with the comment "on serverless an un-awaited promise is killed the moment the response is returned" — which is exactly what happens here. `portal_events` therefore never prunes on Vercel, and grows one row per payment event forever on a Neon free tier.
- **Fix (XS):** `await pruneEvents().catch(() => undefined);` before returning — it is one indexed `delete`. Or move it behind the reconciliation query from P1-1 and run both on the admin page render.
- **Effort:** XS

#### [P3-3] The webhook has no body cap and no rate limit
- **Where:** `app/api/webhooks/stripe/route.ts:50`
- **What:** `await req.text()` on an unauthenticated endpoint, with the HMAC computed over the whole body before anything can reject it. Every other public entry point in this app is rate-limited; this one is not. Vercel caps request bodies around 4.5 MB, so the exposure is bounded there and unbounded on the self-hosted mode.
- **Fix (XS):** reject on `content-length` before reading — Stripe events are a few KB.
  ```ts
  const len = Number(req.headers.get("content-length") || 0);
  if (len > 1_000_000) return new NextResponse("Too large", { status: 413 });
  ```
  A shared-bucket `rateLimit("stripe-webhook", 300, 60_000)` costs nothing and would not throttle real Stripe traffic.
- **Effort:** XS

#### [P3-4] `amount_total` is applied without being compared to the invoice
- **Where:** `app/api/webhooks/stripe/route.ts:144`
- **What:** The event is signature-verified, so `amount_total` is Stripe's truth and cannot be set by the client — this is defense in depth, not a live hole. The gap it covers is a session created outside our flow (a payment link built by hand in the dashboard carrying a matching `client_reference_id`) or an invoice amount edited between checkout creation and webhook arrival, either of which marks the doc fully paid for less than it asks.
- **Fix (XS):** inside the `mutate`, `if (succeeded && amountCents !== null && doc.amountUsd !== null && amountCents < toCents(doc.amountUsd)) { doc.payment.status = "processing"; doc.payment.failureMessage = "Amount received is less than the invoice."; }` — and let the operator notification say so rather than silently settling.
- **Effort:** XS

---

## What is clean (recorded so the next pass doesn't re-derive it)

**The Stripe webhook signature path is correct.** Unit-tested against the real `verifyWebhook`: HMAC is over the **raw body** (a JSON round-trip fails, as it must); timestamp tolerance rejects **both** 301 s stale and 301 s future; **multiple `v1` signatures during secret rotation are accepted** (one bad + one good → accepted); a length mismatch is checked *before* `timingSafeEqual` so a short signature returns a mismatch instead of throwing a 500 that Stripe would retry forever; `v0`-only and empty/non-numeric `t` are refused as malformed; **no field is read before verification** — `parseEvent` runs strictly after `verifyWebhook`. Status-code semantics are right: 400 for a rejected event (visible in the Stripe dashboard, which is where a wrong secret should surface), 200 for an unsubscribed type (no point retrying), 500 for transient (retry is the fix). The `HANDLED` allowlist is checked before the claim, so unsubscribed events never consume an event id.

**Amount integrity holds.** The browser names only a `docId`; the amount, currency, description and recipient are read from the record after the session resolves. `createCheckout` refuses a non-payable doc, enforces the 50-cent floor, and scopes the idempotency key to `ref:amountCents` so a corrected invoice does not re-serve the old checkout. `success_url` never marks anything paid — `app/portal/paperwork/page.tsx` uses `?paid=` only to look the doc up inside `client.docs` and render a "processing" note.

**`refFromSession` is not manipulable.** Split on the *first* colon. Client ids come from `slug()` (`[a-z0-9-]` only, 48 chars) or a UUID slice; doc ids are `crypto.randomUUID()`. Neither can contain a colon. Probed anyway: `":d1"` → null, `"acme:"` → null, `"nocolon"` → null, non-string → null, `"acme:d1:extra"` → `docId="d1:extra"` (harmless — the doc is then looked up *inside that client's own* `docs`, so a mis-split resolves to nothing rather than across an engagement).

**No stored XSS via the drawn signature.** `DATA_URL_PNG` is anchored, restricted to the base64 alphabet, and JS `$` (no `m` flag) does not match before a trailing newline. Probed 13 bypasses: `data:image/svg+xml`, `data:text/html`, `;charset=` insertion, nested-prefix confusion, `image/PNG` case variance, embedded newline + second data URL, quote-break-out for the `<img src>` attribute, URL-encoding, and 400 KB oversize — **all rejected**. The three accepted were a legitimate PNG and two whitespace variants neutralised by the preceding `.trim()`. Base64 of `<svg onload=…>` labelled `image/png` is accepted but inert: browsers honour the declared MIME on a data URL, and `<img>` disables script in SVG regardless. React escapes every other rendered field; zero `dangerouslySetInnerHTML` / `innerHTML` / `eval` in the repo.

**The `clientIpFrom` change is correct and introduces no regression.** Unit-tested across HOPS ∈ {default, 1, 2, 3} × VERCEL ∈ {on, off}. The bug it fixes is real: at `HOPS=2` the old `Math.max(0, len - HOPS)` clamp resolved a single-entry forged chain to index 0 — the attacker's own string. The new `parts.length >= HOPS` guard collapses that to `"untrusted-chain"`. Proxies only ever *append*, so an attacker can lengthen a chain but never shorten it, and lengthening moves the index right onto the true client address (verified: 3-entry chain with two forged prefixes still resolves to the real tail entry). The `"untrusted-chain"` constant is **not** a shared-bucket DoS against legitimate users — traffic that actually traverses the declared proxies always has `len >= HOPS` and never lands in that bucket. `HOPS=0` short-circuits to `"local"` before the array index, so the `parts[len - 0]` → `undefined` case is unreachable. Residual gap is P2-3 above.

**Cross-client isolation is unbroken on the new routes.** `/api/deliverables/[id]/files/[fileId]` resolves session → `client.deliverables` → `deliverable.files` → `getBlob(client.id, file.stored)`. Neither URL segment is ever a lookup key; `stored` comes out of the client's own record. Identical shape to the `/api/files/[docId]` chain verified clean on 2026-08-17. Bytes are proxied with `attachment` + `nosniff` + `private, no-store`, display name through `basename()` with quotes stripped.

**Every page carries its own gate.** Re-checked all ten `page.tsx` after the P0-1 lesson: both new signing pages call `currentClient()` and handle null themselves before touching data; both admin pages still lead with `if (!(await isAdmin())) notFound();`; `app/access/page.tsx` is the intentionally public magic-link landing. `addDeliverable` correctly calls `requireAdmin()` **before** the upload loop, because it uploads outside `withClient` — that ordering is right and easy to get wrong.

**Signature replay and forgery are closed.** `certificateId` is server-random; `docHash`, `signedAt`, `hashedOver` and `signerEmail` are all server-derived; the already-signed check is re-run *inside* the store lock, so two concurrent submits cannot produce two certificates. `verifyIntegrity` recomputes on every certificate render rather than caching a verdict. `seenHash` is a genuine staleness guard (compared against a server-recomputed hash) rather than a trust boundary — correctly scoped.

**Secrets are clean.** All six `.env.local` values scanned against 43 files in `.next/static`: **0 hits**. No `process.env` in any `"use client"` file; no `NEXT_PUBLIC_` anywhere. `lib/pay.ts` / `lib/notify.ts` / `lib/events.ts` are imported only from route handlers and server components (`SystemStatus.tsx` has no `"use client"` directive — verified). `git log --all -p -S` for `sk_live`, `sk_test`, `whsec_`, `re_`, `postgres://`, `PORTAL_SECRET=` across all five commits: every hit is an empty `.env.example` placeholder. `.gitignore` covers `data/`, `.env*.local`, and now `.vercel`.

`db/schema.sql` correctly adds `portal_events` to both the RLS-enable list and the `anon`/`authenticated` revoke list.

## Not checked

- **The live Neon databases.** Out of scope by instruction. `.env.local` was read for key names only. So: whether the *production* store holds legacy docs beyond the one local record is unverified — but the mechanism in P1-2 is store-independent (`normalize()` runs on both drivers) and the local record already exhibits it.
- **The real Stripe API.** No Stripe keys exist in this environment, so `createCheckout` was never exercised against `api.stripe.com` — form encoding, `expires_at`, the idempotency header and the `stripe-version` pin are code-verified only. Run `stripe listen --forward-to localhost:3042/api/webhooks/stripe` + `stripe trigger checkout.session.completed` before going live; that is the one thing that closes this.
- **The pg driver under real concurrency.** `claimEvent`'s `on conflict do nothing returning id` is race-free by construction and I did not doubt it; P1-1 is not a race in that statement, it is a gap *around* it. The file-driver demonstrations transfer because the claim/complete/release sequencing in `route.ts` is driver-independent.
- **No live HTTP instance was started.** Every finding above was reproduced by loading the real modules directly. The two that would benefit from an end-to-end HTTP arm are P1-2 (drive the Sign button on a legacy draft through a browser session) and P2-1 (POST a forged `viewedAt` and read the rendered certificate) — both are already proven at the function level, and both are cheap to add as smoke cases.
- **Dependency CVEs.** `npm audit` / Dependabot not run this pass. Noted for the record: `package.json` still carries `"next": "^15.5.0"` — the lockfile pins 15.5.23 and was verified clean on 2026-08-17, but the caret means a lockfile-less install floats.
- **Anything outside the payments/signing/client-write diff.** The magic-link core, admin auth, and the `/api/files` chain were taken as clean per the ledger baseline and only re-touched where this changeset touches them.

## For Vision (knowledge-gap topics)

- Exactly-once processing for at-least-once webhook delivery: why an insert-based "claim" is not idempotency on its own, how a claim differs from a lease, what makes an unfinished claim recoverable (staleness-based steal, transactional outbox), and why the acknowledgement you return on a duplicate must depend on whether the original attempt actually completed  [ultron auctus-portal 2026-08-22 P1]
- Forward-migration defaults in schemaless (jsonb) document stores: separating shape defaults from capability defaults, why `?? true` on an authorization flag is a different risk class from `?? []` on an array, and the rule that an absent permission field must always resolve to deny  [ultron auctus-portal 2026-08-22 P1]
- What makes an electronic signature survive a hostile challenge under ESIGN / UETA: which audit-trail fields must be server-authoritative versus which may be self-reported, and the pattern for binding a genuinely client-observed timestamp (a server-issued signed nonce round-tripped through the form) so the review-duration claim is provable rather than asserted  [ultron auctus-portal 2026-08-22 P2]

## Next pass

1. **Re-verify P1-1's fix end to end, not at the primitive level.** The lease-based claim is exactly the kind of remediation this ledger's own durable lesson warns about — new code on the money path deserving the same audit as the code it replaces. The specific thing to prove: that a *completed* event still answers 200 duplicate (no infinite retry loop introduced) while an *incomplete* one answers 500, and that the 5-minute staleness window cannot let two workers apply the same event.
2. **Add the four missing smoke cases** — legacy record normalizes to `signable=false`, a forged `viewedAt` does not reach the certificate, a stranded claim is not reported as a duplicate, a no-op sign-off does not notify — and make a skipped webhook block fail the suite instead of printing "skip".
3. **What would unlock more:** Stripe test-mode keys plus `stripe listen`. That is the only way to audit the parts of `createCheckout` and the real event shapes that code reading cannot reach.
4. **Next surface:** `lib/session.ts` + `lib/auth.ts` under the new load — three new authenticated routes now depend on `currentClient()`, and the last full pass over that module predates all of them.
