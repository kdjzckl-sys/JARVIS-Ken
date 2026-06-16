---
agent: vision
query: Production-readiness STANDARD for Alt. Ego's real stack (static SPA + Express LLM-proxy + Supabase) — a gradeable pre-deploy security bar
date: 2026-06-16
mode: dossier
domain: secure-coding
top_finding: For a key-proxy architecture, "production-ready" is six fail-closed gates — secret isolation, proxy authn+cost control, Express hardening (helmet/CORS/error hygiene), static-SPA XSS+CSP, Supabase anon/service_role boundary, and an ops baseline — and the current Alt. Ego server clears the cost-abuse gate but has NO helmet, NO real authn on proxy routes, a wildcard CORS default, and a JSON-file credential store committed to git.
applies_to: [alt-ego]
connects_to: [2026-06-09-rate-limiting-per-user-per-ip-ai-cost-abuse, 2026-06-01-secrets-hygiene-end-to-end, 2026-06-05-owasp-top-10-2021-nextjs-supabase, 2026-05-25-supabase-row-level-security, 2026-05-26-jwt-vs-sessions-supabase-nextjs, 2026-06-06-input-validation-vs-output-encoding, 2026-05-27-prompt-injection-tool-use-authorization]
---

# Alt. Ego Production-Readiness Standard (static SPA + Express LLM-proxy + Supabase)

