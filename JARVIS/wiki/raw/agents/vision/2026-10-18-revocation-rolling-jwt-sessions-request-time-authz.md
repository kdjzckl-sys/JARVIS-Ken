---
agent: vision
query: Revocation under rolling JWT sessions — re-deriving authorization from current state on every request (seat provenance, role, env-granted privilege) instead of relying on state written at sign-in
date: 2026-10-18
mode: concept
domain: secure-coding
top_finding: A rolling JWT has no end date. Auth.js 5 re-signs the session with a fresh 30-day expiry on every read (@auth/core 0.41.3 lib/actions/session.js:33-50), so anything computed at sign-in may never be computed again. The token should prove identity only. Every privilege is re-derived per request from current state, plus two things WSO doesn't have yet — a per-user revocation epoch and an absolute session cap. Alt. Ego and auctus-portal already use epoch plus a fixed 14-day expiry; WSO is the outlier.
applies_to: [general, alt-ego, auctus]
surface: wall-street-os (feat/accounts-connectors @ e2a6e66, local only); cross-checked against auctus-portal lib/auth.ts and Alt. Ego server/routes/_tokens.js
connects_to: [2026-05-26-jwt-vs-sessions-supabase-nextjs, 2026-10-02-cookie-prefixes-domain-scoping-session-fixation, 2026-09-18-allowlist-vs-denylist-fail-direction, 2026-09-28-forward-migration-defaults-absent-permission-deny, 2026-10-16-tenant-seeding-provenance-allowlist]
---

# Revocation under rolling JWT sessions: re-derive authorization on every request

## Mode
Concept. The source is a real finding, Ultron wall-street-os 2026-10-15 **P1-2**: a de-adminned user kept OWNER of the operator's book because the admin seat only lapsed at sign-in. That fix shipped, along with its sibling P2-6. The useful work now is turning the fix into a rule and checking which facts in WSO still follow the old shape.

## Answer
A session token answers one question: *is this the same person who authenticated?* It does not answer *what are they allowed to do right now?* Auth.js 5 uses JWT sessions by default, and those sessions **roll**. Every time the session is read, the library re-encodes the token with an expiry `maxAge` from now (default 30 days). An active user's session therefore never ends. Code that runs only at sign-in, such as `upsertOnSignIn` pruning an admin seat, effectively runs once per account, not once per day. The rule has three parts:
1. The token carries a stable subject and nothing that grants privilege.
2. Seat, role, env-granted admin and tenant are recomputed from authoritative state on every request (OWASP: "Permission should be validated correctly on every request" [3]).
3. Two controls a stateless token can't supply on its own are added: a **per-user revocation epoch** that the request path compares, and an **absolute session cap** that rolling can't extend. NIST SP 800-63B-4 says a definite overall timeout SHALL exist and SHOULD be no more than 30 days even at AAL1 [2].

WSO now gets part 2 right. It has neither control from part 3.

## How it works

**1. Two clocks, and rolling resets only one of them.** A session has an *authentication age* (how long since the person proved who they are) and an *authorization freshness* (how old the privilege facts in use are). OWASP requires both an idle timeout and an absolute timeout "regardless of session activity" [1]. NIST 63B-4 §5.2 says that when either timeout expires the session SHALL be terminated, and §5.1.1 says cookie expiry "SHALL NOT be relied upon to enforce session timeouts" [2]. A rolling JWT gives you an idle timeout and nothing else. In the Auth.js source:

```js
// node_modules/@auth/core/lib/actions/session.js (v0.41.3), :28-50
const token = await callbacks.jwt({ token: payload, ... });
const newExpires = fromDate(sessionMaxAge);          // now + 30d, every read
if (token !== null) {
  ...
  const newToken = await jwt.encode({ ...jwt, token, salt });   // re-sign
  response.cookies?.push(...sessionStore.chunk(newToken, { expires: newExpires }));
} else {
  response.cookies?.push(...sessionStore.clean());   // jwt callback → null = sign-out
}
```

The defaults are set in `lib/init.js:38` (30 days) and `:76` (`updateAge` 24 h). As this code reads, `updateAge` doesn't gate the JWT path: the token is re-signed every time the session action runs. *(inference from source, consistent with the docs: "updated (i.e whenever a session is accessed in the client)" [4].)* So there is no "next sign-in" you can count on.

**2. Anything written at sign-in is a check that ran once and was then trusted for the session's lifetime.** It's the same shape as TOCTOU, with the gap stretched to the life of the session. You can classify every privilege-bearing fact by where it comes from:

