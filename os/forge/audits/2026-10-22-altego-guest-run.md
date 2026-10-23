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

## Fix verify (4ae3915, native deep link)

**Ruling: SHIP-WITH-FIXES.** 4ae3915 closes the native blocker held open since 2026-10-02/10-03, and it ships. **The native build may now proceed** (`cap sync` from 4ae3915 is allowed) while email sign-in stays OFF in prod. The commit leaves one residual, V-1 (P2): the request marker is a bare timestamp that is not bound to any address, so it accepts any valid magic token while it exists. That residual is dormant while email is off, for two reasons. `signIn()` returns at the `cfg.email === false` check before it writes the marker, and nobody, attacker included, can obtain a magic token. **V-1 gates turning email sign-in on.** PRISM's web finding (W-1) is real in part but mis-stated: auth-callback.html does not auto-exchange. It ranks P2 and on its own does not gate the email flip (reasoning below).

Scope: `git show 4ae3915` (alt-ego-app.html +23/-7) on fix/native-deeplink-2026-10-22. The worktree HEAD is 4ae3915, and app and server match the commit. Call sites read from `git show 4ae3915:<file>`: the seam (alt-ego-app.html:21320-21590), `gateSendMagicLink` (:16210), `_restoreEngineState` (:16305), server/routes/auth.js (magic request/verify, `safeReturnTo`, Google callback), _tokens.js `mintMagicToken`, server/public/auth-callback.html, server.js `/auth/callback`, AndroidManifest.xml, iOS Info.plist. Read-only. No device.

**Claim (1): CONFIRMED.**
- The raw branch is gone. The listener now reads only `searchParams.get('token')`. A hash carrying `access_token=` only triggers `console.warn` and a return (:21571-21574).
- No server path sends a token to the app. The only `#access_token=` emitter is the Google callback (auth.js:383-385), and its destination is `safeReturnTo()`, a relative same-origin path on the server origin. The magic request mints `${APP_BASE_URL}/auth/callback?token=` (auth.js:138), an https link. Nothing in the repo mints `altego://`. The web `captureFragment` is unchanged.
- There is exactly one `appUrlOpen` listener (:21562). The only other App-plugin listener is `backButton` (:20644). Nothing reads `getLaunchUrl`. A cold-start link arrives through the same listener (Capacitor retains `appUrlOpen` until a listener attaches), so it hits the same guard. That last point comes from plugin behaviour and was not verified on a device.

**Claim (2): PARTIAL.** Every mechanical claim is true. The security property PRISM inferred from them is not.
- **Can an attacker set or refresh `ae_magic_pending`? NO.** It has one writer: `signIn()` (:21488), native-only, after the email-off early return. `signIn` has one caller: `gateSendMagicLink` (:16222), the user-submitted email form. No deep link or URL parameter reaches it. `_restoreEngineState` writes only `altego.*` keys (:16315), so the server blob cannot plant it. The test confirms it never syncs.
- **Is it consumed before or after the exchange? BEFORE** (:21579). It is removed when read, whether or not the exchange then succeeds. That fails closed, at a cost: a network blip on the real link burns the marker, and an attacker's garbage `?token=` link burns it too, so the victim's genuine link is then refused (a one-shot sign-in DoS, P3).
- **Race: does ANY token pass while the marker exists? YES.** `exchangeMagicToken` POSTs `{token}` alone (:21371-21375) and calls `store()` on any 200. There is no comparison against the address this device requested, and the server's verify binds to nothing on the client. **So the login-CSRF window stays open after every native sign-in request.** For most users that window is the full 20 minutes. iOS registers only the `altego` scheme, has no associated domains, and the server mints https links, so on iOS the legitimate email link opens in Safari and never reaches `appUrlOpen`. Android is the same until assetlinks.json is live for `app.altego.com`. Legitimate use therefore never consumes the marker on those devices.

