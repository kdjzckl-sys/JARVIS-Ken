---
agent: ultron
mode: audit
surface: other
date: 2026-11-07
scope: Keel v1 (os/forge/ventures/keel/v1) re-gate of everything changed since the 2026-11-06 deploy gate (commit 52a03f2d), 53 source files. Covers the deploy-prep pass (Cloudflare Worker cron, prod-env.mjs, publish-repo.mjs, D-2, D-3, the Neon TLS + CA path, privacy wording) and phone-first r1+r2 (queue version poll, decide 409 already_decided, Devices list/remove, mailto/intent hand-off, SSR console, inlineCss, viewport/PhoneShell, offline shell 200, lost-answer parking). Checks re-run under the box rules.
p0_count: 0
p1_count: 0
p2_count: 1
p3_count: 4
vision_topics: 1
top_finding: SHIP-WITH-FIXES. No P0 or P1. One P2 to fix before Kenneth's step 3 (the first publish). publish-repo.mjs checks a string, not the URL git pushes to. Its remote match is not anchored to github.com (I proved evil.example/github.com/kdjzckl-sys/keel-app passes), it never reads the push URL, and a pre-existing non-repo target is `git add -A`'d unscanned into history. Its secret rules, and keel/v1/.gitignore under the auto-commit hook, also miss the files this pass creates: keel-prod.env, .dev.vars, .wrangler/, GOCSPX-, postgres URLs with passwords.
---

# Keel v1: phone-first + deploy-prep re-gate (2026-11-07)

**VERDICT: SHIP-WITH-FIXES.** No P0 or P1. Fix P2-1 (XS-S) before step 3, the first `publish-repo.mjs --apply`. The P3s belong
before testers past Kenneth. No deploy and no push follows from this file; Kenneth decides.

## What I could not resolve

- **Real devices:** WebKit layout, APNs/FCM delivery, the `mailto:` and `intent:` hand-offs on a real iPhone and Android, the
  Google sign-in hand-back inside the installed iOS app, and two real devices on one account. All emulation here is Chromium.
- **G12 live:** `pg_stat_ssl` from the app's own pooled connection. The TLS config is right in code; only the wire proves it.
- **Whether Neon's server chain still ends at ISRG Root X1 today.** I made no network call to Neon, so this rests on stark's
  11-06 docs read. If the chain changes, the pin fails closed (P3-4).
- **The real Cloudflare runtime's `redirect: "manual"`.** The unit test drives a fake fetch.

## Scope and method

