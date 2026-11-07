---
agent: ultron
mode: audit
surface: other
date: 2026-11-06
scope: Keel v1 deploy gate (os/forge/ventures/keel/v1/) for everything after the 11-06 re-gate. Covers the v1.2 PWA (service worker, manifest, icons), Web Push (subscribe/test routes, sender, scheduler, payload copy), Connections (disconnect/revoke, re-consent clock), the angle changes (Permissions panel, triage role field, weekly_receipts) and the brand pass. Also covers migrations 20261106000200, 20261107000100 and 20261107000200 with their grants, the bundle secret scan, and headers/CSP on a production build. I re-ran the checks myself under PAUSE + preflight.
p0_count: 0
p1_count: 0
p2_count: 1
p3_count: 3
vision_topics: 1
top_finding: SHIP-WITH-FIXES. No P0/P1. Cannot-send, the service worker, push payloads, RLS and the bundle all hold, and I re-verified each one. One P2 is a deploy-path gap. The folder has no .vercelignore, so a `vercel deploy` from the CLI can upload .env.local (local VAPID private key, token key ring, cookie secret) and .keel-data/ (40 MB local PGlite) as deployment source. .gitignore only protects the Git path.
---

# Keel v1: deploy gate after v1.2 + angle + brand (2026-11-06)

Baselines: `os/forge/audits/2026-11-06-keel-v11-regate.md` (R-1..R-3), `v1/DEPLOY-PLAN.md`, `v1/DEPLOY-READY.md`,
`ANGLE-2026-11-06.md` and BUILDLOG 2026-11-06 (stark v1.2, angle 1-3, brand, ANVIL whole-tree verify). No git command was run, so
this is a check of the current working tree, not a diff. Nothing under `keel/v1/` was edited. My ad-hoc test and the scan script
live in the session scratchpad. I did not open `.keel-data` (I measured its size only) and did not print any `.env.local` value.
`docs/mobile-shipping-rules.md` covers Capacitor builds. Keel is a PWA with no native shell, so that checklist does not apply. The
web equivalents (SW, manifest, CSP, secrets in the shipped bundle) are covered below.

## Threat model

1. **A hostile inbound sender.** They shape mail, and therefore triage input, the new USER_AREAS role field and draft text. Their
   goal is a send, a redirected recipient, or mail content leaking somewhere new (a push payload, a cached page).
2. **Someone on the tester's phone, or a later user of a shared device.** They open the installed app after sign-out or offline
   and look for cached mail, or receive the previous user's pushes.
3. **A third party on the deploy path.** Vercel source storage, a push service (Apple/Google/Mozilla/Microsoft) reading payloads,
   or a holder of a copy of the DB or of `CRON_SECRET`.

## What I re-ran (preflight GO before every heavy step, free 1.53-2.07 GB, C: about 8.5 GB; render queue PAUSEd and PAUSE removed after each)

| Check | Result |
|---|---|
| `tsc --noEmit --incremental false` | **exit 0** |
| vitest, chunk 1: service-worker, pwa, notifications, connections, permissions, crypto-oauth, send-invariant, rls | **8 files, 100/100 green** |
| vitest, chunk 2: handoff, boundary, receipt, loops, injection | **5 files, 63/63 green** |
| `next build` (Next 15.5.28) | **green, 65 s**. Every page is dynamic (`ƒ`); only `/_not-found`, the manifest and the brand icons are static. |
| Bundle scan (my script; 67 files: `.next/static`, prerendered html/rsc/body/meta, `public/`) | **0 hits**: no value of 16+ characters from `.env.local` (9 checked, key-ring parts included), none of 12 secret names (including `NEXT_PUBLIC_`), no `sk-ant-`, PEM private key, `postgres://user:pass@` or `GOCSPX-` pattern, and no server tells in client chunks (`access_token_enc`, `withService`, `set local role`, `createCipheriv`, `web-push`). |
| `next start` on that build, curl | `/`, `/privacy`, `/settings`, `?_rsc=` → `private, no-cache, no-store`, nonce CSP (`strict-dynamic`, `object-src 'none'`, `base-uri 'none'`, `frame-ancestors 'none'`, `form-action 'self' https://accounts.google.com`), HSTS, XFO DENY, nosniff, no-referrer. `/sw.js` → `no-cache, no-store`, `application/javascript`, its own CSP. Cron with no bearer → 401; wrong bearer → 401. Push subscribe with no session → 401; cross-site → 403. Disconnect cross-site → 403. `GET /api/connections` with no session → 401. Server stopped after (port 3071 confirmed closed). |
| Ad-hoc PGlite sweep over the real migrations (scratchpad) | **5/5**. All 17 `keel.*` tables have RLS on. All 32 policies target `keel_user` only. PUBLIC holds no table privilege. For user B, each of notification_prefs, notification_log, weekly_receipts and push_subscriptions returned 0 rows of A's data; B's UPDATE and DELETE touched 0 rows; B's insert as A was refused. Writes outside the column grants are refused: `notification_log.kind/period_key` and `weekly_receipts` are immutable, and so is `google_connections.google_email`. `push_subscriptions.user_id` can't be reassigned. `sessions` is unreadable. |
| Mutants on a temp copy (`--only`) | **8/8 RED**: pw1 (page cached), pw2 (API cache-first), pw3 (deep link: any `/` path), pw7 (expired subscription sent to), pg1 (panel excess hardcoded false), pw9 (disconnect without run slot), pw12 (7-day clock never restarts), pw13 (RLS off on notification_prefs). |
| `npm audit --omit=dev` | **0** advisories (info through critical). |