### [V-1] P2, native: request marker not bound to the requested address (gates the email flip)
- **Where:** alt-ego-app.html:21488 (writer), :21577-21584 (check), :21369-21382 (`exchangeMagicToken`).
- **What:** While the marker is fresh, any validly signed, unused magic token is exchanged and stored. Unlike web, native shows no "Sign in as X?" step, so the account switch is silent.
- **Why it matters:** The victim asks for a sign-in link in the app. Within 20 minutes they tap an `altego://auth/callback?token=<attacker's own token>` link: a look-alike sign-in email the attacker pre-sent, a web page that triggers the scheme (Safari shows "Open in Alt. Ego?"), or, on Android, a hostile installed app firing the intent. The device is now signed into the attacker's account, and every Astra or identity answer the victim enters lands in the attacker's row, readable by the attacker. This ranks P2 rather than P1 because it needs email on, the attacker cannot see when the window opens, and the victim must tap. The planted `#access_token` it replaces needed none of those.
- **Fix (S):** Bind the marker to the address, reject a mismatch before spending the token, and consume the marker only on a matching exchange that succeeds. The token payload is `{t:'ml', email, jti, exp}` (_tokens.js:82-83) and is client-decodable, the same way auth-callback.html already reads it.

  ```js
  // signIn(), native:
  localStorage.setItem('ae_magic_pending', JSON.stringify({ t: Date.now(), e: String(email).trim().toLowerCase() }));

  // appUrlOpen, after `token`:
  let pend = null;
  try { pend = JSON.parse(localStorage.getItem('ae_magic_pending') || 'null'); } catch (_e) {}
  if (!pend || !pend.e || Date.now() - Number(pend.t) > 20 * 60 * 1000) return;   // not consumed
  let tokEmail = null;
  try { let s = (token.split('.')[1] || '').replace(/-/g, '+').replace(/_/g, '/'); while (s.length % 4) s += '=';
        tokEmail = String(JSON.parse(atob(s)).email || '').toLowerCase(); } catch (_e) {}
  if (tokEmail !== pend.e) { console.warn('[altego-auth] magic link is for a different address.'); return; } // not consumed, token not spent
  if (await exchangeMagicToken(token, pend.e)) localStorage.removeItem('ae_magic_pending');

  // exchangeMagicToken(token, expectEmail): before store()
  if (expectEmail && String(data.user?.email || '').toLowerCase() !== expectEmail) return false;
  ```

  The payload pre-check decides only whether to spend the token. The post-check against the server's `user.email` is the authoritative one. Add a test case to native-deeplink.mjs: marker open for a@x, link for b@x, expect 0 verify calls, the marker still present, and no session. **This case is missing today. Under 4ae3915 it would sign in.**

### [V-2] P3: listener accepts `?token=` on any scheme, host or path
- **Where:** :21565-21570. `new URL(data.url).searchParams.get('token')` with no check of the scheme, host or path.
- **Fix (XS):** Accept only `altego:` + host `auth` + path `/callback`, or `https:` + `app.altego.com` + `/auth/callback`. This is hygiene: any other URL still needs a valid token and the marker.

### [W-1] P2, web (PRISM's finding): confirmed in part, mis-stated, does not gate the email flip on its own
- **Mis-stated:** auth-callback.html does **not** auto-exchange. The page renders inert. It decodes the token's email and shows "Sign in as <full address>? Only continue if that is your email. If it is not, someone sent you their own link: close this page." (:98-99). The verify POST happens only on the button click (:109).
- **Correct:** After that click, the page sets `altego.auth.pending` itself (:128), so the app's `captureFragment` marker check (:21359) is satisfied by the page and protects nothing on this path. The interstitial is the only control. A victim who confirms an address that is not theirs is signed into the attacker's account (login CSRF). The realistic way past the interstitial is a look-alike address.
- **This is not new.** It is the residual that was accepted when that interstitial shipped as the fix for forwarded-magic-link fixation (ledger 2026-10-04, P1-B, "fixed"). It is dormant while email is off (no RESEND key).
- **Rank: P2. I am not ruling it a gate on the email flip.** The interstitial is a real control, and it is the ceiling for the legitimate cross-device case: a link opened in a different browser from the one that requested it cannot carry a local marker, so binding it would break legitimate cross-device sign-in. Recommended alongside V-1, not blocking (S):
  - (a) Web `signIn` writes the same `{t, e}` localStorage marker. auth-callback hard-refuses, with no button, when this browser holds a marker for a *different* address.
  - (b) For the first session after a fragment sign-in, show "Signed in as X · Not you? Sign out".

