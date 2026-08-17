---
agent: ultron
mode: audit
surface: auctus-site
date: 2026-08-17
scope: auctus-portal @db604c6 — magic-link auth, session, gated file download, the new Postgres bytea doc driver, upload validation, admin surface, client-message rendering. Re-verified against @5c8e326 after remediation.
p0_count: 1
p1_count: 1
p2_count: 3
p3_count: 5
vision_topics: 2
reverified_at: 5c8e326
p0_open: 0
p1_open: 0
p2_open: 1
verdict: GO for Vercel (the stated target). P0-1/P1-1/P2-1/P2-2 all verified closed. One new P2 (P2-3) opened by the fix itself — x-vercel-forwarded-for is trusted with no check that the app is on Vercel, which re-opens the admin brute-force lockout on the non-Vercel deploy mode the README supports. Must land before running the portal anywhere but Vercel.
top_finding: RESOLVED at 5c8e326 — was: unauthenticated GET /admin and /admin/<clientId> returned HTTP 200 carrying every client's full engagement record (email, retainer, invoice amounts, doc ledger, complete message bodies) inside the RSC flight payload, because the admin pages never called isAdmin() and the layout gate does not stop the page segment rendering. Re-verified closed: 0 of 10 data markers across 4 anonymous probes.
---

# Auctus client portal: security audit — 2026-08-17

## Scope

Repo `C:\Users\lionelke\Downloads\auctus-portal`, own git repo, branch `master`, HEAD `db604c6`, working tree clean. Next.js 15.5.23 App Router, node runtime, no middleware.

**In scope, audited:**

1. Magic-link auth — `lib/auth.ts`, `lib/session.ts`, `app/api/auth/{request,verify,logout}/route.ts`, `app/access/page.tsx`, `components/{AccessConfirm,SignInForm}.tsx`
2. Gated file download — `app/api/files/[docId]/route.ts`, `getBlob` in `lib/blob.ts`
3. NEW: Postgres `bytea` doc driver — `lib/blob.ts`, `db/schema.sql`
4. Upload validation — `assertUploadable`, `safeName`, `localBlobPath`, allowlist + MIME map, call site in `app/admin/actions.ts`
5. Admin surface — `app/admin/{layout,page}.tsx`, `app/admin/[clientId]/page.tsx`, `app/admin/actions.ts`, `components/AdminLogin.tsx`, `app/api/admin/link/route.ts`
6. Client-message rendering — `components/MessageThread.tsx`, `app/portal/messages/page.tsx`

**Access / method used.** Static read of every handler in scope. Live differential probing against two local `next start` instances: the existing one on :3042 (Postgres driver, empty store — inconclusive, so superseded) and an **isolated instance on :3055** started with `PORTAL_DB_URL` unset and `PORTAL_DATA_DIR` pointed at a *scratchpad copy* of `data/clients.json`. Nothing in the portal repo was modified; nothing was written to Kenneth's Neon database; every probe was a GET. An admin cookie was minted locally (HMAC over the real `PORTAL_SECRET`) purely as the authenticated control arm of the differential.

Also run: `git log --all -p` secret scan across all 3 commits, client-bundle grep of `.next/static` for all five real secret values, lockfile-vs-`node_modules` version reconciliation.

**Explicitly excluded** (per brief, already tracked): transitive `postcss`/`sharp` npm-audit findings, the unset `PORTAL_MAIL_FROM` operational blocker, Neon free-tier 6h retention.

## Threat model

Not APTs. At this stage, three named adversaries:

**1. A curious or hostile person who has the portal URL and nothing else.** A prospect who followed "Client login" off `auctus.co`, a competitor, a former client, or a bot sweeping `portal.auctus.co` for `/admin`. Motivation: see who Auctus works with and what they pay. The README itself concedes `/admin` is security-by-obscurity ("Never linked from `auctus.co` — reach it directly"), so obscurity is the only thing standing between this adversary and the operator console. **This adversary is the one who wins in P0-1.**

**2. A real client of one engagement trying to reach another engagement's data.** Holds a legitimate session cookie. Motivation: idle curiosity, or competitive — two Auctus clients could plausibly be competitors in the same NJ/NY vertical. Attacks the `docId` in `/api/files/<docId>`, the client→doc→bytes chain, and any place a lookup key is not composite. This is the unrecoverable class for a consulting business holding signed agreements.

**3. Whoever receives a forwarded email.** Magic links land in corporate inboxes behind SafeLinks/Proofpoint scanners, get forwarded to assistants, and end up in ticket systems. Motivation: usually none — this is an accident vector, not a malicious one. Attacks token replay, prefetch burn, and link-as-credential.

## Findings

### P0 — fix before next deploy

#### [P0-1] Unauthenticated read of every client record via the admin pages — the layout is the only gate, and it does not stop the page from rendering

- **Where:** `app/admin/[clientId]/page.tsx:45-56` and `app/admin/page.tsx:12-14` (neither calls `isAdmin()`); gate lives only at `app/admin/layout.tsx:9`
- **Effort:** XS (two lines)

**What.** `AdminClientPage` calls `readStore()` (line 51) and renders the full client record. `AdminIndex` calls `readStore()` (line 13) and renders every client. **Neither page performs an authorization check.** The sole gate is `app/admin/layout.tsx:9`, which returns the login form *instead of* `{children}` when `isAdmin()` is false.

