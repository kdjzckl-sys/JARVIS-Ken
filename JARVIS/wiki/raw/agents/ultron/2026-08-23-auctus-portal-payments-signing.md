---
agent: ultron
mode: audit
surface: auctus-portal
date: 2026-08-23
scope: "payments + signing on auctus-portal @ 4573f6b — the unaudited remediation 8ac53a0, plus 18dda81/1fe7da1/b01e67b/32fa27f/1caaa0c/78cfb8d"
p0_count: 1
p1_count: 1
p2_count: 1
p3_count: 1
vision_topics: 3
top_finding: "The Neon project named for production has no portal_events table, and claimEvent() is the one function in lib/events.ts with no error handling — arming Stripe turns every payment webhook into a silent 500 behind a green admin console."
---

# Auctus portal — payments + signing: security audit — 2026-08-23

## Scope

Third pass on this surface. Two prior audits ran 2026-08-22 (ten findings, then
nine more found *inside* those remediations). This pass targets the code that
closed the second round — commit `8ac53a0`, which has never itself been audited —
and sweeps the six commits landed since.

**In scope, read line by line:** `lib/pay.ts`, `lib/events.ts`, `lib/sign.ts`,
`lib/notify.ts`, `lib/db.ts`, `lib/urls.ts`, `lib/session.ts`, `lib/store-shape.ts`,
`lib/deliver.ts` (limiter + `clientIpFrom`), `lib/store-pg.ts` (the P1 prune fix),
`lib/auth.ts` (token primitives + view token), `app/api/webhooks/stripe/route.ts`,
`app/api/pay/[docId]/route.ts`, `app/api/sign/[docId]/route.ts`,
`app/api/deliverables/[id]/route.ts`, `components/SystemStatus.tsx`,
`app/admin/actions.ts` (`setDocFlags`), `scripts/seed.mjs`, `scripts/lib.mjs`,
`scripts/db-import.mjs`, `db/schema.sql`, `.gitignore`, `package.json`.

**Live, read-only verification performed:**
- Production HTTP probes against `portal.auctussystemsops.com` (GET only).
- Read-only SQL (table listing, `select count(*)`) against both Neon projects in
  Kenneth's org via the Neon MCP. Nothing written, nothing altered.

**Out of scope this pass:** magic-link auth core, file upload/download chain,
admin console gating, blob storage — covered by the 2026-08-17 verified-clean
baseline except where noted under "Next pass".

**Not re-derived** (ledger false positives, lines 238/240/242/244): drawn-PNG
data-URL XSS on the certificate, `refFromSession` colon split, `clientIpFrom`
shared-bucket DoS, `notify.ts` header injection / SSRF. All still correct as
recorded; the code behind each is unchanged.

### Two facts established before anything else

**1. `8ac53a0` IS LIVE IN PRODUCTION.** Not assumed — proved. Four API routes are
introduced by that commit and did not exist before it. A GET against a route that
exports only POST returns 405; a route that does not exist returns 404. All four
return 405:

```
GET /api/webhooks/stripe    -> 405
GET /api/sign/probe         -> 405
GET /api/deliverables/probe -> 405
GET /api/pay/probe          -> 405
```

The unaudited remediation is deployed and serving. Any gap in it is exposed now,
not on the next deploy.

**2. Today's production Stripe state, as Kenneth confirmed minutes before this
audit:** `STRIPE_SECRET_KEY` and `STRIPE_WEBHOOK_SECRET` are both **absent**. So
`payDriver()` returns `manual`, no Pay button renders, and the webhook route
answers 500 "Webhook not configured" at line 79 before touching anything. Card
payment is unreachable. **Every payment finding below is ranked for the state
Kenneth is moving into — both keys set — and its dormancy today is stated
explicitly.**

## Threat model

Three adversaries that actually apply to a solo founder with a live client portal
and real invoices:

**The operator, at 1am.** Overwhelmingly the most likely source of loss on this
surface, and the one both P0-1 and P1-1 belong to. Kenneth is about to wire Stripe
against a production database whose schema he has not verified, from a box whose
`.env.local` points at a *different* database, running scripts whose safety guards
read a variable that describes his shell rather than his target. Nobody has to
attack anything.

**An authenticated client with time to waste.** Already through the magic link,
holds a valid session, and can reach `/api/deliverables`, `/api/messages`,
`/api/sign` and `/api/pay` as often as the limiters allow. Motive is annoyance or
curiosity, not profit. This is P2-1's actor: he cannot move money, but he can
exhaust a shared external resource and take a notification channel down with it.