**Test run.** Started `PORT=3077 SERVE_STATIC=1 DATABASE_URL= node server/server.js` from the worktree at 4ae3915 and ran `node os/altego/beta-launch/native-deeplink.mjs http://localhost:3077`: **9/9 PASS, exit 0.** I stopped the server afterwards. The suite proves what it names: a planted `#access_token` is ignored, an unrequested or expired link makes 0 verify calls, a requested link signs in, the marker is consumed, and it never syncs. It does not test the mismatched-address case (V-1). guest-flow was not re-run: the 25/25 is PRISM's, and the web path is unchanged except for the native-only marker write.

**Not checked:**
- Device or simulator behaviour, including cold-start `appUrlOpen` retention on Capacitor 8.4.1.
- Whether prod `APP_BASE_URL` is `https://app.altego.com`. If it is not, the Android App Link filter never matches.
- Whether assetlinks.json is deployed.
- The ledgered custom-scheme interception (2026-07-14 / 2026-09-30), which is unchanged. It matters less now that no server path puts a token on `altego://`, but the iOS scheme and the Android fallback filter are still registered.

**Pins**
1. **Native build: UNBLOCKED** from 4ae3915, with email sign-in off.
2. **Email sign-in flip: GATED by V-1** (S) plus the mismatch test. W-1 (a)+(b) are recommended in the same change, not required.
3. Ledger the 2026-10-02 / 2026-10-03 raw `#access_token` entries as fixed **when 4ae3915 actually ships**, not before.
4. Non-security, for PRISM: as wired, a native iOS user cannot finish email sign-in inside the app (the link opens Safari). Making that work needs associated domains (Universal Links) for `/auth/callback`. This is moot while email is off.

## Fix verify (fb8c0d7)

**Ruling: SHIP. V-1 is CLOSED, and email sign-in may be turned on from the native side.** V-2 is closed too. One condition is procedural, not a code change: the binary must be built by `cap sync` from fb8c0d7 or a descendant of it, and the handler must be grepped in `www/` after the build (R4). Three P3s follow. None of them gates anything. The web `{t, email}` marker (W-1 a) is still recommended, not required, and this commit does not contain it.

**Correction to the 4ae3915 section above.** `app.altego.com` is not Alt. Ego's domain. It is parked on Afternic. Prod `APP_BASE_URL` is `https://www.alt-ego.org`. Wherever the section above says `app.altego.com` (claim 2, the V-2 fix, and Not checked), read `www.alt-ego.org`. The V-2 fix as shipped uses the correct host. AndroidManifest.xml still uses the wrong one (F-3 below).

Scope: `git show fb8c0d7` (alt-ego-app.html +36/-9). The worktree HEAD is fb8c0d7 and the tree is clean. Call sites: `exchangeMagicToken` (:21369), `signIn` marker write (:21493), the `appUrlOpen` listener (:21567-21612), every `store()` caller (:21381, :21391, :21444), server/routes/auth.js `/magic/request` + `/magic/verify` + `upsertUserByEmail`, _tokens.js `mint`/`mintMagicToken`, AndroidManifest.xml. Read-only. No device.

**Payload decode cannot be tricked into a false match. VERIFIED** by a Node probe using the commit's exact decode expression against server-format tokens (`Buffer.toString('base64url')`, unpadded):
- **Padding:** email lengths that leave the body at len%4 = 0, 2 and 3 all decode correctly. len%4 = 1 is impossible for valid base64. If it occurs, `atob` throws, `linkEmail` stays `''`, and the link is refused.
- **Missing or odd email:** `{t:'ml'}`, `email:null`, and `t:'s'` (a session token) all yield `''`. The empty string is refused, because `!linkEmail` is checked and `marker.email` must be truthy. An empty marker can never equal an empty link.
- **Case and whitespace:** the server trims and lowercases before it mints (auth.js:113). The marker does the same at :21493, and the decode does the same again. `" B@X.IO "` decodes to `b@x.io`.
- **Unicode:** `atob` returns Latin-1, so a non-ASCII address decodes as mojibake (`ü@x.io` becomes `Ã¼@x.io`). It never matches, so the link is refused. This fails closed and is not a hole (F-1).
- **Forging the payload buys nothing.** The decode is unauthenticated on purpose. It only decides whether to spend the token. An attacker who copies the victim's address into a payload with a bad signature gets one verify call, which fails. Nothing is stored and the marker survives. The authoritative binding is the server: `/magic/verify` trusts the ledger's email, not the token's (auth.js:180-183), and the client post-check compares against the server's `user.email`.

