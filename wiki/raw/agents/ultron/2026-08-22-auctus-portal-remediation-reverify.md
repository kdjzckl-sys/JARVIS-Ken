---
agent: ultron
mode: audit
surface: auctus-site
date: 2026-08-22
scope: Re-audit of the remediation for the 10 findings from the 2026-08-22 auctus-portal payments+signing audit, plus the full new payments/signing surface — uncommitted working tree on master @401058f (23 modified, 14 untracked, 1606 insertions)
p0_count: 0
p1_count: 1
p2_count: 4
p3_count: 4
vision_topics: 2
top_finding: The new 60-second webhook rate-limit window arms a pre-existing unscoped DELETE in pgRateLimit, so one unauthenticated POST to /api/webhooks/stripe resets EVERY rate limit in the app — including the admin brute-force lockout (10/15min becomes 10/min) and the notification budget this same changeset added.
---

# Auctus client portal: remediation re-verification — 2026-08-22

## Scope

**In scope.** The ten claimed fixes from this morning's audit, attacked as claims rather than
confirmed as a checklist, plus the entire new payments/signing surface the earlier pass had
finite time for: `lib/events.ts`, `lib/pay.ts`, `lib/sign.ts`, `lib/notify.ts`, `lib/auth.ts`,
`lib/store-shape.ts`, `lib/deliver.ts`, `lib/urls.ts`, `app/api/webhooks/stripe/`,
`app/api/sign/[docId]/`, `app/api/pay/[docId]/`, `app/api/deliverables/`,
`app/portal/paperwork/[docId]/` (both new page segments), `app/admin/actions.ts`,
`components/SystemStatus.tsx`, `components/SignForm.tsx`, `components/SignaturePad.tsx`,
`components/PayButton.tsx`, `components/DeliverableSignoff.tsx`, `db/schema.sql`,
`scripts/smoke.mjs` and `scripts/smoke-flows.mjs` end to end, and the dependency delta.

**Access and method.** Read-only. `git status`/`git diff`/`git log` only — no write operation of
any kind. The working tree is byte-identical to how I found it: 23 modified tracked files, 14
untracked paths, `23 files changed, 1606 insertions(+), 110 deletions(-)`, HEAD `401058f`,
re-confirmed after the pass. Two mechanisms were exercised empirically in an isolated scratch
harness under `%LOCALAPPDATA%\Temp\claude\...\ultron-reverify` (now deleted), using faithful
transcriptions of the committed source with types stripped and nothing else changed:
`lib/events.ts:231-291` (the file-driver claim ledger) and `lib/deliver.ts:177-275`
(`clientIpFrom` and its module constants). No Neon database was contacted; `PORTAL_DB_URL` was
never set; no Stripe API call was made.

**Not in scope / not reached.** See "Not checked" — the short version is that the Postgres
driver was reasoned about from source and documented PostgreSQL semantics, not executed, and
that limitation lands squarely on the P1 below.

**A gap in the record, worth fixing before anything else.** The security ledger's five
2026-08-22 entries all cite `JARVIS/wiki/raw/agents/ultron/2026-08-22-auctus-portal-payments-signing.md`.
That file does not exist. `wiki/raw/agents/ultron/` contains exactly two files, both 2026-07
revengine briefs. The morning audit's findings survive only as ledger prose. I did not attempt
to reconstruct the missing brief; this document does not replace it. The ledger currently points
five entries at a citation that cannot be followed.

## Threat model

Unchanged from the morning pass in its actors, sharpened in its targets by what shipped:

1. **An opportunistic scanner.** `/api/webhooks/stripe` is a guessable path on a public host and
   the only unauthenticated POST in the application. It now runs a rate-limit check *before*
   signature verification. Anything reachable before the HMAC is reachable by anyone.
2. **A client who reads the network tab.** Authenticated, owns a real engagement, and is the
   party the signature evidence exists to bind. Their wins are quiet ones — suppressing an
   operator alert, shaping what a certificate asserts about them — not data theft.
3. **A guesser going after `PORTAL_ADMIN_KEY`.** One shared secret opens every client's record.
   The 2026-08-17 lockout is the only thing standing there. Anything that resets it is a direct
   attack on the highest-value credential in the system.

## Findings

### P0 — fix before next deploy

None.

### P1 — fix this week

#### [P1-1] The new 60-second webhook window arms an unscoped DELETE, giving any anonymous caller a one-request reset of every rate limit in the app

- **Where:** `lib/store-pg.ts:154-158` (the unscoped `DELETE`, pre-existing and previously
  harmless) armed by `app/api/webhooks/stripe/route.ts:67` (new, `rateLimit("stripe-webhook", 300, 60_000)`).
  Blast radius lands on `app/admin/actions.ts:98` and `lib/notify.ts:90`.

- **What:** `pgRateLimit` prunes the shared `portal_rate_events` table inside a data-modifying CTE:

  ```sql
  with pruned as (
     delete from portal_rate_events
      where at < now() - ($3::double precision * interval '1 millisecond')
     returning 1
  ), ...
  ```

  There is no `bucket = $1` predicate. The prune uses the **caller's** window against **every**
  bucket. PostgreSQL executes a data-modifying CTE exactly once and to completion whether or not
  the primary query reads its output, and all CTE sub-statements share one snapshot — so the
  delete always runs, the calling request's own count is unaffected, and every *subsequent*
  request to any other bucket sees the pruned table.

  This was latent until today. Before this changeset the shortest window in the app was 10
  minutes and the longest 15, so the worst case was a 15-minute bucket being shaved to 10. The
  P3-3 remediation introduced a **60-second** window — ten times shorter than anything that
  existed — and made the prune a general-purpose reset primitive. It sits on the one route that
  requires no cookie, no signature, and no body, and it fires at `route.ts:67`, *before*
  `verifyWebhook` at `route.ts:78`.

  The full window inventory after this changeset:

  | Bucket | Window | Effective window after one webhook POST |
  |---|---|---|
  | `admin-login:<ip>` (10, failClosed) | 15 min | **60 s** |
  | `email:<addr>` (5) | 15 min | 60 s |
  | `ip:<ip>` (20) | 15 min | 60 s |
  | `verify:<ip>` (30) | 15 min | 60 s |
  | `sign` / `pay` / `msg` / `deliv` | 10 min | 60 s |
  | `notify:<clientId>` (12) | **60 min** | **60 s** |
  | `stripe-webhook` (300) | 60 s | 60 s |