**Claims vs the tree.** Every number I re-ran matches ANVIL's: tsc 0, build green, scan clean, PWA headers. I did not re-run the
other 126 mutants or the remaining 4 of the 22 test files (google-connector, personal, queue, calendar and others in BUILDLOG's
chunks). Those counts are ANVIL's, not mine.

## Verified in code

- **Cannot send.** It is unchanged and still structural. `GOOGLE_SCOPES` = openid, email, gmail.readonly, calendar.readonly. No
  `include_granted_scopes`. `scopeViolation` revokes on a missing or excess scope at the callback (`lib/auth/google.ts:216-219`)
  and on every refresh (`lib/connectors/google.ts:599-604`). The only outbound POSTs are Google's token and revoke endpoints,
  local Ollama, and web-push to allowlisted push hosts. The single `.perform(` is still behind the source gates. The new Permissions
  panel derives everything from stored scopes. `describeGrant.excess` reuses the callback's own `scopeViolation`
  (`lib/grant.ts:53`), so the panel and the refusal can't disagree (pg1 caught). The refresh path now stores Google's returned
  scopes (`coalesce`, pw11). `grant-copy.ts` is type-import only, so it is client-safe, and the build shows no server code in client chunks.
- **Service worker** (`public/sw.js`). Navigations are network-only, with a static offline shell (no script, no account text).
  `/api/*` and cross-origin requests are never intercepted. Only `/_next/static` (cache-first), icons and the manifest
  (stale-while-revalidate) are cached. Activate deletes `keel-data-v1`, the old queue copy. `keel:warm` refuses anything outside
  same-origin `/_next/static`. Scope `/`, `updateViaCache: "none"`, `sw.js` served no-store, `skipWaiting` + `clients.claim`: a
  fixed worker reaches devices on the next load. Sign-out and Delete everything unsubscribe push, delete `keel-*` caches, and send
  `Clear-Site-Data: "cache"`.
- **Push.** Payloads are counts only, built by code (`lib/push/notify.ts`, `schedule.ts`, `RECONNECT_PUSH`). There is no subject,
  name, address or quote, and each payload is encrypted to the subscription (RFC 8291). The SW clamps title, body and tag, and a click
  opens only the 6 allowlisted same-origin paths (pw3). Endpoints are allowlisted (https, port 443, no userinfo, FCM, Mozilla, Apple, WNS)
  at input AND re-checked before every send, so the SSRF surface stays bounded. Subscriptions are deleted on 404/410, on expiry
  (pw7) and after 5 consecutive 4xx. `VAPID_PRIVATE_KEY` is read only in `lib/push/sender.ts`. Only `VAPID_PUBLIC_KEY` reaches
  the client, as a request-time prop on `/settings`. Scheduled pushes claim the `notification_log` row before sending (pw6, per
  BUILDLOG).
- **Connections and re-consent.** Disconnect takes the run slot (pw9) and revokes the refresh token (or the access token) at Google.
  It then deletes the stored tokens and purges every body even when the revoke fails, and the UI says so. A callback restarts
  `consented_at` only when a new refresh token arrives (pw12). Linking is still by `sub` only. Delete everything wipes all 4 new
  tables (`WIPED_TABLES`, pw14 per BUILDLOG).
- **Migrations.** All three are new files, so applied ones were not edited. No `SECURITY DEFINER`. The update grants are column-scoped
  (`skipped_before_ms`/`skipped_at`, `consented_at`, the prefs columns, `notification_log.delivered`), and weekly_receipts has
  no UPDATE at all. The schema-wide sweep above proves the runtime behavior.