That does not work. In the App Router, the layout and the page are separate segments and the page segment still renders; its output is serialized into the RSC flight stream and shipped in the response body regardless of what the layout returned. Visually the anonymous caller sees a login form — but the client data is in the bytes.

**Verified, not inferred.** Isolated instance, real client record, **no cookie of any kind**:

```
# 1. Plain GET, no cookie — looks gated, isn't
curl http://127.0.0.1:3055/admin/demo-brokerage
  -> HTTP 200, 48,706 bytes
     login form present (1 hit "Admin key")   <- what a human sees
     "DEMO — Harbor Point Realty"  LEAKED
     "demo@example.com"            LEAKED
     contactName / outcome         LEAKED
     monthlyUsd (2000)             LEAKED
     "Services agreement"          LEAKED
     "Invoice #002 — month two"    LEAKED
     all 3 message bodies          LEAKED
  data sits inside the self.__next_f.push(...) flight payload

# 2. Same URL + `RSC: 1` — the clean version, login form not even present
curl -H 'RSC: 1' http://127.0.0.1:3055/admin/demo-brokerage
  -> HTTP 200, 39,444 bytes — same data, zero "Admin key" hits

# 3. The index — every client at once
curl -H 'RSC: 1' http://127.0.0.1:3055/admin
  -> HTTP 200, 9,265 bytes — company + email for all clients
```

Authenticated control arm returned 39,988 bytes of the same content, confirming the anonymous response is the real page render and not an error page.

**Precisely which data.** Company, contact name, **client login email**, engagement outcome, status, **monthly retainer**, next invoice date, every milestone and deliverable with titles/descriptions, the **full document ledger** (titles, kinds, statuses, `dueAt`, **invoice amounts**, and stored filenames when set), every meeting with notes, and **the complete client↔Kenneth message thread verbatim**. The one thing *not* exposed is document bytes — `/api/files/<docId>` anonymously returns `401 Unauthorized` (verified), because that route calls `currentClient()` itself.

**Does it cross clients?** It does far worse than cross clients — it needs no client at all. `/admin` enumerates every engagement to an anonymous caller.

**Is it reachable on Vercel?** Yes. The mechanism is React Server Component rendering, not a `next start` artifact — the same Next 15.5.23 renders both, and both admin pages carry `dynamic = "force-dynamic"` so there is no cache layer that would change the outcome. It is also driver-independent: the leak is in the render path, and `readStore()` returns the same `Store` from the file driver or Postgres. The reason the first probe on :3042 came back clean was only that its Postgres store is empty ("No clients yet"), not that it was gated. **Do not read that empty-store result as safety.**

**Why it matters.** `portal.auctus.co/admin` is a guessable path on a subdomain that `auctus.co` publicly links to. One unauthenticated GET returns Kenneth's whole client book — who Auctus works with, what each pays, and the private message thread with each of them. For a consulting business whose clients expect confidentiality, that is contract-breaching disclosure, and it is discoverable by an opportunistic scanner with no skill required. This is the finding that must not survive the day.

**Fix.** Authorize in the page, not the layout. Next's own guidance is that layouts are not an auth boundary; the README already states this principle for Server Actions ("being rendered behind the admin layout guards nothing on its own") — it just was not applied to the page render.

```ts
// app/admin/[clientId]/page.tsx — add the import and make it the first statement
import { isAdmin } from "@/lib/session";
import { notFound } from "next/navigation";

export default async function AdminClientPage({ params }: { params: Promise<{ clientId: string }> }) {
  if (!(await isAdmin())) notFound();      // <- add. notFound(), not a redirect:
                                           //    it renders nothing and reveals nothing.
  const { clientId } = await params;
  const store = await readStore();
  ...
```

```ts
// app/admin/page.tsx — same, first statement in AdminIndex
import { isAdmin } from "@/lib/session";
import { notFound } from "next/navigation";

export default async function AdminIndex() {
  if (!(await isAdmin())) notFound();      // <- add, BEFORE readStore()
  const store = await readStore();
  ...
```

The check must sit **before `readStore()`**, so an unauthorized render never loads the data it could leak. Keep the layout check too — it is what gives Kenneth the login form.

**Re-verify after the fix** by re-running probe 2 above; `RSC: 1` with no cookie must return zero hits for the client's email and message bodies.

**Structural hardening worth doing in the same pass** (belt, not the fix): the portal side already gets this right — `app/portal/layout.tsx` redirects *and* every child page independently calls `currentClient()`. Verified anonymously: `/portal`, `/portal/paperwork`, `/portal/messages`, `/portal/timeline` all return `307` on plain GET and leak nothing on the `RSC: 1` path. The admin side is the only place the per-page check is missing. Mirroring the portal's pattern closes the class, not just the instance.

### P1 — fix this week

#### [P1-1] Rotating `PORTAL_ADMIN_KEY` does not invalidate outstanding admin sessions — the documented recovery path from an admin compromise does nothing

- **Where:** `lib/auth.ts:124-131` (`mintAdmin` / `readAdmin`)
- **Effort:** XS

**What.** The admin cookie is `{ t: "a", exp }` HMAC'd with `PORTAL_SECRET`. It carries **no binding to `PORTAL_ADMIN_KEY`**, and `readAdmin()` checks only the signature, the expiry, and `t === "a"`. The admin key is used exactly once — at login, in `adminKeyMatches` — and never again. So the key that gates the console is not the key that sustains a session.

