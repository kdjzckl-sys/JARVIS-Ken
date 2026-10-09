# Native Google sign-in: one-time code + app-held verifier (design, for ultron review BEFORE build)

PRISM, 2026-10-08. Closes the native deep-link P1 from os/forge/audits/2026-10-03-altego-friends-beta.md (lines 153/154/192): `appUrlOpen` stores a raw `#access_token` from any `altego://` link, so anyone can sign the app into an attacker's account (login CSRF), and whatever the victim enters then goes to the attacker's row.

Nothing in this doc is built. Ultron reviews it first.

## Why not "magic link only on native"

ANVIL offered that as the cheaper path. It doesn't work for us. Production sign-in is **Google only**: no `RESEND_API_KEY`, so email sign-in is off (MEMORY 2026-10-04). A native build that is magic-link-only would have no way to sign in at all. That path only reopens if Kenneth turns email on (Resend account plus a sending domain). The confirm step on the `?token=` path (part 2 below) is still built either way, so it's correct if email comes back.

## What's wrong today (code facts, integ/gtm @ 3225d8d)

- Seam `appUrlOpen` (alt-ego-app.html ~20633) accepts `?token=` (exchanged with no confirm step) **or** `#access_token=` (stored as the session, with no check at all).
- `signInWithOAuth` sets `location.href` to `/api/auth/google/start` **inside the WebView**. Google refuses OAuth in embedded WebViews (`disallowed_useragent`), and on Capacitor the WebView's origin is `capacitor://localhost`, not the backend. **Native Google sign-in very likely doesn't work at all today.** That's inferred from code plus Google policy, NOT verified on a device.
- The server callback ends with `redirect(dest + '#access_token=' + session)`. That's fine on the web (same browser that started, nonce-cookie bound), but it is exactly what must never travel over a custom scheme.

## The flow

```
App (WebView)                     System browser (ASWebAuthenticationSession /     Server                         Google
                                  Chrome Custom Tab via @capacitor/browser)
1 verifier = 32 random bytes
  challenge = b64url(SHA256(v))
  store {verifier, exp:+10m}
  under altego.auth.pkce (device-local)
2 open /api/auth/google/start?native=1&challenge=C ──────────────▶ mint state{nonce, native:1, challenge:C}
                                                                    Set-Cookie ae_oauth_nonce (THIS browser)
                                                                    302 → accounts.google.com ──────────────▶ consent
3                                                                   /google/callback?code&state ◀───────────
                                                                    verify state + nonce cookie (as today)
                                                                    exchange Google code (client secret, as today)
                                                                    find/create user (as today)
                                                                    h = random 32B handoff code
                                                                    INSERT auth_native_codes(sha256(h), user_id, C, exp now+60s)
                                                                    302 → altego://auth/callback?code=h   (NO session in URL)
4 appUrlOpen(code=h)
  require a pending verifier (exp not passed); else ignore
  POST /api/auth/native/exchange {code:h, verifier:v} ─────────────▶ UPDATE auth_native_codes SET used_at=now()
                                                                      WHERE code_hash=sha256(h) AND used_at IS NULL
                                                                        AND expires_at>now()
                                                                        AND challenge=b64url(sha256(v))
                                                                      RETURNING user_id
                                                                    0 rows → 400 (no detail on which check failed)
                                                                    1 row  → mint session (same as the web), 200 {access_token, user}
5 delete altego.auth.pkce; store(session)
```

Why this closes the P1: an attacker can mint a valid handoff code for their own account. But redeeming it needs the verifier whose hash the attacker's code is bound to, and that verifier sits only in the attacker's own app. The victim's app holds a different verifier (or none at all, if it never started a flow), so the exchange fails. A code intercepted by another app registered on `altego://` (scheme hijack) is useless for the same reason. That's the PKCE property, applied to our hop instead of Google's.

## Endpoints