- **Triage role field (angle 2).** The role labels go inside the untrusted fence as a numbered list. The output enum is code-built
  `"none","1".."n"`, and `roleFromTriage` drops anything else. A hostile label can mis-file an email into a tab. It cannot reach a
  recipient, a send, or the model's instructions.
- **Prior re-gate.** R-1 (`LIST_PAGE = 500`, bounded catch-up, `skipped_before_ms`) and R-2 (`KEEL_FINGERPRINT_SECRET`, no production
  fallback, cron purge sweep on a missing key) are in code. I did not re-run T10 or google-connector. R-3: root `.gitignore:247-248`
  carries `**/.keel-data*/` and `**/.keel-data*.lock`. The `git check-ignore` run is still owed (git barred).

## Findings

### P0: none. P1: none.

### P2

#### [D-1] P2. No `.vercelignore`: a CLI deploy can ship the local secrets and the local mail DB as deployment source
- **Where:** `os/forge/ventures/keel/v1/`, which has `.env.local`, `.keel-data/` (40 MB) and `.keel-data.lock` and no `.vercelignore`.
  DEPLOY-PLAN step 4 says "Vercel project pointed at this folder" without naming Git integration or `vercel deploy`.
- **What:** `.gitignore` protects only the Git path. A `vercel deploy` from this folder uploads the working directory according to
  the CLI's own ignore rules. I did not verify which files the CLI skips by default, and nothing in this repo pins the behavior. If
  `.env.local` is uploaded, `next build` on Vercel loads it. Vercel-set variables win, but any name Kenneth forgets to set falls back
  to the local value. For example, a missing `VAPID_PRIVATE_KEY` would silently use the local key, and so would a missing
  `KEEL_TOKEN_KEYS` in a misconfigured deploy. `.keel-data/` is the local PGlite. It holds whatever the localhost runs stored, which
  may include Kenneth's real mail and tokens encrypted under the local `KEEL_TOKEN_KEYS`, the same file being uploaded.
- **Why it matters:** In the bad case, the deployment source on Vercel holds a refresh-token blob next to the key that decrypts it,
  plus any stored mail bodies. That breaks "Class A: user mail never leaves Anthropic". It also breaks DEPLOY-READY's "never import
  `.env.local`" without anyone importing it. The `KEEL_DEV_LOGIN=true` line is inert on Vercel (`lib/config.ts:44` refuses it when
  `VERCEL*` is set), so login is not the risk. The secrets and the DB are.
- **Fix (XS):** add `os/forge/ventures/keel/v1/.vercelignore`:
  ```
  .env
  .env.*
  !.env.example
  .keel-data*
  .next
  node_modules
  tests
  scripts/mutation-check.mjs
  ```
  Then pick ONE deploy path in DEPLOY-PLAN step 4. Prefer Git integration with Root Directory `os/forge/ventures/keel/v1`. After
  the first deploy, open the deployment's Source tab and confirm neither `.env.local` nor `.keel-data` is listed. Add that to the
  DEPLOY-READY section 5 live checks.
- **Gate:** before the first deploy.

### P3

- **[D-2] No cap on push subscriptions per user, and `notifyUser` has no deadline check.** `app/api/push/subscribe/route.ts:28` accepts any
  number of distinct allowlisted endpoints per user. `lib/push/sender.ts:56` POSTs to each one in sequence with a 10 s timeout, inside
  the worker pass (`pass.ts:522`) and the scheduler, and checks no deadline. An allowlisted tester, or a buggy client that rotates
  endpoints, can push the cron past `maxDuration=60` and starve the scheduled pushes and weekly receipts that run after the pass.
  Bad endpoints self-heal (404/410 delete; FCM answers fake ones 404), so this is availability only, and only for named testers.
  **Fix (XS):** before the insert, `select count(*)` the user's subscriptions and refuse with 409 past 10. In `notifyUser`, take an
  optional `deadlineAt` and stop when `Date.now() + 10_000 > deadlineAt`.
- **[D-3] After a VAPID key change, devices go silent but still read "on".** `components/NotificationSettings.tsx` `refresh()` re-POSTs the
  browser's existing subscription on every `/settings` visit. The upsert resets `failure_count = 0` (`subscribe/route.ts:33`). A
  subscription made under the old `applicationServerKey` gets 403 forever and is never cleaned up while the user keeps visiting.
  **Fix (XS):** in `refresh()`, compare `sub.options.applicationServerKey` bytes with `b64urlToBytes(vapidPublicKey)`. On a mismatch,
  unsubscribe and show "off, turn on again". The DEPLOY-READY rule "VAPID: generate once, never rotate without a re-subscribe" covers
  the rest.