**The mismatch check runs before any network call. VERIFIED.** Order in the listener: allowlist (:21578), token present, marker read without removal (:21589), freshness, decode, compare (:21604). `exchangeMagicToken` is the first and only `fetch`, and it is reached only after all of those (:21609). The 14/14 suite asserts `verifyCalls === 0` on mismatch, garbage token, no marker, expired marker, and foreign host.

**The user.email post-check sits before store(). VERIFIED.** :21380 returns `false` before `store()` at :21381. Both sides are lowercased. The server returns the row's stored email (`upsertUserByEmail`, `on conflict (lower(email))`), so the client's lowercasing absorbs legacy mixed case.

**Host/path allowlist uses exact parsing. VERIFIED** with WHATWG `URL` in Node, using the commit's predicate:

| URL | Result |
|---|---|
| `altego://auth/callback` | accept |
| `altego://auth/callback.evil` | refuse (path `/callback.evil`) |
| `altego://auth.evil/callback`, `altego:///auth/callback`, `altego://auth//callback`, `altego:auth/callback`, `altego://auth:1/callback`, `altego://AUTH/callback` | refuse |
| `https://www.alt-ego.org/auth/callback`, `https://WWW.ALT-EGO.ORG/...`, `:443` | accept (https hosts normalize) |
| `https://www.alt-ego.org.evil.com/...`, `https://xalt-ego.org/...`, `http://...`, `//auth/callback`, trailing `/`, `%63allback` | refuse |
| `https://www.alt-ego.org@evil.com/...` | refuse (host is evil.com) |
| `altego://evil@auth/callback`, `https://evil.com@www.alt-ego.org/...` | accept, harmless: the host is ours, userinfo is ignored, and the token+marker checks still apply. An attacker who can deliver this can deliver the clean URL. |

The regex is anchored and escaped, and it tests `u.host`, so `:8443` is refused. Every comparison is exact equality. If WKWebView's parser on the iOS 15 floor ever diverged from Node for the non-special `altego:` scheme, the comparison would refuse the link, which breaks sign-in but cannot open a hole. Not verified on a device.

**No residual path stores a magic-link session without both checks. VERIFIED.** `exchangeMagicToken` has exactly one caller (:21609), and that caller always passes a truthy `marker.email`. The other `store()` callers are `captureFragment` (the web `#access_token`, gated by the sessionStorage pending marker, and never fed by `appUrlOpen`) and `refresh()`, which re-mints an existing session. Neither reaches a magic token. `getLaunchUrl` is still unread, as it was at 4ae3915.

**The marker is consumed only on success. VERIFIED** (:21609-21610). A mismatched, garbage or failed link leaves the marker in place. This also closes the 4ae3915 one-shot DoS (P3). A marker that lingers, for example because the real link opened in Safari, now accepts only a link for the device owner's own address. That is no longer login CSRF: the worst case signs the victim into their own account.

**Test run.** `node os/altego/beta-launch/native-deeplink.mjs` was **not reproduced**. It needs the server on :3077 (`ERR_CONNECTION_REFUSED`), and the brief allowed only a cheap run. The 14/14 is PRISM's. I read the cases: they cover the V-1 mismatch (0 verify calls, marker kept), a garbage token, a foreign host and path, a server-email mismatch, and an https-callback success. My Node probe above covers the decode and allowlist edges the suite lacks.

### [F-1] P3: non-ASCII addresses can never complete native sign-in
- **Where:** :21600 `atob(...)`. The server's `EMAIL_RE` (auth.js:37) accepts non-ASCII.
- **Fix (XS):** `const p = JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(b + pad), c => c.charCodeAt(0))));`. This fails closed today, so it is usability, not security.

