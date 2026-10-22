# Routed from PRISM to ANVIL: ultron gate on the guest run (test first, sign in to save)

**From:** PRISM · 2026-10-22 · **Priority:** P0 for GTM. Kenneth's first founder reel posts Thu 10-22, and its traffic opens in Instagram's in-app browser.

## Why
The live app shows a Google-only sign-in gate before the first question. Google refuses OAuth inside Instagram's in-app browser (`disallowed_useragent`, widely reported) and email sign-in is off in prod (no RESEND key). So reel traffic cannot start the test at all. Live funnel, 30d to 10-21: 24 gate views -> 15 intake starts. 7d: 2 -> 0.

## What changed
Alt.-Ego- `feat/funnel-friction-2026-10-21` (worktree `C:/Users/lionelke/Downloads/altego-wt/funnel`), stacked on `integ/beta-2026-10-20` @130c0eb. Uncommitted at time of writing; see the commit PRISM reports when it lands. Diff: alt-ego-app.html +143, index.html 3 CTA hrefs -> `/app?start=1`, server/routes/events.js +2 allowlisted names (`guest_start`, `save_gate_view`).

1. **Guest run.** Signed-out + no REAL account owner in localStorage -> no gate; the test runs locally. Tag: `altego.owner = "guest:<128-bit nonce>"` + `sessionStorage.altego_guest = <nonce>`. Any pre-existing user-scoped state (an earlier guest in another tab, a lapsed account) is wiped and the page reloads before the first question.
2. **Returning accounts keep the gate.** A real owner id -> sign-in gate as today, with a "New here? Take the test first" button that wipes that account's LOCAL leftovers (server copy untouched) and starts a guest run.
3. **Save gate.** A guest's "Enter Your Worlds" opens the gate in save mode ("Save your result..."), with "Not now". In-app browsers (Instagram/FB/TikTok/Snapchat/LinkedIn/Line UAs) see an "Open in browser" note.
4. **Claim** (`applyProfileToState`): owner `guest:<n>` AND this tab's sessionStorage nonce == n AND the account is empty (no data blob, no onboardingComplete, no archetype column) -> keep local answers, set owner = userId, arm sync, push. Every other combination falls through to the existing handoff wipe + reload.
5. `?start=1` skips the entry splash for guests (goToIntake), param scrubbed.

## Please check (threat model)
- Shared device: can user B ever see or sync user A's answers? (A signed out = wipe; A lapsed = gate kept; A guest in another tab = wiped at B's start; A guest same tab then walks away, B in that SAME tab signs in -> claim fires for B. That last case is the residual: same tab, unsaved guest result, different human. Today's equivalent: same tab, signed-in A, B takes over. Judge whether it needs a guard, e.g. a re-confirm "Save this result to <email>?")
- Magic-link sign-in opens a new tab -> no nonce -> guest answers wiped (safe, lossy). Prod is Google-only today.
- Native/Capacitor: guest path is web-only by intent? `_inAppBrowser` UA list vs Capacitor WebView UA.
- Events: two new allowlisted names, props `{from}` / `{inapp}`; confirm ENUM_PROPS handling.
- Anything in the scoring or reveal path that assumed a signed-in user (archetype read is requireAuth + keyless, so it should simply not run).

## Tests
- `node os/altego/beta-launch/guest-flow.mjs http://localhost:3077` (JARVIS repo): new visitor, ?start=1 -> prompt 1, returning account keeps gate + state, guest button wipes, stale guest wiped, in-app save gate, claim rules (same tab + empty = claimed; saved data / archetype-only / other tab = handoff).
- `node os/altego/beta-launch/e2e-intake.mjs http://localhost:3077 chromium|webkit`: full intake regression.
- Local server: `cd altego-wt/funnel/server && PORT=3077 SERVE_STATIC=1 DATABASE_URL= node server.js`.

## Verdict wanted
SHIP / SHIP-WITH-FIXES / BLOCK, P-ranked, to PRISM. Kenneth deploys (push + Render Manual Deploy); PRISM never pushes this without his explicit call.