**Verified.** The isolated :3055 instance was started with `PORTAL_ADMIN_KEY=testadminkey1234567890`. An admin cookie minted from `PORTAL_SECRET` alone — never having seen that key — was accepted: HTTP 200, zero login-form hits, the full operator console including the "New client" form.

**Why it matters.** This is the incident-response path out of P0-1. If Kenneth concludes the admin console was reached, the intuitive and documented remediation is to rotate `PORTAL_ADMIN_KEY` in Vercel and redeploy. That changes nothing for anyone already holding a cookie — they keep full read/write on every client record for up to the remaining 12 hours, across a redeploy, with no way to see them or evict them. The only lever that actually revokes is rotating `PORTAL_SECRET`, which is undocumented for this purpose and has the side effect of signing out **every client** (14-day cookies) and invalidating every outstanding magic link.

Note the asymmetry: client sessions got this right. `currentClient()` re-reads the record and compares `sessionEpoch`, so **Revoke all sessions** genuinely kills every device. The admin session has no equivalent.

**Fix.** Bind the admin cookie to the key it was issued against, so rotating the key invalidates the cookie:

```ts
// lib/auth.ts
import crypto from "crypto";

/** Short fingerprint of the configured admin key — changes the moment the key does. */
function adminKeyFingerprint(): string {
  const k = adminKey();
  if (!k) return "";
  return crypto.createHash("sha256").update(k).digest("base64url").slice(0, 16);
}

export function mintAdmin(): string {
  return mint({ t: "a", akf: adminKeyFingerprint(), exp: Date.now() + ADMIN_TTL_MS });
}

export function readAdmin(token: string | undefined): boolean {
  const p = verify<Payload & { t?: string; akf?: string }>(token);
  if (!p || p.t !== "a") return false;
  const expected = adminKeyFingerprint();
  // No key configured, or a key that no longer matches the one this cookie was
  // minted against -> the cookie is dead. Rotation now actually revokes.
  if (!expected || p.akf !== expected) return false;
  return true;
}
```

Rotating `PORTAL_ADMIN_KEY` then evicts every admin session on the next request, and it costs Kenneth one re-login. Document it in the README's auth table as the admin revocation lever, next to **Revoke all sessions** for clients.

### P2 — fix this month

#### [P2-1] `clientIp()` trusts the leftmost `X-Forwarded-For`, so the per-IP rate limit is bypassed by a header, and the limiter table takes attacker-controlled keys

- **Where:** `lib/deliver.ts:148-152`
- **Effort:** XS

**What.** `clientIp()` reads `X-Forwarded-For` and returns `fwd.split(",")[0].trim()` — the **leftmost** entry. On a proxied deployment the leftmost entry is the value the *client* supplied; the platform appends the real address to the right of it. So the caller chooses their own rate-limit bucket.

**Verified**, three arms against the live instance:

| Test | Result |
|---|---|
| Fixed email, rotating XFF | `200 200 200 200 200 429 429 429` — per-**email** limit holds at 5 |
| Rotating email, fixed XFF | 20×`200` then `429` — per-**IP** limit works when XFF is honest |
| Rotating email, **rotating XFF** | **24/24 `200`** — per-IP limit fully evaded |

**Why it matters.** Two effects, both bounded but real. First, the per-IP budget (20/15min on request, 30/15min on verify, 30/10min on messages) stops existing as a control. The per-address limit still holds, and that is the one guarding a specific client's inbox, so this is not an inbox-flooding hole — it is the loss of the broad abuse ceiling. Second, and less obvious: on the Postgres driver every call inserts a row into `portal_rate_events` with `bucket` set to the attacker-supplied string (`store-pg.ts:165-168`, `bucket text not null` with no length bound). An attacker rotating the header writes unbounded distinct rows into Neon at request rate — storage and index growth on a free tier, pruned only by the 15-minute window sweep.

**Fix.** On Vercel, `x-real-ip` is set by the platform and is not client-supplied; the right general rule is to count trusted hops from the right, never read from the left.

```ts
// lib/deliver.ts
export function clientIp(req: Request): string {
  // x-real-ip is set by the platform (Vercel) and is not caller-controlled.
  // Prefer it outright. Never trust the LEFTMOST x-forwarded-for entry: the
  // proxy appends the true address on the right, so the left is whatever the
  // caller typed.
  const real = req.headers.get("x-real-ip");
  if (real) return real.trim();

  const fwd = req.headers.get("x-forwarded-for");
  if (fwd) {
    const parts = fwd.split(",").map((s) => s.trim()).filter(Boolean);
    // Rightmost = appended by the hop closest to us.
    if (parts.length) return parts[parts.length - 1];
  }
  return "local";
}
```

Also bound the bucket key so a hostile value cannot bloat the table — `key.slice(0, 100)` at the top of `rateLimit`, or `bucket varchar(120)` in the schema.

#### [P2-2] No brute-force protection on the admin login, and the accepted key floor is 16 characters

- **Where:** `app/admin/actions.ts:78-90` (`adminLogin`), floor at `lib/auth.ts:35-38`
- **Effort:** S

**What.** `adminLogin` is a Server Action — a public POST endpoint — and it calls no rate limiter, records no failure count, and imposes no lockout or backoff. Every other public entry point in this app is limited (`/api/auth/request`, `/api/auth/verify`, `/api/messages`); the one guarding the entire client book is not. `adminKey()` accepts anything ≥ 16 characters.