| Fact | Authoritative source | Where it must be evaluated |
|---|---|---|
| Identity (subject/email) | the IdP at sign-in | the token (this is the only thing the token is for) |
| Env-granted privilege (`WSO_ADMIN_EMAILS`) | process env, now | per request |
| Seat, role, tenant | the accounts doc, now | per request |
| Admission ("may this person use the platform at all?") | policy plus the accounts doc | per request, not only in `signIn` |
| "This session is still trusted" | a per-user epoch / valid-after | per request, compared against the token |

Anything persisted *because of* a privilege goes stale when the privilege does. P2-6 was exactly this: the admin sign-in rewrote `role` to `owner`, and the stored role outlived the admin grant. The fix is to persist **provenance** (`via: "admin"`) and derive the effective role at read time. That's the same principle as [[2026-10-16-tenant-seeding-provenance-allowlist]], applied to privilege instead of data.

**3. Re-deriving handles privilege changes. It doesn't handle "kill this session".** If a cookie is stolen, or Kenneth wants someone *out* rather than demoted, re-deriving roles doesn't help. The user still exists and still resolves to a seat. A stateless token can't be revoked, so you add one small piece of server state that the token is checked against:
- **Epoch / token version.** `users.session_epoch` is an integer embedded in the token at mint time. A request whose token epoch doesn't equal the current value is unauthenticated. Bump it on logout-everywhere, compromise, removal or archive. Cost: one integer, one comparison, and it rides the user lookup you already do.
- **Valid-after timestamp.** This variant compares the token's `authTime`/`iat` against `user.sessionsValidAfter`. It works for libraries where you don't control the mint step.
- **Global kill.** Rotate `AUTH_SECRET`. That logs out every user, so it's for emergencies only.
- A per-token denylist (`jti`) also works. It costs a store lookup per request plus retention up to max lifetime, and an epoch makes it unnecessary when the unit of revocation is the user.

**4. Rolling must be capped from inside the token.** Store `authTime` once, when `trigger === "signIn"`. Then make the jwt callback return `null` when `now − authTime > ABSOLUTE_MAX`. The `null` branch above clears the cookie, so the user re-authenticates. A missing `authTime` resolves to deny, per [[2026-09-28-forward-migration-defaults-absent-permission-deny]]. On deploy, that signs out every existing session once. That's the correct cost, and you pay it once.

**5. A cache in the derivation path sets the real freshness bound.** "Re-derive per request" read from a process-lifetime cache amounts to a sign-in snapshot with extra steps. Revocation is only as fresh as the oldest cache that sits between the request and the authoritative store. React's `cache()` is request-scoped, which is fine. WSO's docstore memory cache (P2-4) isn't, and on more than one instance a removed member stays live on warm instances.

**6. Middleware sees only the token.** WSO's middleware uses `getToken` (`middleware.ts:44`), which decodes the JWE without running the jwt callback. So neither the epoch check nor the absolute cap can live there. They belong in the Node path (`getSessionContext` / the jwt callback). That's acceptable as long as middleware stays a redirect convenience and not the gate (see the CVE-2025-29927 brief).

## How this applies to Kenneth's stack

