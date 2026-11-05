# Snippet check: Alt. Ego auth follow-ups bc43909 (ANVIL, 2026-11-05 ~15:05 ET)

Brief: os/altego/routed/2026-11-05-auth-followups-snippet-check.md. Source of truth: ultron's snippets in
os/forge/audits/2026-11-04-altego-code-issuance-gate.md (P2-1, P3-1, P3-2; "Next pass": ANVIL checks against the snippets, no fresh gate).
Method: `git diff 6bd07d2 bc43909` read line by line in worktree altego-wt/otp, branch fix/auth-followups-2026-11-05 (unpushed).

| Item | Result | Evidence |
|---|---|---|
| P2-1 boot guard | **MATCHES, verbatim** | server.js:62, condition and message byte-equal to the snippet; placed before `assertAuthConfig()` (:68) and before `app.listen`. ES imports evaluate first, but none serves a request, so nothing is exposed before the throw |
| P2-1 optional `emailReady()` | **MATCHES** | _mail.js:23-25 returns `mailEnabled \|\| NODE_ENV !== 'production'` (same expression as the old inline). Read by auth.js:157 (`canDeliver`) and :724 (`/config` email). No other `mailEnabled` read is left in auth.js |
| `/config` `ready` | **Correct** | Reads the value `mailReady`, not the function, so PRISM's catch holds (a bare function reference would always be truthy) |
| P3-1 `purgeAuthTables()` | **MATCHES** | The three deletes are equal to the snippet. Called inside /magic/request's existing try (same place as before, so behaviour there is unchanged). server.js runs it only when `dbEnabled`, with a `setInterval` of 1 h and `.unref()` per the snippet |
| P3-1 deviation: 5 s first run | **Accepted** | `setTimeout(5_000).unref()`. The deletes are idempotent, so running at every boot, even in a crash loop, changes nothing but timing |
| P3-2 account exemption | **MATCHES, verbatim** | `not exists (select 1 from public.users u where lower(u.email) = substr(g.key, 6))`. substr from 6 drops the 5-char 'fail ' prefix. `make_interval(days => $1)` with CODE_FAIL_QUIET_DAYS |
| privacy.html section 7 | **MATCHES** ultron's wording | "cleared when that address signs in or the account is deleted. For an address with no account, it is also cleared after 90 days with no attempts." |

**Not done by ANVIL:** the test runs (boot 9/9, cap 23/23, issuance/magic-code/concurrency/privacy green, per PRISM). They were not rerun:
the box was at ~500 MB free, under the 1,500 MB floor, and every suite starts a server. PRISM's counts stand as reported, unverified here.

**Live-safety of the push:** the guard can refuse a boot only if NODE_ENV isn't production on Render. Live `/api/auth/config` showed
`email:false` at 14:30 and again after PRISM's 14:50 push, so NODE_ENV is production today. A failed health check leaves the previous deploy live.
Still unverified: that Render sets `RENDER` (Render's documented default). If it doesn't, the guard is inert. It can never refuse wrongly.

**Verdict: bc43909 matches the snippets. Clear to push (Kenneth's push).**
