# Yellow note: Alt. Ego deploy thread (status, overnight 10-12 -> 10-13)

Worker: altego-yellow (PRISM seat, headless). Written 2026-10-13 early morning ET.

## Bottom line

The gate **passes for the web**. The push was **not run**: the auto-mode classifier blocked `git push` to the deploy branch as a production deploy, the same block PRISM hit on 10-08. Nothing was pushed or deployed, and no env value was changed. This is a 3-minute job, and only Kenneth can do it.

## 1. Gate verdict

| Source | Verdict | Applies to tonight's push? |
|---|---|---|
| `os/forge/audits/2026-10-08-altego-gtm-integration.md`, section "Re-gate: 3225d8d" | **Web: SHIP.** No new P0, P1 or P2. Three new P3s. | Yes. It covers this exact commit. |
| Same file, native part | Native builds are BLOCKED by the pre-existing deep-link P1 (`appUrlOpen` stores a raw `#access_token`, `alt-ego-app.html:20621`). | No. That only applies to Capacitor/TestFlight builds. |
| `os/forge/audits/2026-10-12-altego-campus-nat-limiters.md` (latest; scope covers live 4bc7c12 and ship tip 3225d8d) | `p1_count: 2`, but in Ultron's own words: "**Live today (both triggers off): no P0, no live P1.**" P1-1 (clientIp is a Render-internal hop) and P1-2 (magic-link limits above the mail quota) block turning ON `ANTHROPIC_API_KEY` or `RESEND_API_KEY`. | Not a block, as long as both keys stay **blank in Render**. |

**Gate = PASS for the web push of 3225d8d, on one condition: `ANTHROPIC_API_KEY` and `RESEND_API_KEY` stay empty in Render.** If either one is set in Render today, the gate fails. Clear it first.

## 2. Repo facts (checked 10-13)

- `Downloads\Alt.-Ego-`: `origin/beta/friends-2026-10-05` = `4bc7c12` (live). `3225d8d` = `origin/integ/gtm-2026-10-08` tip, "fix(profile): scope sync to one sign-in; server 409 on owner mismatch (ultron P2-R4)".
- The push is a clean fast-forward of 14 commits (`merge-base --is-ancestor` true): origin card, `?c=`, `?via=`, birth-optional, privacy wording, the P2-1/R1/R4 profile-sync fixes, and the licence change.
- Live baseline before any push: `www.alt-ego.org/` has **0** matches for "via", and `/api/events/via` returns **404** (the route isn't deployed). That's why `?via=` counts read 0.
- The main checkout is on `feat/birth-optional` with 2 untracked files. The push below doesn't touch the working tree.

## 3. Kenneth: do this (about 3 min plus deploy time)

1. **Render env check (30 s).** dashboard.render.com -> `altego-backend` -> Environment. Confirm `ANTHROPIC_API_KEY` and `RESEND_API_KEY` are **blank**. Leave `PROFILE_REQUIRE_OWNER` unset; that flag is only for the native build.
2. **Push:**
   `git -C C:\Users\lionelke\Downloads\Alt.-Ego- push origin 3225d8d:refs/heads/beta/friends-2026-10-05`
3. **Deploy.** `server/routes/profile.js` changed, so On-Commit auto-deploy should fire. Root files (`index.html`, `alt-ego-app.html`) have NOT auto-deployed in the past (10-04, 10-05). To be safe: `altego-backend` -> **Manual Deploy -> Deploy latest commit**. The deploy log should name `3225d8d`.
4. **Verify (after the deploy shows Live):**
   - `curl -s https://www.alt-ego.org/ | findstr /c:"via"` should return lines (baseline 0).
   - `curl -s -o NUL -w "%{http_code}" https://www.alt-ego.org/api/events/via` should return **401** (baseline 404; 401 = the route exists and is admin-gated).
   - Counting check, from the JARVIS root with `ALTEGO_ADMIN_TOKEN` = `ADMIN_TOKEN` from `Alt.-Ego-\server\.env`: `node os/altego/attribution/via-e2e.mjs https://www.alt-ego.org test-ep999`. It should report the `test-ep999` landed and intake_start each going up by 1.
   - Then, if you want the [GT] snapshot: `node os/altego/attribution/via-readout.mjs --json`.

## 4. ".env 5 vars": stale, nothing to fill

This item has been carried forward from 10-01 ("server/.env 5 vars block first user"). The 5 are the blanks in local `Alt.-Ego-\server\.env`: `ANTHROPIC_API_KEY`, `RESEND_API_KEY`, `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, and `APP_BASE_URL` (localhost). They no longer block anything:
- Prod reads **Render's** env, not this file. Google sign-in has been live on www.alt-ego.org since 10-04. Local `DATABASE_URL` points at the smoke branch on purpose.
- `ANTHROPIC_API_KEY` and `RESEND_API_KEY` must **stay blank**. Ultron gates both (P1-1, P1-2, P2-2, P2-3, plus a spend cap for the LLM key).
- `GOOGLE_CLIENT_*` values exist nowhere on this box. I searched the Alt.-Ego- env files, JARVIS `.env`, and `%LOCALAPPDATA%\hermes\.env` plus every profile. The OAuth client also has no localhost redirect, so filling them locally gains nothing.
- `APP_BASE_URL` stays localhost for local dev.
- Also not on the box: a Render deploy hook or API key, so the deploy can't be triggered by API.

**Suggest dropping this item from the daily note.**

## 5. Kenneth-only (not attempted)

- Alt. Ego LinkedIn company page: yours (10-12 21:43). Kit: `os/altego/linkedin-page/PAGE.md`.
- @altdotego Instagram: display name, switch to Professional account (Creator gets the fuller music library). Yours (10-12 21:43). Kit: `os/altego/instagram-profile/PROFILE.md`.
- Buy the mic and tripod.
- The push and Render deploy above.

## 6. Still open after the deploy (not blocking)

- Ultron P3s on 3225d8d: P3-L1, P3-S1, P3-S2, P3-R7. The batch is on `fix/gtm-p3-2026-10-08` @ f4105fa, not on the ship tip.
- Native: deep-link P1 + `PROFILE_REQUIRE_OWNER=1` before any tester build.
- Account deletion is missing on the deploy branch (App Store 5.1.1(v)); `feat/account-deletion` exists locally.
- Limiter P1-1: Kenneth runs the read-only `auth_magic_links.request_ip` query (see the 10-12 audit) before either key goes on.