- **Why it matters:** Two shipped security controls are defeated, one of them shipped in this
  same changeset.

  *The admin brute-force lockout* (2026-08-17 P2-2, the fix for "a single shared secret with
  unlimited guesses is not a gate"). Attack: 10 guesses at t=0; at t=61s send
  `curl -X POST https://<host>/api/webhooks/stripe`, which deletes every rate row older than 60
  seconds including all 10 admin-login rows; 10 more guesses; repeat. That is ~10 guesses per 61
  seconds — **≈590/hour against a designed ceiling of 40/hour, a 15× amplification** — against
  the single credential that opens every client record. `failClosed: true` does not help: the
  limiter is not failing, it is being told the attempts never happened.

  *The notification budget* (P2-4, shipped today). 12 per hour per client becomes 12 per minute.
  That is ~720 sends/hour from one client — worse than the ~420/hour the original finding
  measured — so the mail-quota exhaustion that takes `notifyPaid` dark is not merely still
  possible, it is faster than before the fix. And the reset does not even require the client:
  any stranger can hold it open.

  Postgres-driver only. `localRateLimit` (`lib/deliver.ts:141-158`) is keyed per bucket; its
  opportunistic sweep at line 152-155 has the same window-confusion shape but only fires above
  500 distinct keys, which is hard to reach when `clientIpFrom` collapses to `"local"`. Postgres
  is the production driver.

- **Fix:** Scope the prune to the bucket it was called for, and stop making a read-path
  side effect of a write-path concern. XS.

  ```diff
  --- a/lib/store-pg.ts
  +++ b/lib/store-pg.ts
   export async function rateLimit(key: string, max: number, windowMs: number): Promise<boolean> {
     const rows = await query<{ allowed: boolean }>(
       `with pruned as (
          delete from portal_rate_events
  -        where at < now() - ($3::double precision * interval '1 millisecond')
  +        where bucket = $1
  +          and at < now() - ($3::double precision * interval '1 millisecond')
          returning 1
        ),
  ```

  Scoping the prune leaves rows for *inactive* buckets behind forever, so pair it with a bounded
  global sweep that uses a fixed horizon rather than the caller's window — put it on the same
  awaited housekeeping seam as `pruneEvents()`, or a `delete ... where at < now() - interval '1 day'`
  fired probabilistically:

  ```ts
  // lib/store-pg.ts — global sweep, fixed horizon, never the caller's window.
  if (Math.random() < 0.01) {
    await query(`delete from portal_rate_events where at < now() - interval '1 day'`);
  }
  ```

  Then add a regression check to `scripts/smoke.mjs` that is only meaningful on the pg driver:
  fill `admin-login:<ip>` to the limit, POST once to `/api/webhooks/stripe`, and assert the
  eleventh admin login attempt is *still* locked out.

- **Effort:** XS for the fix, S with the sweep and the regression check.

### P2 — fix this month

#### [P2-1] The webhook rate limit is a single shared bucket checked before signature verification — an unauthenticated availability attack on the only path that records a payment

- **Where:** `app/api/webhooks/stripe/route.ts:65-71`.
- **What:** The key is the literal string `"stripe-webhook"` — no IP, no caller discriminator —
  and the check runs before `verifyWebhook`. The comment says the bucket is shared "on purpose —
  the caller is supposed to be one party," which is true of the *legitimate* caller and says
  nothing about the illegitimate one. 300 requests per minute is trivially generated. Every
  request beyond that in the sliding window gets 429, including genuine Stripe deliveries. No
  secret is needed to consume the budget.
- **Why it matters:** This is the failure P1-1 (the morning finding) was written to eliminate,
  reached through a different door. Stripe treats 429 as a failed delivery and backs off; a
  sustained flood keeps the endpoint saturated, and after Stripe's retry window closes the event
  is gone and the endpoint is disabled. Money at the bank, invoice showing Due, and this time
  nothing lands in `portal_events` at all — so even the new `strandedEvents()` band in
  `SystemStatus` shows clean, because the claim was never taken.
- **Fix:** Bound the body before the HMAC (that part is right), then verify, then rate-limit only
  what verified. An attacker can still burn CPU on HMACs over ≤1 MB, which is a far cheaper thing
  to lose than the bucket that gates real Stripe traffic. S.

  ```diff
  --- a/app/api/webhooks/stripe/route.ts
  +++ b/app/api/webhooks/stripe/route.ts
     const len = Number(req.headers.get("content-length") || 0);
     if (len > MAX_BODY_BYTES) return new NextResponse("Too large", { status: 413 });
  -  if (!(await rateLimit("stripe-webhook", 300, 60_000))) {
  -    return new NextResponse("Slow down", { status: 429 });
  -  }
   
     const raw = await req.text();
     if (raw.length > MAX_BODY_BYTES) return new NextResponse("Too large", { status: 413 });
   
     let event: StripeEvent;
     try {
       verifyWebhook(raw, req.headers.get("stripe-signature"));
       event = parseEvent(raw);
     } catch (e) { /* ...unchanged... */ }
   
  +  // Limited AFTER verification: only a caller holding the signing secret can
  +  // consume this budget, so a stranger cannot deny service to Stripe. 300/min
  +  // is far above any real delivery rate and exists to bound a runaway loop.
  +  if (!(await rateLimit("stripe-webhook", 300, 60_000))) {
  +    return new NextResponse("Slow down", { status: 429 });
  +  }
  ```

- **Effort:** XS.

#### [P2-2] The notification budget is one bucket shared across every non-payment kind, so a client can starve the signature alert — and the no-op guard does not close the loop it was written for

- **Where:** `lib/notify.ts:89-96`; `app/api/deliverables/[id]/route.ts:73-76`.
- **What:** Two defects that compound.

  First, the guard. It reads:

  ```ts
  const nextState = action === "accept" ? "accepted" : "changes_requested";
  if (deliverable.acceptance === nextState && action === "accept") {
    return NextResponse.json({ ok: true, unchanged: true });
  }
  ```

  The `&& action === "accept"` makes `nextState` dead for the changes branch. Only
  accept→accept is guarded. The attack the finding was written about is the *alternating* flip —
  the ledger's own words: "a client can flip accepted -> changes_requested -> accepted
  indefinitely, each flip sending mail." Alternating never hits the guard, because each request's
  target state differs from the current one. Repeated `changes`→`changes` is also unguarded.
  Every one of those still calls `notifyOperator`, at the route ceiling of 40 per 10 minutes.

  Second, and worse: the only thing actually stopping that is the 12/hour budget, and it is a
  **single bucket keyed on client id alone**, exempting only `payment`. `signature` is not
  exempt. So a client burns 12 slots with deliverable flips in about twelve requests — seconds —
  and then signs an agreement. The `signature` notification at
  `app/api/sign/[docId]/route.ts:172-177` is silently suppressed for the next hour.

- **Why it matters:** The exemption logic treats `payment` as the one event that must never be
  dropped. `signature` is the other one. It is an ESIGN/UETA execution: irreversible, legally
  operative, and it mints a certificate. Kenneth learns about it only by opening `/admin`, which
  is precisely the "suggestion box, not a channel" condition `lib/notify.ts` exists to end. The
  suppression is deliberate, cheap, and leaves nothing but a `console.warn`. Add P1-1 and the
  budget can be reset by a stranger once a minute on top.
- **Fix:** Two changes.

  ```diff
  --- a/app/api/deliverables/[id]/route.ts
  +++ b/app/api/deliverables/[id]/route.ts
     const nextState = action === "accept" ? "accepted" : "changes_requested";
  -  if (deliverable.acceptance === nextState && action === "accept") {
  +  // No `&& action === "accept"`. The attack this exists for is the ALTERNATING
  +  // flip, and a same-state repeat in either direction is not an event.
  +  if (deliverable.acceptance === nextState) {
       return NextResponse.json({ ok: true, unchanged: true });
     }
  ```

  A repeated `changes` request carrying *different* feedback is a real edit; if that matters,
  guard on `nextState === deliverable.acceptance && feedback === (deliverable.feedback ?? "")`
  instead. The alternating flip is still bounded by the budget, so also:

  ```diff
  --- a/lib/notify.ts
  +++ b/lib/notify.ts
  -  if (event.kind !== "payment") {
  -    if (!(await rateLimit(`notify:${event.client.id}`, 12, 60 * 60_000))) {
  +  // `payment` and `signature` are both exempt: each is irreversible, each is
  +  // the only proactive signal that it happened, and neither can be spammed to
  +  // exhaust anyone else's budget. Everything else gets a PER-KIND bucket, so a
  +  // flood of one chatty kind cannot starve a quiet important one.
  +  if (event.kind !== "payment" && event.kind !== "signature") {
  +    if (!(await rateLimit(`notify:${event.client.id}:${event.kind}`, 12, 60 * 60_000))) {
  ```

- **Effort:** XS.

#### [P2-3] Two checks in the smoke suites pass for reasons unrelated to the property they assert

- **Where:** `scripts/smoke-flows.mjs:276-279`; `scripts/smoke.mjs:461-508` (specifically the two
  binary surfaces at `:485-486` against the marker test at `:499`).
- **What:**

  **(a) The P2-1 regression check never posts a client timestamp on a signable request.**

  ```js
  check(
    "a client-supplied timestamp cannot reach the audit trail",
    !JSON.stringify(doc.signature).includes("1970"),
  );
  ```

  `doc` is read at `:226` from the signature produced by the request at `:211-221` — whose body is
  `{name, style, consent, seenHash, viewToken}`. It contains no `viewedAt` field and the string
  "1970" appears nowhere in it. The only request in the suite that *does* carry `viewedAt` is the
  re-sign at `:250-260`, and it sends `new Date().toISOString()` (not 1970) against a document
  that is **already signed**, so it short-circuits at `route.ts:61` before `buildSignature` is
  reached, and it is not the record the assertion reads anyway. This check passes byte-identically
  against the pre-fix code. It proves nothing.

  **(b) The anonymous canary sweep cannot detect a leak on either binary surface.** The sweep
  flags a response only when its body contains the canary, the client email, or "Smoke Test Co".
  Two of the 22 surfaces are byte streams:
  - `/api/deliverables/${delivId}/files/${delivFileId}` — returns `docBytes`, which is
    `%PDF-1.7\n` plus 4096 random bytes. None of the three markers is in it. The comment above
    the entry says "A leak here is the attachment itself, not a rendering of it" — and the
    assertion is structurally incapable of seeing that leak.
  - `/api/files/${signDocId}` — that fixture has `file: null`, so the route 404s with an empty
    body regardless of whether it is gated.

  Both routes *are* correctly gated (I read them: `currentClient()` first, then
  session→client→deliverable→file, `stored` never taken from the URL). This is a test defect,
  not a live hole — but the guard is untested and would stay green if it were removed.

- **Why it matters:** This is the class the P2-2 remediation was written to close, reappearing
  inside the remediation itself. The morning finding's own words were "a suite passing for a
  reason unrelated to the property it claims to assert." Two of the new checks do exactly that,
  and one of them is the regression test for a finding closed in the same changeset.
- **Fix:**

  ```diff
  --- a/scripts/smoke-flows.mjs
  +++ b/scripts/smoke-flows.mjs
  ```
  Move the timestamp probe onto the real signing request, on an unsigned doc, and assert the
  *stored* value ignored it. Seed a second signable doc (`tsDocId`) in setup, then:

  ```js
  const forged = await fetch(`${base}/api/sign/${tsDocId}`, {
    method: "POST", headers: auth,
    body: JSON.stringify({
      name: "Flow Tester", style: "type", consent: true,
      seenHash: EXPECTED_HASH, viewToken: tsViewToken,
      viewedAt: "1970-01-01T00:00:00.000Z",   // the exact pre-fix exploit
    }),
  });
  const sig = (await readStore()).clients.find(c => c.id === id)
    .docs.find(d => d.id === tsDocId).signature;
  check("a client-supplied viewedAt is ignored outright",
    forged.status === 200 && !sig.audit.viewedAt.startsWith("1970"),
    sig.audit.viewedAt);
  // The docId binding — a token minted for one document must not carry to another.
  check("a view token from another document does not apply",
    /* sign a third doc with signDocId's token; assert viewedAt ~= signedAt */ ...);
  ```

  For the sweep, put a marker inside the bytes the binary surfaces would leak:

  ```diff
  -const docBytes = Buffer.concat([Buffer.from("%PDF-1.7\n"), crypto.randomBytes(4096)]);
  +// The canary goes INSIDE the bytes: this fixture is served by two surfaces in
  +// the anonymous sweep, and a marker that only exists in the record cannot
  +// detect a leak of the file itself.
  +const docBytes = Buffer.concat([
  +  Buffer.from(`%PDF-1.7\n%${canary}\n`), crypto.randomBytes(4096),
  +]);
  ```

  (`putBlobRaw` runs before the sweep already, so no ordering change is needed.)
- **Effort:** S.

#### [P2-4] The lease takeover — the actual mechanism of the P1-1 fix — has zero test coverage, and the one stranded-claim test's comment contradicts its code

- **Where:** `scripts/smoke-flows.mjs:400-430`, comment at `:409`.
- **What:** The suite's only claim-ledger test writes an incomplete row with `at` set to **now**,
  delivers that event, and asserts 500. That exercises the *in-lease* branch — the half that says
  "not yet reclaimable." The half that recovers the money — an expired lease *can* be taken over
  and the payment then applied — is never driven. A regression that makes the lease never expire
  (the SQL `WHERE` always false, a `LEASE_MS` misparse, an accidental revert to `on conflict do
  nothing`) reproduces the original P1 exactly and passes the entire suite, because every path it
  tests behaves identically under a permanent claim.

  The comment at `:409` says "`at` is backdated past the lease so the takeover path is NOT what we
  are testing here" — the code does not backdate anything. The code is correct for what it tests;
  the comment describes a different fixture. The next person to reconcile them will change the
  wrong one.

  The same gap covers the rest of the changeset: nothing tests that `normalize()` defaults an
  absent `signable`/`payable` to `false` (both suites seed the flags **explicitly**, at
  `smoke.mjs:112-113/129-130` and `smoke-flows.mjs:86-87/103-104`), nothing tests the P2-4 no-op
  guard or the notify budget, nothing tests the content-length cap or the webhook rate limit, and
  nothing tests the view token's docId binding. The 2026-08-17 pass negative-tested its P0 guard
  by removing it, rebuilding, and watching the check fail. That discipline was not carried into
  this remediation.
- **Why it matters:** A lease that never expires is the original P1-1. It is the one regression
  this suite most needs to catch and the one it structurally cannot.
- **Fix:** Fix the comment to match the code, and add the takeover arm beside it. File driver, S:

  ```js
  // The other half of the lease, and the half that recovers the money: a claim
  // whose lease HAS expired must be takeable, and the payment must then apply.
  const takeoverId = `evt_takeover_${crypto.randomBytes(6).toString("hex")}`;
  ledger[takeoverId] = {
    kind: "checkout.session.completed",
    at: new Date(Date.now() - 20 * 60_000).toISOString(),  // past the 5-min lease
    completedAt: null,
  };
  fs.writeFileSync(ledgerPath, JSON.stringify(ledger, null, 2));
  const res = await post(JSON.stringify({ id: takeoverId, type: "checkout.session.completed",
    data: { object: { id: "cs_takeover", client_reference_id: `${id}:${payDocId2}`,
                      payment_status: "paid", amount_total: 500_00 } } }));
  const after = await readStore();
  const d = after.clients.find(c => c.id === id).docs.find(x => x.id === payDocId2);
  check("an EXPIRED lease is taken over and the payment applied",
    res.status === 200 && d.payment.status === "paid" &&
    JSON.parse(fs.readFileSync(ledgerPath,"utf8"))[takeoverId].completedAt !== null,
    `${res.status} status=${d.status}`);
  ```

  And one plain assertion for the deny-by-default flags, which needs no server at all:

  ```js
  // A legacy doc — written before the flags existed — must normalize to DENY.
  { const s = await readStore();
    s.clients.find(c=>c.id===id).docs.push({ id: legacyId, kind:"agreement",
      title:"Legacy", status:"shared", issuedAt:"2026-01-01", dueAt:null,
      amountUsd:2000, file:null, terms:"x", externalUrl:null, signedAt:null });
    await writeStore(s); }
  const page = await fetch(`${base}/portal/paperwork`, { headers: { cookie } });
  const h = await page.text();
  check("a doc with no capability flags renders no Sign and no Pay button",
    !h.includes(`/portal/paperwork/${legacyId}/sign`) && !h.includes(`Pay $2,000`));
  ```
- **Effort:** S.

### P3 — backlog

#### [P3-1] `PORTAL_EVENT_LEASE_MS` repeats verbatim the parse bug that P3-1 closed for `STRIPE_WEBHOOK_TOLERANCE_S`, in the same changeset

- **Where:** `lib/events.ts:44` and `:54`; documented as an empty knob at `.env.example:139`
  (and `:173` for `PORTAL_EVENT_RETENTION_DAYS`).
- **What:** `const LEASE_MS = Number(process.env.PORTAL_EVENT_LEASE_MS || 5 * 60_000)`. The `||`
  is inside `Number()`, so an unset or empty value is safe but any non-numeric value yields `NaN`.
  `lib/pay.ts:173-183` fixed precisely this shape for the tolerance knob eight lines of reasoning
  ago — "`5m` / `300s` / `five minutes` are all natural things to type" — and `.env.example:135-139`
  describes the lease as "in ms. Default 300000 (5 min)", which is an invitation to type `5m`.
  `PORTAL_EVENT_LEASE_MS=0` is also accepted as a literal zero.
- **MEASURED**, isolated harness, faithful transcription of `lib/events.ts:231-291`:

  | `PORTAL_EVENT_LEASE_MS` | LEASE_MS | 8 concurrent first claims | in-lease reclaim | completed reclaim |
  |---|---|---|---|---|
  | unset | 300000 | **1 winner of 8** | denied | denied, `isCompleted=true` → 200 |
  | `"5m"` | **NaN** | **8 winners of 8** | **granted** | denied |

  With `NaN`, `Date.now() - Date.parse(at) < NaN` is always false, so the lease check is disabled
  and the claim is a no-op — the exactly-once guarantee `portal_events` exists to provide is gone.
  On Postgres the same value reaches `('NaN' || ' milliseconds')::interval`, which I expect to
  raise `invalid input syntax for type interval`; `claimEvent` is not wrapped in a try/catch at
  `route.ts:104`, so that would be a 500 on every delivery — a total webhook outage from one
  typo, with no diagnostic. **I could not execute that leg** (see Not checked).
- **Why it is P3 and not higher:** on the file driver the damage is bounded by the record-level
  replay guard at `route.ts:194` (`doc.payment?.lastEventId === event.id`) and the corresponding
  guard in `applyRefund` at `:251`, both of which run under the store lock. Concurrent handlers
  do not double-apply. It requires operator misconfiguration of an optional knob.
- **Fix:** XS. Reuse the parse the same changeset already wrote:

  ```diff
  --- a/lib/events.ts
  +++ b/lib/events.ts
  -const RETENTION_DAYS = Number(process.env.PORTAL_EVENT_RETENTION_DAYS || 90);
  +const RETENTION_DAYS = finiteEnv(process.env.PORTAL_EVENT_RETENTION_DAYS, 90);
  -const LEASE_MS = Number(process.env.PORTAL_EVENT_LEASE_MS || 5 * 60_000);
  +const LEASE_MS = finiteEnv(process.env.PORTAL_EVENT_LEASE_MS, 5 * 60_000);
  +
  +/**
  + * Same defensive parse as STRIPE_WEBHOOK_TOLERANCE_S in lib/pay.ts, and for the
  + * same reason: these are security controls with a SILENT failure mode. `5m` is
  + * NaN, every comparison against NaN is false, and the lease stops existing.
  + */
  +function finiteEnv(raw: string | undefined, fallback: number): number {
  +  const n = Number(raw);
  +  return Number.isFinite(n) && n > 0 ? n : fallback;
  +}
  ```
- **Effort:** XS.

#### [P3-2] The 1 MB webhook cap bounds the declared length, not the body

- **Where:** `app/api/webhooks/stripe/route.ts:65-66` and `:73-74`.
- **What:** `Number(req.headers.get("content-length") || 0)` is `0` when the header is absent —
  which is what `Transfer-Encoding: chunked` produces. The request then reaches
  `await req.text()`, and Next.js App Router route handlers have no default body-size limit
  (`api.bodyParser.sizeLimit` is Pages Router only), so the whole stream is buffered before the
  post-read check at `:74` can reject it. On Vercel the platform's ~4.5 MB request cap masks it;
  self-hosted — which the README supports — it is unbounded, and the shared limiter in P2-1 lets
  300 of them per minute.
- **Fix:** XS. Stream-count instead of trusting the header.

  ```ts
  // Bound the READ, not the claim about it: content-length is absent on a
  // chunked request, and `req.text()` will happily buffer whatever arrives.
  const reader = req.body?.getReader();
  if (!reader) return new NextResponse("Empty", { status: 400 });
  const chunks: Uint8Array[] = [];
  let total = 0;
  for (;;) {
    const { done, value } = await reader.read();
    if (done) break;
    total += value.length;
    if (total > MAX_BODY_BYTES) { await reader.cancel(); return new NextResponse("Too large", { status: 413 }); }
    chunks.push(value);
  }
  const raw = Buffer.concat(chunks).toString("utf8");
  ```
- **Effort:** XS.

#### [P3-3] `PORTAL_TRUST_X_REAL_IP=1` is inert on its own, and `.env.example` does not say so

- **Where:** `lib/deliver.ts:233` (the `TRUSTED_PROXY_HOPS < 1` early return) versus `:273`
  (the `x-real-ip` branch); documented at `.env.example:128-132`.
- **What:** The `x-real-ip` branch sits *after* the zero-hops early return, so setting only
  `PORTAL_TRUST_X_REAL_IP=1` off Vercel changes nothing — `PORTAL_TRUSTED_PROXY_HOPS` must also
  be ≥ 1. The `.env.example` copy ("Set to 1 ONLY when a proxy you control (nginx, Caddy) writes
  it") never mentions the dependency, so an operator who fronts the app with nginx and sets the
  documented flag silently keeps the shared `"local"` bucket for every caller.
- **MEASURED** (`clientIpFrom` transcription, `x-real-ip: 9.9.9.9`):

  | config | result |
  |---|---|
  | default (off Vercel) | `local` — the P2-3 fix holding; was `9.9.9.9` pre-fix |
  | `PORTAL_TRUST_X_REAL_IP=1` alone | `local` — **the flag does nothing** |
  | `HOPS=1` alone | `local` |
  | `HOPS=1` + `TRUST_X_REAL_IP=1` | `9.9.9.9` — the intended behaviour |
  | `VERCEL=1`, `x-vercel-forwarded-for: 8.8.8.8` | `8.8.8.8` |

  Direction of failure is safe (stricter, one shared bucket) — this is a documentation defect,
  not a hole.
- **Fix:** XS. Either state the dependency in `.env.example`, or move the `x-real-ip` branch
  above the zero-hops return so the flag stands alone (it already carries its own explicit
  trust statement, which is the whole justification for the branch):

  ```diff
  +# Requires PORTAL_TRUSTED_PROXY_HOPS >= 1 as well — the hop check runs first,
  +# and with 0 hops NO forwarding header is consulted, this one included.
   PORTAL_TRUST_X_REAL_IP=
  ```
- **Effort:** XS.

#### [P3-4] `db/schema.sql` still documents the claim as permanent and `on conflict do nothing`

- **Where:** `db/schema.sql:73-95` (the `portal_events` comment block).
- **What:** The comment describes "`on conflict do nothing returning id`" and says a row with a
  null `completed_at` is "an event that was taken and never applied." The code is now
  `on conflict do update ... where ... returning id` with a five-minute lease, so an incomplete
  row younger than the lease is a *normal in-flight* event, not a fault. The comment mentions
  neither the lease nor `PORTAL_EVENT_LEASE_MS`. An operator reading `schema.sql` during an
  incident would conclude a stranded event needs manual intervention when it self-heals, and
  would not know the takeover window exists.
- **Why it matters more than usual here:** the morning P1-1 finding cited this exact file for
  documented-invariant drift ("a documented invariant with no reader is worse than none, because
  it is trusted"). The remediation added the reader (`strandedEvents()`, and the red band in
  `SystemStatus.tsx` — both of which I verified are real and correctly gated behind
  `isAdmin()` at `app/admin/page.tsx:21` before `SystemStatus` renders at `:28`) and left the
  prose describing the old mechanism.
- **Fix:** XS — rewrite the comment to describe the lease, and name the env var.
- **Effort:** XS.

## Verdict on each of the ten claimed fixes

| # | Claim | Verdict |
|---|---|---|
| **P1-1** | Webhook claim is a lease; `isCompleted` splits 200 from 500; `notifyPaid` outside the claim; `strandedEvents()` + red band | **HOLDS** (code), **WEAKENED** (test + config) |
| **P1-2** | `normalize()` defaults `signable`/`payable` to `false`; `setDocFlags` admin action | **HOLDS** |
| **P2-1** | Server-minted `mintViewToken`/`readViewToken`; `SignatureAudit.ip` nullable; conditional certificate copy | **HOLDS** (code), regression test is vacuous — see P2-3 |
| **P2-2** | Both suites check `STRIPE_WEBHOOK_SECRET`; negative webhook assertions tightened to `400` | **HOLDS**, but the suites carry two *new* false-green checks — see P2-3 |
| **P2-3** | `x-real-ip` gated behind `PORTAL_TRUST_X_REAL_IP=1` | **HOLDS** (measured) |
| **P2-4** | No-op accept returns `unchanged:true`; 12/hr per-client notify budget, `payment` exempt | **BROKEN** — see P2-2 and P1-1 |
| **P3-1** | Tolerance parse is `Number.isFinite(t) && t > 0 ? t : 300` | **HOLDS**, did not generalize — see P3-1 |
| **P3-2** | `pruneEvents()` awaited | **HOLDS** |
| **P3-3** | 1 MB content-length cap + shared `rateLimit("stripe-webhook", 300, 60s)` | **BROKEN** — the limiter introduced P1-1 and P2-1; the cap is bypassable (P3-2) |
| **P3-4** | Underpayment holds at `processing` with an UNDERPAID alert | **HOLDS** |

**Detail on the two "HOLDS with a caveat" rows.**

*P1-1.* The mechanism is sound on both drivers. The SQL is genuinely atomic: `ON CONFLICT DO
UPDATE ... WHERE` evaluates the predicate against the existing row inside one statement, a
concurrent conflicting inserter blocks until the first commits and then re-evaluates against the
updated tuple, and when the WHERE fails no row is updated so `RETURNING` yields nothing and
`rows.length === 1` is false. A completed row matches no branch and is never reclaimable. The
file driver reproduces the same guarantees — **measured**: 1 winner of 8 concurrent first claims,
1 winner of 6 concurrent expired-lease takeovers, in-lease reclaim denied with `isCompleted=false`
(→ 500, correct), completed reclaim denied with `isCompleted=true` (→ 200, correct), ancient
completed row never reclaimable. The promise-chain serialization in `withLocalLedger` holds.
No permanent-retry storm: a losing claim on an incomplete event returns 500, but the lease
guarantees a later attempt takes it over, so the 500 is self-limiting. Two residuals, neither a
finding on its own: (a) a process that dies between `mutate` and `completeEvent` leaves the doc
correctly marked paid, but the retry's `handle()` returns `null` at the record-level replay guard
and **`notifyPaid` never fires for that payment** — the money is recorded, the alert is not;
(b) `strandedEvents()` on the file driver goes through `withLocalLedger`, which writes the ledger
back on every read, so rendering `/admin` is a write. Both bounded, both worth one line in the
next changeset.

*P2-1.* Forgery is closed (HMAC under `PORTAL_SECRET`), cross-document replay is closed
(`p.doc !== docId` at `lib/auth.ts:155`), the `t: "v"` discriminator **is** checked in both
directions, and expiry degrades to `now` — i.e. zero time under review, the conservative
direction, exactly as claimed. There is no adversarial gain from replaying an old same-doc token
(the page genuinely was open). The one residual: `audit.ip` is still **signer-controllable** in
the self-hosted `HOPS>=1` mode — measured, a single-entry `X-Forwarded-For: 1.2.3.4` resolves to
`1.2.3.4`, survives `capturedIp()` because it is not one of the three sentinels, and is printed
on the certificate under "IP address" with the "from where" clause asserted. A disputing client
can therefore still put a false address on their own certificate. On Vercel it is genuine.
Cheapest fix: only treat an address as evidence when it came from `x-vercel-forwarded-for` or
from a chain with at least one trusted hop *and* a corroborating header — or add an explicit
`PORTAL_IP_IS_EVIDENCE` gate distinct from the rate-limit trust setting.

## What the fixes newly broke

1. **`rateLimit("stripe-webhook", 300, 60_000)` (P3-3) created P1-1.** The 60-second window is
   ten times shorter than anything previously in the app, and `pgRateLimit`'s prune uses the
   caller's window against every bucket. It converted a dormant SQL sloppiness into an
   unauthenticated reset primitive against the admin lockout and the notify budget.
2. **The same limiter created P2-1** — a shared, pre-verification bucket on the money path.
3. **P2-4's no-op guard does not cover the transition it was written for**, and its backstop
   (the notify budget) starves `signature`.
4. **The remediation's own tests regressed the standard the 2026-08-17 pass set.** That pass
   removed its guard, rebuilt, and confirmed the check failed. This one added a vacuous
   assertion for P2-1, left the P1-1 takeover and the P1-2 default untested, and put two blind
   surfaces in the anonymous sweep.
5. **`db/schema.sql`'s `portal_events` comment now describes a mechanism the code abandoned** —
   the same doc-drift class the P1-1 finding raised against that file.

Nothing else regressed. The App Router data-boundary class specifically **holds**: both new
segments (`app/portal/paperwork/[docId]/sign/page.tsx:29-30` and
`.../certificate/page.tsx:31-32`) call `currentClient()` as the first statement and handle `null`
themselves before `params` is awaited or any record is touched — verified by reading, alongside
all five pre-existing `/portal` pages and both `/admin` pages, which still lead with their own
check. `SystemStatus` is `async` now and reads `portal_events`, and it renders only inside
`app/admin/page.tsx` behind `if (!(await isAdmin())) notFound();`. No layout is load-bearing
anywhere. `setDocFlags` (`app/admin/actions.ts:448-463`) goes through `withClient` → `requireAdmin`
as its first act, and its guards (`!!d.file || !!d.terms`, `!d.signature`, `amountUsd > 0`) are
correct. `normalize()` is the sole read seam for both drivers (`store-file.ts:47`,
`store-pg.ts:58/67`) and nothing else anywhere reconstructs either flag — grepped across every
`.ts`/`.tsx`/`.mjs`/`.sql`. No new dependencies were added by this 1606-line changeset.

## Not checked

- **The Postgres driver was never executed.** No throwaway Postgres or Docker is available on
  this box and the real Neon projects are out of bounds by instruction. Both Postgres-side
  claims — P1-1's unscoped-prune reset and P3-1's `'NaN milliseconds'::interval` error — are
  **source-verified plus reasoned from documented PostgreSQL semantics, not runtime-proven**.
  P1-1's repro is five lines against a scratch database and should be run before the fix is
  called landed: insert 10 rows with `bucket='admin-login:x'`, wait 61 s, call `rateLimit` with
  `windowMs = 60000` on any other bucket, then count the `admin-login:x` rows. I expect zero.
- **The live Stripe API.** No keys in this environment. `stripe listen` + `stripe trigger` before
  go-live remains outstanding from the morning pass.
- **The suites were not run.** Running `smoke-flows.mjs` needs a built server, and building writes
  `.next/`; I chose not to disturb the tree under review. Every suite finding above is from
  reading both files end to end, which is what the brief asked for.
- **`npm audit` / Dependabot.** `auctus-portal` has no GitHub remote configured that I probed, and
  the changeset adds zero dependencies. `next` is still `^15.5.0` with the lockfile pinned at
  15.5.23 — already tracked from 2026-08-17.
- **The 1970-timestamp exploit against the *pre-fix* code.** I did not reconstruct the old
  `SignForm` to confirm the vacuous test would have passed against it. The reasoning is
  structural (the request body carries no `viewedAt` on any signable request) and I am confident,
  but it is inference, not measurement.
- **Header-injection on `notifyOperator`'s `reply_to`.** `subjectFor` strips CR/LF from the
  headline; `reply_to: event.client.email` is operator-authored, and `bodyFor` is plain text
  only. I read it and found nothing, but I did not fuzz it.

## For Vision (knowledge-gap topics)

- Shared rate-limit tables and window confusion: why a limiter's prune must be scoped to the
  bucket it was called for, how a data-modifying CTE in Postgres executes regardless of whether
  the outer query reads it, and why introducing one short-window bucket can silently shorten every
  other window in the system  [ultron auctus-site 2026-08-22 P1]
- Writing a regression test that can actually fail: negative-testing a security fix by reverting
  the guard and confirming the check goes red, and how to spot an assertion that passes
  identically against the vulnerable code it was written to catch  [ultron auctus-site 2026-08-22 P2]

## Next pass

1. **Re-verify P1-1's fix against a real Postgres.** This is the third consecutive audit on this
   surface where the Postgres path is the production path and the only unverified one. A
   throwaway local Postgres (or a Neon branch that is explicitly not `auctus-portal-verify` or
   `Auctus-Portal`) would close it permanently and make `smoke-flows.mjs` green on the pg driver
   instead of permanently red at `:401`, which is its own slow-acting problem: a gate that cannot
   pass on the production configuration is a gate that gets ignored.
2. **Write the missing 2026-08-22 payments+signing brief, or correct the five ledger citations
   that point at it.** Five entries currently cite a file that does not exist.
3. **Then a live Stripe pass** — `stripe listen` + `stripe trigger` against a preview deploy,
   covering the takeover path with a real delivery schedule rather than a forged one.

## Proposed security-ledger lines

To be appended under `## Open risks` by the parent agent, with Kenneth's go-ahead. Ultron did not
write them.

```
- 2026-08-22 | auctus-portal (working tree, remediation re-verify) | the NEW 60s webhook rate-limit window arms a pre-existing UNSCOPED delete in pgRateLimit — one unauthenticated POST resets EVERY rate limit in the app | open | P1, TOP FINDING, gates deploy. store-pg.ts:154-158 prunes portal_rate_events with `where at < now() - $3` and NO `bucket = $1`, so the prune uses the CALLER's window against every bucket; PG runs a data-modifying CTE exactly once regardless of reference, and all sub-statements share one snapshot, so the calling request is unaffected and every SUBSEQUENT request to any other bucket sees the pruned table. Latent until today: the previous shortest window was 10 min (longest 15), so worst case was 15->10. P3-3's new rateLimit("stripe-webhook",300,60_000) at webhooks/stripe/route.ts:67 is 10x shorter than anything that existed, sits on the only route needing no cookie/signature/body, and fires BEFORE verifyWebhook at :78. DEFEATS TWO SHIPPED CONTROLS: (1) the 2026-08-17 P2-2 admin brute-force lockout, 10/15min -> 10/min = ~590 guesses/hr vs a designed 40/hr, a 15x amplification against the single key that opens every client record — failClosed does not help, the limiter is being told the attempts never happened; (2) TODAY's P2-4 notify budget, 12/hr -> 12/min = ~720 sends/hr, WORSE than the ~420/hr the original finding measured, and resettable by a stranger rather than only the client. Also resets the magic-link per-address (5/15min) and per-IP (20/15min) limits. pg driver only (the production driver); localRateLimit is per-key and its >500-key sweep has the same shape but is hard to reach when clientIpFrom collapses to "local". Fix XS: add `bucket = $1` to the prune, plus a bounded global sweep on a FIXED horizon (not the caller's window) on the same awaited housekeeping seam as pruneEvents(). NOT RUNTIME-PROVEN — no throwaway Postgres available; repro is 5 lines. Brief: JARVIS/wiki/raw/agents/ultron/2026-08-22-auctus-portal-remediation-reverify.md
- 2026-08-22 | auctus-portal (working tree) | the Stripe webhook rate limit is a SHARED bucket keyed on a literal string and checked BEFORE signature verification — unauthenticated DoS on the only path that records a payment | open | P2, introduced by the P3-3 remediation. route.ts:65-71: rateLimit("stripe-webhook",300,60_000), no IP, no caller discriminator, no secret required to consume it. 300 req/min is trivially generated against a guessable public path; every request beyond that in the sliding window 429s, genuine Stripe deliveries included. Stripe treats 429 as a failed delivery and backs off; a sustained flood keeps it saturated until the retry window closes and the endpoint is disabled. This is the exact failure the morning P1-1 was written to eliminate, reached through a different door — and WORSE in one respect: no claim is ever taken, so the new strandedEvents() band in SystemStatus shows clean. Fix XS: bound the body, verify, THEN rate-limit only what verified — an attacker can still burn HMACs over <=1MB, which is far cheaper to lose than the bucket gating real Stripe traffic. Brief: 2026-08-22-auctus-portal-remediation-reverify.md
- 2026-08-22 | auctus-portal (working tree) | P2-4 BROKEN: the no-op guard misses the transition it was written for, and the notify budget is one bucket that starves the signature alert | open | P2. (1) deliverables/[id]/route.ts:73-76 computes nextState then discards it for the changes branch — `&& action === "accept"` means only accept->accept is guarded. The attack the finding named is the ALTERNATING flip (accepted -> changes_requested -> accepted), which never hits the guard because each request's target differs from the current state; changes->changes is unguarded too. Every one still calls notifyOperator at the 40-per-10-min route ceiling. (2) notify.ts:89-96 keys the 12/hr budget on client id ALONE and exempts only kind==="payment". `signature` is NOT exempt, so a client burns 12 slots with deliverable flips in ~12 requests (seconds), then signs an agreement and the ESIGN execution notification at sign/[docId]/route.ts:172-177 is suppressed for an hour with nothing but a console.warn — Kenneth learns of a legally-operative, irreversible act only by opening /admin, the exact "suggestion box not a channel" condition notify.ts exists to end. Compounds with the P1 above, which resets the budget once a minute from outside. Fix XS: drop the `&& action === "accept"`; exempt `signature` alongside `payment`; make the remaining budget PER-KIND (`notify:${clientId}:${kind}`) so a chatty kind cannot starve a quiet important one. Brief: 2026-08-22-auctus-portal-remediation-reverify.md
- 2026-08-22 | auctus-portal (working tree) | the remediation's OWN tests: two checks pass for reasons unrelated to what they assert, and the P1-1 lease takeover has zero coverage | open | P2, same class as the P2-2 finding it was written to close. (1) smoke-flows.mjs:276-279 asserts a client-supplied timestamp cannot reach the audit trail via `!JSON.stringify(doc.signature).includes("1970")` — but `doc` comes from the request at :211-221 whose body has NO viewedAt field and no "1970" anywhere; the only request carrying viewedAt (:250-260) sends a CURRENT date against an ALREADY-SIGNED doc, which short-circuits at route.ts:61 and is not the record read. Passes byte-identically against pre-fix code. (2) smoke.mjs:461-508 anonymous canary sweep flags only bodies containing the canary/email/"Smoke Test Co"; two of its 22 surfaces are byte streams — /api/deliverables/<id>/files/<fid> returns 4096 random bytes behind %PDF-1.7 (no marker) and /api/files/<signDocId> 404s because that fixture has file:null — so the sweep is structurally incapable of catching a leak on either, and would stay green if their auth were removed (both ARE correctly gated; this is a test defect). (3) smoke-flows.mjs:400-430 tests only the IN-LEASE branch; the EXPIRED-lease takeover — the half that recovers the money — is never driven, so a regression to a permanent claim reproduces the original P1 and passes the whole suite. Its comment at :409 claims `at` is "backdated past the lease"; the code sets it to now. Also untested: normalize()'s deny-by-default (both suites seed signable/payable EXPLICITLY), the P2-4 no-op guard, the notify budget, the content-length cap, the view token's docId binding. The 2026-08-17 pass negative-tested its P0 guard by removing it and watching the check fail; that discipline was not carried here. Fix S: put the 1970 probe on a real signing request against an unsigned doc; put the canary INSIDE docBytes; add the takeover arm and a legacy-doc-renders-no-buttons assertion. Brief: 2026-08-22-auctus-portal-remediation-reverify.md
- 2026-08-22 | auctus-portal (working tree) | PORTAL_EVENT_LEASE_MS repeats verbatim the NaN parse bug that P3-1 closed for STRIPE_WEBHOOK_TOLERANCE_S, in the same changeset | open | P3. events.ts:44,54 use `Number(process.env.X || default)` with the `||` INSIDE Number(), so unset/empty is safe but any non-numeric value is NaN — while pay.ts:173-183 fixed exactly this shape for the tolerance knob in the same diff, reasoning that "5m / 300s / five minutes are all natural things to type". .env.example:139 ships PORTAL_EVENT_LEASE_MS as an empty documented knob described "in ms. Default 300000 (5 min)"; :173 does the same for PORTAL_EVENT_RETENTION_DAYS. `=0` is also accepted literally. MEASURED on a faithful transcription of events.ts:231-291: unset -> LEASE_MS 300000, 1 winner of 8 concurrent first claims, in-lease reclaim denied, completed never reclaimable; PORTAL_EVENT_LEASE_MS="5m" -> LEASE_MS NaN, 8 WINNERS OF 8, in-lease reclaim GRANTED — the lease check is disabled and the claim is a no-op. Bounded on the file driver by the record-level replay guard (route.ts:194 and :251 under the store lock), which is why this is P3 not higher. On PG the same value reaches `('NaN' || ' milliseconds')::interval`, expected to raise invalid-input-syntax; claimEvent is NOT wrapped at route.ts:104, so that is a 500 on every delivery = total webhook outage from one typo — REASONED, NOT EXECUTED (no Postgres available). Fix XS: a shared finiteEnv() helper, the parse pay.ts already has. Brief: 2026-08-22-auctus-portal-remediation-reverify.md
- 2026-08-22 | auctus-portal (working tree) | three P3 residuals on the remediated surface | open | P3 batch, backlog. (1) The 1MB webhook cap bounds the DECLARED length only: route.ts:65 reads content-length, absent on Transfer-Encoding: chunked, so the request reaches `await req.text()` at :73 and Next App Router route handlers have no default body-size limit (api.bodyParser.sizeLimit is Pages Router only) — the whole stream is buffered before the post-read check at :74 can reject it. Vercel's ~4.5MB platform cap masks it; self-hosted (README-supported) it is unbounded, and the shared limiter allows 300/min of them. Fix XS: stream-count via req.body.getReader() and cancel past the cap. (2) PORTAL_TRUST_X_REAL_IP=1 is INERT without PORTAL_TRUSTED_PROXY_HOPS>=1 — deliver.ts:233's zero-hops early return precedes the x-real-ip branch at :273 — and .env.example:128-132 never says so, so an operator behind nginx who sets the documented flag silently keeps the shared bucket. MEASURED: default -> local (P2-3 fix HOLDING, was 9.9.9.9 pre-fix); TRUST_X_REAL_IP=1 alone -> local; HOPS=1 + TRUST=1 -> 9.9.9.9. Fails safe (stricter); documentation defect. Fix XS. (3) db/schema.sql:73-95 still documents `on conflict do nothing` and a permanent claim, and never mentions the lease or PORTAL_EVENT_LEASE_MS — so an operator reading it during an incident treats a self-healing in-flight row as a fault. This is the same file the morning P1-1 cited for documented-invariant drift; the remediation added the reader (strandedEvents() + the SystemStatus red band, both verified real and correctly gated behind isAdmin() at admin/page.tsx:21) and left the prose describing the abandoned mechanism. Fix XS. Brief: 2026-08-22-auctus-portal-remediation-reverify.md
- 2026-08-22 | auctus-portal (working tree, remediation re-verify) | SEVEN of the ten remediations VERIFIED HOLDING; the App Router data-boundary class holds app-wide on the new segments | watch | no action; recorded so the next pass does not re-derive it. HOLDS: P1-1 lease mechanism (SQL genuinely atomic — ON CONFLICT DO UPDATE ... WHERE evaluates against the existing row inside one statement, a conflicting concurrent inserter blocks then re-evaluates against the updated tuple, a failed WHERE yields no RETURNING row, a completed row matches no branch; file driver MEASURED equivalent: 1 winner of 8 concurrent first claims, 1 of 6 concurrent expired-lease takeovers, in-lease denied with isCompleted=false -> 500, completed denied with isCompleted=true -> 200, ancient completed never reclaimable; the 500-on-incomplete is self-limiting because the lease guarantees a later takeover). P1-2 (normalize() is the SOLE read seam for both drivers, store-file.ts:47 + store-pg.ts:58/67; grepped every ts/tsx/mjs/sql — NOTHING else reconstructs either flag; setDocFlags at admin/actions.ts:448-463 is gated by withClient -> requireAdmin as its first act and its guards are correct; every other normalize() default is deny-or-neutral: acceptance "not_requested", signature null, payment null, notifiedAt raw.at). P2-1 code (forgery closed by HMAC, cross-doc replay closed by p.doc !== docId at auth.ts:155, the t:"v" discriminator IS checked both directions, expiry degrades to now = zero review time, the conservative direction). P2-3 (MEASURED, x-real-ip -> "local" by default off Vercel). P3-1 tolerance parse. P3-2 pruneEvents awaited at route.ts:147. P3-4 underpayment holds at processing with an UNDERPAID alert and payment-kind notifications are budget-exempt. APP ROUTER BOUNDARY HOLDS: both new segments (paperwork/[docId]/sign/page.tsx:29-30, .../certificate/page.tsx:31-32) call currentClient() as the FIRST statement and handle null themselves before params is awaited or any record is read; all five pre-existing /portal pages and both /admin pages still lead with their own check; no layout is load-bearing anywhere; SystemStatus is now async and reads portal_events but renders only inside admin/page.tsx behind isAdmin() -> notFound(). ZERO new dependencies in a 1606-line changeset (Stripe via raw REST, no SDK). TWO SMALL RESIDUALS, not findings: a process dying between mutate and completeEvent leaves the doc correctly paid but notifyPaid never fires for that payment (the retry's handle() returns null at the record-level replay guard); and strandedEvents() on the file driver goes through withLocalLedger, which writes the ledger back on every read, so rendering /admin is a write. Also: certificate audit.ip is still SIGNER-CONTROLLABLE in the self-hosted HOPS>=1 mode (MEASURED: single-entry X-Forwarded-For survives capturedIp() and prints under "IP address" with the "from where" clause asserted) — genuine on Vercel, forgeable off it. LEDGER GAP: all five 2026-08-22 entries cite wiki/raw/agents/ultron/2026-08-22-auctus-portal-payments-signing.md, which DOES NOT EXIST — that directory holds only the two 2026-07 revengine briefs. Brief: 2026-08-22-auctus-portal-remediation-reverify.md
```
