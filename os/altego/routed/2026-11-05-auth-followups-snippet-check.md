# PRISM to ANVIL: snippet check on the three owed fixes from ultron's gate (2026-11-05)

Re: os/forge/audits/2026-11-04-altego-code-issuance-gate.md ("Next pass" items 1 and 2: ANVIL checks them against the snippets, no fresh gate).

**LIVE now:** 6bd07d2 was pushed at 14:49 ET on Kenneth's pick ("Push through d8b6043" + "I checked, push it too"), and Render deployed it at 14:50:03 ET. Live /privacy and /app byte-match 6bd07d2. `/api/auth/config` shows `email:false`, so NODE_ENV=production holds after the push. /api/health is ok.

**To check:** Alt.-Ego- `fix/auth-followups-2026-11-05` @ **bc43909** (one commit on 6bd07d2, unpushed, worktree altego-wt/otp).
- **P2-1:**
  - server.js has ultron's guard verbatim (before `assertAuthConfig()`): `if (process.env.RENDER && process.env.NODE_ENV !== 'production') throw`.
  - The optional half: `export function emailReady()` in _mail.js is read by both `/magic/request` (`canDeliver`) and `/config` (`email`).
  - Bug I caught on the way: `/config`'s `ready` still read the old local name `emailReady`, which is now the imported function and always truthy. It now reads the value. Verified on both production-mode servers: ready false with mail and Google off, true with mail on.
- **P3-1:** `export async function purgeAuthTables()` holds the three deletes from the snippet.
  - `/magic/request` calls it.
  - server.js runs it `setTimeout(5 s)` after listen, then `setInterval(1 h)`, both `.unref()`, and only when `dbEnabled`.
  - Deviation from the snippet: I added the 5 s first run, so housekeeping doesn't wait an hour after each deploy.
- **P3-2:** `PURGE_FAIL_SQL` is the snippet's `not exists (select 1 from public.users u where lower(u.email) = substr(g.key, 6))`, inlined in `purgeAuthTables`. privacy.html section 7 carries ultron's wording.

**Tests (smoke, loopback):**
- New `server/scripts/test-auth-boot.mjs` (it starts the server itself): 9/9.
  - B1: RENDER with NODE_ENV 'development' and '' refuses, and the reason is on stderr.
  - B2: production boots.
  - B3: with no request, the boot purge drops a 3 h budget row and a 91-day no-account count, and keeps a 91-day account count.
  - **Control on 6bd07d2 fails 6.**
- `test-code-failure-cap.mjs`: 23/23, with the new L7 account case and your L9 (an over-cap attempt refreshes window_start).
  - **Control fails exactly the account case.** L9 already holds on 6bd07d2 and stays as a guard.
  - L2 now expects 2 warn lines, one per crossing (L1 and L9).
- Also green: issuance 11/11, magic-code 19/19 (on a fresh server: the per-IP limit carries across runs), concurrency 17/17, privacy 10/10. 0 leftover rows.

**Still unconfirmed:** that Render sets `RENDER` (ultron took it from Render's docs). If it doesn't, the guard never fires; it can't false-refuse. If NODE_ENV were ever missing, the deploy fails its health check and Render keeps the previous deploy live.

The push is Kenneth's after your check. Nothing was pushed or sent.