**Why it matters.** If Kenneth uses the README's generated 18 random bytes (144 bits), online brute force is irrelevant and this stays theoretical. The risk is that nothing *enforces* that. A 16-character human-chosen key — the kind that gets typed in under deploy pressure — is guessable at unlimited attempts-per-second against a single-factor gate whose reward is every client's data. The floor and the missing limiter are the same weakness from two directions. `.env.local` currently holds a 24-character key, consistent with the generator; that is a fact about today's config, not a control.

**Fix.** Rate-limit the action and raise the floor:

```ts
// app/admin/actions.ts
import { headers } from "next/headers";
import { clientIp, rateLimit } from "@/lib/deliver";

export async function adminLogin(_prev: string | null, fd: FormData): Promise<string | null> {
  if (!adminKey()) return "PORTAL_ADMIN_KEY is not set (needs at least 32 characters).";

  // A Server Action is a public POST. This gate protects every client record —
  // it gets the tightest budget in the app.
  const h = await headers();
  const ip = clientIp(new Request("http://local", { headers: h }));
  if (!(await rateLimit(`admin:${ip}`, 5, 15 * 60_000))) {
    return "Too many attempts. Wait 15 minutes.";
  }

  const submitted = str(fd, "key", 256);
  if (!submitted || !adminKeyMatches(submitted)) return "Wrong key.";
  ...
```

```ts
// lib/auth.ts — 16 chars is not a credential for this blast radius
export function adminKey(): string | null {
  const k = process.env.PORTAL_ADMIN_KEY;
  return k && k.length >= 32 ? k : null;
}
```

Fix P2-1 first or the limiter key is spoofable. The README already tells Kenneth to generate 18 random bytes (24 base64url chars) — raising the floor to 32 means regenerating with `randomBytes(24)`; update the README snippet in the same edit so the documented command satisfies the new floor.

### P3 — backlog

#### [P3-1] The rate limiter fails open on any Postgres error
`lib/deliver.ts:117-127` returns `true` when `pgRateLimit` throws. Deliberate and documented (availability over enforcement), and the security property that matters — single-use, 20-minute tokens — does not depend on it. Worth recording rather than fixing: the pool is `max: 3` (`lib/db.ts:50`), so induced pool exhaustion is a plausible way to switch limiting off entirely, and the blast radius is magic-link email to a real client's inbox. Accept, but log at `warn` with a counter so it is visible if it ever becomes the steady state.

#### [P3-2] `addDoc`'s manual `file` field bypasses `safeName` and the extension allowlist
`app/admin/actions.ts:301` sets `file = str(fd, "file", 200).replace(/[\\/]/g, "")` with no `safeName()` and no `assertUploadable()`. Admin-only and bounded — separators are stripped so `..` can climb exactly one level and `path.basename()` in `localBlobPath` stops the rest; the Postgres and Supabase drivers key/encode the value so neither is reachable. It does let a doc record name a `.html`, which then leans entirely on `attachment` + `nosniff` rather than the allowlist. Fix: run it through `safeName()` and `assertUploadable(name, 1)`.

#### [P3-3] CSP allows `'unsafe-inline'` scripts, and no HSTS header is set
`next.config.ts:23` — `script-src 'self' 'unsafe-inline'` is required by Next's bootstrap without a nonce, and it defeats CSP as an XSS backstop. No XSS sink was found (see false positives), so this is depth, not an active hole. Separately there is no `Strict-Transport-Security` header; Vercel does not add one to custom domains by default. Add `{ key: "Strict-Transport-Security", value: "max-age=63072000; includeSubDomains; preload" }` to the same header block — one line, and the portal is https-only anyway.

#### [P3-4] `adminKeyMatches` leaks the admin key's length
`lib/auth.ts:134-141` returns `false` on a length mismatch before reaching `timingSafeEqual`. Standard and mostly unavoidable, but it does hand an attacker the exact length for free. Hash both sides to a fixed width first (`sha256`) and compare the digests, which makes the comparison length-independent.

#### [P3-5] Login-CSRF on `/api/auth/verify`
The route takes the token from the body and sets a session cookie with no Origin check or state parameter. Someone holding their own valid magic link can force a victim's browser to POST it, silently placing the victim in the attacker's engagement. Impact is low here — the victim would be viewing the attacker's own data, and the only write available is posting a message into that attacker's thread — but it is confusing rather than harmless. Fix: check `Origin` against `PORTAL_BASE_URL` on the verify route and reject a mismatch.

## Verified clean — properties that hold under adversarial testing

Recorded because the brief asked for them specifically, and because a claim tested and held is worth as much as a finding.

**Magic link, end to end** (live, real token minted through `/api/admin/link`):

