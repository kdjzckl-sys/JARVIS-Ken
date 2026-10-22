---
agent: ultron
mode: audit
surface: alt-ego
date: 2026-10-22
scope: commit da79cf2 (feat/funnel-friction-2026-10-21, on integ/beta-2026-10-20 @130c0eb) - guest run, save gate, guest claim in applyProfileToState, ?start=1 deep link, 2 new event names
p0_count: 0
p1_count: 1
p2_count: 1
p3_count: 4
vision_topics: 1
top_finding: Native only - unvalidated appUrlOpen #access_token + the new guest claim lets an attacker link capture a guest's answers into the attacker's account; web is unaffected (per-tab pending marker), so web ships today and native waits on an XS fix
---

# Alt. Ego guest run: security gate, 2026-10-22

Status: FINAL. Code review plus 4 browser runs (guest-flow 19/19; e2e chromium + webkit green once a test-selector collision is scoped; see Test runs).

## Verdict: SHIP-WITH-FIXES (web: SHIP today; native build: BLOCKED until P1-1 lands)

No P0. The web deploy (push + Render Manual Deploy) is safe to ship as-is for the founder reel. The guest claim is correctly scoped on the web: it needs this tab's sessionStorage nonce to match the `guest:` owner tag AND an empty server account, every other combination falls into the existing handoff wipe, and the server's ownerId 409 lines up with the claimed owner (claim sets `_profileOwner = p.userId`, which is the GET's `req.auth.sub`). The web sign-in path cannot be driven by an attacker into a guest tab, because `captureFragment()` only accepts a `#access_token` this tab asked for (`altego.auth.pending`, 15 min, single use, alt-ego-app.html:21304-21306), and the server OAuth state is nonce-cookie-bound.

The one real hole is native-only (P1-1). The same `alt-ego-app.html` goes into `www/` at the next `cap sync`, so the fix is required before any native build, not before today's web deploy. It is a one-line fix, so landing it in this commit before pushing would be better.

Same-tab walk-away residual: **no "Save this result to <email>?" re-confirm required on web.** Reasoning below (P3-1). The re-confirm becomes required only if the guest path ships on native without P1-1.

## Scope

Commit da79cf2 only: alt-ego-app.html (+143), index.html (3 CTA hrefs), server/routes/events.js (+2 allowlisted names). Read against the code it calls into: applyProfileToState / pullProfile / onAltEgoSignedIn / pushProfile / _disarmProfileSync (alt-ego-app.html:16285-16493), the auth-seam gate controller and the native appUrlOpen handler (21287-21541), the load-time restore (21096-21100), server/routes/profile.js GET/PUT (228-275), server/routes/events.js ENUM_PROPS/cleanProps, and capacitor.config.ts. Read-only; nothing pushed or deployed.

## Threat model

1. **Shared device, sequential humans** (dorm lounge, a friend's phone handed over after the reel): the history here is four 10-08 passes on identity bleed. The new state this commit adds is "unsaved guest answers in localStorage + this tab," which did not exist before (pre-commit, nothing was written before sign-in).
2. **Login-CSRF / session fixation attacker**: someone who wants another person's intake answers (birth data, eight private reflective prompts) and can get a link in front of them. Before this commit, forcing a victim into the attacker's account captured nothing, because the victim's local state was owner-tagged to the victim and the handoff wiped it. The guest claim is designed to carry local answers INTO whatever account signs in, so it is exactly the primitive this attacker needs.
3. **Opportunistic abuse of public endpoints** at reel-scale volume: unchanged by this commit (the client gate was never a server control; see Checked and clean).

## Findings

### P1: fix before any native build (XS; recommended in this commit)

#### [P1-1] Native: the guest claim turns the open appUrlOpen token-fixation bug into guest-answer capture
- **Where:** claim at alt-ego-app.html:16370-16384; native handler at alt-ego-app.html:21504-21514 (`else store({ access_token: token, user: null })`); guest path has no native exclusion (guestGateDecision, ~16132).
- **What:** On native, `appUrlOpen` stores a raw `#access_token` from any `altego://auth/callback#access_token=...` URL with no pending-marker check (this is ledger entries 2026-10-02 / 2026-10-03, still open). The WebView page persists, so the guest's sessionStorage nonce is still present when the attacker token arrives. Sequence: `store()` -> `_applyGate` signed in -> `onAltEgoSignedIn` -> GET /api/profile with the ATTACKER token returns the attacker's fresh, empty row (GET auto-creates it, profile.js:228-238) -> the claim conditions all hold (guest owner, nonce match, empty account) -> `scheduleProfileSync()` pushes the victim's full `state` + every `altego.*` engine key into the attacker's row, with `ownerId` = the attacker's id, so the server 409 passes. The victim is then dropped into `enterApp('home')` signed into the attacker's account and keeps writing to it.
- **Why it matters:** the attacker gets the victim's birth date/time/place and their written answers to the private reflective prompts, and keeps getting everything the victim does next. Before this commit the same token fixation captured nothing (owner mismatch -> handoff wipe). Delivery is a link that redirects to the custom scheme; on Android any installed app can fire it (ledger 2026-07-14: `autoVerify=false`).
- **Why P1, not P0:** native is not what deploys today, and exploitation needs a native build in a victim's hands and a link opened mid-guest-run.
- **Fix (XS):** require a save intent that only this tab's own save-gate tap can create, and gate the claim on it. This closes native AND narrows P3-1 on web.
  ```js
  // when a sign-in is started from the gate (gateSignInGoogle + the magic-link submit), before redirecting:
  if (isGuestRun()) { try { sessionStorage.setItem('altego_save_intent', String(Date.now())); } catch (_e) {} }

  // in applyProfileToState, inside the guest branch:
  let intent = 0;
  try { intent = Number(sessionStorage.getItem('altego_save_intent') || 0); sessionStorage.removeItem('altego_save_intent'); } catch (_e) {}
  const fresh = intent && (Date.now() - intent) < 15 * 60 * 1000;
  if (tabNonce && owner === 'guest:' + tabNonce && serverEmpty && fresh) { /* claim */ }
  ```
  Minimum alternative if time is short: `if (window.Capacitor?.isNativePlatform?.()) return false;` at the top of `guestGateDecision` (native keeps today's gate). The root fix is still the ledgered one: drop the `#access_token` branch in appUrlOpen, or apply the same `altego.auth.pending` check there.
- **Effort:** XS

### P2: fix this week

#### [P2-1] Reloading after the reveal skips the save gate; the guest lands in the worlds shown as "Signed in."
- **Where:** load-time restore alt-ego-app.html:21097-21100 (`if (state.archetype) { ...; enterApp(); }`); `hideAuthGate()` shows the Account link whenever the seam exists (16051-16052); `openAccountModal()` prints "Signed in." when there is no user (19710).
- **What:** the save gate is only wired into `showWorldSelect()`. A guest who reloads after the reveal (or whose Instagram in-app browser restores the page) goes straight to `enterApp()` with no account. `startGuest()` -> `hideAuthGate()` then shows the "Account" link, whose modal says "Signed in." (Probe-confirmed: this is true for EVERY guest from the first screen, not only after a reload.) No data leaves the device: every world endpoint that touches the server is `requireAuth` (llm `...user`, module-progress, credentials mint/list), and `authFetch` throws `auth_required`, which callers treat as offline. So this is not a confidentiality issue. It is an auth-state integrity issue (the UI tells a signed-out person they are signed in) and a silent data-loss path: nothing a guest does in the worlds is ever saved, and there is no sign-in affordance from there.
- **Fix (XS):**
  ```js
  // top of enterApp(startWorld)
  if (typeof isGuestRun === 'function' && isGuestRun()) { openSaveGate(); return; }
  // hideAuthGate(): don't offer the Account link to a guest
  if (so && window.__altEgoAuth && !(typeof isGuestRun === 'function' && isGuestRun())) so.classList.add('shown');
  ```
  Check that "Not now" from a reload lands somewhere sensible (the reveal screen, not a blank screen).
- **Effort:** XS

### P3: backlog

#### [P3-1] Same-tab walk-away residual (ruling requested by PRISM): no re-confirm needed on web
- **Case:** guest A finishes in a tab and leaves; B, in that same tab, taps Enter Your Worlds and signs in; the claim saves A's result into B's account.
- **Ruling:** acceptable without a "Save this result to <email>?" modal on web. (1) B is physically in A's tab and can already read everything on screen; the claim copies data B has, it does not reveal new data. (2) A had nothing saved, so A loses nothing server-side. (3) B sees the reveal before tapping Enter Your Worlds, so B is not silently given someone else's identity. (4) It is strictly smaller than today's baseline: signed-in A walks away and B has A's whole account. A modal would cost conversion at exactly the step this commit exists to unblock. The only adversarial version of this case is login CSRF, which is P1-1.
- **Cheap hardening (optional, XS):** the P1-1 save-intent marker already means the claim fires only after a sign-in started from this tab's save gate. If you also want to cap the stale-tab case (a library or kiosk tab left open for days), store the guest start time with the nonce and skip the claim when it is older than ~6 h (handoff instead). **If the guest path ever ships on native without P1-1, the email re-confirm becomes required** (it is the standard login-CSRF defense and the attacker's email would show).

#### [P3-2] `guest_start.from` is a free string; not in ENUM_PROPS
- **Where:** server/routes/events.js ENUM_PROPS (~101-105).
- **What:** both new names fall through to `cleanProps`: flat primitives, key- and length-capped, nested values dropped. `from` ('gate'|'auto') is therefore stored as any short string a client sends; `inapp` is a boolean, which cleanProps keeps. This is no worse than the other non-enum events on this public endpoint, but the house pattern for user-controllable label props is the enum.
- **Fix:** `guest_start: { from: new Set(['gate', 'auto']) }`. Do NOT add `save_gate_view` to ENUM_PROPS as-is: `enumProps()` only keeps string values and would drop the boolean `inapp`.
- **Effort:** XS

#### [P3-3] Two guest tabs in one browser share the localStorage engine keys
- **What:** tab 2's auto guest start wipes tab 1's engine keys and retags the owner. Tab 1 keeps its sessionStorage state and keeps writing `altego.*` keys to localStorage, which tab 2's claim then collects (`_collectEngineState` reads all of localStorage). Tab 1 can no longer claim (nonce mismatch -> handoff, correctly). In practice this is one human with two tabs, so the realistic harm is a commingled engine blob, not a disclosure. Backlog; a nonce-scoped key prefix would fix it if it ever matters.

#### [P3-4] "New here? Take the test first" on a lapsed account wipes that account's unsynced local changes with no confirm
- **What:** by design the server copy is untouched, which is the right security call (it removes the lapsed account's leftovers from a shared browser). The only cost is that anything dirty and never pushed is gone after one tap. Acceptable; noted so it is a known trade, not a surprise.

## Checked and clean

- **Claim conditions** (16370-16384): owner `guest:<n>`, this tab's sessionStorage nonce equals n, and the server row is empty (`!serverHasState && !p.onboardingComplete && !p.archetype`). An archetype-only row, saved data, another tab, or a new tab (magic-link tab, reopened browser) all fall to the mismatch branch, because `'guest:..' !== userId`, which gives the existing handoff wipe and a single reload. The claim clears `altego_guest` and `altego_handoff`, so `isGuestRun()` is false afterwards and the save gate cannot re-trigger.
- **Server owner checks:** PUT /api/profile 409s when `ownerId !== sub`; the claim's `ownerId` is `p.userId` from a GET made with the same token, and `pullProfile` already discards a response if the generation or the token changed mid-flight. PROFILE_REQUIRE_OWNER=1 is satisfied (ownerId is always sent). The claim cannot write another user's row; the worst a malicious client can do is write junk into its own row, which was always possible.
- **startGuest wipe ordering:** `_disarmProfileSync()` runs before the wipe, and a reload follows whenever prior state existed, so no in-memory leftovers survive. If storage is blocked it falls back to the sign-in gate (fail closed). No reload loop: after the reload the tab nonce matches and `isGuestRun()` short-circuits.
- **Returning accounts:** a real owner id keeps the gate; `_wipeUserLocalState()` keeps `altego.owner` on sign-out (it is in `_PROFILE_LOCAL_SKIP`), so a signed-out account stays a "returning account" and is never auto-guested.
- **Magic-link new tab:** no nonce, so handoff wipe: lossy and safe, as the brief says. Email sign-in is off in prod anyway.
- **`?start=1`:** `_guestDeepLink` reads one param, and `replaceState`s to `u.pathname + u.search + u.hash` of the current same-origin URL. There is no navigation sink and no HTML sink, so no open redirect and no XSS. It only runs inside `startGuest` (never for returning accounts, where the param is inert).
- **New DOM:** the save note, in-app note and buttons are static markup; nothing user-controlled is interpolated.
- **In-app UA list vs Capacitor:** capacitor.config.ts sets no `appendUserAgent`/`overrideUserAgent`, so the WebView UA does not match `/Instagram|FBAN|FBAV|FB_IAB|TikTok|musical_ly|BytedanceWebview|Snapchat|LinkedInApp|Line\//`. Native never shows the "Open in browser" note, which is correct. A false positive would only show a harmless note.
- **Scoring and reveal path:** the model read (`/api/archetype/read`, requireAuth) is wrapped in try/catch and returns null on `auth_required`, so the guest gets the local read. Geocode (intake birth step) is public, as before; its missing limiter is already ledgered (2026-07-14, P3).
- **Server exposure:** unchanged. The sign-in gate was always client-side and never protected an endpoint. Guests reach exactly the endpoints that were already public.

## Non-security observation for PRISM (funnel, not a gate item)

Instagram in-app guests can START now, but they still cannot SAVE in-app: Google refuses the UA and email sign-in is off in prod. "Open in browser" moves them to Safari/Chrome, which is a different storage jar, so the guest result does not follow them and they land on a fresh guest run. Expect IG-sourced `save_gate_view` with `inapp: true` to convert to `signin_complete` at about 0 until email sign-in is on (RESEND key) or a result-transfer exists. Copy nit: the note says "Instagram's built-in browser" but the regex also matches FB/TikTok/Snapchat/LinkedIn/Line.

## Extra scope: ed6f6d5 rides the same push

The worktree HEAD is now **ed6f6d5** ("landing: reel hook headlines via allowlisted ?h="), stacked on da79cf2, index.html +45. Kenneth's push will carry it, so it was reviewed too. **Clean.** `?h=` is length-capped (<=16), lowercased, and accepted only on an own-key match against a fixed 5-key map (`hasOwnProperty`, so `__proto__`/`constructor` fail). The raw value never reaches the DOM or an event; the lines are built with `createElement` + `textContent`; a card link (`?c=`) wins. No XSS or injection path. Its commit message says it is not browser-tested yet; that is a functional check, not a security one.

## Test runs

Local server: `PORT=3077 SERVE_STATIC=1 DATABASE_URL= node server.js` (flat-file data, no LLM key) serving the worktree at ed6f6d5.

1. **guest-flow.mjs: 19/19 PASS, exit 0.** Covers new visitor, ?start=1, returning account keeps gate + state, guest button wipe, stale guest wipe, in-app save gate, and all four claim rules.
2. **e2e-intake.mjs chromium: FAIL at e2e-intake.mjs:188, a TEST-SELECTOR COLLISION, not an app regression.** The intake reached the reveal (48 steps, archetype computed; birth-optional unlock left the archetype unchanged), then `p.$('text=/enter your worlds/i')` timed out on "element is not visible". A probe confirmed the first match is now the commit's own hidden `<p id="auth-save-note" hidden>Save your result to enter your worlds...` (alt-ego-app.html, auth gate markup), which sits earlier in the DOM than the reveal button. Leaf matches: `auth-save-note[hidden]`, `BUTTON`, `SCRIPT`. **Fix for PRISM (test, not app):** e2e-intake.mjs:188 should use `p.$('button:has-text("Enter Your Worlds")')`. I did not edit the test (read-only gate). The same probe confirmed `isGuestRun() === true` right after a fresh /app load (guest auto-start works in the real seam).
3. **e2e-intake chromium, re-run from a scratchpad copy with ONLY that selector changed (1 replacement): PASS, exit 0, `ERRORS console [] page []`.** Full intake -> reveal -> save gate -> worlds -> tabs -> Higher-Self plans/sessions rendered. So the app regression surface is green; the only red was the test's selector.
4. **e2e-intake webkit (iPhone 13 profile, same scratchpad copy): PASS, exit 0.** Reveal after 51 steps, `SAVE_GATE {"shown":true}`, `ERRORS console [] page []`.
5. **P2-1 probe (scratchpad p21.mjs):** on a FRESH guest load (entry screen, no archetype) `#sign-out-link.shown` is already true, and opening it renders **"Signed in."** So the misleading account state applies to every guest from the first screen, not only after a reload. The reload-into-worlds half is confirmed from code rather than a probe (the in-page golden seed did not build an archetype on this build): `state` boots from this tab's sessionStorage (alt-ego-app.html:10330), the load-time restore calls `enterApp()` whenever `state.archetype` exists (21097-21100), and `startGuest()` short-circuits on the matching nonce with no wipe.

Server stopped after the runs (port 3077 listener killed). Nothing in the alt-ego worktree was modified; the e2e copy and probes live only in the session scratchpad.

## Not checked

- A real Google OAuth round trip into the claim (the local server has no Google client). The claim was exercised by guest-flow T6 against the in-page `applyProfileToState` with synthetic profiles, plus code review of the redirect path (sessionStorage survives the same-tab cross-origin round trip).
- Native: no device or simulator build. P1-1 is from code reading of the shipped `appUrlOpen` handler. I did not attempt it end to end.
- Prod env flags (PROFILE_REQUIRE_OWNER, Google/email enablement) on Render: not readable from here.
- Real Instagram in-app browser behaviour (UA string, "Open in browser" storage behaviour). That is a funnel question, noted above.

## For Vision (knowledge-gap topics)

- How login CSRF / session fixation turns into data theft once an app carries anonymous pre-auth state into whichever account signs in next (the "claim on sign-in" pattern), and which binding controls defeat it: sign-in intent markers bound to the initiating tab, showing the destination account before merging, and why custom-scheme deep links are not an authenticated channel.  [ultron alt-ego 2026-10-22 P1]

## Next pass

1. After PRISM lands P1-1 + P2-1: re-gate the diff (XS), and fix e2e-intake.mjs:188's selector so the repo's own regression is green without a scratchpad copy.
2. Before the first native build that carries the guest path: close the ledgered appUrlOpen `#access_token` branch (2026-10-02 / 2026-10-03 entries) and run a device test that fires `altego://auth/callback#access_token=<other account>` mid-guest-run. Expected: no claim.

## Fix verify (e34f287)

**Ruling: SHIP for this push (web, fast-forwarding origin/beta).** The native build stays **BLOCKED** because one P1-1 claim is only half true (pin N-1). Nothing in this push builds native, so N-1 does not block the push. It does block the next `cap sync`.

Scope: `git show e34f287` (alt-ego-app.html +59/-4, server/routes/events.js +14/-3), plus one guest-flow run. Worktree confirmed clean at e34f287.

**P1-1, web: CLOSED.**
- **Who writes the intent.** `altego_save_intent` has exactly one writer, `_markSaveIntent()`. It is called only from `gateSignInGoogle` and `gateSendMagicLink`, and it no-ops unless `isGuestRun()`. No URL, hash or deep-link path writes it. The `appUrlOpen` handler stores a token and nothing else. A deep link cannot set the intent or carry it.
- **Same tab.** The intent is sessionStorage, so it is per tab and per origin. It survives the same-tab Google round trip and is absent in a fresh tab opened from an email link. That tab has no `altego_guest` nonce either.
- **Expiry and consumption.** The check is `Date.now() - t <= 15 min`. The intent is removed on read, and a non-numeric value turns into NaN, which is refused. `_takeSaveIntent()` is the last term of the `&&`, so a failed nonce check or a non-empty account never consumes it.
- **Test evidence.** The tests "T6 no save intent" and "T6 stale save intent" both fall to handoff.

**P1-1, native: NOT closed. "Guest run is off on Capacitor" is false.**
- **The check itself is sound.** The native check calls `Capacitor.isNativePlatform()` on the bridge object. It does not sniff the UA, and web content cannot forge it without XSS.
- **[N-1] It guards only the auto path (`guestGateDecision`).** On native that function returns false, so the sign-in gate shows. `_setSaveMode(false)` leaves `#auth-guest-btn` ("New here? Take the test first", alt-ego-app.html:4867) visible. One tap runs `startGuest(true)`, which has no native check, so a native guest run still exists.
- **Why the intent is not a native control.** On native the legitimate magic-link return is itself an `altego://` deep link. The 15-minute "victim just started sign-in" window is exactly when the victim is expecting a link, so an attacker-fired `altego://auth/callback#access_token=ATTACKER` still claims. The intent narrows the window; it does not close it.
- **Fix (XS):** move the guard into `startGuest`. That covers both entry points.
  ```js
  function startGuest(fromButton) {
    try { if (window.Capacitor && window.Capacitor.isNativePlatform && window.Capacitor.isNativePlatform()) { showAuthGate(); return; } } catch (_e) {}
    ...
  ```
  Also hide `#auth-guest-btn` on native in `_setSaveMode` (`guest.hidden = !!on || originIsNative()`). The root fix is still the ledgered one: drop the raw `#access_token` branch in `appUrlOpen`.
- Residual fail-open: if `window.Capacitor` were not yet injected when the guard runs, the guard reads false and allows the guest run. Capacitor injects its bridge at document start, so this is theoretical.

**P2-1: CLOSED as claimed.**
- `enterApp` returns to `openSaveGate()` after its `intake_complete` emit.
- `showWorldSelect` emits `intake_complete` once for guests and clears `_aeRevealedThisSession`, so the event is not double-counted.
- `hideAuthGate` hides the Account link for a guest. `startGuest` sets the nonce before it calls `hideAuthGate`, so the guest check sees the guest run. The claim branch re-shows the link.
- A guest reload goes to `_repaintRevealFromState` instead of `enterApp`. Tapping "Not now" closes the gate over the reveal.
- Tests T7 and T8 pass.

**P3-2: CLOSED.** `guest_start: { from: Set['gate','auto'] }`. `save_gate_view` is left out deliberately, which is correct: `enumProps` would drop its boolean `inapp`.

**NEW /api/events/via: clean, one P3.**
- **Auth.** The route keeps `adminOnly`: fail-closed 503 when `ADMIN_TOKEN` is unset, and a sha256 + `timingSafeEqual` compare.
- **SQL.** Fully parameterized (`$1` days clamped to 1-365, `$2` VIA pattern, `$3` limit). The `'card:' || (props->>'c')` concatenation happens inside Postgres on a column value. There is no JS string interpolation.
- **Label values.** `props.c` is enum-filtered to `ARCH_IDS` on write, and `c` is deleted when `ref != 'card'` (events.js:303-304). That filtering exists only since 5ce805d (2026-10-08). With `?days=365`, a junk `ref=card` row posted before 10-08 could surface as a free-text `card:<junk>` label.
- **Per-user leak.** The output is JSON only, with no in-repo renderer and no anon_id or user_id columns. Counts per archetype expose nothing per user that the admin cannot already read in `public.events`.
- **[N-2] P3, optional (XS):** add `and props->>'c' = any($4::text[])`, passing `[...ARCH_IDS]`, so the label is closed at read time too.

**Test run.** Started `PORT=3077 SERVE_STATIC=1 DATABASE_URL= node server/server.js` from the worktree at e34f287, then ran `node os/altego/beta-launch/guest-flow.mjs http://localhost:3077`: **25/25 PASS, exit 0**. The server on :3077 was stopped afterwards. I did not re-run e2e. The PRISM claim of chromium + webkit green is unverified by me.

**Not checked:** N-1 end to end on a device or simulator (code reading only); the e2e line-188 fix; Render prod env flags.

**Pins**
1. **N-1 (P1, native only):** native guard at the top of `startGuest` plus `#auth-guest-btn` hidden on native. This is required before any `cap sync`/native build from beta. It does not block today's web push.
2. N-2 (P3): read-side archetype allowlist on `/via`. Backlog.

## Fix verify (15f17b1)

**Ruling: SHIP.** N-1 and N-2 are both closed as claimed. 15f17b1 can ride the next web push. **The native build is still BLOCKED**, but not by this commit. The appUrlOpen raw `#access_token` branch is byte-for-byte unchanged (alt-ego-app.html:21558-21569 at 15f17b1: `else store({ access_token: token, user: null })`), and it is still the native-build blocker. It is ledgered open on 2026-10-02 and 2026-10-03. 15f17b1 removes the guest-answer capture that P1-1 added on top of it. It does not remove the underlying token fixation: an attacker-fired `altego://auth/callback#access_token=ATTACKER` still signs a native user into the attacker's account, and everything they enter afterwards lands in the attacker's row. The fix is still the ledgered one. Drop the `#access_token` branch on native, or validate the token through `/api/auth/session` against a pending marker before `store()`. Do it before any `cap sync`.

Scope: `git show 15f17b1` (alt-ego-app.html +4/-1, server/routes/events.js +3/-2) on fix/native-guest-guard-2026-10-22, plus the call sites it touches, read from `git show 15f17b1:<file>`. The worktree HEAD is e34f287 on feat/landing-hooks; 15f17b1 is only on the fix branch. Read-only. No browser run.

**N-1 (P1, native): CLOSED.**
- **Every path into `startGuest` on native is guarded.** It has exactly two callers in the file: the `#auth-guest-btn` onclick (:4867) and `guestGateDecision` (:16120). The new guard is the first statement of `startGuest` (:16089), so it covers both callers and any console or `window` invocation. `guestGateDecision` keeps its own guard as well (:16118), so the auto path is guarded twice.
- **The guard uses the Capacitor bridge.** Both new checks call `window.Capacitor.isNativePlatform()`. `startGuest` calls it inline; `_setSaveMode` goes through `originIsNative()` (:12164), which wraps the same call. Neither check uses the UA. `_inAppBrowser()` still sniffs the UA, but only to toggle the in-app note, so it is not a control.
- **`_setSaveMode` cannot re-show the button.** `_setSaveMode` is the only writer of `#auth-guest-btn.hidden` (one reference at :16172), and its expression is now `!!on || originIsNative()`, so every call keeps the button hidden on native, whether it passes true or false. The gate becomes visible only through `showAuthGate`, `openSaveGate` and `hideAuthGate`/`closeSaveGate`, and each calls `_setSaveMode` in the same synchronous tick that removes `checking`. During the initial `shown checking` splash, `.auth-actions` (which holds the button) is `display:none` (:4777). The `[hidden]` rule is `display:none !important` (:4791), so no class can override it.
- **The button is cosmetic anyway.** Even if it were visible, a tap calls `startGuest`, which shows the gate and returns before it writes a nonce or wipes any state.
- **Residual (P3, not a fix item).** Both guards fail open if `isNativePlatform()` throws: the `try/catch` swallows the error and the guest run continues. Capacitor core's `isNativePlatform` is a plain getter on an object injected at document start, so this is theoretical. It is the same residual I noted on e34f287.

**N-2 (P3, /via): CLOSED.**
- **`$4` is a bound parameter.** The query adds `props->>'c' = any($4::text[])` with `Array.from(ARCH_IDS)` as the fourth element of the values array, and `_db.js` `q()` passes it to `pg`'s `pool.query(text, values)`. `pg` serialises the JS array to a Postgres `text[]`. No string is interpolated.
- **The id list is the canonical 12, from the write side's own constant.** The read uses the same `ARCH_IDS` Set (events.js:71) that the write-side enum check introduced in 5ce805d uses (`landing_view: { ref: LANDING_REFS, c: ARCH_IDS }`, :104). The read side and the write side cannot drift apart. The 12 ids also match `server/data/archetype-defs.json` (caregiver, creator, explorer, hero, innocent, jester, lover, magician, rebel, sage, sovereign, warrior).
- **Effect.** A pre-10-08 junk `ref=card` row is now excluded from the card branch. Its `via` is used only when it matches `$2`, so no free-text `card:<junk>` label is left.

**Test run.** Not re-run. PRISM's 25/25 on guest-flow.mjs is plausible because the web path is unchanged: every new branch is false off Capacitor. No web test can exercise the native guard. Proving it needs a simulator run of the gate with the button hidden and a console call of `startGuest(true)` that leaves the gate up.

**Not checked:** N-1 on a device or simulator (code reading only); the `/via` query against real rows (PRISM reports it ran read-only on the smoke Neon branch, which I did not verify); whether any native build carrying da79cf2..e34f287 was ever installed on a device (if one was, a guest run could have started there).

**Pins**
1. **Native-build blocker (P1, unchanged):** the appUrlOpen raw `#access_token` branch (ledger 2026-10-02 / 2026-10-03; custom-scheme interception, ledger 2026-09-30). No `cap sync` until it is closed.
2. N-1 and N-2: closed in 15f17b1. Ledger them as fixed when 15f17b1 actually ships.