**An anonymous scanner hitting `/api/webhooks/stripe`.** The only unauthenticated
write path in the app. He cannot forge a signature. What he *can* do is make the
route spend work — and the body cap and the below-verification placement of the
limiter were both put there for him by the previous pass, and both hold. He is now
a non-event, which is worth saying: two passes moved him from "can reset the admin
brute-force lockout" to "burns some HMAC CPU."

## Findings

### P0 — fix before next deploy

#### [P0-1] `portal_events` does not exist in the Neon project named for production, and the one function that writes to it has no error handling — arming Stripe records zero payments behind a green admin console

- **Where:** `lib/events.ts:94-116` (`claimEvent`, no try/catch) ·
  `app/api/webhooks/stripe/route.ts:138` (called outside any try) ·
  `lib/events.ts:221-224` + `components/SystemStatus.tsx:34,104` (the monitoring
  that is supposed to catch exactly this) · Neon project `Auctus-Portal`
  (`lively-star-52853674`)

- **What:** Two independent defects that combine into total, silent payment loss.

  *The missing table.* `portal_events` was introduced by `8ac53a0`'s
  `db/schema.sql`. Verified by direct read of both Neon projects in Kenneth's org:

  | project | id | tables | clients |
  |---|---|---|---|
  | `Auctus-Portal` | `lively-star-52853674` | portal_clients, portal_doc_blobs, portal_links, portal_rate_events — **no portal_events** | 0 |
  | `auctus-portal-verify` | `red-mud-38959795` | the four above **plus portal_events** | 0 |

  `auctus-portal-verify` is the rig the previous pass ran `npm run db:push`
  against; its `portal_rate_events` still holds the 14 probe rows from
  2026-08-23 01:15 UTC. `.env.local`'s `PORTAL_DB_URL` points at that verify
  project (`ep-fancy-shape-avjiwyra-pooler.c-11.us-east-1.aws.neon.tech`), **not**
  at the project named for production. So the database that got migrated is the
  scratch one, and the project named `Auctus-Portal` is a schema generation behind
  the code that is currently live.

  *The unguarded write.* `claimEvent` is the **only** exported function in
  `lib/events.ts` without a try/catch. `isCompleted`, `completeEvent`,
  `releaseEvent`, `strandedEvents` and `pruneEvents` all have one. `db.ts:423-429`
  does not catch either, and neither does the call site at route line 138.

- **Why it matters:** Trace a genuine, correctly-signed
  `checkout.session.completed` the moment both Stripe keys are set:

  1. `hasWebhookSecret()` — passes (secret now set).
  2. `readBounded` — passes.
  3. `verifyWebhook` — **passes.** The money is real and Stripe has already
     collected it.
  4. `rateLimit("stripe-webhook", …)` — passes. Note `deliver.ts` catches Postgres
     errors here and **fails open**, so even this does not surface a database
     problem.
  5. `claimEvent` → `insert into portal_events …` → Postgres
     `relation "portal_events" does not exist` → uncaught → Next returns **500**.

  Stripe retries with exponential backoff for roughly three days, then stops and
  marks the event failed. Every card payment in that window is collected by Stripe
  and **never recorded in the portal**. The invoice still reads Due, and the
  client — who has a receipt — is told he owes money.

  Now the part that makes this a P0 rather than a P1: **nothing tells Kenneth.**
  The remediation that closed the original P1-1 built exactly one reconciliation
  signal — `strandedEvents()` → the red band in `SystemStatus`. That band lists
  rows in `portal_events` that were claimed and never completed. In this failure
  **no row is ever written**, so there is nothing to list; and `strandedEvents()`
  itself catches the same missing-table error at `events.ts:221-224` and returns
  `[]`. `notifyOperator` is never reached — the throw is upstream of route line
  174. `payHalfWired` (`SystemStatus.tsx:51`) will be false, because both keys
  *are* set. The admin console renders "Stripe Checkout ✓ / Webhook verified ✓"
  and a clean stranded band while 100% of payments go unrecorded.

  `SystemStatus`'s own docstring states its purpose: "a config that works
  perfectly in testing and silently does nothing in production… None of those
  error. That is what they have in common, and why they are all stated out loud
  here." It enumerates three such faults and misses the fourth — the schema being
  behind the code — which is both the most likely one right now and, on at least
  one of the two candidate databases, currently true.

  This is the fourth consecutive pass on this repo where the remediation carried a
  defect at least as serious as the finding it replaced, and the pattern is now
  specific enough to name: **the fix built a monitor for the failure it had just
  understood, and the monitor shares a dependency with the thing it monitors.**