## Mode
Dossier — one concrete artifact: the gradeable "what done looks like" bar for THIS stack, read against the real files in `C:\Users\lionelke\Downloads\Alt.-Ego-\` so Ultron's parallel code audit has a rubric to score findings against. This is the standard, not the audit.

## Answer

"Production-ready" for a key-proxy app is six gates, each fail-closed. Grade every audit finding against the matching item. P0 = ships-broken / wallet-or-data exposure; P1 = real exposure under normal use; P2 = hardening / hygiene.

**Gate 1 — Secrets & key isolation**
- [ ] LLM/API keys exist ONLY in server `process.env`, never in client bundles, never in `localStorage`. *(P0)*
- [ ] `.env` git-ignored AND never present in history; a key that ever touched git is treated as compromised and rotated, not deleted. *(P0)*
- [ ] No real secret-shaped strings in committed source (placeholders OK). *(P1)*
- [ ] Documented key-rotation path: provider console revoke + new key + redeploy, achievable in minutes. *(P1)*
- [ ] No PII/credential data file committed to the repo. *(P0 once populated)*

**Gate 2 — LLM-proxy hardening (OWASP LLM Top 10 2025)**
- [ ] Every paid route is metered BEFORE the model call (per-IP floor + per-session cap). *(P0 — LLM10 Unbounded Consumption / Denial-of-Wallet)*
- [ ] Per-field input bounds run before any token is spent. *(P1 — LLM10)*
- [ ] Real authn on routes that spend money or write data — not just an unauthenticated rate limiter. *(P1, hard P0 at public beta scale)*
- [ ] Untrusted user input is fenced/labeled as data, never concatenated into the system instruction. *(P1 — LLM01 Prompt Injection)*
- [ ] Model output that hits the DOM or a downstream sink is treated as untrusted and encoded at the sink. *(P0 — LLM05 Improper Output Handling; this is the bridge to Gate 4)*
- [ ] Per-template `max_tokens` caps and a hard provider spend cap / billing alert exist. *(P1)*

**Gate 3 — Express/Node prod hardening**
- [ ] `helmet()` (or equivalent explicit security headers) is mounted. *(P1)*
- [ ] CORS is an explicit origin allowlist in production — never `*`. *(P0 if the API ever sets cookies/credentials; P1 otherwise)*
- [ ] Error responses never leak `e.message`, stack traces, or internal paths to the client. *(P1)*
- [ ] `app.set('trust proxy', <exact hop count>)` matches the deploy topology. *(P1 — wrong value breaks the rate limiter)*
- [ ] TLS terminated in front (HTTPS only, HSTS); no plaintext in prod. *(P0)*
- [ ] `npm audit` clean of high/critical; lockfile committed; deps pinned. *(P1)*

**Gate 4 — Static SPA standard**
- [ ] No `innerHTML` (or equivalent) sink fed by user-, model-, or network-derived data without sanitization/encoding. *(P0 — DOM XSS)*
- [ ] A Content-Security-Policy is set (header preferred; `<meta>` acceptable for a static host) that blocks inline/eval script execution as the XSS backstop. *(P1)*
- [ ] No secret of any kind reaches the client; the "paste your own key into localStorage" fallback is gated/removed for the public beta. *(P0)*
- [ ] Session/auth state uses Supabase's httpOnly-cookie path, not bearer tokens hand-stored in `localStorage`. *(P1)*

**Gate 5 — Supabase prod standard**
- [ ] `service_role` key is server-only; the client only ever sees the `anon`/publishable key. *(P0)*
- [ ] RLS is ENABLED on every user-data table, with deny-by-default policies — not "enabled but no policy" and not relying on `service_role` to bypass. *(P0)*
- [ ] Supabase `get_advisors` security lints clean before launch. *(P1)*

**Gate 6 — Deploy & ops baseline**
- [ ] Structured request/error logging that excludes secrets and prompt PII. *(P1)*
- [ ] Abuse signal: spend-per-window and 429-rate are observable. *(P1)*
- [ ] Automated DB backups verified restorable (Supabase paid tier or manual). *(P1)*
- [ ] Health endpoint doesn't leak config beyond a boolean (current `/api/health` returns `hasKey` boolean — fine; don't add model/provider detail for unauthenticated callers). *(P2)*

---

## How it works (evidence, tied to the real files)

### Gate 1 — Secrets & key isolation
The whole architecture exists to satisfy one rule: the API key never reaches the browser. The standard for a key-proxy is (a) keys live in server env only, (b) the client calls your proxy, never the provider, (c) any key that touched a client or a git commit is dead and must be rotated [1][2]. NIST SP 800-57 and OWASP's Secrets Management Cheat Sheet both make rotation — not just removal — the required response to exposure, because git history and CDN caches are append-only from the attacker's view [2][3].

Against the repo: `server/.env.example` ships empty keys with a "do NOT commit .env" banner; `.gitignore` covers `.env`/`.env.*.local`; `git ls-files` shows no tracked `.env` and history search for `sk-ant` returns only a placeholder in an HTML input field — **Gate 1 secret-isolation clears.** Two gaps remain: (1) `server/data/credentials.json` is git-tracked — currently `{ "credentials": [] }`, harmless now, but the moment it holds real Pathway Marks (which carry `userId`) it commits user data to history; move it out of the tree to Supabase or a git-ignored volume before beta. (2) The README/UI still advertises a "paste your key into localStorage" fallback — see Gate 4.

### Gate 2 — LLM-proxy hardening
OWASP's LLM Top 10 (2025) names the two risks this proxy lives or dies on: **LLM10 Unbounded Consumption** (the Denial-of-Wallet case — an open `/api/llm/*` route burns real Anthropic credit) and **LLM01 Prompt Injection** [4][5]. The production bar:

- **Cost control before the model call.** `server/routes/_llm-guard.js` already implements the correct shape your own rate-limiting brief specified [[2026-06-09-rate-limiting-per-user-per-ip-ai-cost-abuse]]: a per-IP fixed-window floor (30/min) on the whole router, a per-session hourly cap (10/hr) keyed on `sha256(sessionId+ip)` so rotating a body field can't bypass it, per-field input bounds (`MAX_STRING_LEN`/`MAX_ARRAY_LEN`/depth/key caps) that reject oversized payloads at 400 before a token spends, and fail-closed behavior (limiter throw → 429). **This gate's cost-abuse half clears, and clears well.** The code's own header flags the one known hole: counters are per-process, so going multi-instance multiplies the limit by instance count — swap the `Map` for a shared store (Upstash/Redis) before horizontal scaling.
- **Authn is the missing half.** The limiters gate *volume*, not *identity*. There is no authentication on `/api/llm/*` or `/api/credentials/mint` — anyone who can reach the host can generate pathways and mint credentials. Pre-beta on an obscure URL that's an accepted tradeoff; at public beta it's a P1 trending P0. The fix is already teed up in the guard's own comment: when Supabase auth lands, key the session limiter on the verified JWT `sub` and reject unauthenticated calls on the spend/write routes. This is exactly the "real auth fill" your JWT brief specified [[2026-05-26-jwt-vs-sessions-supabase-nextjs]].
- **Prompt-injection posture.** `routes/llm.js` builds prompts by `String.split('{{slot}}').join(value)` — it string-concatenates user `data` directly into the same prompt that carries `SYSTEM_POLICY`. The Anthropic Messages API only has one `role: user` content here, so there's no system/user role separation; the SYSTEM_POLICY is just a text prefix the user content can argue with. The standard (your own injection brief [[2026-05-27-prompt-injection-tool-use-authorization]] and OWASP LLM01 [5]) is: put policy in the actual `system` parameter, fence user data in delimiters and tell the model to treat it as untrusted data, and — critically — never let injection cross a *trust boundary*. Here the blast radius is bounded (the model only returns text/JSON to one user; the forced-tool `build_course_pathway` path plus `validatePathway()` means even a hijacked model can't emit arbitrary structure that escapes the renderer). So injection is P2 for the generation routes as built — worth fixing, not a launch blocker — *provided* Gate 4 holds, because the real damage path is injected model output reaching an `innerHTML` sink.
- **Output handling (LLM05).** This is where Gate 2 and Gate 4 fuse. Model output is rendered into a DOM that uses `innerHTML` 98 times. If any model-returned string reaches `innerHTML` unescaped, prompt-injection becomes stored XSS. That makes the output-encoding item a P0 — see Gate 4.

### Gate 3 — Express/Node prod hardening
Express's own "Production Best Practices: Security" page is the canonical checklist [6]: use Helmet, set `trust proxy` correctly, don't run with `NODE_ENV` unset, handle errors without leaking, keep deps current. Against `server.js`:
- **No `helmet`.** `package.json` deps are `cheerio, cors, dotenv, express` — Helmet isn't installed. Helmet sets `X-Content-Type-Options: nosniff`, `X-Frame-Options`/frame-ancestors, removes `X-Powered-By`, and can set a CSP and HSTS [6][7]. For an API that returns JSON this is lower-stakes than for an HTML app, but `views/cert.html` and `/api/credentials/cert/:id` render server HTML — those responses need the headers. **Gate 3 helmet item fails: add `app.use(helmet())`.**
- **CORS default is `*`.** `server.js` reads `CORS_ORIGIN || '*'` and `.env.example` ships `CORS_ORIGIN=*` with a "local dev only" note. The standard is an explicit allowlist in prod [6][8]. It's `*` so it's not currently sending credentials (the spec forbids `Access-Control-Allow-Credentials: true` with `*` [8]), but the launch bar is: set `CORS_ORIGIN` to the real beta origin(s). **Item fails until that env is set in prod.**
- **Error leakage.** `makeHandler` returns `error: String(e.message || e)` to the client on 500, and the LLM callers throw provider messages (`j.error.message`). That can surface Anthropic/OpenAI internals or "ANTHROPIC_API_KEY not set" to an attacker probing the host. Standard: log the detail server-side, return a generic `{ ok:false, error:'internal_error' }`. **Fails.**
- **`trust proxy`.** `server.js` reads an exact numeric hop count from env and defaults to 0, with a loud comment warning never to set `true`. This is correct and rare-to-get-right — **clears.** Just remember to set `TRUST_PROXY_HOPS=1` (or whatever the host edge count is) at deploy, or the per-IP limiter keys on the proxy's IP and collapses everyone into one bucket.
- **TLS/HTTPS** is a deploy-platform property, not in code — required, verify HSTS at launch.
- **Dependency hygiene:** Express `^4.19.2` is current-enough (4.19 fixed the open-redirect CVE-2024-29041) but run `npm audit` and pin before launch [6].

### Gate 4 — Static SPA standard
This is the highest-risk gate because `alt-ego-app.html` is a ~700KB single-file vanilla-JS app with **98 `innerHTML` assignments and no framework auto-escaping** and **no CSP `<meta>` in the head** (head has only charset + viewport). The standard for innerHTML-heavy vanilla JS [9][10]:
- Any value that is user-, model-, or network-derived must reach the DOM via `textContent`/`createElement`/`setAttribute`, or be sanitized with a vetted library (DOMPurify) before `innerHTML`. Static template strings with no interpolated untrusted data are fine; the audit's job (Ultron's) is to find the ones that interpolate. The *standard* says: zero unsanitized untrusted→innerHTML paths. **This is the P0 to grade hardest.**
- **CSP as backstop.** OWASP's XSS Prevention and CSP cheat sheets make CSP the defense-in-depth that contains an XSS you missed [10][11]. For a static host, a `<meta http-equiv="Content-Security-Policy">` with `default-src 'self'; script-src 'self'` (no `'unsafe-inline'`/`'unsafe-eval'`) neuters injected `<script>` and most inline handlers. The wrinkle: a 700KB inline-`<script>` HTML file likely *relies* on inline script, which a strict CSP blocks — moving to external JS (the `_combined.js` already exists) or nonces is the real work. **Fails today; non-trivial to fix — flag it now so it's scoped, not discovered at launch.**
- **The localStorage key fallback.** The UI literally says: *"paste-key fallback stores the key in localStorage. Any script on this page can read it."* That's an honest warning, but in production it's a foot-gun: an attacker key, a phished user, or one XSS reads it. **Standard: remove the paste-key path for public beta; backend-only.** The app already probes `/api/health` and prefers the proxy — make the proxy mandatory in prod builds.
- **Auth/session:** when Supabase auth lands, use the httpOnly-cookie session path per [[2026-05-26-jwt-vs-sessions-supabase-nextjs]], not hand-stored bearer tokens in `localStorage` (which the 98 innerHTML sinks make readable by any XSS).

### Gate 5 — Supabase prod standard
**Verified finding: Supabase is not yet wired into the server.** The only "supabase" hit in `server/` is a *comment* in `_llm-guard.js` ("If/when Alt. Ego wires Supabase auth…"). The brief's premise that "Supabase is used in `_llm-guard.js`" is inaccurate against the current code — it's referenced as a future plan, not a dependency (no `@supabase/supabase-js` in `package.json`). So Gate 5 is **forward-looking**, and that's the right time to set the standard before the wiring exists:
- `service_role` key never leaves the server; the browser gets only the `anon`/publishable key [12][13]. Your RLS brief already nails why: `service_role` *bypasses RLS entirely*, so a leaked service key is a full DB breach [[2026-05-25-supabase-row-level-security]].
- RLS **enabled with explicit policies** on every user table. "Enabled, no policy" = deny-all (safe but broken); "disabled" on a table exposed via the anon key = public read/write (catastrophic). Deny-by-default, then add `auth.uid() = user_id` policies [12].
- Run Supabase `get_advisors` (security lints) and clear them before launch — it catches RLS-disabled tables and exposed columns automatically [13].
- Don't repeat the cross-venture footgun the wiki already records for [[supabase]]: "service_role bypass is the recurring footgun."

### Gate 6 — Deploy & ops baseline
"Production" minimally means more than "runs on localhost" [6][14]: HTTPS, a process supervisor (PM2/systemd/platform), structured logging that excludes secrets and prompt content, observable spend (so a Denial-of-Wallet attack is *seen*, not discovered on the invoice), automated restorable backups, and `NODE_ENV=production`. Current logging is `console.log` of config on boot (fine) — add per-request error logging server-side once Gate 3's error-hygiene fix lands so you keep the detail you stop sending to clients.

## How this applies to Kenneth's stack
This *is* the Alt. Ego stack — every item above is graded against the real files. The headline for the move-to-prod decision: the **cost-abuse gate (the thing that protects your Anthropic bill) is genuinely well-built** — `_llm-guard.js` is a textbook fail-closed limiter and matches the spec you wrote yourself. The gaps that block a clean launch are, in priority order: (P0) the missing CSP + auditing the 98 innerHTML sinks, the localStorage paste-key fallback, and getting `credentials.json` out of git before it holds real users; (P1) add `helmet()`, lock `CORS_ORIGIN` off `*`, stop leaking `e.message` on 500s, and add real authn to the mint/generate routes when Supabase auth lands; (P2) move prompt policy into the `system` param and fence user data. Hand this checklist to Ultron's audit as the rubric — each finding gets a gate + a P-level.

## How this connects to the wiki
- Strengthens: `[[2026-06-09-rate-limiting-per-user-per-ip-ai-cost-abuse]]` — the `_llm-guard.js` implementation is the live proof-of-concept of that brief; this dossier confirms it shipped correctly and names the multi-instance caveat.
- Strengthens: `[[2026-06-01-secrets-hygiene-end-to-end]]` — adds the concrete "leaked key in git = rotate not delete" + "don't commit the credential JSON" rules for this repo.
- Strengthens: `[[2026-06-05-owasp-top-10-2021-nextjs-supabase]]` — extends the OWASP grading to a non-Next.js static-SPA + Express surface, plus OWASP LLM Top 10.
- Strengthens: `[[2026-05-25-supabase-row-level-security]]` / `[[2026-05-26-jwt-vs-sessions-supabase-nextjs]]` — the Gate 5 + auth items are the forward-looking application of both.
- Contradicts: the recorded stack assumption — wiki/memory list Alt. Ego as "Next.js + Supabase." **It is not.** It's a vanilla-JS static SPA + Express LLM-proxy, with Supabase still un-wired (referenced only in a comment). The `[[alt-ego]]` entity page and `kenneth.md` infra line should be corrected.
- New page worth writing: `[[alt-ego-production-readiness-standard]]` — promote this six-gate checklist to a reusable concepts page Ultron cites on every Alt. Ego audit.
- New page worth writing: `[[denial-of-wallet]]` — OWASP LLM10 deserves its own concept node; it's the central threat this whole architecture answers.

## Where we're uncertain
- **Supabase wiring is absent in the code I read** — if there's a separate, uncommitted Supabase integration (edge functions, a different branch), Gate 5 should be graded against that, not this. Verify before treating Gate 5 as purely forward-looking.
- **The 98 innerHTML sinks are a count, not a verdict.** Whether each is fed untrusted data is Ultron's line-by-line job; I'm setting the bar (zero unsanitized untrusted→innerHTML), not declaring how many violate it.
- **CSP feasibility on the inline-script HTML** is real engineering, not a config toggle — a strict CSP may break the current single-file build until script moves external. Scope it as work, not a checkbox.
- **OWASP LLM Top 10 version:** I'm citing the 2025 list (LLM01 Prompt Injection, LLM10 Unbounded Consumption). Numbering shifted from the 2023/2024 lists; confirm against the current genai.owasp.org release at audit time [4][5].
- Express 4.x is EOL-track as 5.x is now stable; not a launch blocker, but a migration to note. (inference — verify current 4.x support window at deploy.)

## If Kenneth wants to push further
1. A focused dossier on **CSP for inline-heavy static apps** — strict-dynamic, nonces vs hashes, and the exact path to a `script-src 'self'` policy without rewriting the whole single-file build. This is the single most leveraged hardening item and the hardest one.
2. A **DOMPurify vs manual-encoding** concept brief for the vanilla-JS render layer — when sanitization beats `textContent`, what config to use, and the supply-chain cost of adding it, so the innerHTML remediation is principled rather than whack-a-mole.

## Sources

Accessed 2026-06-16. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conf talks, recognized practitioners), **scraped** (SO / blog / marketing / Wikipedia).

1. **OWASP Secrets Management Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html — rotation-on-exposure, no-secrets-in-source. Tier: primary.
2. **NIST SP 800-57 Part 1 Rev. 5, Key Management.** https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final — key lifecycle / rotation as the response to compromise. Tier: primary.
3. **OWASP ASVS v4 (V2/V6/V14).** https://owasp.org/www-project-application-security-verification-standard/ — the verification-level framing behind "gradeable bar." Tier: primary.
4. **OWASP Top 10 for LLM Applications (2025).** https://genai.owasp.org/llm-top-10/ — LLM01 Prompt Injection, LLM10 Unbounded Consumption (Denial-of-Wallet). Tier: primary.
5. **OWASP LLM01:2025 Prompt Injection + LLM05 Improper Output Handling (detail pages).** https://genai.owasp.org/llmrisk/llm01-prompt-injection/ — injection across trust boundaries, output-as-untrusted. Tier: primary.
6. **Express — Production Best Practices: Security.** https://expressjs.com/en/advanced/best-practice-security.html — Helmet, trust proxy, error handling, CORS, deps, TLS. Tier: primary.
7. **Helmet docs.** https://helmetjs.github.io/ — exact headers set, CSP/HSTS config. Tier: primary.
8. **MDN — CORS / Access-Control-Allow-Origin.** https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS — wildcard vs credentials rule, allowlist guidance. Tier: primary.
9. **MDN — Element.innerHTML (security considerations).** https://developer.mozilla.org/en-US/docs/Web/API/Element/innerHTML — why innerHTML with untrusted input is a DOM-XSS sink; textContent alternative. Tier: primary.
10. **OWASP Cross-Site Scripting Prevention Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html — context-aware encoding, DOMPurify for innerHTML. Tier: primary.
11. **OWASP Content Security Policy Cheat Sheet / MDN CSP.** https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html — CSP as XSS backstop, script-src 'self', no unsafe-inline. Tier: primary.
12. **Supabase Docs — Row Level Security & Going to Production.** https://supabase.com/docs/guides/database/postgres/row-level-security — RLS enable + policy, anon vs service_role boundary. Tier: primary.
13. **Supabase Docs — Production Checklist + Security Advisors.** https://supabase.com/docs/guides/platform/going-into-prod — service_role server-only, advisor lints, backups. Tier: primary.
14. **Node.js — Security Best Practices.** https://nodejs.org/en/learn/getting-started/security-best-practices — prod env, dependency hygiene, error handling. Tier: primary.
15. **Alt. Ego repo (read 2026-06-16):** `server/server.js`, `server/routes/_llm-guard.js`, `server/routes/llm.js`, `server/routes/credentials.js`, `server/.env.example`, `server/package.json`, `.gitignore`, `alt-ego-app.html` (innerHTML/localStorage grep), `git log/ls-files`. — Tier: primary (the target system).

### Triangulation notes
- **"Keys must be server-only + rotate-on-exposure"**: OWASP Secrets [1] + NIST 800-57 [2] + Node best-practices [14] converge; all treat exposed-then-removed as still-compromised. Repo state verified: no `.env` tracked, no real key in history.
- **"Denial-of-Wallet is the load-bearing LLM-proxy risk"**: OWASP LLM10 [4] + the live `_llm-guard.js` implementation + your prior rate-limiting brief converge — and the code matches the recommended control, so this is verified-built, not just recommended.
- **"innerHTML + no CSP = the SPA's biggest exposure"**: MDN [9] + OWASP XSS [10] + CSP guidance [11] agree on the sink and the backstop; the 98-count and missing-CSP are verified facts of the file, the per-sink verdict is deferred to Ultron's audit.
- **"Supabase not yet wired"**: verified by grep (`server/` has one comment-only reference) + absence from `package.json` — contradicts the recorded "Next.js + Supabase" stack assumption.