- **[D-4] Cron cadence choice (DEPLOY-READY "Not green yet" 1).** Option (b), a daily cron on Hobby, also stretches the 24 h body
  purge to "24 h plus one cron interval", so up to about 48 h. That contradicts `content/privacy.md`. It also means the
  morning-brief, follow-up and re-consent push windows only fire if the single daily run lands inside them, and the re-consent nudge
  is the one that keeps a Testing token alive. Option (c) adds one more holder of `CRON_SECRET`: use a dedicated value, never one
  shared with anything else. Option (a), Pro, has neither problem. This changes no code; it is an input to Kenneth's plan choice.

## Ruled out

- **Taking over a subscription through the owner-level delete in the subscribe route** (`route.ts:25-27`). Moving another user's
  device requires its push endpoint URL, which is an unguessable capability URL never shown in any view. Without the matching device
  keys, the takeover gives the attacker nothing. Not exploitable.
- **No CSP on `/brand-icon/*.svg`, `/manifest.webmanifest` or `/sw.js` (excluded from middleware).** The SVG is code-generated with no
  input, `sw.js` carries its own CSP, and nosniff applies. Not exploitable.
- **A leaked DB is enough to push phishing to testers' phones.** It is not. FCM and Apple require the VAPID JWT, and the private key
  lives only in env. Even with both, a click opens only allowlisted Keel paths.

## Not checked

- **Real push through FCM/APNs** with production VAPID keys, and an iOS 16.4+ home-screen install. This needs the deployed origin and a
  device. The CDP local push proves only the SW handler.
- **OAuth from an installed iOS app.** Navigating to `accounts.google.com` leaves the manifest scope. Whether the callback cookie lands in
  the standalone app's cookie jar or in the in-app browser's is a device check (it decides whether sign-in works installed, not security).
- **G11/G12** live, the `git check-ignore` for R-3, the Vercel CLI's default ignore list (D-1), 126 of 134 mutants, and the
  google-connector, personal and queue suites (ANVIL's numbers, not re-run by me).
- GitHub Dependabot/code-scanning/secret-scanning alerts were not pulled (git barred this pass). The machine-wide `gh` token still has
  no per-agent isolation (standing note).
- Whether `.keel-data` holds real mail. I did not open it.

## For Vision (knowledge-gap topics)

- Which files a deploy actually uploads: why .gitignore is not a deploy boundary (Vercel CLI upload vs Git integration,
  `.vercelignore`, Next.js `.env*` load order on a hosted build), and how to prove what shipped from the deployment's source listing  [ultron other 2026-11-06 P2]

## VERDICT: SHIP-WITH-FIXES

**What I could not resolve:** whether a real push reaches a phone, whether sign-in works from the installed iOS app, and whether the
Vercel CLI would upload `.env.local`/`.keel-data` by default. All three are settled only on the deployed URL, a device, or by D-1's belt.

**Settled:** no P0/P1. The cannot-send guarantee is unchanged and structural: scope pin, revoke on excess at callback and on refresh,
and a panel derived from the same test. The service worker caches no page, API response, mail or token. Push payloads are counts only,
with allowlisted deep links and endpoints. Every keel table is under own-row RLS for `keel_user` with column-scoped writes, which I
proved schema-wide on the real migrations. The client bundle carries no secret. Headers and CSP are right on a production build.
ANVIL's verification claims match what I re-ran.

**Before deploy:** D-1 (XS) and Kenneth's cron/plan choice. Then DEPLOY-READY section 5 in order, with D-1's Source-tab check added.
D-2 and D-3 are XS and belong in the next stark pass, before testers past Kenneth.
**Not changed by this:** Council KILL 0-7 (held). Founder test 0/10. Kill check 2026-11-28. A hosted build is not demand.

## Ledger lines (for Kenneth or ANVIL to paste into `areas/learning/security-ledger.md`; this run wrote only this file)

Under `## Open risks`:
- 2026-11-06 | keel-v1.2 | no .vercelignore: a CLI deploy can upload .env.local (local secrets) and .keel-data (local mail DB) as deployment source; .gitignore guards only the Git path | open | P2; before first deploy
- 2026-11-06 | keel-v1.2 | push: no per-user subscription cap, and notifyUser has no deadline check (cron starvation) | open | P3; lib/push/sender.ts:56
- 2026-11-06 | keel-v1.2 | push: a stale-VAPID subscription is re-registered on every /settings visit, resetting failure_count; silent, never cleaned | open | P3; subscribe/route.ts:33

Under `## Ruled-out false positives`:
- 2026-11-06 | keel-v1.2 | push subscription takeover via the owner-level endpoint delete | false-positive | needs the victim's unguessable endpoint URL, and a moved row cannot decrypt without the device keys