- **Fix:** Two parts. Both required; neither is sufficient alone.

  *(a) Operational, before setting either Stripe key.* Establish which connection
  string Vercel actually holds, then migrate **that** database:

  ```
  # with PORTAL_DB_URL set to the PRODUCTION value, not .env.local's
  npm run db:push
  # then confirm:
  #   select to_regclass('public.portal_events');   -- must not be null
  ```

  *(b) Code — make the fault loud instead of silent.* Two edits.

  In `app/api/webhooks/stripe/route.ts`, wrap the claim so a storage fault is
  distinguishable from a duplicate and actually reaches Kenneth:

  ```ts
  let claimed: boolean;
  try {
    claimed = await claimEvent(event.id, event.type);
  } catch (e) {
    // The ledger cannot be written. Stripe MUST come back — but a 500 alone is
    // invisible, and this is the one fault that leaves nothing behind to find
    // later: no claim row, so the stranded-events band stays clean.
    console.error("[portal] event ledger unavailable:", (e as Error).message);
    await notifyOperator({
      kind: "payment",            // exempt from the per-client budget
      client: /* system/null-client variant */ SYSTEM_CLIENT,
      headline: `WEBHOOK LEDGER DOWN — ${event.type} ${event.id} not recorded`,
      detail: `claimEvent threw: ${(e as Error).message}\nCheck portal_events exists on this deployment's PORTAL_DB_URL.`,
    }).catch(() => undefined);
    return new NextResponse("Ledger unavailable", { status: 500 });
  }
  ```

  In `components/SystemStatus.tsx`, add the schema check to the panel whose whole
  job is stating silent config faults out loud:

  ```ts
  // Cheap, one round trip. The schema being behind the code is the fourth
  // silent-config fault and the only one this panel could not see.
  const schemaOk = hasDb()
    ? (
        await query<{ t: string | null }>(
          `select to_regclass('public.portal_events')::text as t`,
        ).catch(() => [{ t: null }])
      )[0]?.t !== null
    : true;
  ```

  rendered above the stranded band:

  ```tsx
  {!schemaOk && (
    <p className="rounded-lg border border-[var(--risk)] px-4 py-3 text-xs leading-relaxed text-[var(--risk)]">
      <strong>The database is behind this build.</strong> portal_events is
      missing, so every Stripe webhook will fail and no payment can be recorded.
      Run <strong>npm run db:push</strong> against this deployment&apos;s
      PORTAL_DB_URL before enabling payments.
    </p>
  )}
  ```

- **Effort:** S — (a) is one command plus one query; (b) is ~25 lines.

- **Dormancy:** Not reachable today. Both Stripe keys are absent, so the route
  returns 500 at line 79 before any of this runs. It arms the moment
  `STRIPE_SECRET_KEY` and `STRIPE_WEBHOOK_SECRET` are set — which is the next
  thing Kenneth is planning to do.

### P1 — fix this week

#### [P1-1] `npm run seed` writes demo data into whatever database `PORTAL_DB_URL` names; the "refuses to run in production" guard reads a variable that never describes the destination

- **Where:** `scripts/seed.mjs:29-38` · `scripts/lib.mjs:13-26` (`loadEnv`), `:41`
  (`usingDb`), `:124` (`readStore`), `:158` (`writeStore`) · `README.md:31` ·
  `scripts/db-import.mjs`

- **What:** The seed script opens with a stated guarantee:

  > "Refuses to run against a store that already has clients, and refuses to run
  > in production — demo data must never reach a real portal."

  Both guards are currently ineffective, and the first is structurally wrong.

  *Guard one, `NODE_ENV === "production"` (seed.mjs:29).* This describes the shell
  the script runs in. The destination is chosen by `PORTAL_DB_URL`. Verified:
  neither `.env.local` nor `.env.example` sets `NODE_ENV`, and plain
  `node scripts/*.mjs` does not set it either — so on Kenneth's box the guard is
  unconditionally false. Meanwhile `scripts/lib.mjs` `loadEnv()` explicitly loads
  `.env.local`, `usingDb()` returns true whenever `PORTAL_DB_URL` is present, and
  `readStore`/`writeStore` then talk to **Postgres**, not the local JSON file. The
  comment at `lib.mjs:34-38` says so in as many words: "these scripts follow
  whichever store the app is configured for."

  *Guard two, `store.clients.length > 0` (seed.mjs:35).* Verified by direct query:
  **both** Neon projects currently hold 0 clients. This guard is also open right
  now, against either target.

  *And it is a documented step.* `README.md:31`, in the quick start:
  `npm run seed   # optional: one clearly-labelled DEMO client`.

- **Why it matters:** The seeded record is not inert filler. `scripts/seed.mjs`
  writes a doc with `signable: true` (line 237), an invoice with `amountUsd: 2000`
  and `payable: true` (lines 275-285), and an executed signature whose SHA-256 is
  computed over the real terms text (lines 22-24, 43-45) precisely so the
  certificate renders `intact` rather than `altered`.

  So one documented command, run from Kenneth's own laptop with no unusual flags,
  writes into a live client-facing system: a fabricated $2,000 payable invoice, a
  document armed for e-signature, and an ESIGN certificate that verifies. Once
  Stripe is wired that invoice renders a working Pay button. If it lands in the
  same database as a real client's records it appears in `/admin` beside them.

  Related, same command family, worth one line: the local `data/clients.json` on
  this box already carries a demo client with three of Kenneth's real personal
  mailboxes in `altEmails`. That file is correctly gitignored and untracked
  (verified — `git ls-files data/` is empty), but `npm run db:import -- --go`
  exists specifically to copy the local store into Postgres and has no demo
  filter. The demo record and those addresses are one `--go` from production,
  where any of the three mailboxes could magic-link into it.

  The general shape is the one this repo keeps hitting and the ledger has now
  recorded three times: **a control that documents a protection it does not
  implement.** It is also the second instance of this exact variable: the
  2026-08-17 alt-ego P1-2 was an auth gate wrapped in
  `if (NODE_ENV === "production")` that silently downgraded identity when the var
  was unset. `NODE_ENV` is not a safety boundary.

- **Fix:** Gate on the destination, not the shell. In `scripts/seed.mjs`, replace
  lines 29-32:

  ```js
  import { blankClient, readStore, uid, usingDb, writeStore } from "./lib.mjs";

  // NODE_ENV describes the shell this script runs in. The DESTINATION is chosen
  // by PORTAL_DB_URL, and on this box that points at a live database — so the
  // old `NODE_ENV === "production"` check was unconditionally false exactly when
  // it mattered. Guard the thing that decides where the write lands.
  if (usingDb() && process.env.PORTAL_ALLOW_DB_SEED !== "1") {
    console.error(
      "PORTAL_DB_URL is set — seeding would write demo data into a real database.\n" +
      "Unset PORTAL_DB_URL to seed the local file store, or set PORTAL_ALLOW_DB_SEED=1\n" +
      "if you genuinely mean to seed this database.",
    );
    process.exit(1);
  }
  ```

  And in `scripts/db-import.mjs`, after the store is read, refuse demo records
  loudly rather than copying them silently:

  ```js
  const demo = clients.filter(
    (c) => c.id.startsWith("demo-") || /^DEMO\b/.test(c.company || ""),
  );
  if (demo.length && !process.argv.includes("--allow-demo")) {
    console.error(`Refusing to import ${demo.length} DEMO client(s): ${demo.map((c) => c.id).join(", ")}`);
    console.error("Remove them from the local store first, or pass --allow-demo.");
    process.exit(1);
  }
  ```

- **Effort:** XS — two guards, roughly 20 lines total.

- **Note on severity:** Not remotely exploitable. Ranked P1 on consequence and on
  the likelihood of the operator path, not on attacker reach: it is one documented
  command away from fabricated financial and e-signature records inside a
  production system, under a written guarantee that it cannot happen.

### P2 — fix this month

#### [P2-1] A client can still flip a deliverable indefinitely; the guard whose comment says it stops that does not, and the per-kind budget that *does* bound it sums to ~9x the mail provider's daily quota — taking the exempt payment and signature alerts down with it

- **Where:** `app/api/deliverables/[id]/route.ts:66-87` (the no-op guard) ·
  `lib/notify.ts:102-111` (per-kind budget and the exemptions)

- **What:** Two layers, and the gap is between them.

  *The guard does not implement its own comment.* Lines 68-78 name the attack
  precisely — "a client can flip accepted -> changes -> accepted indefinitely, and
  every flip mails Kenneth" — and the previous pass corrected it from
  `acceptance === nextState && action === "accept"` to guard "both directions."
  The shipped predicate is:

  ```ts
  if (deliverable.acceptance === nextState && sameFeedback) {
  ```

  In an **alternating** flip, `deliverable.acceptance` is never equal to
  `nextState` — that is what alternating means. The guard fires only on
  accept→accept and on changes→changes-with-identical-text. The alternating flip
  the comment names still passes through and still notifies, every time. The
  correction changed which no-op is caught; it did not reach the documented
  attack.

  *The budget bounds it, but not below the resource it protects.* What actually
  caps the flood is `notify.ts:105` — 12/hour per (client × kind). The previous
  pass split this into per-kind buckets so a deliverable flood could not starve the
  signature alert, and exempted `payment` and `signature` entirely because
  "neither is spammable." Both changes are correct as far as they go.

  The gap is the aggregate. Non-exempt kinds are `message`, `deliverable_accepted`
  and `deliverable_changes` — three buckets × 12/hour = **36 operator emails per
  hour from a single client**, all comfortably inside the route limits (40 sign-off
  actions and 30 messages per 10 minutes). Over a day that is 864 sends against a
  **Resend free tier of 100 per day**. One bored client exhausts the daily quota in
  under three hours.

- **Why it matters:** `notify.ts`'s own reasoning is that the resource being
  protected is the mail quota, not any one route — "the limit has to live where the
  sends converge rather than on each caller." The per-kind split moved the budget
  to the right place but sized each bucket independently, so the sum was never
  checked against the ceiling.

  The consequence lands exactly where the exemptions were meant to guarantee
  safety. `payment` and `signature` are exempt from the budget *so that they can
  never be dropped* — but exemption from an internal budget is not exemption from
  the provider's quota. Once Resend returns 429 for the day, a signature alert
  (the ESIGN execution of an agreement) and a payment alert (money landing) both
  fail at the provider, and `notifyOperator` swallows the rejection by design
  (`Promise.allSettled`, `console.error`, lines 126-131). The channel goes dark
  precisely when it matters — the failure mode the budget was introduced to
  prevent, reached one level up.

  Bounded, and that is why it is P2 and not P1: no money is mis-recorded (the
  webhook still writes the payment; only the alert is lost), nothing crosses a
  client boundary, and it needs an authenticated client choosing to be a nuisance.

- **Fix:** Two edits.

  Make the guard match its comment — `app/api/deliverables/[id]/route.ts`, after
  line 87. Bound the *rate* of state changes rather than trying to recognise the
  pattern:

  ```ts
  // The alternating flip is the documented attack and the predicate above cannot
  // see it: in an alternation, acceptance is never equal to nextState.
  if (!(await rateLimit(`signoff:${client.id}:${id}`, 6, 60 * 60_000))) {
    return NextResponse.json(
      { ok: false, error: "This deliverable has changed hands several times — message us instead." },
      { status: 429 },
    );
  }
  ```

  Add a global per-client send budget in `lib/notify.ts`, keeping the per-kind
  buckets (they solve a different problem — starvation between kinds):

  ```ts
  const EXEMPT: NotifyKind[] = ["payment", "signature"];
  if (!EXEMPT.includes(event.kind)) {
    // Per-KIND: stops one kind starving another.
    if (!(await rateLimit(`notify:${event.client.id}:${event.kind}`, 12, 60 * 60_000))) { /* … */ }
    // GLOBAL: the per-kind buckets sum to 36/hr across three kinds, ~864/day
    // against a 100/day Resend free tier — so the EXEMPT kinds could still be
    // starved at the PROVIDER even though nothing starves them here.
    // Budget the resource, not just the caller.
    if (!(await rateLimit(`notify:${event.client.id}:all`, 20, 60 * 60_000))) {
      console.warn(`[portal] notification suppressed (client global budget): ${event.kind}`);
      return;
    }
  }
  ```

- **Effort:** XS — two `rateLimit` calls.

### P3 — backlog

#### [P3-1] A partial Stripe refund silently leaves the invoice reading "paid"

- **Where:** `app/api/webhooks/stripe/route.ts:275-303` (`applyRefund`), line 287
- **What:** `const refunded = obj.refunded === true;` — on a Stripe `charge`
  object, `refunded` is true only for a **full** refund. A partial refund delivers
  `charge.refunded` with `refunded: false` and a non-zero `amount_refunded`. The
  handler then writes `lastEventId` and leaves `status` at `paid`, `doc.status` at
  `paid`, and `payable` false. No `amount_refunded` is recorded, and no operator
  notification fires — `applyRefund` returns void, so `handle()` returns null and
  `notifyPaid` is skipped.
- **Why it matters:** Money leaves the account and the portal keeps telling the
  client the invoice is settled in full. It is a records-accuracy defect on the
  money path, not an exploitable one — only Kenneth can issue a refund, and the
  Stripe dashboard stays authoritative. But this is a business that will issue a
  partial credit at some point, and the portal is the artifact the client reads.
- **Fix:** Read the amount, record it, and alert either way.
  ```ts
  const refundedCents = num(obj, "amount_refunded") ?? 0;
  const fully = obj.refunded === true;
  doc.payment = {
    ...doc.payment,
    status: fully ? "refunded" : doc.payment.status,
    refundedCents: refundedCents || null,   // add to the Payment type
    lastEventId: event.id,
  };
  ```
  and return a notification from `applyRefund` so a partial credit reaches
  Kenneth's inbox like every other money event.
- **Effort:** S — one type field, ~10 lines, plus a line on the doc row so the
  client sees the credit.
- **Dormancy:** Unreachable today (no Stripe keys); arms with the rest.

## Verified clean this pass

Stated so the next pass does not re-derive it. Each was checked against
`8ac53a0`'s code, not inherited from the prior baseline.

- **`18dda81` is layout-only.** Read the full diff: the sole change is the `<pre>`
  className, dropping `max-h-[28rem] overflow-auto`. `{payload.text}` is unchanged,
  the hash is still computed server-side by `signablePayload()` over the same
  bytes, and nothing about the submitted payload moved. The commit's evidentiary
  argument is sound and it strengthens the certificate's "time under review" claim
  rather than weakening it. **No security effect.**
- **Signature core.** `verify()` (`auth.ts:65-86`) is HMAC-SHA256, length-checked,
  `timingSafeEqual`, `exp` enforced, with a `t` discriminator each reader
  re-checks. `readViewToken` binds to `docId` and rejects a token minted for
  another document. `buildSignature` refuses on absent consent, on a `seenHash`
  mismatch against the server-recomputed hash, and on any drawn image that is not
  a base64 PNG under 300KB. The sign route re-checks `signature` under the store
  lock (`route.ts:136-142`), so a double submit returns the original certificate id
  rather than minting a second.
- **Webhook signature path.** Raw-body HMAC; multiple `v1` candidates accepted for
  secret rotation; `Number.isFinite` tolerance parse defaulting to 300s; timestamp
  checked in both directions. The limiter now sits **below** `verifyWebhook`
  (line 119) and the body cap counts bytes actually received rather than trusting
  `content-length` (`readBounded`, lines 60-76). Both prior-pass fixes confirmed in
  place.
- **The P1 prune fix holds.** `store-pg.ts:170-204`: the delete is scoped
  `where bucket = $1`, and the global sweep is a fixed `interval '1 day'` no caller
  can influence. `deliver.ts` `SWEEP_HORIZON_MS` is likewise fixed at one hour. The
  reset-switch class is closed.
- **Capability defaults deny.** `store-shape.ts:152-153` — `signable` and `payable`
  both `?? false`, no kind inference. `setDocFlags` (`actions.ts:448-464`) sits
  behind `withClient` → `requireAdmin()` and re-validates both flags against the
  doc's actual content.
- **No secrets in the client bundle.** Zero `NEXT_PUBLIC_*` anywhere in the repo.
  The only `process.env` reads under `components/` are in two server components
  (`SystemStatus`, `DeliveryStatus`) and neither renders a key value —
  `RESEND_API_KEY` is coerced to a boolean.
- **`data/` is untracked and gitignored** (`git ls-files data/` empty). Client
  records and uploaded paperwork have never been committed.
- **Production response headers are correct:** CSP with `frame-ancestors 'none'`
  plus `base-uri`/`form-action 'self'`; HSTS `max-age=63072000`;
  `X-Frame-Options: DENY`; `X-Content-Type-Options: nosniff`;
  `Referrer-Policy: strict-origin-when-cross-origin`; `Permissions-Policy` locking
  camera/mic/geolocation; `Cache-Control: private, no-store` on the portal shell.
- **`32fa27f`, `1caaa0c`, `78cfb8d`, `1fe7da1`, `4573f6b`** touch no money or
  signing logic. `32fa27f` and `78cfb8d` are env/README text; `1caaa0c` is two CSS
  scroll containers; `1fe7da1` changes a fallback marketing URL and README copy;
  `4573f6b` adds `templates/*.txt` — plain-text client documents that no code path
  loads (confirmed).

## Not checked

Stated honestly; none of these should be read as clean.

- **Which Neon project production actually uses.** The Vercel MCP token returns
  403 for this project ("scoped to a different project/team"), and Vercel exposes
  no environment *values* through any read API. I established that one candidate
  database lacks `portal_events` and that `.env.local` points at the other one — I
  could **not** establish which connection string is in Vercel. **Kenneth must
  resolve this by hand before setting the Stripe keys.** If production uses
  `Auctus-Portal`, P0-1 is live as written. If it uses `auctus-portal-verify`,
  P0-1's missing-table half is not live but a second problem is: production and the
  audit rig would be sharing a datastore, and P1-1's seed path points straight at
  it.
- **Whether the live portal holds any real client records.** Both Neon projects
  show `portal_clients` = **0 rows**. Either onboarding has not happened yet, or
  production points at a third database I cannot see. This bounds the blast radius
  of every finding above and I could not settle it.
- **The Stripe webhook end to end.** Never executed against a live signing secret,
  because none exists in production. Every payment finding is traced through code
  and confirmed against store/limiter behaviour, not observed on the wire.
- **No live probes of the authenticated surface.** This pass was read-and-propose:
  I did not drive a magic link, a signature, a sign-off, or a checkout against
  production. The previous pass's live probes ran against `auctus-portal-verify`
  and their results are inherited here, not re-run.
- **Dependency CVEs.** `npm audit` not run; no `gh` alert endpoints queried (the
  repo has no git remote, so Dependabot / code-scanning / secret-scanning are all
  unavailable, not "zero"). Four production dependencies (`next`, `pg`, `react`,
  `react-dom`), all caret-ranged. Worth a separate `/sweep`.
- **Resend account state.** The 100/day figure in P2-1 is the documented free-tier
  limit; I did not verify which plan the live `RESEND_API_KEY` belongs to. On a
  paid plan the quota-exhaustion half of P2-1 relaxes — the guard defect does not.
- **`git log -p -S` history scan for secrets.** Not run this pass; covered by the
  2026-08-17 baseline, and `8ac53a0` added no secret-bearing file.

## For Vision (knowledge-gap topics)

- How to make a web application fail loudly when its database schema is behind its deployed code — startup schema assertions, migration version tables, and why "the migration ran somewhere" is not a deploy gate  [ultron auctus-portal 2026-08-23 P0]
- Why NODE_ENV is not a safety boundary, and how to gate a destructive script on the destination it will write to rather than the environment it runs in — the second instance of this exact variable in Kenneth's stack after the alt-ego auth inversion  [ultron auctus-portal 2026-08-23 P1]
- Sizing layered rate limits against a hard external quota — how per-bucket budgets that are each individually correct sum above the downstream ceiling they exist to protect, and what an "exempt" class actually buys you  [ultron auctus-portal 2026-08-23 P2]

## Next pass

1. **Immediately after P0-1(a):** re-verify. Run
   `select to_regclass('public.portal_events')` against the production connection
   string, then send a Stripe CLI test event
   (`stripe trigger checkout.session.completed`) and confirm a row lands in
   `portal_events` with a non-null `completed_at`. That single check closes this.
2. **Get the Vercel token scoped to this project.** Three of the seven
   "not checked" items are blocked on it, and the answer to "which database is
   production" should not require inference from Neon compute counters.
3. **Then audit what this pass deliberately left alone:** the magic-link auth core
   and the file download chain as they stand at `4573f6b`. The 2026-08-17 baseline
   predates `8ac53a0`, which modified `lib/auth.ts` and `lib/deliver.ts` — so that
   baseline is inherited, not re-verified, and this repo's own record says
   inherited baselines on modified files are where the bugs are.