### [F-2] P3: make the post-check unconditional
- **Where:** :21380 `if (expectedEmail && ...)`. The only caller always passes a value, but a future caller that omits it silently skips the binding.
- **Fix (XS):** `if (!expectedEmail || String(data.user?.email || '').toLowerCase() !== expectedEmail) return false;`. Add the two allowlist cases (`altego://auth/callback.evil`, `https://www.alt-ego.org.evil.com`) and a forged-payload case (victim address, bad signature: 1 verify call, no session, marker kept) to native-deeplink.mjs.

### [F-3] P3: the Android App Link filter verifies a domain Alt. Ego does not own
- **Where:** android/app/src/main/AndroidManifest.xml:29-37, `autoVerify="true"`, host `app.altego.com` (parked, buyable). The comment above it still says "Supabase redirect URL".
- **What:** Whoever buys altego.com controls verification for that host. They gain nothing today, because the fb8c0d7 allowlist refuses `app.altego.com` before anything is read. The cost is functional. No https callback that the app accepts is routed to it on Android, so the https branch of the allowlist is unreachable on both platforms, and native email sign-in completes in the browser (behind the web interstitial), not in the app.
- **Fix (S):** Change the host to `www.alt-ego.org` (add the apex `alt-ego.org` if it serves). Serve `/.well-known/assetlinks.json` there with the release cert fingerprint, and drop the Supabase comment. Do the iOS associated-domains counterpart when Universal Links are wanted.

**Pins**
1. **Email sign-in flip from native: UNGATED** by fb8c0d7, provided the shipped bundle contains it (grep `www/` for `ae_magic_pending` + `JSON.stringify({ t:` after `cap sync`).
2. **Ledger:** the 2026-10-02 / 2026-10-03 raw `#access_token` entries and V-1 move to fixed **when a build from fb8c0d7 or later actually ships**, not on merge.
3. F-1 to F-3 are backlog. F-3 is the one PRISM will hit first, the day in-app email sign-in is expected to work.

---

## 2026-10-22 deploy-tip gate: d028c8c + 4ec7daf

**Routed by:** PRISM (os/altego/routed/2026-10-22-deploy-tip-gate.md), ~17:00 ET. **Gated by:** ANVIL static read of `git show d028c8c:alt-ego-app.html`. The ultron pass dispatched for this stalled at 600s and wrote nothing, so **this is ANVIL's ruling, not a fresh ultron pass**. That is acceptable here because d028c8c touches no auth, payment, secrets or sync code; see the caveat at the end.

**Verified:** `git ls-remote` shows origin/beta/friends-2026-10-05 = d028c8c. 295e907 = ANDROID_APP_LINKS_SETUP.md only (+10/-15).

### Verdict
**d028c8c (the tip, as a whole, for the next Render deploy, WEB): SHIP.** Two P3s go to backlog; neither blocks. 4ec7daf look-back: F-1, F-2 and F-3 are all CLOSED, with no regression. Native stays out of scope (R4).

