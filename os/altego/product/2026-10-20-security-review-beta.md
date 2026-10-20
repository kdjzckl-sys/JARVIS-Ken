# Security review: Alt. Ego beta line `integ/beta-2026-10-20` (2026-10-20)

**Reviewer:** PRISM, not ultron. ultron isn't on PRISM's roster, so this is PRISM's own pre-push review, run because Kenneth asked for it. If you want the formal gate on top, route it to anvil.

**Scope:**
- `git diff origin/beta/friends-2026-10-05..HEAD`: 20 commits, 14 files, +1873 / -225. Worktree is `C:/Users/lionelke/Downloads/altego-wt/craft`.
- Priority: account deletion (`server/routes/account.js`, the mount in `server.js`, CORS), the LLM sign-in gate (`llm.js`, `_llm-guard.js`), and the client changes in `alt-ego-app.html`.

## Verdict: SHIP

There are no P0 or P1 findings. Two P2s are worth fixing:
- **P2-1** is a 3-line client patch. Apply it before the push, because it is a privacy promise the policy already makes.
- **P2-2** is not a risk today because the site runs keyless. It must land before any `ANTHROPIC_API_KEY` goes on Render.

## Findings

### P2-1. Deletion leaves the analytics `anonId` on the device, so "detached" history can be re-linked
- **Where:** `alt-ego-app.html:19484`
  - `submitAccountDelete` calls `_wipeUserLocalState()`.
  - That function skips every key in `_PROFILE_LOCAL_SKIP` (`alt-ego-app.html:16082`), and the skip list includes `altego.anonId` and `altego.owner`.
- **What goes wrong:** after a deletion, the server sets `events.user_id = null` but keeps `anon_id`, as `0002_events.sql` intends. The device keeps that same anonId.
  - If the person signs in or signs up again on the same browser, new events carry the new `user_id` and the old anonId.
  - A join on `anon_id` then re-attaches the deleted account's full funnel history to the new identity.
- **Why it matters:** privacy.html section 6 says the remaining rows are "detached from your identity". On a re-signup they wouldn't be.
- **Fix:** in `submitAccountDelete`, directly after `_wipeUserLocalState();`, add:
```js
  // The anonymous usage rows the server keeps are only anonymous if this device
  // stops carrying their id: rotate it, and drop the deleted account's owner stamp.
  try { localStorage.removeItem('altego.anonId'); localStorage.removeItem('altego.owner'); } catch (_e) {}
```
  - The page reloads 1.8 s later, so `AE` mints a fresh anonId on load (`alt-ego-app.html:4375-4376`).
  - Ordinary sign-out keeps the anonId on purpose. Only deletion should rotate it.

### P2-2. No global LLM spend ceiling (must land before a key goes on)
- **Where:** `server/routes/llm.js:15`
  - `const user = [requireAuth, sessionLimiter, dailyUserLimiter]`
  - The limiters themselves are in `server/routes/_llm-guard.js:89-119`.
- **What goes wrong:** the caps are per user (10/hour, 60/day) and per IP (30/min). Accounts are free to create.
  - Magic-link sign-up is limited to 5 per 15 min per email and 20 per 15 min per IP (`routes/auth.js:120-121`).
  - So a script rotating email addresses and IPs gets 60 paid calls/day per account, with nothing capping the total. That's harmless while keyless; with a key it's an open bill.
- **Fix:** add one process-wide limiter and put it last in `user`:
```js
// _llm-guard.js
export const LLM_GLOBAL_DAILY = capFromEnv('LLM_GLOBAL_DAILY', 500);   // all users, all paid routes
export const globalDailyLimiter = makeLimiter({
  name: 'global_daily',
  windowMs: 24 * 60 * 60 * 1000,
  max: LLM_GLOBAL_DAILY,
  keyOf: () => 'global'
});
// llm.js
import { ipLimiter, sessionLimiter, dailyUserLimiter, globalDailyLimiter, boundInput } from './_llm-guard.js';
const user = [requireAuth, sessionLimiter, dailyUserLimiter, globalDailyLimiter];
```
  - Also extend `scripts/test-llm-auth.mjs` with a `global` phase: set `LLM_GLOBAL_DAILY=3`, make three calls from three different users, and the fourth call must return 429.

### P3-1. Delete needs only a valid session: no recent sign-in, no rate limit
- **Where:** `server/routes/account.js:109`
- **What goes wrong:** anyone holding a stolen bearer can delete the account. Sessions live 14 days (`routes/_tokens.js:26`).
  - The typed `DELETE` stops accidents, not attackers.
  - The route is idempotent, and every call needs a live session, so flooding it does nothing except DB work.
- **Fix (later, not a blocker):** require a session minted in the last 15 minutes, or a fresh magic link, before deleting. Apple doesn't require this.

### P3-2. In `AUTH_MODE=supabase`, the route says "deleted" while the identity-provider account survives
- **Where:** `server/routes/account.js:116`
- **What goes wrong:** `deleteFromDb` clears the Neon tables. If the server is ever run with `AUTH_MODE=supabase`, which `assertAuthConfig` still allows in production, the Supabase `auth.users` row is untouched, but the response still says `deleted: true`.
  - Production is on `neon` per the 2026-08-17 migration, so this is latent.
