---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-06-16
scope: Alt. Ego repo (C:\Users\lionelke\Downloads\Alt.-Ego-) — full pre-deploy gate. Static frontend (alt-ego-app.html, _combined.js, authoring.html, index.html), Express LLM proxy (server/), credentials/courses routes, secrets handling, git history, deps. NOT Next.js/Supabase (stack-on-record was wrong).
p0_count: 2
p1_count: 4
p2_count: 4
p3_count: 3
vision_topics: 3
top_finding: No authentication anywhere — userId is a client-chosen 'u_'+Date.now() string, so credential mint/list are full IDOR and every "auth gate" is cosmetic. This is an architectural gap, not a bug.
---

# Alt. Ego: security audit — 2026-06-16

## Scope

**Audited (working tree + full git history, all branches):**
- Express backend proxy: `server/server.js`, `routes/llm.js`, `routes/_llm-guard.js`, `routes/credentials.js`, `routes/courses.js`, `views/cert.html`, `.env.example`, `package.json` + installed `node_modules` versions.
- Static frontend: `alt-ego-app.html` (~700KB), `_combined.js` (~500KB), `authoring.html`, `index.html`.
- Secrets: `server/data/credentials.json`, git history secret scan across all commits, client-bundle key scan.
- `.claude/settings.local.json` (JARVIS-side permission posture for this repo).