- `GET /access?token=…` does **not** burn the token — returns 200 and the token still verifies afterwards. The mail-scanner-prefetch defense is real.
- `POST /api/auth/verify` #1 → 200. Replay of the same token → **401**. The single-use burn holds, and it happens inside the same `mutate()` that mints the session (`verify/route.ts:36-48`), which is a genuine serialized read-modify-write in both drivers — an in-process promise chain on file (`store-file.ts:66-77`), a transaction-scoped `pg_advisory_xact_lock` on Postgres (`db.ts:81-95`). Two simultaneous submissions cannot both win.
- Cookie attributes exactly as claimed: `Secure; HttpOnly; SameSite=lax; Max-Age=1209600` (14 days).
- **No email enumeration:** known and unknown addresses both return `200 {"ok":true}`, byte-identical.
- **Epoch revocation works:** a correctly-signed session carrying a stale `epoch` is rejected (307). `currentClient()` re-reads the record rather than trusting the cookie beyond the id.
- **Signature verification order is correct.** `verify()` (`auth.ts:57-78`) computes the HMAC over the raw body string and runs `timingSafeEqual` **before** any `JSON.parse` or field access. No claim is trusted pre-verification, and a tampered signature is rejected (307). Malformed base64url cannot help: the signature covers the encoded string, so a decode variant has no valid signature.
- **No token type-confusion.** The `t` discriminator is enforced on every read path. A magic token replayed as a session cookie → rejected (307). A session token replayed as the admin cookie → rejected (login form rendered). Both credentials are keyed on the same `PORTAL_SECRET`, and the discriminator is what makes that safe.
- `PORTAL_SECRET` under 32 chars throws rather than defaulting (`auth.ts:23-33`); `PORTAL_BASE_URL` unset in production throws rather than trusting `Host` (`urls.ts:13-15`). Both verified by read.

**File download chain** — could not be broken. With a valid session: own `docId` whose `file` is null → 404; random UUID → 404; a stored filename passed as a `docId` → 404; encoded traversal → 404. Anonymously → **401**. The chain is `session → client.docs.find(d => d.id === docId) → getBlob(client.id, doc.file)`: the docId is only ever matched inside the session-resolved client's own record, and the blob read is keyed on the composite `(client_id, stored)` where both halves come from that record. There is no path where a `docId` reaches the blob table, and no path where `client_id` is caller-influenced. Bytes are proxied, never redirected — the session is the credential, not the URL. The `db/schema.sql` claim about `portal_doc_blobs` not weakening the one-row-per-client model **holds as written**.

**Upload validation.** `safeName` (`blob.ts:83-93`) strips separators before `basename`, collapses dot-runs, whitelists `[A-Za-z0-9._-]`, and trims leading/trailing dots and dashes — `"..\..\.."` reduces to a harmless stem as documented. The extension survives sanitization by design, and `assertUploadable` then rejects anything outside the allowlist, so `.html` and `.svg` are refused outright with `attachment` + `nosniff` as second and third layers. `assertUploadable` runs at both the call site (`actions.ts:295`, on `upload.size` before `arrayBuffer()`) and again inside `putBlob` (`blob.ts:157`). The `Date.now()` storage-key prefix is a collision guard, not a security control, and is not relied on as one.

**Client-message rendering.** Zero `dangerouslySetInnerHTML`, `innerHTML`, `eval`, or `new Function` anywhere in `app/`, `components/`, `lib/`, or `scripts/`. `MessageThread.tsx:88-90` renders `{m.body}` as a React text child. Plain text as claimed.

**Every Server Action re-checks admin auth — claim verified per-action, not in aggregate.** All 17 exported actions in `app/admin/actions.ts` gate correctly: `createClient` and `addDoc` call `requireAdmin()` as their first statement; the other 14 mutations route through `withClient()`, which calls `requireAdmin()` before touching the store; `adminLogin` is the intentional public entry point. No action is reachable without the check. **This is exactly the discipline the page components are missing (P0-1)** — the actions got it right and the pages did not.

**CSRF on Server Actions.** Covered twice over: Next 15 verifies Origin/Host on action requests, and both cookies are `SameSite=Lax`, which blocks cross-site POST. No gap found.

**Secrets and supply chain.** `.env.local` is untracked and covered by `.gitignore` (`.env`, `.env.local`, `.env*.local`); `data/` is gitignored so client records and paperwork cannot enter version control. `git log --all -p` across all 3 commits: no secret — every hit is an empty placeholder in `.env.example` or a `postgresql://...` doc string. Client bundle boundary is clean: all five real values from `.env.local` (`PORTAL_SECRET`, `PORTAL_ADMIN_KEY`, `PORTAL_DB_URL`, `RESEND_API_KEY`, `PORTAL_BASE_URL`) grep to **zero** hits across `.next/static`. The one apparent hit for the string `PORTAL_ADMIN_KEY` in `admin/layout-*.js` is the input placeholder text in `AdminLogin.tsx:22`, not a value. No `NEXT_PUBLIC_` anywhere; no `process.env` in any `"use client"` component. `next` resolves to **15.5.23** in both `package-lock.json` and `node_modules` — no caret drift, past CVE-2025-29927, and no middleware for it to apply to. Lockfile v3 with integrity hashes, official registry.

## Ruled out — checked, not exploitable

- **`getBlob` pooled-buffer over-read.** Not present. `blob.ts:211` is `new Uint8Array(bytes.buffer, bytes.byteOffset, bytes.byteLength)`, which is the correct form. Demonstrated the difference directly against a pooled Buffer holding a neighbouring row's bytes: the actual expression yields 8 bytes and leaks nothing; the naive `new Uint8Array(bytes.buffer)` yields **8192** bytes and does leak the neighbour. The code is on the right side of that line, and the comment at `blob.ts:140-141` explaining the wrap is accurate.
- **Cross-client file read via a guessed or stolen `docId`.** Not reachable — see the file-download chain above. The README's and schema's claims survive adversarial probing.
- **Path traversal through `safeName` / `localBlobPath` / the Supabase object key.** Not reachable on any of the three drivers.
- **Magic-token ↔ session-token ↔ admin-token replay** despite the shared `PORTAL_SECRET`. Blocked by the `t` discriminator, verified live on both directions.
- **Empty-store "clean" result on :3042.** Explicitly *not* evidence of safety — that instance's Postgres store has no clients, which is why the P0 probe came back quiet there. Recorded so nobody re-runs it and concludes the surface is fine.