### 1. d028c8c W6 early stop: threat model, answered from code
- **(a) No writes outside ENGINE.KEYS.** VERIFIED. `ENGINE.store` (6857) is raw localStorage JSON get/put/del. Everything the probe path writes goes through `store.put` to a KEYS entry: `commitPhilosophy` -> philProfile (7838); `runScoringPipeline` (8177) -> scoreCard, edtProfile, naming, iconSeed (8143), snapshot (8173) and session via `setState`. The SCORING_FAILED catch branch also goes through `setState`. Every one of those keys is in `KEYS` (6842-6856), so `_probeMargin`'s snapshot of `Object.values(ENGINE.KEYS)` covers all of it. The pipeline makes no fetch, AE event, `state.*` write or module-cache write.
- **(b) Nothing can be pushed or claimed mid-probe.** VERIFIED. The probe is fully synchronous (no await, no timer), and JS can't interleave with it. The only path to the server is `saveState()` -> `scheduleProfileSync()` (16588), which is a 1500 ms debounced `setTimeout` gated on `_profileReady` + `_authGen`. The probe never calls `saveState`, and the next `saveState` (in `renderPhilLocked`, 11345) runs AFTER the `finally` restore, so any push reads restored state. `requestModelRead` (7975, not awaited) resolves on a later task and can't land between snapshot and restore. The app registers no `storage` event listener, so other tabs don't act on the probe's intermediate writes. A guest claim (`applyProfileToState`) or a sync push can only ever see pre-probe or restored values.
- **(c) Restore is correct except when it throws.** VERIFIED for the normal path. Keys that were absent are deleted. Values round-trip through JSON.parse/stringify of strings that `store.put` wrote with JSON.stringify, so they come back byte-identical, which matches PRISM's early-stop.mjs 10/10. A throw in `commitPhilosophy` or the pipeline is handled by `finally`. **The gap is P3-1** below.
- **(d) An early reveal skips no gate.** VERIFIED. "See it now" -> `finishPhilosophy()` (11366) -> `goToShadow()` -> shadow round -> `computeAndReveal()` (11563). That is the exact path a 20-pick run takes: the real pipeline, the incomplete-scoreCard guard and `_aeRevealedThisSession` for intake_complete. `scorePhilosophy` scores answered items over opportunity, so a partial set is a supported input. The server has no philosophy logic at all (`git grep -i phil d028c8c -- server/` only finds the course catalog CSV), so nothing server-side assumes 20 answers.
- **(e) Resume and shared devices are fine.** VERIFIED. `earlyOffered`/`earlyDeclined` live on `state.phil`, which is in sessionStorage (`saveState`, 10532), and a new run resets it (`state.phil = null`, 10987/11218). If the tab reloads on the locked screen, the resume re-renders the current item and the offer for that checkpoint isn't shown again (`earlyOffered === index`). That costs the user nothing and corrupts nothing. Nothing crosses to a second account.

### Findings
- **P3-1 restore loop is not failure-isolated** (`_probeMargin`, ~11338, the `saved.forEach` in `finally`). If one `store.put` throws (QuotaExceededError near the ~5 MB localStorage cap), every key after it in KEYS order stays at its probe value: session COMPLETED, snapshot `active:true` built from a partial run, scoreCard. `_earlyStopReady` swallows the error and the test carries on. INFERRED impact: it needs a near-full localStorage, and the real reveal later overwrites all those keys. A user who abandons right after it happens resumes with a COMPLETED session from a partial read. **Fix:** restore each key in its own try/catch, and if a put fails, `store.del` that key; for these keys, absent is safer than a probe value.
- **P3-2 analytics labels the early stop as a skip** (renderPhilLocked "See it now": `AE.submitStep({ skipped: true, early: n })`). INFERRED, not traced into the AE readout. A funnel that counts `skipped` as drop-off would read every early finisher as a skip. **Fix:** confirm the readout splits on `early`, or give it its own step label.
- Product note, not a defect: per the commit's own held-out benchmark, 0.6% of users (1.2% on the training bank) get a different result than the full 20 would have given. That's accepted by design.

### 2. 4ec7daf fix-verify (already live on web)
- **F-1 CLOSED.** VERIFIED. The deep-link payload goes atob -> `Uint8Array.from(bin, c => c.charCodeAt(0))` -> `TextDecoder().decode` -> JSON.parse.
- **F-2 CLOSED.** VERIFIED. `if (!expectedEmail || <user.email> !== expectedEmail) return false`. The only caller (21666) passes `marker.email`, so a missing address means no session.
- **F-3 CLOSED in code.** VERIFIED. AndroidManifest `android:host` app.altego.com -> www.alt-ego.org. Still open, and Kenneth's: serve `/.well-known/assetlinks.json` with the release-key SHA-256. Until then the link falls back to the web "Sign in as <email>?" page, which is safe.
- No regression seen in the +5/-2 app diff.

### Caveat (stated, not buried)
d028c8c changes intake flow and local scoring state. It touches no auth, token, payment, secret or server code, and the sync/claim surfaces it could have leaked into are unchanged and were gated earlier today (15f17b1/4ae3915/fb8c0d7). If Kenneth wants an independent ultron read anyway, the scope is just (a) and (b) above. Nothing deploys without Kenneth's go.
