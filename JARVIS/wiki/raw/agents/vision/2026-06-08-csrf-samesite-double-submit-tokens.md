---
agent: vision
query: "CSRF in 2026: SameSite cookies, double-submit, and when you still need a token"
date: 2026-06-08
mode: concept
domain: secure-coding
top_finding: "SameSite=Lax-by-default kills most classic CSRF but is not a complete defense; on cookie-auth apps you still need a token (use HMAC-signed double-submit, not naive) — but Next.js Server Actions are POST-only + Origin/Host-checked and intentionally tokenless, so Alt. Ego's risk lives in Route Handlers, not Actions."
applies_to: [alt-ego, jarvis, general]
connects_to: [supabase-auth-model, supabase-rls, token-storage, alt-ego, jarvis, supabase]
---

# CSRF in 2026: SameSite cookies, double-submit, and when you still need a token

## Mode
**concept** — Kenneth is building cookie-authed surfaces (Alt. Ego on Next.js + Supabase) and needs the durable mental model of *when CSRF is already handled for him vs. when he has to add a control*, plus how it lands on his actual framework. This isn't a single lookup (pulse) or a landscape survey (litreview); it's a technique he needs to retain and apply.

## Answer
CSRF is the attack where a victim's browser auto-attaches their cookies to a forged cross-site request, so the server can't tell a real action from a malicious one. In 2026 the ground has shifted: browsers now default cookies to `SameSite=Lax`, which alone blocks the classic cross-site `POST`/`fetch` CSRF that dominated the 2010s. **But Lax is not a complete defense** — it still permits cookies on top-level GET navigations, it's scoped to the registrable domain (so a sibling subdomain can defeat it), it has a soft `Lax+POST` 2-minute exemption in Chrome, and old browsers ignore it. OWASP's current verdict is explicit: for cookie-authenticated apps, **a CSRF token (or an equivalent custom-header / Origin check) is still essential**; SameSite is defense-in-depth, not the defense [1]. The good news for Kenneth: **Next.js Server Actions are deliberately tokenless and still safe** — they're POST-only and compare `Origin` against `Host`/`X-Forwarded-Host`, rejecting mismatches [4]. The CSRF risk in his stack therefore concentrates in custom **Route Handlers** (`route.ts`) and any state-changing GET, not in Actions.

## How it works

**The attack mechanism.** Cookies are ambient authority: the browser attaches them to *every* request to their origin, regardless of who initiated it. An attacker hosts a page that auto-submits a form (or fires an image/fetch) at `yourapp.com/transfer`; the victim's session cookie rides along; the server, seeing a valid session, executes [1]. CSRF works precisely because the attacker never needs to *read* the response or *steal* the cookie — they only need the browser to *send* it.

**SameSite — the browser-level fix and its holes** [2][3]:
- `Strict` — cookie sent only on same-site requests; blocks even top-level inbound links (breaks "click email link → land logged in").
- `Lax` — cookie sent on same-site requests **plus** cross-site requests that are *both* a top-level navigation *and* a safe method (GET/HEAD/OPTIONS). Blocks cross-site POST, `fetch()`, `<img>`/`<script>` subresources, and `<iframe>` navigations [3].
- `None` — sent everywhere; **must** be paired with `Secure` or the browser rejects it [2][3].
- **Default = Lax** when the attribute is omitted, in all modern browsers [2][3].