## Not checked

- **Live Vercel deployment.** Nothing is deployed yet; all runtime testing was against local `next start`. P0-1's reachability on Vercel is argued from the mechanism (RSC segment rendering, `force-dynamic`, identical Next build) rather than observed on the platform. **Re-run the P0-1 probe against the Vercel preview URL before promoting** — it is a two-command check and it is the one result worth confirming on the real host.
- **The Postgres driver end-to-end with real data.** The live Neon store is empty, and seeding it would have meant writing to Kenneth's database. Every driver-specific claim (composite-key blob read, advisory-lock serialization, `portal_rate_events` growth) is from code reading plus the file-driver equivalent, not a live Postgres round-trip. The `npm run smoke` suite covers this path and should be run against the preview.
- **Supabase Storage driver.** No `SUPABASE_URL`/`SUPABASE_SERVICE_ROLE_KEY` configured, so that branch was read but never executed. Bucket privacy (`npm run storage:init` refusing a public bucket) is unverified.
- **`scripts/` operator tooling** (`smoke.mjs`, `db-push.mjs`, `db-import.mjs`, `sync-from-jarvis.mjs`, `seed.mjs`) — out of the stated scope. `sync-from-jarvis.mjs` reads the JARVIS repo and deserves its own pass, since it is the one script that crosses the repo boundary the README exists to maintain.
- **The `blobDriver()` / `blobTarget()` duplication** the README flags at `scripts/lib.mjs`. Not diffed. It is a correctness footgun (a script writing where the app will not look), not a security boundary, but it should be reconciled before the paperwork flow is trusted.
- **Operational, not security, noted in passing:** `MAX_BYTES` is 25 MB but Next's Server Action `bodySizeLimit` defaults to **1 MB** and is not raised in `next.config.ts`. Uploads between 1 and 25 MB will fail at the framework before reaching `assertUploadable`. Signed agreements routinely exceed 1 MB. This also means the 25 MB memory-buffering concern is moot in practice.

## For Vision (knowledge-gap topics)

Both root causes are missing mental models rather than slips — P0-1 in particular is a correct principle (stated verbatim in the README for Server Actions) that was not recognized as applying to page renders, which is exactly the shape of a model gap.

- How authorization boundaries actually work in the Next.js App Router: why a layout is not an auth gate, how RSC flight payloads can carry a segment's rendered output into a response the layout appears to have blocked, and why the check belongs in the page/data-access layer  [ultron auctus-portal 2026-08-17 P0]
- Deriving a trustworthy client IP behind a reverse proxy or CDN: why the leftmost `X-Forwarded-For` entry is attacker-controlled, the trusted-hop counting rule, and what this means for any rate limit or abuse control keyed on IP  [ultron auctus-portal 2026-08-17 P2]

## Next pass

1. **Re-audit after the P0-1 and P1-1 fixes** — both are XS, and the P0-1 fix needs its probe re-run to confirm (`RSC: 1`, no cookie, zero hits on client email and message bodies) rather than assumed.
2. **Audit `scripts/sync-from-jarvis.mjs`** as its own surface. It is the only code that reaches into the JARVIS repo, and the entire justification for the portal being a separate repo is that JARVIS content must not reach the portal's build host.
3. **Run the full audit against the Vercel preview once deployed**, with `PORTAL_DB_URL` live and a seeded second client — that unlocks the one thing this pass could not do: a real two-client cross-tenant test of the file chain against Postgres, rather than a one-client store plus code reading.

---

# Re-verification pass — 2026-08-17, against `5c8e326`

Fixes for all four findings were committed at `5c8e326` (7 files, +273/−21). Rebuilt from source first — the running build predated the fix — then re-ran the original harness against an isolated `next start` on :3055 (file driver, scratchpad copy of `clients.json`, `PORTAL_ADMIN_KEY=auctus-test-admin-key-2026`). Repo untouched: `git status` clean at `5c8e326` throughout.

**Verdict: P0-1 CLOSED. P1-1 CLOSED. P2-2 CLOSED (with one honest gap). P2-1 CLOSED for the Vercel target but NOT for the non-Vercel deploy mode the README supports — one new P2 opened below.**

## P0-1 — CLOSED

Original reproduction re-run verbatim, anonymous, zero cookies:

| Probe | Before | After |
|---|---|---|
| plain `GET /admin/demo-brokerage` | 200, **48,706 B**, all data | 200, **8,068 B** |
| `RSC: 1` `GET /admin/demo-brokerage` | 200, **39,444 B**, all data | 200, **4,486 B** |
| `RSC: 1` `GET /admin` | 200, **9,265 B**, every client | 200, **4,047 B** |
| plain `GET /admin` | — | 200, **7,540 B** |

Checked against **10 data markers** taken from the live record (company, contactName, email, outcome, monthlyUsd, both doc titles, all three message bodies). **All four responses: 0 of 10 present.** Not "the status changed" — the data is gone from the body.

**Does `notFound()` actually suppress the flight payload?** Yes, and structurally rather than incidentally. The remaining 8,068 bytes contain the login form (`Admin key`, `Operator console`, `Unlock` — rendered by the layout) plus the not-found boundary (`not be found`, `404`). A `__next_f.push` block is still present, as it is on every App Router page, but it carries none of the 10 markers. The reason is ordering: `notFound()` throws before `params` is awaited and before `readStore()` is called, so the client record is **never loaded into the render at all**. There is no data in scope for a boundary to accidentally serialize. That is the right shape of fix — it removes the data from the render rather than trying to suppress its output.