**Not audited / could not verify (see "Not checked"):** runtime deploy config (no live host given), the actual `.env` (correctly gitignored, not present), `_combined.js` deep XSS review (only key/secret/Supabase scan run on it — it appears to be an older bundled copy of `alt-ego-app.html`'s logic), Supabase RLS (no Supabase is actually wired — only referenced in code comments).

**Access used:** local filesystem + git only. No deployed instance, no credentials, no Supabase project.

## Threat model

Realistic adversaries at pre-beta for a consumer self-knowledge app with persona/PII:

1. **Opportunistic bot / scanner.** Hits the public Express server, fuzzes `/api/*`. Finds the unauthenticated LLM routes and the unauthenticated credential mint. Motivation: free LLM compute (if Kenneth's server key is set) and defacement/spam credential records. This is the single most likely attacker and the proxy was clearly built with it in mind.
2. **A curious/hostile user.** Opens devtools, sees `userId` is client-generated, sets it to anything. Mints credentials they didn't earn, enumerates/lists other users' credentials by guessing userIds, reads/writes their own persona data freely. Motivation: gaming the "Prove Yourself" Brotherhood credential, or just poking. The whole value prop of Alt. Ego is identity integrity — this directly attacks it.
3. **A competitor scraping.** Pulls the course catalog and the whole client bundle (it's all static). Low harm — the IP is the persona model, which is mostly client-side logic anyway. Not worth defending hard pre-beta.

Not in the model at this stage: nation-state, targeted APT, insider with prod access (Kenneth is the only operator). Calibrate fixes accordingly.

## Findings

### P0 — fix before next deploy

#### [P0-1] No authentication layer — userId is client-chosen, so credential mint/list are full IDOR
- **Where:** `alt-ego-app.html:4209-4226` (`newSession` → `userId: 'u_' + Date.now().toString(36)`), `server/routes/credentials.js:111` (`/mint`), `:184` (`/list?userId=`), `:193` (`/:id`).
- **What:** There is no auth anywhere in the system. The user's identity is a string the *browser* generates and stores in localStorage. The credentials router trusts `body.userId` on mint and `req.query.userId` on list with zero verification. `/api/credentials/:id` and `/cert/:id` serve any credential by id to anyone.
- **Why it matters:** (1) **Forged credentials** — anyone can `POST /api/credentials/mint` with any `userId`, `displayName`, `archetype`, `completedAt` and get a server-HMAC-signed "Pathway Mark" without completing a single course. The HMAC signature is real, so the forged credential *verifies as authentic*. For an app whose third pillar is "Prove Yourself," this voids the entire credential's meaning. (2) **Enumeration / IDOR** — `GET /api/credentials/list?userId=<guess>` returns another user's full credential records (displayName, archetype, shadow, completion history — PII about who they are). userIds are `u_<base36 timestamp>`, low-entropy and guessable/iterable. (3) The signing secret being server-side (good design) buys nothing when the *minting authority itself* is unauthenticated.
- **Fix:** You cannot fully fix this without an identity provider, and that's the real pre-beta blocker. Minimum viable gate before any public deploy:
  - Wire a real auth (Supabase Auth is the path you already reference in comments — it gives you a verified JWT `sub`). Then in `credentials.js`, derive `userId` from the **verified JWT**, never from the request body/query:
    ```js
    // pseudo — replace body.userId / req.query.userId with:
    const userId = req.auth?.sub;            // from verified Supabase JWT (middleware)
    if (!userId) return res.status(401).json({ ok:false, error:'unauthenticated' });
    // mint: payload.userId = userId (ignore body.userId entirely)
    // list: only ever list `userId === req.auth.sub` — drop the query param
    ```
  - On `/mint`, additionally require **server-side proof of completion** — the server must independently confirm the 5 modules were completed (stored server-side), not trust a client POST. Today the client asserts completion. Until completion state lives server-side and is checked, the Pathway Mark is unforgeable-signed but trivially mint-on-demand.
  - `_llm-guard.js:94` already anticipates this ("If/when Alt. Ego wires Supabase auth, prefer a verified JWT `sub`"). The codebase knows. It just isn't built yet.
- **Effort:** L (this is the launch-gating architectural item, not a patch).

#### [P0-2] Unauthenticated LLM proxy routes = Denial-of-Wallet on Kenneth's API key
- **Where:** `server/routes/llm.js:14` (`router.use(ipLimiter)` is the *only* gate on most routes), `:426-430` (`chart-truth-report`, `astra-guidance`, `chronicle-analysis`, `post-event-debrief`, `native-course-draft` — all reachable with no auth and no session limiter / no `boundInput`).
- **What:** Five of the six LLM routes are protected by **only** the per-IP limiter (30 req/min/IP). They have no per-session cap and — critically — **no `boundInput`** (the per-field size cap). Only `/higher-self-course-pathway` stacks `sessionLimiter + boundInput`. So `POST /api/llm/native-course-draft` (max_tokens 4096) and the four 1024-token routes accept arbitrary-size payloads up to the 256KB body limit and burn Kenneth's `ANTHROPIC_API_KEY` on every call.
- **Why it matters:** When the server has a key set (production intent — `hasKey:true` drives the frontend to use the backend), an attacker rotating IPs (or behind a single NAT under 30/min) can run the `nativeCourseDraft` and per-template prompts repeatedly. The per-IP limiter is a real floor but the missing `boundInput` on the 4096-token draft route means each request can stuff up to ~256KB of prompt → max token spend per call. This is OWASP LLM10 (Unbounded Consumption), the exact threat the guard file documents — but the guard isn't mounted on most routes.
- **Fix:** Mount `boundInput` on the whole LLM router (it's cheap and idempotent), and add `sessionLimiter` to the generation routes:
  ```js
  // routes/llm.js
  router.use(ipLimiter);
  router.use(boundInput);          // <-- add: bound every /api/llm/* payload before any token spend

  // and stack sessionLimiter on the paid routes:
  router.post('/native-course-draft', sessionLimiter, makeHandler('nativeCourseDraft'));
  router.post('/chart-truth-report',  sessionLimiter, makeHandler('chartTruthReport'));
  // …same for astra-guidance, chronicle-analysis, post-event-debrief
  ```
  Real fix once auth lands: key the limiter on the verified JWT `sub` instead of `sessionId+IP`, so an attacker can't reset the counter by rotating the client-supplied `sessionId`.
- **Effort:** S (the controls exist; they're just not wired onto these routes).

### P1 — fix this week

#### [P1-1] CORS default is `*` — same-origin assumption is not enforced
- **Where:** `server/server.js:51-55`, `.env.example:21` (`CORS_ORIGIN=*`).
- **What:** `cors({ origin: (process.env.CORS_ORIGIN || '*').split(',') })`. If `CORS_ORIGIN` isn't set in prod `.env`, the server accepts cross-origin requests from any site. Combined with P0-1 (no auth) and P0-2 (unmetered LLM), any third-party page can drive these endpoints from a victim's browser.
- **Why it matters:** A malicious site can call your unauthenticated mint/LLM endpoints using a visitor's network position. Not catastrophic given there are no cookies/credentials to ride, but it removes one of the only remaining barriers.
- **Fix:** Set `CORS_ORIGIN` to the actual deployed frontend origin(s) in prod `.env` and make the server **refuse to boot with `*` when `NODE_ENV=production`**:
  ```js
  const origins = (process.env.CORS_ORIGIN || '').split(',').map(s=>s.trim()).filter(Boolean);
  if (process.env.NODE_ENV === 'production' && (origins.length === 0 || origins.includes('*'))) {
    throw new Error('CORS_ORIGIN must be an explicit allowlist in production');
  }
  app.use(cors({ origin: origins.length ? origins : false, methods:['GET','POST'], allowedHeaders:['Content-Type'] }));
  ```
- **Effort:** XS.

#### [P1-2] Unauthenticated POST `/reload` endpoints — cache poisoning / DoS lever
- **Where:** `server/routes/courses.js:363` (`POST /api/courses/reload`), and `routes/native-courses.js` exposes `POST /reload` per server.js:73 comment.
- **What:** Anyone can POST to `/api/courses/reload` and `/api/native-courses/reload`. Each clears the in-memory cache and re-reads the JSON from disk. No auth.
- **Why it matters:** Lower severity than the LLM routes (no key spend, no model call) but it's a free cache-buster: hammer `/reload` to force constant disk reads and defeat the 1-hour cache, amplifying load on the `/all` + scraper paths (which make outbound HTTP fetches — see P2-1). It's a DoS amplifier and an unauthenticated state-mutating endpoint, which shouldn't be public.
- **Fix:** Gate both `/reload` routes behind a shared-secret header (single operator, so a static admin token in env is proportionate), or bind them to localhost only:
  ```js
  function adminOnly(req,res,next){
    if (req.get('x-admin-token') !== process.env.ADMIN_TOKEN || !process.env.ADMIN_TOKEN)
      return res.status(403).json({ ok:false, error:'forbidden' });
    next();
  }
  router.post('/reload', adminOnly, /* … */);
  ```
- **Effort:** XS.

#### [P1-3] User's pasted LLM API key stored in plaintext localStorage
- **Where:** `alt-ego-app.html:5758-5769` (`getLlmSettings`/`setLlmSettings`/`clearLlmKey`), `:5777` (`x-api-key: settings.apiKey`), `:5779` (`anthropic-dangerous-direct-browser-access: 'true'`).
- **What:** The fallback "paste-key" path stores the user's own Anthropic/OpenAI key in `localStorage` (`LLM_SETTINGS_KEY`) and calls the provider directly from the browser with `anthropic-dangerous-direct-browser-access: true`. This is the *user's* key, not Kenneth's — so it's not Kenneth's wallet at risk — but any XSS on the page (see P2-3 surface) exfiltrates a paying user's provider key, and localStorage is readable by any script on-origin.
- **Why it matters:** A leaked user key is the user's money and trust, and a breach of a user's key on *your* app is your reputational problem at beta. The `dangerous-direct-browser-access` flag is named that for a reason — it disables the CORS protection Anthropic ships specifically to stop browser key exposure.
- **Fix:** For beta, **remove the paste-key path entirely** and require the backend proxy (which is the production-correct path the code already prefers). If you must keep an offline/static mode, (a) never persist the key (in-memory only, cleared on reload), (b) gate the whole paste-key UI behind a "advanced/local-only" flag, (c) document loudly that the key is sent from the browser. The proxy already exists — lean on it.
- **Effort:** S.

#### [P1-4] `authoring.html` "auth gate" is cosmetic; the draft route behind it is unauthenticated
- **Where:** `authoring.html:125-277` (localStorage passcode gate — `:259` sets the passcode to whatever the first visitor types: "hit unlock and we'll set one"), backend `routes/llm.js:430` (`/api/llm/native-course-draft`, no auth).
- **What:** The authoring tool's gate is pure client-side theater: it reads `localStorage.altego.authoring.passcode`, and if none is set, it *accepts and stores whatever you type as the passcode*. Anyone who opens `authoring.html` unlocks it. Worse, the gate is irrelevant — the route it protects (`/api/llm/native-course-draft`) is directly callable with curl, no passcode involved.
- **Why it matters:** If `authoring.html` ships to the same public host as the app (it's in the same repo, tracked, same static deploy), anyone can author native courses on your LLM budget and inject content into your catalog pipeline. The "Internal · Course Authoring" label implies it should never be public-reachable.
- **Fix:** (1) Do **not** deploy `authoring.html` to the public host — keep it on a separate internal/localhost-only deploy, or behind real auth. (2) Put the `native-course-draft` route behind the same admin token as P1-2 (it's an authoring/operator action, not an end-user one). A client-side passcode gates nothing.
- **Effort:** S.

### P2 — fix this month

#### [P2-1] SSRF-adjacent: scraper fetches a hardcoded URL list, but the pattern is fragile
- **Where:** `server/routes/courses.js:115-139` (`fetchHtml`, `_probeAndTitle` — `fetch(url)` + `cheerio.load`), URL lists at `:188`, `:205`.
- **What:** The course scraper fetches URLs and parses them with cheerio. **Today this is safe** — the URLs are a hardcoded constant list (CS50, MIT OCW), not user-supplied, so there's no SSRF and no untrusted-HTML-into-a-dangerous-sink (cheerio parses, only `<title>` text is extracted). I'm flagging it because the architecture (`SCRAPERS` registry, "add a new scraper here") invites a future where a URL comes from the catalog JSON or an ingestion script, at which point `fetch(arbitraryUrl)` becomes SSRF (internal metadata endpoints, `file://` won't work with fetch but internal `http://169.254.169.254/` will on a cloud host).
- **Why it matters:** Not exploitable now. Becomes P0 the moment any scraper URL is influenced by external data.
- **Fix:** Before that day: validate every scrape URL against an allowlist of hostnames + `https:` scheme, block private/link-local ranges, and cap response size + add a fetch timeout (currently unbounded — a slow origin hangs the request). Add a comment on the `SCRAPERS` registry: "URLs MUST be operator-controlled constants — never wire a user/catalog-supplied URL here without SSRF guards."
- **Effort:** S.

#### [P2-2] No security headers (CSP, HSTS, X-Frame-Options, X-Content-Type-Options)
- **Where:** `server/server.js` (no `helmet`, no header middleware); `views/cert.html` served raw.
- **What:** The Express app sets no security headers. The server-rendered cert page and any HTML it serves have no CSP — so the XSS mitigations in `cert.html` (the `escapeHtml` calls) are the *only* defense, with no defense-in-depth.
- **Why it matters:** A clickjacking frame around the cert/verify page, or a missed escape becoming live script, with nothing to contain it. On a static-host frontend you also want HSTS once HTTPS is on.
- **Fix:** Add `helmet` to the Express app and set a strict CSP on the cert route specifically:
  ```js
  import helmet from 'helmet';
  app.use(helmet({ contentSecurityPolicy: { directives: {
    defaultSrc: ["'self'"], scriptSrc: ["'self'"], styleSrc: ["'self'","'unsafe-inline'"],
    imgSrc: ["'self'","data:"], frameAncestors: ["'none'"] } } }));
  ```
  For the static frontend, set the same headers at the CDN/host layer (Vercel/Netlify `_headers` or Cloudflare). The cert page in particular should send `frame-ancestors 'none'`.
- **Effort:** S.

#### [P2-3] Heavy `innerHTML` usage in the frontend — 98 sinks, persona data flows through them
- **Where:** `alt-ego-app.html` — 98 `innerHTML`/`insertAdjacentHTML`/`outerHTML`/`document.write` occurrences.
- **What:** The app renders extensively via `innerHTML`. I did **not** trace all 98 to confirm whether user-controlled strings (name, chronicle entries, displayName, free-text reflections) reach a sink without escaping — that's a deeper pass than this gate covered. The risk class: persona/chronicle data the user types, re-rendered via `innerHTML`, is a stored-XSS vector. Self-XSS only matters where one user's data renders in another user's session (e.g. Brotherhood/shared views, cert pages) — and the cert page *is* server-rendered with `escapeHtml` (good), so the backend cert path is covered. The client app is the unknown.
- **Why it matters:** If any cross-user surface (Brotherhood "Prove Yourself", shared profiles, leaderboards) renders another user's free text via `innerHTML` without sanitizing, that's stored XSS against other users — the worst-case for a social/identity app.
- **Fix:** Audit the cross-user render paths specifically (not all 98 — just the ones that display data authored by a *different* user). For those, switch to `textContent` or sanitize with a tiny allowlist. Default-escape any user free-text. This needs its own focused pass — see "Next pass."
- **Effort:** M (targeted), L (if all 98 reviewed).

#### [P2-4] Verbose error messages return raw exception strings to the client
- **Where:** `server/routes/llm.js:421` (`error: String(e.message || e)`), `:449`; `credentials.js:163` (`'failed to persist credential: ' + err.message`); `courses.js:301` (`scrapeError: err.message`).
- **What:** Several handlers return `err.message` straight to the client on 500. Anthropic/OpenAI error strings, filesystem paths, and internal failure detail leak to anyone hitting the endpoint.
- **Why it matters:** Recon aid — an attacker learns whether a key is set, which provider, filesystem layout, internal failure modes. Low impact alone, compounds with the unauthenticated routes.
- **Fix:** Log the detail server-side, return a generic message + an error id to the client:
  ```js
  catch (e) { console.error('[llm]', templateKey, e); res.status(500).json({ ok:false, error:'internal_error' }); }
  ```
- **Effort:** XS.

### P3 — backlog

#### [P3-1] Dependencies are current — no action, noting for the record
- **Where:** `server/package.json`, installed `node_modules`.
- **What:** Installed versions: **express 4.22.1** (caret-resolved up from the 4.19.2 floor — patched past CVE-2024-29041 open-redirect and CVE-2024-43796 XSS that affected <4.20/4.21), **cheerio 1.2.0**, **cors 2.8.6**, **dotenv 16.6.1**. No known criticals in these installed versions as of the knowledge cutoff. `body-parser 1.20.5` (transitive) is patched. Caret ranges (`^`) mean a fresh `npm install` floats — fine for now, pin before launch.
- **Fix:** Run `npm audit` against the lockfile on the deploy host to confirm (I could not run it live here). Pin exact versions in `package.json` before the production deploy so the lockfile is authoritative. Enable Dependabot on the repo.
- **Effort:** XS.

#### [P3-2] `credentials.json` flat-file store won't survive a real deploy
- **Where:** `server/routes/credentials.js:30,54-59` (writes to `data/credentials.json` on disk).
- **What:** Credentials persist to a tracked JSON file on the server's local disk. On ephemeral/serverless hosts (Vercel, Render free tier, Fly) the filesystem is non-persistent — minted credentials vanish on redeploy/restart. It's also a write-contention risk under concurrency (no locking; concurrent mints can lose writes). The file is tracked in git (currently empty — fine), but if it ever holds real records, you'd be committing user PII.
- **Why it matters:** Not a classic security hole, but a data-integrity + accidental-PII-in-git risk. Move credential storage to the same DB as auth (Supabase) when P0-1 is built. Add `server/data/credentials.json` to `.gitignore` now so real records never get committed.
- **Fix:** `.gitignore` the file today; migrate the store to Postgres/Supabase with the auth work.
- **Effort:** XS now, M with the auth migration.

#### [P3-3] JARVIS-side: `.claude/settings.local.json` allows broad `git push *` / `git commit` in this repo
- **Where:** `.claude/settings.local.json`.
- **What:** The local Claude permissions allow `Bash(git push *)`, `Bash(git add *)`, `Bash(git commit -m ' *)`. Proportionate for a solo operator, but `git push *` with a wildcard would let an agent push to any remote/refspec. Noting per the JARVIS-surface mandate, not a live exploit.
- **Fix:** Tighten to `Bash(git push origin *)` if you want to constrain the remote. Low priority — single operator.
- **Effort:** XS.

## Not checked

- **Live deploy posture** — no running instance or host given. The HTTPS assumption, the actual `TRUST_PROXY_HOPS` value, whether `authoring.html` is actually served publicly, and whether `CORS_ORIGIN`/`NODE_ENV` are set in prod `.env` are all **unverified**. To check: point me at the deploy target (host + the rendered `/api/health` response) and I'll confirm `hasKey`, the trust-proxy hop count, and which files are publicly reachable.
- **`_combined.js` deep review** — scanned for keys/secrets/Supabase/direct-API only (clean except the same direct-call path as the HTML). It looks like an older bundled copy of the app logic; if it's dead/unshipped, delete it to shrink attack surface. Confirm whether it's served.
- **The 98 frontend `innerHTML` sinks** — not individually traced (P2-3). Needs a focused cross-user-render pass.
- **Supabase RLS** — **nothing to check**: no Supabase client is wired (only referenced in code comments as a future spec). The "audit RLS table-by-table" item in the brief is N/A for this codebase as it stands. When you wire Supabase Auth (P0-1), RLS becomes the central audit item — every table off by default, write the policy in the same migration.
- **`npm audit` live run** — could not execute against the deploy host; deps look current from installed versions but confirm on the host.

## For Vision (knowledge-gap topics)

The P0s are not one-off slips — they trace to two genuine missing models (auth-as-identity-source, and where cost/abuse controls must be mounted). The CORS/`*` default is also a recurring mental-model gap, not a typo. Three topics:

- How browser-issued identity (client-generated userIds, localStorage "sessions") fails as an authorization basis, and why server-trusted identity (verified JWT `sub` from an IdP) must be the source for any per-user read/write or credential issuance — worked against the Supabase Auth model Alt. Ego will adopt.  [ultron alt-ego 2026-06-16 P0-1]
- Denial-of-Wallet / OWASP LLM10 (Unbounded Consumption): where rate-limiting and input-bounding must sit (every paid route, not the convenient one), per-user vs per-IP keying, and why a client-supplied session id can't be the limiter key.  [ultron alt-ego 2026-06-16 P0-2]
- Secure CORS configuration: why `origin: '*'` is a production footgun, the interaction between CORS, credentials, and unauthenticated state-changing endpoints, and fail-closed config patterns (refuse-to-boot on `*` in prod).  [ultron alt-ego 2026-06-16 P1-1]

## Next pass

1. **The focused frontend XSS pass (P2-3):** trace only the cross-user render paths in `alt-ego-app.html` — Brotherhood/shared/leaderboard surfaces where one user's free text renders in another's session. That's where stored XSS lives in an identity app, and it's the one thing this gate deliberately didn't finish.
2. **Re-audit after auth lands.** Once Supabase Auth is wired for P0-1, the surface shifts to: RLS on every table, JWT verification on the Express middleware, and re-keying the rate-limiter on `sub`. That's a new audit, and it's the one that actually clears Alt. Ego for beta.

What would unlock more: the live deploy target (host + `/api/health` output) to verify deploy posture, and confirmation of whether `authoring.html`/`_combined.js` are publicly served.
