---
agent: vision
query: Safe redirect-target validation after auth — WHATWG authority-state parsing (//, /\, \/), the correct returnTo algorithm, and why signing a redirect target into OAuth `state` makes the CSRF defense vouch for the payload
date: 2026-09-01
mode: dossier
domain: secure-coding
top_finding: "Every string that reaches the WHATWG parser's authority states is off-origin, and `//`, `/\`, `\/`, `\\` and `///` all reach them — but the deeper failure is architectural: alt-ego signs caller-supplied `returnTo` into the OAuth `state`, so the HMAC attests to the attacker's payload and `st.returnTo` reads like trusted server state at the redirect line. Verified: the state nonce is never bound to the user agent, so it isn't RFC 6749 §10.12 CSRF binding either."
applies_to: [alt-ego, auctus, jarvis, general]
connects_to: [supabase-auth-model, 2026-07-14-safe-redirect-validation, 2026-08-17-alt-ego-neon-auth, altego-mobile-audit-2026-07-14, 2026-06-08-csrf-samesite-double-submit-tokens, 2026-05-26-jwt-vs-sessions-supabase-nextjs, 2026-06-30-channel-aware-authorization-multi-entrypoint]
---

# Authority-Relative URLs and the OAuth `state` Payload Problem

`VERIFY: (1) the fix Ultron proposed for alt-ego P1-1 (/^\/(?!\/)/.test(rt) && !rt.includes('\\')) is incomplete as a general predicate — the ASCII-tab form defeats it, and only an Express-version-specific encoding detail neutralizes it at that call site; (2) alt-ego's OAuth state nonce is never bound to the user agent (no cookie is set anywhere in server/), so it does not implement RFC 6749 §10.12 CSRF binding at all; (3) the alt-ego Google flow sends no code_challenge, so PKCE is not an alternative CSRF defense there.`

## Mode

**dossier** — this is a deep file on two concrete artifacts read directly: the WHATWG URL Standard's basic-URL-parser state machine (the exact clauses that route `/\host` into an authority state), and the `state` parameter as specified in RFC 6749 §10.12 / RFC 9700 §2.1. Both were traced against live source (`Alt.-Ego-/server/routes/auth.js`, `_tokens.js`, Express 4.22.2, `encodeurl` 2.0.0) and against a real 2026 advisory pair that failed this exact way. This is the second pass on the class; [[2026-07-14-safe-redirect-validation]] covered the `new URL(next, base)` trap and the single-leading-slash predicate, and is not re-tread here.

## Answer

`startsWith('/')` is a string test. Same-origin-ness is decided by a state machine. The WHATWG basic URL parser has a set of **authority states**, and the moment parsing enters one, the next characters become a *host* — the base URL's host is discarded. For a special scheme (`http`/`https`/`ws`/`wss`/`ftp`/`file`), five distinct inputs reach an authority state: `//host`, `/\host`, `\/host`, `\\host`, and `///host`. `startsWith('/')` accepts three of them. The single-leading-slash regex `/^\/(?!\/)/` still accepts `/\host` — which is precisely how Angular SSR shipped **CVE-2026-33397** (2026-03-19) as an incomplete fix for **CVE-2026-27738**, in the same quarter Kenneth hit this.

The second half is worse and is the genuinely new ground. Alt. Ego takes `?returnTo=` from the query string at `auth.js:214`, HMAC-signs it into the OAuth `state` at `_tokens.js:113`, and at `auth.js:333` reads it back as `st.returnTo`. The signature is not broken — it is working exactly as designed, and that is the problem. An HMAC attests to **provenance, not safety**: it proves *we* minted the blob, and we mint whatever the query string contains. What the signature actually buys the attacker is *laundering* — at line 333 the value no longer looks caller-supplied, it looks like verified server state, which is why a one-character predicate was considered sufficient there. Compounding it: the nonce inside that state is **never compared to anything** (verified — zero `Set-Cookie`/cookie usage anywhere in `server/`), so `state` is a self-signed token, not the user-agent binding RFC 6749 §10.12 requires, and the flow sends no `code_challenge`, so PKCE isn't covering for it.

## How it works

### 1. The empirical surface (measured, not recalled)

Ran against Node 24.13.1, resolving each candidate `returnTo` against `https://altego.app` and scoring it under four candidate predicates:

| input | `startsWith('/')` | `/^\/(?!\/)/` | `+ !includes('\')` | `/^\/[^/\\]/` | resolves to origin |
|---|---|---|---|---|---|
| `/dashboard` | pass | pass | pass | pass | `https://altego.app` |
| `//evil.example.com` | **pass** | block | block | block | **`https://evil.example.com`** |
| `/\evil.example.com` | **pass** | **pass** | block | block | **`https://evil.example.com`** |
| `\/evil.example.com` | block | block | block | block | `https://evil.example.com` |
| `\\evil.example.com` | block | block | block | block | `https://evil.example.com` |
| `///evil.example.com` | **pass** | block | block | block | **`https://evil.example.com`** |
| `/<TAB>/evil.example.com` | **pass** | **pass** | **pass** | **pass** | **`https://evil.example.com`** |
| `/<LF>/evil.example.com` | **pass** | **pass** | **pass** | **pass** | **`https://evil.example.com`** |
| `/%2f%2fevil.example.com` | pass | pass | pass | pass | `https://altego.app` (safe) |
| `/@evil.example.com` | pass | pass | pass | pass | `https://altego.app` (safe) |

Two results worth sitting with. **The tab/newline forms defeat every string predicate in the family**, including the one Ultron proposed in the P1-1 fix note. And `/@evil.example.com` and `/%2f%2f...` are *safe* — which tells you the danger isn't "attacker-looking characters," it's specifically **entering an authority state**.

### 2. Why the parser does this — the spec trace

The WHATWG URL Standard's basic URL parser is a state machine, and the whole behavior falls out of three clauses [1]:

- **Input sanitization, before any state runs.** "If input contains any leading or trailing C0 control or space… Remove any leading and trailing C0 control or space from input." Then: "If input contains any ASCII tab or newline… **Remove all ASCII tab or newline from input.**" This is a *deletion*, not a rejection — it happens with only a validation error logged, and browsers do not surface validation errors. So `/<TAB>/evil.com` is `//evil.com` before the state machine sees a single character. Your regex inspected a string the parser will never parse.
- **`relative state`.** Reached when the input has no scheme and a base URL exists. "If c is U+002F (/), then set state to **relative slash state**. Otherwise, if url is special and c is U+005C (\\), *invalid-reverse-solidus validation error*, set state to **relative slash state**." Note that both `/` and `\` land in the same place — the error is diagnostic only.
- **`relative slash state`.** "If url is special and c is U+002F (/) **or U+005C (\\)**, then: if c is U+005C (\\), *invalid-reverse-solidus validation error*. Set state to **special authority ignore slashes state**." And that state: "If c is neither U+002F (/) nor U+005C (\\), then set state to **authority state** and decrease pointer by 1" — i.e. it eats an unbounded run of slashes and backslashes in any mix, then everything after becomes userinfo/host. That is why `///host`, `/\host`, `\/host`, `\\host` and `//\host` are all identical to `//host`.

The load-bearing generalization: **a special-scheme URL cannot distinguish `/` from `\` in the authority region.** Any predicate that names one and not the other is a denylist with a known gap, which is exactly the failure mode OWASP's cheat sheet warns about ("This should be based on an allow-list approach, rather than a denylist") [5].

### 3. Where the framework silently saves you — and why you can't rely on it

Alt. Ego's redirect is `res.redirect(dest + '#access_token=…')` on Express 4.22.2. Two measured layers sit between the predicate and the browser:

- **Node's HTTP header validation** rejects LF/CR in a header value outright (`ERR_INVALID_CHAR`) → the request 500s. So the newline form is *not* exploitable through a `Location` header on any Node server; it's a CRLF-injection guard doing double duty. **TAB is a legal HTTP field-value character (HTAB) and passes** — a raw `res.writeHead(302, {Location: '/<TAB>/evil.example.com#…'})` emits it verbatim, and the browser then strips it per clause 1 above.
- **Express's `encodeurl` 2.0.0** percent-encodes the tab to `%09`, which lands in *path* state, not authority state. Measured through a live Express 4.22.2 server: `tab → /%09/evil.example.com` → stays on `altego.app`. But the same run shows `encodeurl` passes `\`, `//` and `///` **through untouched** (its allowed-character class `\x3F-\x5F` covers U+005C). This is not accidental: Express 4.19.2 changed exactly this encoding path to fix **CVE-2024-29041** [7], whose whole subject was "malformed URLs… evaluated in unexpected ways by common redirect allow list implementations."

So: the tab bypass is real as a class and dead at *this* call site, saved by a transitive dependency's character class that changed for security reasons within the last two years and is documented nowhere in the predicate. That is not a defense — it is a coincidence with a version number. Two places it evaporates: (a) a client-side hop (`location.href = dest`) has no `encodeurl` in the path at all — alt-ego's `public/auth-callback.html:98` currently hardcodes `/alt-ego-app.html`, so it's clean *today*, but it is exactly where a "honor returnTo on magic-link too" feature would land; (b) Next.js `redirect()` / `NextResponse.redirect`, which is a different encoding path entirely.

### 4. This is not theoretical — it shipped twice in Angular this year

- **CVE-2026-27738** / GHSA-xh43-g2fq-wjrj (2026-02-25, moderate) — `@angular/ssr` open redirect via `X-Forwarded-Prefix`: the normalizer stripped only a *single* leading slash, so `///evil.com` survived [8].
- **CVE-2026-33397** / GHSA-vfx2-hv2g-xj5f (2026-03-19, moderate, CVSS v4 6.9) — *"Protocol-Relative URL Injection via Single Backslash Bypass in Angular SSR"*, explicitly **"an incomplete fix for CVE-2026-27738."** The corrected logic blocked multiple leading slashes and missed `\evil.com`, which the app prefixed into `/\evil.com`; "Browsers interpret the `/\` sequence as `//`." Patched in 20.3.21 / 21.2.3 / 22.0.0-next.2 [9].

A framework team with a dedicated security process, having *just* fixed this class, re-shipped it three weeks later by enumerating slash forms instead of enumerating parser states. That is the argument for the resolve-and-compare step below rather than a cleverer regex.

### 5. The correct decision procedure for a post-auth `returnTo`

Ordered, and each step exists because the one above it is insufficient alone:

**Step 0 — don't take a URL.** OWASP's strongest form: "have the user provide short name, ID or token which is mapped server-side to a full target URL" [5]. If the set of post-login destinations is finite (it is, for Alt. Ego — Astra, Higher-Self, Brotherhood, a course, a credential), accept `?to=astra` and look it up. This removes the class rather than filtering it. Second-strongest: if nothing passes `returnTo` today, **delete the parameter**.

**Step 1 — validate at mint time, not only at use time.** This is the fix to the laundering problem, not a duplicate of step 2. If the value is rejected before it is signed, the signed blob can never contain an attacker payload, and no downstream reader can be fooled by its provenance.

**Step 2 — the predicate, as an allowlist over parser states:**

```js
const ORIGIN = 'https://altego.app'; // fixed constant, never derived from a request header

function safeReturnTo(raw, fallback = '/alt-ego-app.html') {
  if (typeof raw !== 'string' || raw === '' || raw.length > 512) return fallback;
  // (a) reject every byte the URL parser deletes or that can terminate a header.
  //     C0 controls + space + DEL. Do NOT strip-then-accept: reject.
  if (/[\u0000-\u0020\u007F]/.test(raw)) return fallback;
  // (b) must be path-absolute, and must not enter an authority state.
  if (raw[0] !== '/') return fallback;
  if (raw[1] === '/' || raw[1] === '\\') return fallback;
  if (raw.includes('\\')) return fallback;          // belt: no backslash anywhere
  // (c) resolve and CONFIRM it stayed — this is the constraint, not the construction.
  let u;
  try { u = new URL(raw, ORIGIN); } catch { return fallback; }
  if (u.origin !== ORIGIN) return fallback;
  // (d) forward the PARSED pieces, never the raw string. Drop the fragment —
  //     we append our own, and an inherited one is a token-smuggling channel.
  return u.pathname + u.search;
}
```

Three structural points, in priority order over the regex itself:

- **(a) rejects rather than strips.** Stripping tabs and re-testing is fine security-wise but leaves you reasoning about two strings; rejecting means the string you validated is the string you emit.
- **(c) is the actual guarantee.** The regex is a fast pre-filter; `u.origin !== ORIGIN` is what would have caught `/\host`, `///host` and every form nobody has thought of yet — including whatever the next incomplete-fix CVE turns out to be. `ORIGIN` must be a constant, not `appUrl(req)`; deriving it from `Host`/`X-Forwarded-Host` makes the comparison attacker-controlled on both sides. (alt-ego's `appUrl(req)` is worth a separate look for this reason.)
- **(d) drops the fragment.** RFC 9110 §17.11: "when a redirect occurs and the original request's fragment identifier is inherited by the new reference in `Location`, this might have the effect of disclosing one site's fragment to another site. If the first site uses personal information in fragments, it ought to ensure that redirects to other sites include a (possibly empty) fragment component in order to block that inheritance" [4]. RFC 9700 §4.1.3 gives the same countermeasure operationally: attach `#_` [2].

### 6. The `state` parameter — what it's specified to do, and what signing a payload into it costs

**What `state` is for.** RFC 6749 §10.12, verbatim: *"The client MUST implement CSRF protection for its redirection URI. This is typically accomplished by requiring any request sent to the redirection URI endpoint to include a value that **binds the request to the user-agent's authenticated state** (e.g., a hash of the session cookie used to authenticate the user-agent)… The binding value enables the client to verify the validity of the request by **matching the binding value to the user-agent's authenticated state**"* [3]. RFC 9700 §2.1 tightens it to a MUST: *"one-time use CSRF tokens carried in the `state` parameter that are **securely bound to the user agent** MUST be used for CSRF protection"* — with the alternative that a client *"MAY rely on the CSRF protection provided by PKCE"* if it has confirmed AS support [2].

The operative word in both is **binding**. `state` is a *carrier*; the security property lives in the comparison against something only this browser has.

**What alt-ego's state actually is.** `mintOAuthState(nonce, returnTo)` → `mint({ t:'os', nonce, returnTo, exp }, authSecret())` (`_tokens.js:113`). `readOAuthState` → `p.t === 'os' && typeof p.nonce === 'string'` (`_tokens.js:117-120`). The nonce is generated at `auth.js:213`, signed, round-tripped, and **type-checked on return — never compared.** Verified by grep: there is no `Set-Cookie`, no cookie middleware, and no server-side nonce store anywhere in `server/routes/` or `server.js`. So:

1. **It is not §10.12 CSRF binding.** It proves "our `/start` minted this," which any attacker can cause by loading `/start` themselves. There is no user-agent-side counterpart to match against. The code comment at `_tokens.js:107-111` states the intended property ("without it an attacker can feed the callback their own authorization code") — the intent is right and the mechanism is one comparison short. (This is a distinct finding from P1-1 and belongs in Ultron's next pass.)
2. **PKCE is not backstopping it.** The authorization request at `auth.js:217-228` sends `client_id, redirect_uri, response_type, scope, state, access_type, prompt, include_granted_scopes` — no `code_challenge`. So RFC 9700 §2.1's PKCE alternative does not apply, and `state` is the only CSRF defense in the flow.

**Why adding `returnTo` to it is a distinct, compounding defect.** Signing does three things, and only the first is desirable here:

- It gives **integrity** — the value wasn't modified in transit. True, and irrelevant: the attacker doesn't need to modify it, they *authored* it via `?returnTo=`.
- It gives **provenance** — "this server produced this blob." Also true. Also worthless as a safety property, because the server produces whatever the query string says.
- It gives, to the human reading line 333, an **unearned impression of trust.** `st.returnTo` reads as decoded server state, not as `req.query.returnTo` with extra steps. That is the real damage. A signature over unvalidated input is a **laundering step**: it converts attacker data into data that looks internal, and every reader downstream of the verify call inherits the wrong prior. The one-character predicate at line 333 is what that wrong prior looks like in code.

The general rule to carry: **an integrity mechanism attests to provenance, never to safety. Signing untrusted input is not validation — it is a promise to redeliver the attacker's bytes faithfully.** Anything crossing an attacker-reachable boundary in `state` should be an opaque random handle; everything else belongs in the record that handle points to.

**The correct shape:**
```
/start:    rt = safeReturnTo(req.query.returnTo)        // validate BEFORE anything else
           nonce = randomBytes(32).base64url
           store server-side (or in a __Host- HttpOnly SameSite=Lax cookie):
               { nonce -> { returnTo: rt, exp, single_use: true } }
           state = nonce                                 // opaque. nothing else crosses.
/callback: match req.query.state against the stored nonce, constant-time; consume it
           returnTo comes from the SERVER-SIDE record, never from the parameter
           dest = safeReturnTo(record.returnTo)          // validate again at use time
```
SameSite=Lax is correct here: the OAuth callback is a top-level GET navigation, so a Lax cookie is sent. See [[2026-06-08-csrf-samesite-double-submit-tokens]].

### 7. Why the fragment makes this the worst version of the class

RFC 9700 §4.1.2 documents the canonical fragment-exfiltration chain: the AS issues `Location: https://client/cb?...#access_token=…`, the client's open redirector 303s onward *without* a fragment, and — per RFC 9110 §17.11 — *"the user agent will reattach the original fragment… to the URL,"* landing the token on `attacker.example`. The RFC notes this *"allows circumvention even of very narrow redirection URI patterns, but not of strict URL matching"* [2].

Alt. Ego doesn't need that chain. At `auth.js:333-335` the server **mints its own 14-day session and writes it into the fragment itself**, concatenated onto an attacker-chosen destination:

```
302 Location: //evil.example.com#access_token=SESSIONTOKEN
```

verified emitted verbatim through live Express 4.22.2. No reattachment quirk, no pattern-matching weakness, no Google misconfiguration required. The comment above that line — *"Hand the session back through the URL fragment, not the query string. A fragment is never sent to the server, never lands in access logs"* — is correct reasoning about the *right* origin. The fragment's confidentiality property is entirely a function of which origin the URL points at, and that is the one thing the predicate on line 333 fails to establish. RFC 9700 §2.1.2 is blunt about the underlying pattern: *"Clients SHOULD NOT use the implicit grant (response type token) or other response types issuing access tokens in the authorization response,"* because they are *"vulnerable to access token leakage and access token replay."* Alt. Ego's own session hand-off is structurally an implicit grant with itself.

## How this applies to Kenneth's stack

### Alt. Ego — this is the live P1, still unfixed as of today

I re-read the source rather than trusting the ledger. **As of 2026-09-01, `server/routes/auth.js:333` still reads `st.returnTo && st.returnTo.startsWith('/') ? st.returnTo : '/alt-ego-app.html'`.** Two weeks after the 2026-08-17 audit, nothing has changed. `googleEnabled` is still false (`GOOGLE_CLIENT_ID` absent from `server/.env`, confirmed), so it remains dormant — and it goes live at DEPLOY_RUNBOOK §2.2, which is the next step. The attack needs no configuration error on Kenneth's side: a victim clicks an on-domain `https://altego.app/api/auth/google/start?returnTo=//evil.example.com` link, consents at a genuine Google screen, and their 14-day session token lands in `location.hash` on the attacker's origin. Revocation is `session_epoch` bump — logout-all — because the token is otherwise indistinguishable from a real one.

Do these five things, in this order, before Google credentials go into `.env`:

1. **Delete `returnTo`.** Nothing passes it today (grep the frontend before you commit to this — I verified the server side, not the 857 KB app shell). Removing the parameter closes P1-1, the `state`-payload problem, and the laundering problem in one commit. Everything below is what you need *if* you keep it.
2. **Validate at mint time** (`auth.js:214`), not just at use time. This is the step that stops the HMAC from attesting to attacker bytes.
3. **Replace the predicate at line 333 with `safeReturnTo` above** — and use its return value (`u.pathname + u.search`), not the raw string. Ultron's suggested `/^\/(?!\/)/.test(rt) && !rt.includes('\\')` blocks the two forms you were attacked with; it does **not** block `/<TAB>/evil.com` in general, and only `encodeurl` 2.0.0's character class saves it here. Don't ship a predicate whose correctness depends on a transitive dependency's undocumented behavior.
4. **Bind the state to the browser** — this is the separate finding, and it is arguably the bigger one. Store the nonce in a `__Host-` HttpOnly SameSite=Lax cookie (or a server-side single-use row) and **compare** it at `auth.js:244`, constant-time. Right now `state` provides no CSRF protection at all, and per RFC 6819 §4.4.1.8 the payoff for an attacker is binding *their* Google identity to the victim's Alt. Ego account — which, for a product whose entire thesis is "Prove Yourself," is an identity-integrity failure before it's a security one. It also directly re-enables threat 2 in Ultron's own model.
5. **Add PKCE** (`code_challenge` / `code_challenge_method=S256`) to the Google request. Google supports it for web clients; it's ~10 lines and gives you RFC 9700 §2.1's second CSRF layer for free.

**Also on this surface:** `googleRedirectUri(req)` derives from `appUrl(req)`. Check whether that reads a request header. If it does, it is the same class one layer up — an attacker-influenced value being used as an origin constant — and it is exactly the shape of CVE-2026-27738 (`X-Forwarded-Prefix`). And `auth.js:270-273` skips `id_token` signature verification with a TLS-provenance argument that is correct for that hop but becomes wrong the day any code path accepts an `id_token` from the browser.

**The mobile sibling — same question, different resolver.** The 2026-07-14 P1 (`android:autoVerify="false"` on the `altego://` intent-filter) is this brief's question asked of Android's intent resolver instead of the URL parser: *where does the callback actually land, and who decided?* On web, the WHATWG parser decides and defaults to permissive. On Android, the intent resolver decides and, without `autoVerify`, defaults to "any app that claimed the scheme." RFC 8252 §8.1 names the property directly: *"multiple apps can typically register the same scheme, which makes it indeterminate as to which app will receive the authorization code,"* while §7.2 says app-claimed `https` URIs are the option where *"the identity of the destination app is guaranteed to the authorization server by the operating system"* — and therefore *"native apps SHOULD use them over the other options where possible"* [6]. PKCE blocks token takeover there but not auth-DoS, which is the correct read in the mobile audit. Since Alt. Ego ships to iOS/Android via Capacitor, the App Links migration and the web `returnTo` fix are **one beta gate**, not two: both are "prove the callback lands where you think it lands." Worth noting the fixes cross — moving Android to `https://altego.app/auth/callback` routes the mobile callback through the *same* Express handler, so a broken predicate becomes a mobile bug too.

### Auctus

`auctus-portal` is magic-link auth on Neon with Stripe live and $3,000 of real invoicing behind it. Two checks: (a) does any post-auth bounce accept a caller-supplied destination — if so, `safeReturnTo` verbatim; (b) `lib/deliver.ts` already carries the `TRUSTED_PROXY_HOPS` finding, which is the same family — **a constant derived from an attacker-influenced header**. Make "origin constants are compile-time constants, never request-derived" a line in `docs/production-stack-checklist.md`, and put `safeReturnTo` in the shared util rather than re-implementing per callback. The wow-cockpit P2 from 2026-07-08 is still open and is the third instance of this class; fix it with the same shared function, not a third bespoke predicate.

### JARVIS

`jarvis-ui` is Tailscale-exposed, not internet-facing, so the priority is low — but the `/api/flag-answer` and cockpit auth seams are the shape. The more useful JARVIS action is a **grep-able invariant**: `rg "startsWith\('/'\)|startsWith\(\"/\"\)"` across every repo, plus `rg "redirect\(.*req\.(query|body)"`, as a pre-deploy check. This class has now hit three surfaces in eight weeks; it deserves a mechanical gate, not vigilance. That is a `/predeploy` item.

## How this connects to the wiki

- **Strengthens:** [[2026-07-14-safe-redirect-validation]] — that brief established the `new URL(next, base)` trap and the single-leading-slash predicate. This one supplies the spec trace for *why* (`relative state` → `relative slash state` → `special authority ignore slashes state`), the measured predicate table, and the finding that its own recommended regex is incomplete against the ASCII-tab form. Its "decode before you validate" and "control-char stripping" caveats are now empirically bounded: `%2f%2f` is safe, TAB/LF are not, LF is killed by Node's header validator.
- **Strengthens:** [[2026-08-17-alt-ego-neon-auth]] — supplies the primary-source backing for P1-1 and adds a **new, distinct finding on the same lines**: the `state` nonce is never bound to the user agent, so the flow has no working CSRF defense (no PKCE either). That should be its own P1 in the next Ultron pass.
- **Strengthens:** [[altego-mobile-audit-2026-07-14]] — frames `autoVerify` and web `returnTo` as one question with two resolvers, with RFC 8252 §7.2/§8.1 as the primary the mobile audit's "vision topic" asked for.
- **Strengthens:** [[2026-06-08-csrf-samesite-double-submit-tokens]] — the OAuth `state` binding is a double-submit token; `__Host-` + SameSite=Lax is the same machinery, and Lax works here because the callback is a top-level GET.
- **Strengthens:** [[2026-06-30-channel-aware-authorization-multi-entrypoint]] — "where does the callback land" is the multi-entrypoint question applied to a redirect target; web and mobile are two channels onto one auth decision.
- **Contradicts:** the fix note in [[2026-08-17-alt-ego-neon-auth]] P1-1 — `/^\/(?!\/)/.test(rt) && !rt.includes('\\')` is not a complete predicate; it passes `/<TAB>/evil.com`, and is only safe at that call site because of `encodeurl` 2.0.0. Not a refutation of the finding (the finding is right and severe), a refutation of the remediation's sufficiency.
- **New page worth writing:** [[authority-relative-url-parsing]] — the parser-state framing (`//`, `/\`, `\/`, `\\`, `///` all reach an authority state; tab/newline are deleted pre-parse), the `safeReturnTo` algorithm, and the CVE-2026-27738 → CVE-2026-33397 incomplete-fix pair as the canonical worked example. This is the brick Ultron cites on every auth-callback audit; the [[2026-07-14-safe-redirect-validation]] proposal of [[open-redirect-cwe-601]] should fold into it.
- **New page worth writing:** [[signing-is-not-validation]] — the general principle: an integrity mechanism attests to provenance, not safety; signing unvalidated input launders attacker data into apparently-trusted state. This generalizes well past redirects — it applies to JARVIS's chain-of-custody seals, `credentials.js` credential minting (where the completion gate holds but everything the credential *says* is client-dictated — the same defect), and any HMAC'd cookie or capability URL in the stack. Likely the higher-leverage of the two pages.

## Where we're uncertain

- **The tab bypass at alt-ego's call site is blocked, and I want that stated precisely.** Measured: `encodeurl` 2.0.0 → `%09`. It is *not* blocked in raw Node `writeHead`, and I have **not** tested Next.js `redirect()` / `NextResponse.redirect` or Vercel's edge runtime. If Kenneth wants the tab form treated as dead in `auctus-portal` or `jarvis-ui`, that needs its own measurement.
- **Browser-side confirmation is inferred from spec + Node's URL implementation**, both of which implement the same WHATWG algorithm. I did not drive a real Chrome/Safari/Firefox against these payloads. (inference) Given the spec mandates the behavior and Node's parser is the same algorithm, divergence is unlikely — but "no browser was harmed in the making of this table" is the honest caveat.
- **`appUrl(req)`** — I flagged it as worth checking without reading it. Whether it derives from a request header is unverified and would change the severity of step (c) in `safeReturnTo`.
- **Whether the Alt. Ego frontend passes `returnTo`** — verified absent on the server side only. The 857 KB app shell was not grepped. If something does pass it, "delete the parameter" stops being the cheapest fix.
- **`state` binding: confirmed absent, consequence partly inferred.** The absence of any cookie/nonce store is verified by grep across `server/routes/` and `server.js`. The *exploitability* (attacker mints a state at `/start`, feeds their own code to the victim's callback) follows from RFC 6819 §4.4.1.8's described attack and is not separately demonstrated against a live Google flow — it can't be, since `googleEnabled` is false.
- **The `encodeurl` character-class reading** is from the installed `node_modules/encodeurl/index.js` at version 2.0.0. Express could bump it; the behavior is version-pinned, which is exactly the argument for not depending on it.

## If Kenneth wants to push further

- **One pass on `state` design across the stack.** The `returnTo`-in-`state` mistake generalizes: which other signed blobs in JARVIS/Alt. Ego/Auctus carry attacker-influenced fields that downstream code reads as trusted because the signature verified? Candidates worth a sweep: the credential token embedded in `/api/credentials/cert/:id`, Auctus portal magic-link tokens, and JARVIS's chain-of-custody seals (which already produced a "TAMPERING" false-positive under concurrency — a different failure, same trust-in-a-signature reasoning). That is the [[signing-is-not-validation]] page written as an audit rather than a concept.
- **A `safeReturnTo` conformance test suite** — the ten-row table above as a checked-in test that runs in `/predeploy` across every repo that redirects. Ties to [[2026-08-25-regression-tests-that-can-fail]]: this class has recurred three times, and a test with the actual bypass strings in it is the only thing that makes the fourth recurrence loud instead of silent.

## Sources

Accessed 2026-09-01. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade**, **scraped**.

1. **WHATWG URL Standard — basic URL parser.** https://url.spec.whatwg.org/ — verbatim clauses for leading/trailing C0-control-or-space removal, "Remove all ASCII tab or newline from input", `relative state`, `relative slash state`, `special authority slashes state`, `special authority ignore slashes state`, `path or authority state`, and the special-scheme table. The load-bearing citation for every browser-behavior claim here. Tier: primary.
2. **RFC 9700 — OAuth 2.0 Security Best Current Practice** (Jan 2025). https://www.rfc-editor.org/rfc/rfc9700.txt — §2.1 (state MUST be bound to the user agent; PKCE alternative; clients MUST NOT expose open redirectors), §2.1.2 (implicit grant / fragment-borne tokens SHOULD NOT be used), §4.1.2 (fragment reattachment + open redirector chain, worked example), §4.1.3 (exact matching; `#_` countermeasure), §4.11.1 (client as open redirector). Tier: primary.
3. **RFC 6749 — The OAuth 2.0 Authorization Framework.** https://www.rfc-editor.org/rfc/rfc6749.txt — §10.12 verbatim: `state` must carry a value that *"binds the request to the user-agent's authenticated state"* and is verified by *"matching the binding value to the user-agent's authenticated state."* The clause alt-ego's implementation does not satisfy. Tier: primary.
4. **RFC 9110 — HTTP Semantics, §17.11 "Disclosure of Fragment after Redirects."** https://www.rfc-editor.org/rfc/rfc9110.txt — fragment inheritance across a `Location` redirect and the empty-fragment countermeasure; the normative basis for RFC 9700 §4.1.2. Tier: primary.
5. **OWASP — Unvalidated Redirects and Forwards Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html — token→URL server-side mapping as the strongest form; allowlist-not-denylist; "validating and sanitizing user-input to determine whether the URL is safe is not a trivial task." Tier: primary.
6. **RFC 8252 — OAuth 2.0 for Native Apps.** https://www.rfc-editor.org/rfc/rfc8252.txt — §7.2 (app-claimed `https` URIs; OS guarantees destination-app identity; native apps SHOULD prefer them), §8.1 (private-use schemes are indeterminate; code interception per RFC 7636 §1). The primary for the `autoVerify` sibling finding. Tier: primary.
7. **GHSA-rv95-896h-c2vc / CVE-2024-29041 — Express open redirect via malformed URLs.** https://github.com/expressjs/express/security/advisories/GHSA-rv95-896h-c2vc — affected <4.19.2 and 5.0.0-alpha.1..<5.0.0-beta.3; the fix changed how the `Location` header is encoded; workaround is to pre-parse with `new URL`. Explains why `encodeurl` 2.0.0 encodes what it encodes. Tier: primary.
8. **GHSA-xh43-g2fq-wjrj / CVE-2026-27738 — "Angular SSR has an Open Redirect via X-Forwarded-Prefix"** (published 2026-02-25, moderate). https://github.com/angular/angular-cli/security/advisories/GHSA-xh43-g2fq-wjrj — original fix stripped one leading slash; `///host` survived. Tier: primary.
9. **GHSA-vfx2-hv2g-xj5f / CVE-2026-33397 — "Protocol-Relative URL Injection via Single Backslash Bypass in Angular SSR"** (published 2026-03-19, moderate, CVSS v4 6.9). https://github.com/advisories/GHSA-vfx2-hv2g-xj5f — explicitly *"an incomplete fix for CVE-2026-27738"*; `\evil.com` → `/\evil.com`; *"Browsers interpret the `/\` sequence as `//`."* Patched 20.3.21 / 21.2.3 / 22.0.0-next.2. Tier: primary.
10. **RFC 6819 — OAuth 2.0 Threat Model, §4.4.1.8 "CSRF Attack against redirect-uri."** https://www.rfc-editor.org/rfc/rfc6819.txt — the attacker binds *their* identity at the external IdP to the victim's client account; countermeasure is `state` linking the authorization request to the redirect. Tier: primary.
11. **Live source: `C:\Users\lionelke\Downloads\Alt.-Ego-\server\routes\auth.js` (lines 211-232, 236-248, 333-335) and `_tokens.js` (lines 106-120), read 2026-09-01.** Tier: primary.
12. **`encodeurl` 2.0.0 source, `node_modules/encodeurl/index.js:22` — `ENCODE_CHARS_REGEXP`**, as installed in `Alt.-Ego-/server` alongside Express 4.22.2. The allowed range `\x3F-\x5F` includes U+005C, which is why backslash passes through unencoded. Tier: primary.
13. **Empirical measurement, Node 24.13.1, 2026-09-01** — `new URL()` resolution across 13 candidate `returnTo` values; raw `http.createServer` `Location` emission (TAB survives, LF → `ERR_INVALID_CHAR`); live Express 4.22.2 `res.redirect` emission for each payload. Tier: primary (own measurement).
14. **Ultron audits: `2026-08-17-alt-ego-neon-auth.md` (P1-1), `altego-mobile-audit-2026-07-14.md` (P1-1), `2026-07-08-wow-cockpit-vercel-app.md` (P2).** Local wiki. Tier: primary (own prior work).

### Triangulation notes

- **`/\host` is authority-relative for special schemes**: triangulated across [1] (spec clauses `relative state` → `relative slash state` → `special authority ignore slashes state`), [9] (a shipped CVE whose description states the same mechanism in the same words), and [13] (own measurement: `new URL('/\\evil.example.com','https://altego.app').origin === 'https://evil.example.com'`). Full convergence, three independent kinds of evidence.
- **`startsWith('/')` and `/^\/(?!\/)/` are both incomplete**: [13] measures it; [8]+[9] are the same two failures shipped consecutively by a framework security team; [5] explains the structural reason (denylisting slash forms instead of allowlisting the safe shape). Convergent. The tab-form result is single-source (own measurement) but directly predicted by [1]'s deletion clause, so it is confirmed by construction rather than by a second observer.
- **`state` must be bound to the user agent**: [3] §10.12 and [2] §2.1 state it independently, twelve years apart, with §2.1 upgrading SHOULD→MUST. [10] §4.4.1.8 supplies the attack the binding prevents. Convergent, and none of the three is satisfied by a self-signed nonce that is never compared.
- **Fragment-borne credentials leak through any redirect**: [4] §17.11 (HTTP-layer mechanism) and [2] §4.1.2 (OAuth-layer worked example, citing §17.11) converge. Alt. Ego's case is strictly worse than the RFC's scenario and needs no reattachment — verified in [13] via the emitted `Location` header.
- **Disagreement worth naming:** [5] (OWASP) leads with server-side token→URL mapping and host allowlists and never names the relative-path constraint; the `safeReturnTo` algorithm is the correct *instantiation* of its allowlist principle for an internal destination, plus the resolve-and-compare step from [1]. Don't cite it as "OWASP says use a relative path" — OWASP says use an allowlist, and this is what an allowlist looks like when the target set is "my own site."