**No client-existence oracle.** Real vs fake `clientId` initially looked like an oracle (8,068 vs 8,080 bytes), but that was id length, not existence. Controlling for it: after normalizing the id out of both bodies, real and fake are **byte-identical at 8,034 chars**, and a fake-vs-fake control is identical too. The earlier 3-byte delta was `demo-brokerage` (14 chars) vs the 13-char fakes, echoed 3× in the router state tree. Anonymous callers cannot distinguish a real engagement id from a fabricated one.

## Are there other layout-as-gate routes? — audited, none left

Enumerated every layout and every page in the app:

- **3 layouts total.** `app/layout.tsx` (root, no gate, nothing to gate). `app/admin/layout.tsx` (login-form gate, now backed by per-page checks). `app/portal/layout.tsx` (`redirect()` gate, already backed by per-page `currentClient()`).
- **9 pages.** 8 of 9 now carry their own auth check. The one that does not — `app/access/page.tsx` — is the magic-link landing page and is intentionally public; it takes a token and consumes nothing on GET.

**The `/portal` `redirect()` reasoning, verified empirically rather than accepted.** All five portal routes, anonymous, both plain and `RSC: 1`, checked against 5 markers: `/portal`, `/portal/paperwork`, `/portal/messages`, `/portal/timeline`, `/portal/deliverables` → plain `307`, RSC `200`, **all clean, zero markers on every one**. Worth noting the RSC path returns `200` rather than `307` (the redirect is expressed inside the flight payload) — which is exactly the shape that made P0-1 dangerous, so it was right to insist on testing rather than reasoning. It leaks nothing because the portal pages independently resolve the session. `redirect()` throwing is the *secondary* reason it is safe; the per-page `currentClient()` is the load-bearing one.

## P1-1 — CLOSED

Minted 12 admin cookies with **valid outer signatures** (using the real `PORTAL_SECRET`) and replayed each against `/admin`. Only a correct fingerprint grants access:

| Cookie | Result |
|---|---|
| valid `kf` (control) | **GRANTED** |
| legacy cookie, no `kf` claim | rejected |
| `kf` from a different admin key | rejected |
| `kf: null` / `kf: 12345` / `kf: true` | rejected |
| `kf: [good]` (array) / `kf: {v:good}` (object) | rejected |
| `kf` truncated to 21 chars | rejected |
| `kf` extended (`good+"X"`) | rejected |
| valid `kf` but `t: "s"` | rejected |
| valid `kf`, expired | rejected |

Type-confusion is blocked by the `typeof p.kf !== "string"` guard; truncation and extension by the length check before `timingSafeEqual`; the `t` discriminator and expiry still hold independently.

**Rotation now genuinely revokes** — tested directly against `lib/auth.ts`: a cookie minted under key A reads `true` under key A, **`false` after rotating to key B**. That was the entire point of the finding.

**Domain separation is sound.** The fingerprint input is `"admin-key:" + key` HMAC'd under `PORTAL_SECRET`, while token bodies are base64url JSON (always starting `eyJ`). The two input spaces cannot collide, so the shared secret is not being used ambiguously. Truncation to 22 base64url chars (132 bits) is irrelevant to security here — an attacker who could find a colliding fingerprint still cannot forge the outer signature.

**Two caveats worth knowing, neither a vuln:**

1. **Rotation is not one-way.** The fingerprint is deterministic, so rotating A→B→A revives cookies minted under A, if any are still inside their 12-hour `exp`. Practically irrelevant, but it means rotation is "change the key and leave it changed," not a revocation event with a permanent record.
2. **A too-short key now locks the console out entirely, with a misleading message.** `ADMIN_KEY_MIN_LENGTH` rose 16 → 24, and `adminKey()` returns `null` below it, so `mintAdmin()` throws and `readAdmin()` returns `false`. Verified: a 16-char key is `REJECTED` and minting throws `"PORTAL_ADMIN_KEY is not set"` — which is wrong, it *is* set, just short. **If the production key is 16–23 chars, `/admin` becomes unreachable after this deploy.** The `.env.local` key is exactly 24, so Kenneth is fine — with zero margin. `randomBytes(18).toString("base64url")` produces exactly 24, so the documented generator meets the floor precisely. Worth widening that error string to say "or shorter than 24 characters."

## P2-1 — the core fix works; residual holes off-Vercel

Unit-tested `clientIpFrom` directly (function body asserted **byte-identical** to the committed `lib/deliver.ts`, 1,382 chars), `PORTAL_TRUSTED_PROXY_HOPS=1`:

| Headers | Returns | |
|---|---|---|
| `xff: 1.2.3.4, 203.0.113.9` | `203.0.113.9` | forged prefix correctly ignored |
| `xff: 6.6.6.6, 7.7.7.7, 203.0.113.9` | `203.0.113.9` | holds with 2 forged entries |
| `xff: <script>alert(1)</script>` | `unknown` | charset bound works |
| `xff:` 50 chars | `unknown` | length bound works |
| `xff: aaaa.bbbb.cccc` | `aaaa.bbbb.cccc` | passes the regex — bounded in shape, not cardinality |
| **`xff: 1.2.3.4` (single entry)** | **`1.2.3.4`** | **attacker-controlled when no proxy appends** |
| **`x-vercel-forwarded-for: 9.9.9.9`** | **`9.9.9.9`** | **trusted unconditionally** |
| **`x-vercel…: 9.9.9.9` + `xff: 1.1.1.1, 203.0.113.9`** | **`9.9.9.9`** | **overrides a legitimate chain** |