**Wall Street OS (`feat/accounts-connectors` @ e2a6e66), fact by fact:**
- **Admin seat lapse: re-derived.** `lib/accounts/index.ts:149` `if (m.via === "admin" && !isAdminEmail(user.email)) return null;` runs on every request through `getSessionContext` (`lib/auth/session.ts:24-31`, request-scoped `cache()`). This is the P1-2 fix and it's correct.
- **Effective role: re-derived.** `:159` `role: isAdminEmail(user.email) && ws.id === PRIMARY_WORKSPACE_ID ? "owner" : m.role`. `setMembership` no longer persists the upgrade (`:49-52`, P2-6). Correct.
- **`isAdmin` and the `/mail` gate: live env.** `:160` and `middleware.ts:53` read `WSO_ADMIN_EMAILS` on every request. Correct, but an env change only takes effect after a process restart (env is read at boot by the host). Note it, nothing to fix.
- **Member removal: state-derived.** `removeMember` (`:318-330`) rewrites `user.workspaceId`, so the next request resolves to the personal desk. Correct.
- **Admission: sign-in only, gap.** `decideSignIn` runs only inside the `signIn` callback (`lib/auth/config.ts:90-93`). Nothing on the request path asks "is this person still admitted?", and there's no user-level disable flag. Kenneth can demote or remove someone from a workspace, but he can't take a known user off the platform. That user keeps a live session and becomes owner of a personal desk (the audit's threat model #1). *(This is a design gap, not a bypass of any stated control. P2 in my read; Ultron should grade it.)*
- **Identity revocation: none.** No jwt callback is defined (`config.ts:86-102`), the user record has no epoch or valid-after, and grep finds nothing matching `sessionVersion|tokenVersion|iat` in `lib/auth` or `lib/accounts`. A stolen session cookie stays valid as long as it's used at least every 30 days. The only kill switch is rotating `AUTH_SECRET`.
- **Absolute timeout: none.** `session: { strategy: "jwt" }` (`config.ts:84`) takes the 30-day rolling default, so there's no overall cap. That falls short of 63B-4 §2.1.3's "definite reauthentication overall timeout SHALL be established" [2] for a surface holding client deal lists and synced mailbox snippets.
- **Cache: open (P2-4).** All of the above is only as fresh as `docstore.ts:357-383` on pg. The single-instance GO condition stands.

Minimal fix sketch (S effort; stark builds, Ultron gates):

```ts
// lib/auth/config.ts
const ABSOLUTE_MAX_S = 7 * 24 * 3600; // pick: <=30d per NIST AAL1; 7d is reasonable for a deal book
callbacks: {
  async jwt({ token, trigger }) {
    const now = Math.floor(Date.now() / 1000);
    if (trigger === "signIn") token.authTime = now;
    if (typeof token.authTime !== "number" || now - token.authTime > ABSOLUTE_MAX_S) return null; // fail closed
    return token;
  },
  async session({ session, token }) {
    (session as any).authTime = token.authTime; // server-side only; the client sees no privilege
    return session;
  },
  // signIn + redirect unchanged
}

// lib/accounts/index.ts — contextForEmail(email, authTime)
if (user.disabledAt) return null;                                        // platform-level off switch
if (!user.sessionsValidAfter || authTime < Date.parse(user.sessionsValidAfter) / 1000) return null;
```

Set `sessionsValidAfter = now` on create, on remove-from-platform and on "sign out everywhere". An absent value denies, so backfill it when you migrate.

**auctus-portal: already on the right pattern.** `lib/auth.ts:188-189` mints `{t:"s", sub, epoch, exp: now + 14d}`, a **fixed** expiry with no rolling, so it's also an absolute cap. `lib/session.ts:23` `if (client.sessionEpoch !== session.epoch) return null;`. `app/admin/actions.ts:207,214` bumps the epoch on revoke and on archive. The admin cookie binds to the key fingerprint `kf` (`:224-243`), which is the same idea applied to a credential instead of a user and was the 2026-08-17 P1 fix. Worth checking (not verified here): does anything privilege-bearing besides `sub`/`epoch` get read from the token instead of the client record?

**Alt. Ego: same pattern, partly verified.** `server/routes/_tokens.js:93-102` mints `{t:"s", sub, epoch, exp: now + 14d}`, and the header comment (`:10-11`) says bumping `users.session_epoch` invalidates every outstanding session. I didn't open the comparison site in `routes/_auth.js`, so that the epoch is actually compared on every authenticated route is **(unverified)**. The ledger's open P1 (deep-link session fixation, `alt-ego-app.html:18475/18650`) is the mirror image: a valid attacker token gets *accepted* rather than a revoked one being *kept*. An epoch bump does kill a fixated session once noticed.

**JARVIS:** no user sessions. The analog is agent credentials loaded at process start and never re-checked, which [[2026-09-22-least-privilege-secret-loading-in-process]] already covers.

## How this connects to the wiki
- Strengthens: [[2026-05-26-jwt-vs-sessions-supabase-nextjs]] covered "JWTs are hard to revoke" in the abstract. This brief adds the concrete mechanism (epoch plus absolute cap), the Auth.js rolling behavior from source, and the rule that the token proves identity only.
- Strengthens: [[2026-10-02-cookie-prefixes-domain-scoping-session-fixation]]. OWASP's "regenerate the session ID on privilege change" [1] has a JWT-world equivalent: keep privilege out of the token so there's nothing to regenerate, and bump the epoch when trust changes.
- Strengthens: [[2026-09-28-forward-migration-defaults-absent-permission-deny]]. Missing `authTime` or `sessionsValidAfter` resolves to deny.
- Strengthens: [[2026-10-16-tenant-seeding-provenance-allowlist]]. Persist provenance (`via`) and derive capability at read time. The same idea, applied to privilege.
- New page worth writing: [[session-revocation-patterns]], a concept page with epoch vs valid-after vs jti-denylist vs secret rotation, the cost of each, and which Kenneth surfaces use which.

## Where we're uncertain
- `updateAge` not applying to the JWT path is read from `@auth/core` 0.41.3 source, not stated in the docs. A later 5.x release could change it. Re-check on upgrade.
- Whether `auth()` called from a React Server Component actually *writes* the refreshed cookie: RSCs can't set cookies, so in practice the roll probably happens via `/api/auth/session` (client polling) and route handlers. Either way the token rolls for any user with the app open. *(inference)*
- The Alt. Ego epoch comparison site wasn't read (see above).
- NIST AAL mapping: WSO signs in via Google/Microsoft (federation, SP 800-63C), so the RP sets its own session policy. The 30-day AAL1 ceiling is a SHOULD. Its being a *definite* overall timeout is a SHALL.

## If Kenneth wants to push further
1. Continuous access evaluation: OpenID Shared Signals / CAEP and OIDC Back-Channel Logout, so a Google/Microsoft account disable propagates into WSO without waiting for the cap.
2. Making revocation testable: a property test where, for any sequence of {de-admin, remove, invite-revoke, epoch-bump}, the next request's context never grants more than the current doc implies (fast-check, see [[2026-10-10-property-based-testing-fuzzing-validators]]).

## Sources

Accessed 2026-10-18. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade**, **scraped**.

1. **OWASP Session Management Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html — idle and absolute timeouts ("regardless of session activity"), server-side invalidation as "mandatory", session ID renewal "after any privilege level change". Tier: primary (OWASP guidance).
2. **NIST SP 800-63B-4, Digital Identity Guidelines: Authentication and Authenticator Management.** https://pages.nist.gov/800-63-4/sp800-63b.html and https://pages.nist.gov/800-63-4/sp800-63b/session/ — §2.1.3/2.2.3/2.3.3 overall timeout (AAL1 SHOULD ≤30 d, AAL2 ≤24 h / 1 h idle, AAL3 ≤12 h / 15 min); §5.2 "When either timeout expires, the session SHALL be terminated"; §5.1.1 cookie expiry SHALL NOT enforce timeouts. Tier: primary.
3. **OWASP Authorization Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html — "Validate the Permissions on Every Request"; "Deny by Default". Tier: primary (OWASP guidance).
4. **Auth.js reference: session options and jwt callback.** https://authjs.dev/reference/core#session — default strategy JWT (JWE cookie), `maxAge` 2592000 s, `updateAge` 86400 s, jwt callback runs "whenever a session is accessed in the client". Tier: primary (official docs).
5. **@auth/core 0.41.3 source** (as installed in wall-street-os): `lib/actions/session.js:28-55` (re-sign with fresh expiry each read; `null` from jwt callback clears cookies) and `lib/init.js:38,76` (defaults). Tier: primary (source).
6. **MITRE CWE-613: Insufficient Session Expiration.** https://cwe.mitre.org/data/definitions/613.html — "permits an attacker to reuse old session credentials or session IDs for authorization"; mitigation "Set sessions/credentials expiration date." Tier: primary.
7. **RFC 7519 §4.1.4 (`exp`) and §4.1.6 (`iat`).** https://www.rfc-editor.org/rfc/rfc7519 — `exp` is the only built-in end of a JWT's validity, and `iat` is the anchor for a valid-after comparison. Tier: primary (cited from the standard; not re-fetched this run).
8. **Ultron, wall-street-os accounts + connectors audit, 2026-10-15.** `JARVIS/wiki/raw/agents/ultron/2026-10-15-wall-street-os-accounts-connectors.md` — P1-2, P2-4, P2-6 and the source topic. Tier: primary (in-repo audit with file:line).
9. **Kenneth's code, read this run:** wall-street-os `lib/auth/config.ts`, `lib/auth/session.ts`, `lib/accounts/index.ts`, `lib/accounts/policy.ts`, `middleware.ts` @ e2a6e66; auctus-portal `lib/auth.ts`, `lib/session.ts`, `app/admin/actions.ts`; Alt. Ego `server/routes/_tokens.js`. Tier: primary (source).

Save to: JARVIS/wiki/raw/agents/vision/2026-10-18-revocation-rolling-jwt-sessions-request-time-authz.md — ready to /ingest after save.