The diff is `git diff 52a03f2d HEAD` (the 11-06 gate's commit) over keel/v1: 53 non-test, non-doc files, every one read. I made
no edits under keel/v1 beyond BUILDLOG lines. My probes and scan scripts live in the session scratchpad. I printed no secret and
read `.env.local` only inside the scan script, for names and value comparison.

`docs/mobile-shipping-rules.md` is the Capacitor checklist. Keel is a PWA with no native shell and no custom scheme, so the web
equivalents below stand in for it.

Box: one shared `heavy.lock` around each heavy step. Preflight was GO every time (free 1,549-2,212 MB, commit 84.6-87.4%, C:
about 4.3 GB). No PAUSE existed at the start; I created my own around each step and removed it after. No install, no git
writes, no deploy, and no call to Neon, Vercel, Cloudflare, Google or GitHub.

## Threat model

1. **A hostile inbound sender.** They shape mail, so they shape the draft subject and body that now flow into `mailto:` and
   `intent:` URLs. Their goal is an extra recipient, a hijacked intent, or a second hand-off.
2. **Someone holding the founder's phone** (lost, shared or borrowed). They open the installed app, try Devices, or press
   Back after sign-out, looking for the queue HTML that is now server-rendered.
3. **The deploy path itself.** A production secret lands in a git history, or the code reaches the wrong repo (the older
   `kdjzckl-sys/keel`). This pass's scripts and the auto-commit hook are the controls. No attacker is needed, only one slip.

## What I re-ran

| Check | Result |
|---|---|
| `tsc --noEmit --incremental false` | **exit 0** (9 s) |
| vitest `--maxWorkers=1`, 13 of 26 files in 2 chunks: cron-worker, prod-env, publish-repo, notifications, phone-sync, handoff, boundary, pwa, service-worker, send-invariant, queue, console-logic, rls | **166/166 green** (90 + 76) |
| Mutants `--only`, temp copies: cw4 (redirect followed), pe3 (KEEL_DEV_LOGIN written), db1 (channel_binding let through), d2e (pre-check before the cross-user delete gone), pr2 (any GitHub remote), ph6 (send_disabled turned into already_decided), ph7 (device delete as owner with no user clause), ph13 (raw fallback URL), ph14 (no Gmail package) | **9/9 RED**, no temp copy left |
| `next start` on the 05:01 build (no source file is newer than BUILD_ID), 127.0.0.1:3071, fixture login, stub model, throwaway PGlite | **31/31 live probes PASS** (below). Server stopped, port closed, data dir removed, 0 error lines in the log. |
| Tracked-set scan: the 187 `git ls-files` that publish-repo copies, 10 rules (publish-repo's 4 plus GOCSPX-, a postgres URL with a password, npg_, vercel_, 64-hex, a KEEL_TOKEN_KEYS value), and the 7 `.env.local` values of 16+ characters | **0 secrets.** All 10 rules first proved on a planted probe. The only matches are the localhost `KEEL_APP_URL` and the default VAPID mailto, neither secret. |
| R-3, owed from 11-06: `git check-ignore` | **Closed.** `.env.local`, `.keel-data`, `.keel-data.lock`, `.next` and `node_modules` are ignored (`keel/v1/.gitignore`). |
| wrangler pin (npm registry) | 4.152.0 was published 2026-10-22T14:43Z (16 days ago). It needs Node 22 or newer. |

**The live probes.** Each of these held:

- `/` returns `private, no-cache, no-store` with a nonce CSP, signed in and signed out. So does `/?_rsc`.
- The poll returns 401 without a session. With one, it returns `{version}` only: 22 base64url characters, private no-store,
  and stable when nothing changes.
- **D-2 live:** 10 subscriptions are accepted and the 11th gets 409 `too_many_devices`. Re-registering a device already on
  the account at the cap gets 200. A non-push-service endpoint gets 400.
- The Devices list returns the keys `id/label/addedAt/lastUsedAt/tag` with 16-character tags. No endpoint string appears
  anywhere in the response.
- A DELETE with no Origin or Sec-Fetch-Site gets 403, and so does one from another origin. A missing id and a malformed id
  get the same 404 body, and so does an id that was already deleted.
- Deciding an unknown id gets 409 `decision_invalid`, never `already_decided` and never with a hand-off. With no Origin it gets 403.
- Cron gets 401 with no bearer and 401 with a wrong one. `/sw.js` is served no-store.
- Sign-out sends `Clear-Site-Data: "cache"`. Afterwards the old cookie gets 401 on the poll and on `/api/queue`.
- **SSR:** after a fixture pass, `/` carries the first decision's id and the version. After sign-out, `/` with the old cookie
  renders sign-in, and that id is absent.
- The session cookie is `HttpOnly; Secure; SameSite=Lax`.

**Claims vs the tree.** Every number I re-ran matches ANVIL's 03:38-05:20 run. I did not re-run the other 13 vitest files,
the other 177 mutants or the phone matrix, so those counts are ANVIL's. The dependencies are unchanged since 11-06
(`package.json` is not in the diff), so the 11-06 `npm audit` (0 advisories) still applies.

## Verified in code

- **Cloudflare Worker** (`deploy/cron-worker/worker.js`, `wrangler.toml`):
  - It refuses a secret under 32 characters, an unparseable URL, and anything that is not https.
  - It sends `redirect: "manual"`, and a 3xx throws, so the bearer token never follows a redirect (cw4).
  - It has a 55 s `AbortSignal` (under the route's 60 s) and cancels the body without reading it.
  - It logs fixed strings plus a status code or an error name, never the message, URL or secret (cw2, cw5).
  - It has no fetch handler, `workers_dev = false` and `preview_urls = false`. No account id, URL or secret is in the file.
  - The route compares the bearer with `safeEqual` and fails closed under 32 characters. `vercel.json` schedules nothing (cw6).
  - **D-4 holds for the running systems:** Vercel and the Worker are the only holders of CRON_SECRET (but see P3-3).
- **prod-env.mjs:**
  - `randomBytes(32)`: 64-hex for the cookie, fingerprint and cron secrets, and `1:` + base64 for the token keys. VAPID comes from `web-push`.
  - It writes with `flag: "wx"`, which is atomic no-overwrite, so a race past `existsSync` still cannot clobber the file.
  - It refuses a path inside cwd or inside the nearest `.git` above it. Stdout carries names and the output path only.
  - The FORBIDDEN list matches DEPLOY-READY section 2 and refuses `NEXT_PUBLIC_*` (pe3).
  - The embedded PEM's SHA-256 is checked against `96:BC:EC:06:...:08:C6`, which is ISRG Root X1's published fingerprint.
  - On Windows, mode 600 is a no-op. The file in `%USERPROFILE%` inherits the profile ACL (the user, SYSTEM and
    Administrators); on this domain-joined box the domain admins can read it too. It is not in a Known Folder Move path.
- **Neon TLS** (`lib/db/client.ts`, against pg 8.23.1 and pg-connection-string 2.14.1, read in `node_modules`):
  - Production refuses to start without `KEEL_DB_CA_PEM`, and a remote URL needs it even in development.
  - `ssl = {ca, rejectUnauthorized: true}`. node verifies the chain and the host, which is the `verify-full` equivalent.
  - Any `ssl*`, `uselibpqcompat` or `channel_binding` parameter is refused. Keys are decoded by URLSearchParams, so a
    `%73slmode` spelling is caught too. That matters because pg-connection-string would otherwise rebuild `ssl` from the
    string and override the code.
  - `enableChannelBinding` exists in this pg (client.js:87) and uses SCRAM-SHA-256-PLUS when offered. Falling back to plain
    SCRAM cannot be forced by a man in the middle, because the pinned, host-checked TLS sits under it.
  - **Pooled is correct:** every setting is transaction-local (`set_config(...,true)`, `set local role`), the only lock is
    `pg_advisory_xact_lock`, and node-postgres uses unnamed statements. RLS still binds after `set local role keel_user`
    (NOBYPASSRLS, verified on Neon 11-06), whatever attributes `keel_owner` carries.
- **D-2:**
  - The unlocked pre-check runs before the owner-level cross-user delete, so a capped user cannot use the route to evict
    another account's row (d2e).
  - The insert re-checks under `pg_advisory_xact_lock(hashtext(...))`, which is transaction-scoped and pool-safe.
  - A race in which another user re-inserts the endpoint between the two transactions makes ON CONFLICT DO UPDATE hit the
    RLS USING check and error. It is not a takeover.
  - `notifyUser` starts no send within `SEND_TIMEOUT_MS` of the deadline. The deadline is threaded through schedule,
    notify, pass and the test route (`maxDuration` 30, deadline 25 s).
- **D-3:** a mismatch deletes on the server, unsubscribes and tells the user. `unknown` re-posts. Every current engine exposes
  `applicationServerKey`, so `unknown` is a theoretical case.
- **Poll** (`/api/queue/version`):
  - The session is checked first, then the reads run under RLS with the user named in each WHERE.
  - It takes no input, so there is nothing to enumerate.
  - It is not a cross-site timing oracle: a `SameSite=Lax` cookie is not sent on cross-site subresource requests, so a
    hostile page's fetch arrives unauthenticated.
  - The hash is truncated to 132 bits and covers only the user's own state.
  - Cost: one session lookup plus a 5-statement transaction per poll. The poll is not a DoS beyond any authenticated
    route, and Hobby and Neon Free cap rather than bill. Quota is the real cost (P3-1).
- **Decide 409:**
  - `alreadyDecided` runs only after `approveDecision` (or hold/kill) has refused with `decision_invalid` or
    `approval_invalid`. It is a read through `decidedStatus` (RLS plus `user_id`), returns `handoff: null`, and never writes.
  - A hold that has come due counts as open again (ph4).
  - `send_disabled` keeps its 200 (ph6).
  - **Lost-answer parking hides nothing.** A tap that landed shows as `handed_off` under Recent, and `repo.ts realLinks`
    rebuilds the same recipient-checked links there for 24 h (Console.tsx:1177). A tap that didn't land leaves the card
    open for a retry. Suggestion (copy, no finding): the handed_off 409 line could say "its Gmail links are under Recent".
- **Devices:**
  - The DELETE is same-origin, session-checked, `withUser`, with `id = $1 and user_id = $2`. Foreign, missing and malformed
    ids get one identical 404, proven live.
  - The list never carries the endpoint (ph8, live).
  - The tag is a 96-bit prefix of the SHA-256 of a high-entropy capability URL and is shown only to its owner: no privacy issue.
  - UA parsing runs on at most 512 characters with anchored, non-backtracking regexes, and a UA can only mislabel the user's
    own row.
- **Hand-off links:**
  - The recipients are the same `isPlainEmail` and thread-allowlist output as `composeUrl`.
  - Every address and value goes through `encodeURIComponent`, so `;`, `#`, `&`, `=` and `?` cannot open a new intent extra
    or a `mailto` hfield (`&bcc=`).
  - The intent is pinned to `package=com.google.android.gm`, and its fallback is one encoded https mail.google.com value (ph13, ph14).
  - The client only picks among server-built hrefs and opens nothing by itself on a phone. CSP has no navigation directive
    for these schemes, and none is needed.
- **SSR / service worker / CSP:**
  - The page is dynamic, so Next sends `private, no-cache, no-store` (proven on the build).
  - `sw.js` is network-only for navigations and `/api`. The offline shell is a static string with no script, served 200 no-store.
  - `inlineCss` changes no directive.
  - **One inaccuracy:** the `app/page.tsx` comment says middleware sets no-store. It doesn't; it is Next's default for a
    dynamic page. The behavior is right, but pin it (one line in `next.config` headers for `/`) so a future static change can't lose it.
- **Unchanged and confirmed:** no commit since the 11-06 gate touches `lib/auth`, `app/api/auth`, `middleware.ts` or
  `lib/send/executor.ts`. The scopes, the send invariant and the CSP stand as gated. `UseOnPhone` shows
  `window.location.origin` only, so there is no token and no session hand-over.

## Findings

### P0: none. P1: none.

### P2

#### [P2-1] publish-repo.mjs guards the wrong things: the remote check is a substring, the target may already hold unscanned files, and its secret rules (and keel/v1/.gitignore) miss the files this pass creates

- **Where:** `scripts/publish-repo.mjs` lines 45-56 (`parseRemote`/`checkRemote`), 112-118 (`originOf`), 170-180 (copy,
  then `git add -A`), and 28-41 (`secretPath`/`CONTENT_RULES`). Also `keel/v1/.gitignore`.
- **What:**
  1. **The remote match is not anchored to the host** (proven): `https://evil.example/github.com/kdjzckl-sys/keel-app`,
     `https://notgithub.com/kdjzckl-sys/keel-app.git` and `file:///C:/tmp/github.com/kdjzckl-sys/keel-app` all return `ok`.
     It also checks `git remote get-url origin`, the fetch URL, and then runs `git push origin`. A `remote.origin.pushurl`
     (or a pushInsteadOf rule) sends the push somewhere the check never saw, including the refused `kdjzckl-sys/keel`.
     The 2026-08-29 ledger entry is the same class: the guard checked what the control said, not what it did.
  2. **A target folder that exists but is not a repo** gets `git init` and `git add -A`. `stale` is computed only when it is
     already a repo, so every pre-existing file is committed unscanned. When origin is added later, `git push origin
     HEAD:main` pushes that first commit, and its history, to GitHub. The default `keel-deploy` does not exist today, so
     this needs a `--target=` or a folder Kenneth made by hand.
  3. **The belts miss this pass's own files.** `secretPath` passes `keel-prod.env`, `.env.production`,
     `deploy/cron-worker/.dev.vars` and `.wrangler/`. The content rules have no `GOCSPX-`, no postgres URL with a password
     and no `npg_`. `keel/v1/.gitignore` ignores none of `keel-prod.env`, `.dev.vars` or `.wrangler/` (git check-ignore exit 1).
     The README tells Kenneth to run `wrangler` inside `keel/v1/deploy/cron-worker` in JARVIS, which creates `.wrangler/`
     there. The auto-commit hook commits anything that isn't ignored, and "tracked" is exactly what publish-repo publishes.
- **Why it matters:** a filled `keel-prod.env` dropped in the keel folder holds every production secret. Step 8 has Kenneth
  handle that file. The hook commits it into JARVIS-Ken, and the next publish copies it to keel-app and through Vercel's
  GitHub app. Of its contents, only `ANTHROPIC_API_KEY` trips a content rule. The Google secret, the Neon password, the
  token keys, the cookie, fingerprint and cron secrets, and the VAPID private key all pass. A secret in git history means
  rotating everything; deleting the file is not enough. Every leg needs a slip rather than an attacker. That is why this is
  P2 and not P1, the same reasoning as 11-06 D-1.
- **Fix (XS-S), before step 3:**
  ```js
  // parseRemote: parse, don't search. Only the three GitHub forms, host-anchored.
  export function parseRemote(url) {
    const m = /^(?:https:\/\/github\.com\/|git@github\.com:|ssh:\/\/git@github\.com\/)([A-Za-z0-9-]+)\/([A-Za-z0-9._-]+?)(?:\.git)?\/?$/i.exec(String(url).trim());
    return m ? `${m[1]}/${m[2]}`.toLowerCase() : null;
  }
  // originOf -> every URL git will really use (get-url expands insteadOf / pushInsteadOf):
  function originUrls(target) {
    if (!fs.existsSync(path.join(target, ".git"))) return [];
    try {
      const f = git(target, ["remote", "get-url", "origin"]).trim();
      const p = git(target, ["remote", "get-url", "--push", "--all", "origin"]).trim().split(/\r?\n/).filter(Boolean);
      return [f, ...p];
    } catch { return []; }
  }
  // refuse unless EVERY url passes checkRemote(url) === "ok"
  // a non-repo target must be empty:
  if (exists && !isRepo && fs.readdirSync(target).length > 0) stop(`${target} exists, is not a git repo and is not empty; pick an empty folder.`);
  // after `git add -A`, before commit: the index must be exactly `files`
  const staged = git(target, ["ls-files", "-z"]).split("\0").filter(Boolean);
  const extra = staged.filter((f) => !files.includes(f));
  if (extra.length) stop(`${extra.length} file(s) staged that are not tracked keel files (first: ${extra[0]}); nothing committed.`);
  ```
  ```js
  // secretPath additions
  if (base.endsWith(".env") || base === ".dev.vars" || base.startsWith(".dev.vars.")) return "env file";
  if (parts.includes(".wrangler")) return "wrangler state (.wrangler)";
  // CONTENT_RULES additions
  ["Google OAuth client secret (GOCSPX-)", /GOCSPX-[A-Za-z0-9_-]{10,}/],
  ["Postgres URL with a password", /postgres(?:ql)?:\/\/[^\s:@/'"`]+:[^\s@/'"`]{4,}@/],
  ["Neon password (npg_)", /npg_[A-Za-z0-9]{8,}/],
  ```
  Add to `keel/v1/.gitignore` (the tracked `.env.example` stays tracked):
  ```
  .env.*
  !.env.example
  *.env
  .dev.vars*
  .wrangler/
  ```
  Add tests for each case above (the evil-host URL, a pushurl, a non-empty non-repo target, `keel-prod.env`, `.dev.vars`,
  GOCSPX-) and one mutant each for the anchor and the push-URL check. Also consider making the published docs an allowlist.
  BUILDLOG.md holds far more internal JARVIS context than the 7 briefs it already leaves out. Keel-app is private, so that
  part is optional.

### P3

- **[P3-1] One visible tab keeps Neon awake for good.** `Console.tsx:415` polls every 30 s while the tab is visible and
  has no idle backoff. A desktop console left on a second monitor means the compute never scales to zero, on top of the
  cron that wakes it every 15 minutes. Neon Free's monthly compute allowance is capped; check the console meter, I did not
  verify today's number. The failure mode is the database suspended for the rest of the month: availability, no data
  exposure. **Fix (XS):** track the last `pointerdown`/`keydown`/`touchstart`, and skip the interval check after 10 minutes
  with no input. Focus and visibility still check at once, so G3 holds for anyone actually using the device.
- **[P3-2] Remove is not revocation, and there is no "sign out everywhere".**
  - Removing device B from device A deletes B's row. B then re-registers silently the next time it opens /settings:
    `refresh()` re-posts the browser's subscription. Yet the confirmation says "Keel no longer pushes to that device".
  - For a lost phone, the 30-day session cookie can only be cut off with Delete everything.
  - The session code is unchanged, but the phone-first Devices UI implies this control exists.
  - **Fix (S):** add `POST /api/auth/signout-all`: same-origin, session-checked,
    `withService: update keel.sessions set revoked_at = now() where user_id = $1 and revoked_at is null`, then clear the
    cookie. Change the Remove copy to "...until that device opens Settings again. Lost the phone? Sign out everywhere."
- **[P3-3] D-4's "sole holder" leaves out the file, and privacy.md's Cloudflare line is a little too strong.**
  - `%USERPROFILE%\keel-prod.env` stays on disk, a third holder of CRON_SECRET and of every other production secret,
    readable by the domain admins of this box.
  - The route also answers the Worker with counts (`users`, `drafted`, `paused`, `errors`, `scheduledPushes`), while
    privacy.md says Cloudflare "gets back a status code".
  - **Fix (XS):** add to DEPLOY-READY steps 8 and 10: "mark every variable Sensitive in Vercel; after the Worker secrets
    are set, delete keel-prod.env". Either make the route answer `{ ok }` to the Worker, or reword privacy.md to "a status
    code and a few counts, never mail, names or addresses".
- **[P3-4] A single-root CA pin fails closed if Neon's chain moves.** `KEEL_DB_CA_PEM` holds ISRG Root X1 only. A Neon
  certificate that chains to another root (Let's Encrypt's ECDSA X2 or a newer hierarchy, or a CA change) takes production
  down at the first connection after the swap. That is fail-closed and the right direction, but it is an outage. **Fix (XS):**
  in prod-env.mjs, write the bundle X1 + X2 with both fingerprints checked; node and pg accept a concatenated PEM, and
  `PEM_CERT_RE` passes. Add "TLS error on connect = check Neon's chain first" to the section 5 runbook.

## Ruled out

- **Intent or mailto injection from a hostile subject or body.** Every value is `encodeURIComponent`'d. Recipients come only
  from the thread allowlist, so no `;S.x=`, `#Intent`, `&bcc=` or new-recipient path exists. ph13 and ph14 are RED.
- **The poll as a cross-site timing or existence oracle.** It takes no input, reads only the user's own state, and a Lax
  cookie is absent on cross-site fetches.
- **D-2: a race that deletes another account's row.** It requires that account's endpoint, which means the same physical
  browser. It causes at most one missed push, and that device heals on its next /settings visit.
- **The server-rendered queue outliving sign-out.** Proven live: no-store, the service worker is network-only, and the old
  cookie renders sign-in with no decision id in the HTML.
- **The dev-login copy in the client bundle** (ANVIL's P3 candidate). It is dead text on Vercel: `devToolsEnabled()` is false
  there, so `SignIn` never renders it. It holds no secret and is the same invented name for everyone, so it is not a finding.
- **The Worker or the scripts printing secrets.** cw2, cw5 and pe2 are pinned by tests and mutants. I read every log line by hand.

## Not checked

- The 12 on-device items in DEPLOY-READY, G12 live, and Neon's current chain (no Neon call). How the Vercel Git path treats
  `.vercelignore`: deploys come from keel-app's tracked files, so it is only a belt there. Cloudflare's real `redirect:
  "manual"` behavior.
- 13 of 26 vitest files, 177 of 186 mutants and the phone matrix: ANVIL's numbers, not re-run by me. GitHub
  Dependabot/code-scanning/secret-scanning alerts: GitHub calls were barred. The machine-wide `gh` token still has no
  per-agent isolation (standing note).
- `publish-repo.mjs --apply` (git writes are barred). Its behavior is read from code plus the pure-function probes above.

## For Vision (knowledge-gap topics)

- Allowlist by parsing, not by pattern: host-anchored URL checks, checking the URL a tool will actually use (git pushurl /
  insteadOf, redirects), and keeping ignore rules and secret scanners in step with every new secret-bearing file a tool
  creates (wrangler .dev.vars/.wrangler, generated env files)  [ultron other 2026-11-07 P2]

## Notes for Kenneth's steps (not findings)

- **Step 3:** wait for P2-1. Publishing into a fresh, empty `keel-deploy` with the default target is safe even today. The
  gaps bite on later publishes and on a hand-made target.
- **Step 10:** `KEEL_WORKER_URL` must be the final host. If the domain redirects apex to www (Vercel's default when you add
  both), every run logs `status 307/308` and does nothing. That is correct, because the bearer token never follows a
  redirect, but it is silent until you read the log.
- Run wrangler outside JARVIS (in `keel-deploy/deploy/cron-worker`) until P2-1's `.gitignore` lands.

## Ledger lines (for Kenneth or ANVIL to paste into `areas/learning/security-ledger.md`; this run wrote only this file and BUILDLOG lines)

The 11-06 gate's lines were never pasted. The ledger has no Keel entry. They are included here, updated.

Under `## Confirmed vuln classes`:
- 2026-11-07 | keel-v1 | no .vercelignore: a CLI deploy could upload .env.local and .keel-data (11-06 D-1) | fixed | .vercelignore + Git integration from keel-app; Source-tab check in DEPLOY-READY 5.0
- 2026-11-07 | keel-v1 | push: no per-user device cap, and notifyUser had no deadline (11-06 D-2) | fixed | cap 10 under pg_advisory_xact_lock, deadline threaded through every caller; live 10 then 409, d2a-d2e RED
- 2026-11-07 | keel-v1 | push: stale-VAPID subscription re-posted forever (11-06 D-3) | fixed | key compare in refresh(), drop + tell the user; d3a/d3b RED

Under `## Open risks`:
- 2026-11-07 | keel-v1 deploy path | publish-repo remote allowlist is a non-anchored substring on the fetch URL (pushurl unchecked); non-repo target committed unscanned; secretPath/CONTENT_RULES and keel/.gitignore miss keel-prod.env, .dev.vars, .wrangler/, GOCSPX-, postgres-with-password | open | P2; before the first publish
- 2026-11-07 | keel-v1 | queue poll has no idle backoff: a visible tab keeps Neon from scaling to zero (quota/availability) | open | P3
- 2026-11-07 | keel-v1 | Devices Remove is not revocation (re-registers on next /settings); no sign-out-everywhere for a lost phone | open | P3
- 2026-11-07 | keel-v1 | keel-prod.env persists as a third secret holder; privacy.md says Cloudflare gets only a status code (it gets counts) | open | P3
- 2026-11-07 | keel-v1 | Neon CA pin is ISRG Root X1 only: fails closed on a chain change | open | P3

Under `## Ruled-out false positives`:
- 2026-11-07 | keel-v1 | intent:/mailto: hand-off injection via ';' '#' '&' in subject/body | false-positive | every value encodeURIComponent'd, recipients from the thread allowlist only; ph13/ph14 RED
- 2026-11-07 | keel-v1 | /api/queue/version as a cross-site timing oracle | false-positive | no input, own state only, SameSite=Lax cookie absent on cross-site fetches
- 2026-11-06 | keel-v1.2 | push subscription takeover via the owner-level endpoint delete | false-positive | needs the victim's unguessable endpoint URL; a moved row cannot decrypt without the device keys

## Next pass

After P2-1 lands: re-run `publish-repo.test.ts` plus the new mutants, then one dry run against a throwaway non-empty target to
see the refusal. After deploy: G12 from the app, then the on-device list, especially items 1, 3, 4 and 15 (installed-app
sign-in and the two hand-offs). Those settle what this box cannot.

Not changed by this gate: Pitch Council KILL 0-7 (held), founder test 0/10, kill check 2026-11-28. A hosted build is not demand.