Why Lax is necessary-but-not-sufficient:
1. **State-changing GETs slip through.** Lax only constrains *unsafe methods*. If any mutation is reachable by GET, Lax does nothing [1]. (This is exactly why Next.js's "never mutate on GET" model is a structural CSRF defense — see below.)
2. **Registrable-domain scope, not origin.** SameSite is keyed to the registrable domain (`yourapp.com`), not the full origin. A compromised or taken-over *sibling subdomain* (`blog.yourapp.com`) counts as same-site and can write cookies or send same-site requests [1]. This is the same subdomain-trust footgun that defeats naive double-submit (below).
3. **`Lax+POST` 2-minute window.** Chrome's intervention: a cookie set as Lax-*by-default* (no explicit attribute) is still sent on top-level cross-site POST if it was created ≤2 minutes ago, to avoid breaking some SSO/login POST flows [2][3]. It's a temporary exemption Google has long said will be removed, but as of this writing the public Chromium docs still describe it as in place and don't give a confirmed removal date *(see Uncertainty)*. Setting `SameSite=Lax` **explicitly** opts out of this window.
4. **Legacy browsers ignore SameSite entirely** — so it can't be your only line [1][4].

**The token defenses** [1]:
- **Synchronizer (server-stored) token** — server generates a per-session (or per-request) random token, stores it server-side, embeds it in the form/AJAX header. On submit it compares request-token vs. stored-token. Strongest, but requires server-side state. Must never travel in the URL or a GET (leaks to logs/referer).
- **Double-submit cookie** — stateless: the token lives in *both* a cookie and a request header/field; the server just checks they match. Two flavors, and the distinction is the whole point:
  - **Naive double-submit (OWASP now discourages)** — a bare random value in cookie + body. **Bypassable by anyone who can write a cookie on your domain** — vulnerable sibling subdomain, DNS takeover, or plaintext-HTTP cookie injection. The attacker sets *both* halves to a value they know, and the match passes [1].
  - **Signed / HMAC double-submit (OWASP's recommendation for new code)** — the token is `HMAC(server_secret, session_id || random) || random`. Bound to the session and signed with a server-only key, so an attacker who can write a cookie still can't forge a valid token without the secret. Compare in constant time [1]. OWASP: *"Always bind the CSRF token explicitly to session-specific data."*
- **Custom request header (e.g. `X-CSRF-Token`, or even a static `X-Requested-With`)** — for JSON APIs. A cross-origin attacker *cannot* set custom headers without triggering a CORS preflight, which your server simply doesn't approve. So "the custom header is present" ≈ "this was a same-origin/programmatic call" [1].
- **`Sec-Fetch-Site` (Fetch Metadata)** — modern browsers stamp every request with `Sec-Fetch-Site: same-origin | same-site | cross-site | none`. Reject unsafe methods carrying `cross-site`. OWASP treats this as a strong primary signal **but mandates a fallback** (Origin/Referer check) for browsers that don't send it [1].
- **Origin / Referer verification** — compare the source origin against the expected target origin. The browser sets these and JS can't override them (forbidden headers). Caveat: a small fraction of legitimate requests omit them (privacy configs, some proxies), so you decide fail-open vs. fail-closed on absence [1].

**OWASP's load-bearing line, verbatim:** *"CSRF tokens are still essential for web applications that rely on cookies for authentication"* and *"SameSite is useful as a defense-in-depth control but it does not replace a proper CSRF defense in most deployments"* [1].

## How this applies to Kenneth's stack

**Alt. Ego (Next.js App Router + Supabase) — mostly already defended, but know *why*:**

1. **Server Actions are safe and intentionally tokenless.** Next.js implements every Server Action as POST-only and rejects any request whose `Origin` ≠ `Host`/`X-Forwarded-Host` [4]. That Origin-vs-Host check is a CSRF defense that doesn't depend on SameSite at all — it covers the legacy-browser and 2-minute-window gaps. Next's own words: *"Server Actions doesn't use CSRF tokens, therefore HTML sanitization is crucial."* So **don't bolt a CSRF-token library onto Server Actions** — it's redundant. The cost is that you must trust your reverse-proxy/`X-Forwarded-Host` config (Vercel sets it correctly; a misconfigured self-host could spoof it).

2. **The real CSRF surface is Route Handlers (`route.ts`) and middleware.** Next explicitly calls these "escape hatches" where *"CSRF protection has to be done manually… the traditional rules apply"* [4]. Any `route.ts` POST/PUT/DELETE that authenticates via a cookie and isn't an Action needs its own control: check `Origin`/`Sec-Fetch-Site`, or require a non-cookie credential. Audit every `route.ts` in Alt. Ego with this lens.

3. **Never mutate on GET.** Next's model never uses GET for side-effects, which neutralizes the #1 Lax hole [4]. Keep it that way — the moment a `route.ts` GET deletes/writes something, Lax stops protecting you and you've reopened classic CSRF.

4. **The Supabase angle changes the threat model.** Where Alt. Ego uses the standard Supabase pattern — **JWT access token in an `httpOnly` cookie via `@supabase/ssr`** ([[supabase-auth-model]]) — that cookie is auto-sent on requests, so it *is* CSRF-relevant for any same-origin cookie-authed endpoint. But if a path instead authenticates by an `Authorization: Bearer <jwt>` header that JS attaches explicitly (common for direct PostgREST/API calls), **that path is structurally CSRF-immune** — the browser never auto-attaches a custom header cross-site. Knowing which of your endpoints are cookie-authed vs. header-authed tells you exactly which ones need CSRF thought. This is the bridge to [[supabase-rls]]: RLS authorizes *who* the request is for, CSRF protects *whether the user meant to send it* — different layers, both required.

5. **Cookie hygiene that makes SameSite actually hold:** set auth cookies `Secure`, `httpOnly`, and prefix with `__Host-` where possible (forces Secure + host-scoped path, and — critically — **blocks sibling-subdomain cookie writes**, closing the registrable-domain hole that defeats naive double-submit). Set `SameSite=Lax` *explicitly* to opt out of Chrome's 2-minute POST window.

**JARVIS:** Any local web surface (the jarvis-ui `/dash` cockpit, the orb's WebSocket channel) that performs state changes off a cookie is CSRF-relevant *if* it's reachable from a browser that also visits other sites. WebSocket has its own twist — the handshake is a GET that *does* carry cookies and is **not** protected by SameSite=Lax the way you'd hope (cross-site WS upgrade can ride Lax cookies in some configs); the correct control is an `Origin`-header allowlist on the WS upgrade. Worth an explicit check on the orb channel.

**Auctus / PropSignal (Streamlit):** Streamlit apps are session-token-based and mostly not classic form-CSRF targets, but the bigger finding from prior briefs stands — the app is functionally single-tenant with no auth in front of the URL ([[2026-05-22-ultron-prop-signal-client-readiness]]). CSRF is moot until there's a real authenticated session to forge against; this becomes relevant only when the Supabase-Auth rebuild lands.

## How this connects to the wiki
- **Strengthens:** [[supabase-auth-model]] — the `httpOnly`-cookie storage choice it already recommends is exactly what makes endpoints CSRF-relevant; this brief adds the missing "and therefore you need an Origin/token check" half. Add CSRF as a sibling concern to token storage.
- **Strengthens:** [[supabase-rls]] — clarifies the layer split: RLS ≠ CSRF defense. RLS can't tell a forged-but-authenticated request from a real one; that's CSRF's job. A reviewer who conflates them (thinks "RLS is on, so we're safe") has a gap.
- **Strengthens:** [[alt-ego]] / [[jarvis]] / [[supabase]] (entity hubs) — adds the CSRF brick to their security web.
- **New page worth writing:** [[csrf-defense]] — concept hub: attack mechanics, SameSite holes, signed-double-submit vs synchronizer, the Next.js Server-Action-vs-Route-Handler split. Pairs with the dangling [[token-storage]] from the JWT brief.
- **New page worth writing:** [[samesite-cookies]] — the three values, Lax-by-default, registrable-domain scope, `__Host-` prefix, Chrome 2-min window. Referenced by both CSRF and session-management topics.

## Where we're uncertain
- **Chrome `Lax+POST` 2-minute window status.** Public Chromium docs (chromium.org/updates/same-site) still describe it as an active temporary intervention and the community threads I found are 2020–2021; I could **not** confirm a 2025/2026 final-removal date from a primary source [2][3]. Treat "it may already be gone in current Chrome" as *(inference — unverified)*. Mitigation is the same either way: set `SameSite=Lax` explicitly to opt out.
- **MDN canonical URL drift.** The dedicated `/SameSite` page 404'd; I pulled SameSite behavior from MDN's `Set-Cookie` page instead [3]. Substance (defaults, Secure requirement, Lax request-type list) is consistent across MDN and OWASP, so this is well-triangulated despite the URL change.
- **Next.js version pinning.** The Origin-vs-Host Server-Action check is documented as of the Next.js 14 security model [4]. Kenneth should confirm Alt. Ego's Next version retains it (it does through 15, *(inference)* — verify against his `package.json`). The encryption of closed-over Action variables (auto-generated key per build) is also a 14+ behavior worth confirming.
- **WebSocket/SameSite interaction** for the JARVIS orb is stated from general protocol knowledge, not a fetched primary source this run — flagging the Origin-allowlist recommendation as sound but un-triangulated here.

## If Kenneth wants to push further
1. **A 30-minute Route Handler audit of Alt. Ego** — grep every `route.ts`, classify each as Action-backed (safe) vs. custom cookie-authed POST (needs Origin/`Sec-Fetch-Site` check) vs. header-authed (immune). This is a concrete Ultron-style pass the wiki should hold the output of.
2. **Dossier on `__Host-`/`__Secure-` cookie prefixes** — the cheap, underused control that closes the sibling-subdomain hole defeating both SameSite and naive double-submit; one page, high leverage for both ventures.

## Sources

Accessed 2026-06-08. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **OWASP — Cross-Site Request Forgery Prevention Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html — current OWASP defense hierarchy; "tokens still essential," naive-vs-HMAC double-submit, SameSite-as-defense-in-depth, Sec-Fetch-Site + Origin fallback. Load-bearing source. Tier: **primary**.
2. **Chromium — SameSite Updates & FAQ.** https://www.chromium.org/updates/same-site/ , .../faq/ — Lax-by-default rollout and the `Lax+POST` 2-minute intervention as a temporary measure. Tier: **primary**.
3. **MDN — Set-Cookie (SameSite attribute section).** https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Set-Cookie — Strict/Lax/None semantics, Lax-as-default, `Secure` required for None, exact request-type list Lax is/ isn't sent on, the 2-minute default-Lax POST note. Tier: **primary**.
4. **Next.js — How to Think About Security in Next.js (Markbåge, official Next.js blog).** https://nextjs.org/blog/security-nextjs-server-components-actions — Server Actions are POST-only + Origin-vs-Host checked + tokenless; Route Handlers are manual-CSRF escape hatches; "never mutate on GET" model. Tier: **primary**.

### Triangulation notes
- **"SameSite=Lax is now the browser default"**: triangulated across OWASP [1], Chromium [2], MDN [3] — all three independently state Lax-by-default in modern browsers. Consensus, no disagreement.
- **"You still need a token/Origin check on cookie-auth apps"**: OWASP [1] states it directly for the general case; Next.js [4] *implements the equivalent* (Origin-vs-Host) rather than a token, confirming the principle via a different mechanism. They converge on "SameSite alone is insufficient" while differing on the chosen control (token vs. Origin check) — both valid per OWASP's hierarchy.
- **"Naive double-submit is broken via subdomain cookie-write"**: OWASP [1] is the primary; the registrable-domain scope that enables it is independently confirmed by MDN [3] and Chromium [2]'s same-site definitions. The vulnerability and its mechanism triangulate cleanly.