| Endpoint | Change |
|---|---|
| `GET /api/auth/google/start` | Accepts `native=1` + `challenge` (43 chars of b64url, the exact length checked; else 400). Puts `{native, challenge}` in the signed state. The web path is unchanged. |
| `GET /api/auth/google/callback` | If `st.native`: no session mint. Insert the handoff row and 302 to `altego://auth/callback?code=<h>`. The scheme is a server constant, never taken from input. The web path is unchanged. |
| `POST /api/auth/native/exchange` | New. Body `{code, verifier}`, both strings with length checks (code 43, verifier 43). One atomic `UPDATE ... RETURNING`. Rate limit per IP (same helper as `/magic/verify`). The response is a session, the same shape as `/magic/verify`. |

## Storage and TTLs

| Item | Where | TTL | Notes |
|---|---|---|---|
| verifier | app `localStorage['altego.auth.pkce']` = `{v, exp}` | 10 min | Must survive iOS killing the WebView while the browser sheet is up, so not memory-only. Added to `_PROFILE_LOCAL_SKIP` so it **never syncs**. Deleted on success, on expiry, and on sign-out. |
| state + nonce cookie | as today | 10 min | Unchanged. It binds start→callback to one system browser. |
| handoff code | `auth_native_codes(code_hash text pk, user_id uuid, challenge text, created_at, expires_at, used_at)` | 60 s, single use | Stores the sha256 of the code, never the code itself. Purge rows older than 1 day in the existing cleanup path (or lazily on insert). |
| session | as today | as today | Unchanged. |

Migration: one table plus an index on `expires_at`. Add it to the server's migration list and apply it to the smoke branch first.

## Client changes (the seam)

1. **Delete the `#access_token` branch** from `appUrlOpen`. A deep link can never carry a session again.
2. `appUrlOpen` handles exactly two forms:
   - `altego://auth/callback?code=` → exchange, but only with a pending, unexpired verifier.
   - `?token=` (magic link, if email ever comes back) → **confirm screen first**. It shows the full email decoded from the token body ("Sign in as kenneth@...?"), not a masked one (10-03 lesson: `k***@` collides with lookalike signups). Exchange only on tap.
   - Any other URL is ignored.
3. On native, `signInWithOAuth` opens `/google/start?native=1&challenge=` in the **system browser** (`@capacitor/browser`, which uses SFSafariViewController/Custom Tabs). It needs `@capacitor/browser`, version-pinned, through the ultron plugin gate (CLAUDE.md §6).
4. The exchange result goes through `store()`, so the P2-R4 generation logic (`_authGen`) runs as it does for any sign-in.

## Open questions for ultron

1. Is a 60 s handoff TTL right, given the system browser → app switch on a slow phone? 120 s?
2. Should the custom scheme be replaced by **universal / app links** (https://www.alt-ego.org/app-auth with AASA + assetlinks)? PKCE already makes interception harmless, so I'd treat it as hardening, not a blocker. Agree?
3. iOS: `ASWebAuthenticationSession` via a plugin, or `@capacitor/browser`? The second is simpler, but SFSafariViewController doesn't auto-close on the scheme redirect. The app closes it after `appUrlOpen`.
4. Should exchange failures be distinguishable for telemetry only (logged server-side, never in the response)?

## Test plan (before any native tester build)

- Server, smoke branch: start with a bad challenge → 400. Exchange with the wrong verifier → 400 and the code is NOT burned (or burned? ultron to decide; burning on any attempt is simpler and stricter). Replay → 400. Expired → 400. Happy path → session for the right user. A web start without `native` → unchanged `#access_token` to the same origin.
- Client, in page: a deep link with `#access_token` → ignored. A code with no pending verifier → ignored. A code plus a wrong verifier → no session. Happy path through `store()` → shared-device R4 cases still 12/12.
- Device (Codemagic artifact): the docs/mobile-shipping-rules.md checklist (www/ grep, CAP_DEV_SERVER_URL, deep-link handler), plus a real Google sign-in on iOS and Android.

## Cost

Server about 80 lines plus 1 migration. Seam about 60 lines. One new pinned plugin. Ultron review, build, then a device test on the Codemagic artifact.