**The hop-counting is correct and the original bypass is closed on Vercel**, where a real proxy always appends. Confirmed end-to-end too: 26 requests with a fixed `X-Forwarded-For` → 20 allowed then 6× `429`, limit intact.

But on the :3055 instance (not behind Vercel), 26 requests with rotating headers: **`X-Forwarded-For` → 26/26 allowed; `X-Vercel-Forwarded-For` → 26/26 allowed.** Both evade. `X-Real-IP` correctly held (20 then 429) because it is only consulted after XFF, and `next start` supplies its own XFF from the socket peer.

### [P2-3] NEW — `x-vercel-forwarded-for` is trusted with no check that the app is on Vercel

- **Where:** `lib/deliver.ts`, `clientIpFrom` — the `x-vercel-forwarded-for` branch
- **Effort:** XS

`x-vercel-forwarded-for` is honored unconditionally **and takes precedence over everything else**, including a correctly-formed multi-hop `X-Forwarded-For`. On Vercel that is right: Vercel strips any client-supplied copy, so it is the most trustworthy source available. Anywhere else it is just a header the caller chose. The README explicitly supports a non-Vercel mode — file driver, "Local dev, or one long-lived box under a process manager" — and this is strictly worse than the pre-fix behaviour there, because an operator who correctly puts nginx or Cloudflare in front and gets a genuine XFF chain **still** loses to a forged `x-vercel-forwarded-for`.

**Why it matters more than a rate limit.** P2-2's admin brute-force lockout is keyed on this same function (`clientIpFrom(await headers())`) and is fail-**closed**. Off-Vercel, rotating either header hands an attacker a fresh 10-guess bucket per request — which re-opens P2-2 on that deployment mode. The lockout is now the only control standing between a guesser and every client record.

**Fix.** Gate the header on the deployment, using the signal the codebase already relies on (`components/SystemStatus.tsx` reads `process.env.VERCEL`):

```ts
// lib/deliver.ts, inside clientIpFrom
// Only meaningful ON Vercel, where the platform strips any client-supplied
// copy before setting its own. Anywhere else it is just a header the caller
// chose, and trusting it beats the x-forwarded-for hop counting below.
if (process.env.VERCEL) {
  const vercel = h.get("x-vercel-forwarded-for");
  if (vercel) return normalizeIp(vercel.split(",").pop());
}
```

Then make the trust assumption explicit rather than implicit, so a non-Vercel deploy fails loudly instead of silently: if `!process.env.VERCEL` and `PORTAL_TRUSTED_PROXY_HOPS` is unset, either default the hop count to `0` (treat `X-Forwarded-For` as untrusted and fall through to the socket peer) or surface it in `SystemStatus` the way the ephemeral-storage fault already is. The single-entry-XFF row in the table above is the same root cause: the default of 1 trusted hop silently assumes a proxy is present.

## P2-2 — CLOSED on the primitives, with one honest gap

Verified directly against the committed module:

- **Counting:** `rateLimit(key, 10, 15min)` called 14× → `..........LLLL`. Exactly 10 allowed, then locked.
- **`failClosed` semantics, against a simulated Postgres outage:** default path returns `true` (fails open — the client magic-link behaviour, deliberately preserved); `{ failClosed: true }` returns `false` (fails closed). Both log distinctly (`allowing:` / `denying:`). Correct in both directions, and the client path is genuinely unchanged.
- Counting **before** the key comparison is confirmed by reading the committed diff — a wrong guess costs an attempt.

**Not runtime-proven:** I could not drive the `adminLogin` Server Action end-to-end over HTTP. The action id recovered from the client chunk (`60e2006…`) was rejected by the server with *"Failed to find Server Action"* — a wire-format/encoding mismatch on my side, not a defect in the fix. So the lockout is verified at the primitive level and by code reading, **not** as a live 11th-attempt lockout through the real form. Treat it as the coordinator asked: code- and unit-verified, not end-to-end. The cheapest way to close this properly is a `scripts/smoke.mjs` case that drives the real form, which is also re-runnable in CI.

Also still true and unchanged: on the file driver `failClosed` is inert, because `localRateLimit` has no database to fail. It only bites on the Postgres path — which is the production path, so that is the right place for it.

## Re-verification summary

| Finding | Status |
|---|---|
| P0-1 unauthenticated admin data leak | **CLOSED** — verified, 0/10 markers across 4 probes, no existence oracle |
| P1-1 admin cookie survives key rotation | **CLOSED** — verified, 11/11 forgery variants rejected, rotation revokes |
| P2-1 leftmost-XFF spoofing | **CLOSED on Vercel** — hop counting correct; see P2-3 for the residue |
| P2-2 no admin brute-force lockout | **CLOSED** on counting + fail-closed primitives; end-to-end action not driven |
| **P2-3 `x-vercel-forwarded-for` trusted off-Vercel** | **OPEN — new** |

**Deploy verdict: GO for Vercel**, which is the stated target and where P2-3 does not bite. P2-3 must land before the portal is ever run anywhere else, and the P0-1 probe should still be re-run once against the Vercel preview — the mechanism argument is strong but it remains the one claim never observed on the real host.

