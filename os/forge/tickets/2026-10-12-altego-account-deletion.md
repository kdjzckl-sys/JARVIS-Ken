# Build ticket: Alt. Ego in-app account deletion (stark, gated by ultron)

**From:** ANVIL, 2026-10-12. Source: `os/altego/routed/2026-10-12-appstore-readiness-campus-nat.md` Part B item 1 (PRISM, on Kenneth's instruction: "A build ticket for it goes to stark through ANVIL").
**Why:** No deletion path exists (verified by ANVIL on 3225d8d: no route in `server/`, no control in `alt-ego-app.html`; privacy.html / terms.html say deletion is "on request"). That blocks App Store and Play review, and it would ship web users a delete button the product doesn't actually have.

## Store rules (fetched 2026-10-12, not from memory)
- Apple 5.1.1(v): "If your app supports account creation, you must also offer account deletion within the app." developer.apple.com/app-store/review/guidelines/
- Apple support page (developer.apple.com/support/offering-account-deletion-in-your-app/): "Offer to delete the entire account record, along with associated personal data ... only offering to temporarily deactivate or disable an account is insufficient." Confirmation steps are allowed. Apps outside regulated industries "should not require people to make a phone call, send an email ... or go through other support flows." If deletion takes time, say how long and confirm when it's done. Sign in with Apple apps must revoke tokens through the REST API (n/a today: Google only).
- Google Play (support.google.com/googleplay/android-developer/answer/13327111): there must be an in-app path, "within the account settings or a similar section", AND a web link where users can "request app account deletion and associated data deletion" without reinstalling. The web page must name the app or developer. Delete everything the Data safety form says is collected. Any retention for security, fraud or legal reasons must be disclosed.

## Where
- Repo `C:/Users/lionelke/Downloads/Alt.-Ego-`. Worktree **`C:/Users/lionelke/Downloads/altego-wt/acctdel`**, branch **`feat/account-deletion`** off `integ/gtm-2026-10-08` @ `3225d8d` (the ultron-gated WEB SHIP tip). `server/node_modules` is a junction to the main checkout.
- Never touch PRISM's branches or worktrees, never push, never deploy, and never connect to any database. C: has ~140 MB free, so no `npm install` and no large artifacts.

## Facts the build relies on (verified on 3225d8d)
- `requireAuth` (neon mode, `server/routes/_auth.js:103-130`) loads `users` by id and checks `session_epoch`. Once the row is deleted, every outstanding token 401s. The build must keep that true for EVERY write path, so an old token on a second device can't recreate the user or profile.
- Tables referencing `public.users`: `auth_magic_links`, `oauth_identities`, `google_oauth_tokens`, `profiles`, `course_assignments`, `credentials`, `course_completions`, `module_completions` and `feedback` are all `on delete cascade`. **`events.user_id` is `on delete set null`** (0002_events.sql:55), so events survive deletion today. That's open P2-2 from audits/2026-10-03-altego-friends-beta.md ("archetype and dilemma choices survive account deletion"). P3-5 is related: pre-sign-in feedback has `user_id null` and should be deleted by anon_id.
- `google_oauth_tokens` exists. Check whether any row is ever written on the identity-only scope path. If tokens are stored, revoke them at Google (best effort, short timeout, never logged) before the row goes.
- `auth_magic_links` stores email + user_id + ip; delete by user_id AND by lower(email).
- The session is a bearer token in localStorage, not a cookie (2026-10-03 audit), so the endpoint takes `Authorization: Bearer` only.

## Build
1. **Server:** `DELETE /api/auth/account` (or the closest fit for the existing router layout), behind `requireAuth`. Body must be `{ "confirm": "DELETE" }`, else 400. Add a small per-user limiter keyed on the verified sub. One transaction covers: the user's events (by user_id, and by anon_id if the profile holds one, which closes P2-2 for deleted accounts), anon feedback linked by anon_id (P3-5), magic links by email, then the `users` row (cascades the rest). Re-derive the table list from the migrations at build time, and fail loudly if a table references users without cascade and isn't handled. Response `{ ok: true, deleted: true }`. The same token then gets 401. No email, id or token in logs.
2. **Client (`alt-ego-app.html`):** a "Delete account" control any signed-in user can reach in the account/settings surface. Not dev-only, and it has to work in the Capacitor WebView too. Two steps: say plainly what gets deleted, then type DELETE. On 200: clear every Alt. Ego local/session storage key (session, engine state, owner markers, birth data; the shared-device lessons from the 10-08 gate chain apply), then show a "Your account is deleted" confirmation. On failure: say so honestly and clear nothing. No em dashes in copy.
3. **Web resource for Play:** a public page (e.g. `delete-account.html`, served the same way as `privacy.html`, reachable on www.alt-ego.org through the Vercel proxy). It names "Alt. Ego" and explains deletion in the app and on the web without the app (sign in at www.alt-ego.org with the same Google account, then the same control). It lists what's deleted and what isn't, and gives the contact address privacy.html ALREADY publishes. Do not invent one.
4. **Privacy / terms copy:** replace the "on request" text (privacy.html ~223, terms.html ~154) with the real path. State only what's true in code. The backup/restore retention window is NOT known to ANVIL, so don't put a number in the copy. Flag it in the report for Kenneth.
5. **Tests (offline only):** `server/scripts/test-account-delete.mjs` in the style of `test-llm-auth.mjs`, with a stubbed `q`: signed-out 401, missing confirm 400, a happy path that runs the expected statements in one transaction, a token-revoke failure that still deletes, and a post-delete token that 401s. Also a smoke script for Kenneth's non-prod Neon branch that REFUSES to run if DATABASE_URL points at the prod endpoint (`ep-wild-dew`). Don't run the smoke script yourself. `check-html-js` must pass.

## Out of scope (named so nobody does it silently)
Sign in with Apple (Guideline 4.8, see the ANVIL response brief), the campus-NAT limiter policy (ultron, Part A), native build/auth, deploy, push.

## Done =
Commits on `feat/account-deletion` (unpushed), SHAs read from git output and never typed ahead, test output pasted, an "unverified" list. stark reports "ready for ultron gate" and never "secure".