- **Fix:** at the top of the handler:
```js
  if ((process.env.AUTH_MODE || 'dev').toLowerCase() === 'supabase') {
    return res.status(501).json({ ok: false, error: 'delete_not_supported_in_supabase_mode' });
  }
```

### P3-3. Flat-file `stripUser` can delete a non-user record whose key equals the dev user id
- **Where:** `server/routes/account.js:69`
- **What goes wrong:** `credentials.json` is keyed by credential id. A dev user named like a credential id would delete that credential.
  - This is dev-only: production refuses to boot without `DATABASE_URL` (`server.js:65`), and dev identity is refused in production (`_auth.js:37-49, 154`).
- **Fix:** none needed for shipping. Optionally skip the `k === userId` rule for `credentials.json`.

### P3-4. LLM caps are in-memory
- **What goes wrong:** a deploy or restart resets every user's hourly and daily count. A second Render instance would double the caps.
- **Fix:** fine for one instance. Move the caps to Postgres if Render ever scales out.

### P3-5. The gate P3 backlog isn't in this line
- **What:** `fix/gate-p3-backlog` (`547828e`) is unmerged. It holds:
  - the server-side 260-char cap on the fit-check note
  - the answer-fence `< >` escape after NFKC normalization
  - re-validation of the stored model read on every read
  - logging only a code for non-JSON upstream responses
- **Risk:** low while keyless and the model read is off.
- **Fix:** merge it into the next beta line.

### P3-6. Deletion is unproven against Neon, and the production foreign keys are unverified
- **What:** the Neon path (`deleteFromDb`, `account.js:52`) was checked by reading only.
  - The race guarantee below assumes the production database actually has the foreign keys from `migrations/neon/0001_init.sql`.
- **Fix:** before the first real user deletes, run `test-account-delete.mjs`, or a Neon variant of it, against a throwaway Neon branch. Then delete that branch.

## What was checked, and how

| Area | Result | How |
|---|---|---|
| Identity for delete comes only from `req.auth.sub`; an id in the body is ignored | OK | run (`test-account-delete.mjs`: a body `userId: 'u_keep'` still deleted only `u_del`) + read |
| `confirm === 'DELETE'` gate, exact match | OK | run (missing → 400, lowercase → 400) |
| SQL parameterized; table names from a constant list | OK | read `account.js:52-67` |
| Table coverage against `0001_init.sql` + `0002_events.sql` | OK: all 9 user-keyed tables + `users`; magic links also cleared by email; `events` detached; `courses` has no user column | read |
| Transaction: `users` row locked `for update`, deletes, then commit; rollback on throw (`_db.js tx`) | OK | read |
| Google refresh token: revoked after commit with a 5 s timeout; logs show only a status code, never the token | OK | read `account.js:94-107` |
| Outstanding sessions after delete | 401 everywhere: `requireAuth` (`_auth.js:120-132`), `/api/auth/session` and `/api/auth/refresh` (`auth.js` ~407, ~432) re-read `users` | read |
| An unused magic link issued before delete | dead: its row is deleted, and verification needs an unburned row | read |
| A profile PUT racing the delete (Neon) | can't recreate the row: the FK check needs `KEY SHARE` on `users`, which conflicts with the delete's `FOR UPDATE`; once the delete commits, the FK fails and the PUT returns 500 | read (relies on P3-6) |
| Dev `x-dev-user` reachable in prod | no: boot guard plus a runtime 503 | read `_auth.js:37-49, 154-156` |
| CSRF | n/a: auth is a bearer header; the only cookie is the OAuth nonce | read |
| CORS adds `PUT` | OK: only `/api/profile` uses PUT; origins stay the explicit allowlist (production refuses `*` or empty, `server.js:146-152`); no `credentials` mode | read |
| `/api/llm` end-user routes signed-in only; caps keyed on the verified sub; rotating `sessionId` doesn't reset them | OK | run (`test-llm-auth.mjs`: 4/4 phases, 0 model calls when signed out, with and without a key) |
| LLM logging | only `e.message`, never the request body or key | read `llm.js:571, 608, 638, 732` |
| Receipts: user text rendered with `textContent` / `createTextNode` only; never sent over the network or put on the Origin Card | OK | read |
| B2 invite: `navigator.share({ url: BH_INVITE_URL })`, a constant `https://alt-ego.org/`; toasts use `textContent` | OK | read `alt-ego-app.html:19370-19391, 20336` |
| `getUser()` on the auth seam returns the server-described `{id,email}` for display; nothing trusts it | OK | read |
| New `innerHTML` in the diff (Brotherhood feed, attest picker) | both escape user strings with `escapeHtml`; other values are constants | read |
| Secrets in the diff | none (only test placeholders like `test-not-a-real-key`) | grep |
| Repo internals served publicly | no: live `/scripts/*.mjs`, `/server/package.json`, `/server/data/profiles.json` return 404 | 5 GETs on public URLs |

## What could not be verified
- The Neon delete path end to end, and whether the production database has the 0001/0002 foreign keys (P3-6).
- Render's real `CORS_ORIGIN`, `NODE_ENV` and `AUTH_MODE` values (the env isn't visible from here). Confirm `AUTH_MODE=neon` and that `capacitor://localhost` is in `CORS_ORIGIN` before the native build.
- Anything on a real iPhone.

No code was changed and nothing was committed. The only things run were the two existing tests and five public GETs.
