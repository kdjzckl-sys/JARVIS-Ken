# Keel on a phone: the traps, and what Keel does about each (round 1, 2026-11-07)

stark, phone-first pass round 1. Each trap gives: the claim, its source and the date read, what Keel did before,
what changed, and what only a real device can prove. **Nothing in the "device only" lines has been run.** They
are on-device checks for Kenneth, never passes. The box is Windows, with no iPhone, no Xcode and no Android
device. Playwright drives Chromium with an iOS user agent, which is not WebKit.

Sources were read on 2026-11-07 with WebFetch and WebSearch. Where only community reports exist, the entry
says so.

---

## 1. Google sign-in from the installed app

**Claims**
- iOS 16.4+ home-screen web apps are their own context. WebKit, "Web Push for Web Apps on iOS and iPadOS"
  (webkit.org/blog/13878, read 2026-11-07): a Home Screen web app shows in the App Switcher "separate from
  Safari or any other browser". The post says nothing about cookies.
- Community reports say the home-screen app's cookie and storage jar is not Safari's, and that an OAuth
  redirect can come back in the wrong context, failing the state check. Sources: Auth0 community "Universal
  login broken on homescreen app in iOS 12.2", an Apple Discussions thread from iOS 7, and Stack Overflow
  "oidc and pwa add to home screen". These are not Apple documentation, and they cover different iOS
  versions.
- Google OAuth 2.0 policies (developers.google.com/identity/protocols/oauth2/policies, read 2026-11-07):
  "A developer must not direct a Google OAuth 2.0 authorization request to an embedded user-agent under the
  developer's control." The examples are libraries that can insert scripts, alter routing or read session
  cookies. Home-screen apps and PWAs are not mentioned. Keel controls no user agent: the installed app is
  Safari's or Chrome's own engine, with no script injection and no cookie access, so it is not an embedded
  user-agent in the policy's terms.
- Android: an installed PWA (WebAPK) runs inside Chrome. The Stack Overflow report above states that
  Android Chrome shares storage with the home-screen app. **Confirmation status:** a secondary source agrees,
  but no Chrome primary doc was found in this pass, so it is listed as device only.

**Before:** "Sign in with Google" was already a same-window link to `/api/auth/google/start`. That route
answers 302 to Google, with no popup and no `window.open`. The state and PKCE cookie
(`/api/auth/google`, HttpOnly, SameSite=Lax, 10 min) lands in whichever jar starts the flow. The callback
answers 303 to `/` and sets the session cookie.

**Changed:**
- A comment pins the rule in `components/SignIn.tsx`: same window, full page, never a popup.
- No flow change. If iOS completes the callback in a different jar, the cookie-bound state fails closed as
  `state_missing` ("That sign-in link expired. Start again."). That is the safe failure: no session is
  created in the wrong place, and there is no login-CSRF gap.

**Rejected tonight:** a server-held "hand-back" code that lets the standalone app claim a session completed
in another jar. It is session-establishment code, it would need an ultron design review, and there is no
device evidence yet that iOS 17/18 still splits the jars on this redirect.

**Device only:**
1. iPhone, iOS 16.4+, installed from Safari: sign out, then sign in from the home-screen icon. Record whether
   Google opens in place or in a sheet, and whether the app ends signed in or shows `state_missing`.
2. Android: install from Chrome, then sign in from the icon. Expected: signed in, with the session shared
   with Chrome.

## 2. Approve on a phone (the Gmail hand-off)

**Claims**
- The `mail.google.com/mail/?view=cm&fs=1&to=&su=&body=` compose URL is not documented by Google. On a phone
  it may open the Gmail app through universal links or App Links, or the mobile web UI. Either one may drop
  the compose fields. **Device only.**
- Chrome Android intents (developer.chrome.com/docs/android/intents, read 2026-11-07): the form is
  `intent:…#Intent;scheme=…;package=…;S.browser_fallback_url=[encoded_full_url];end`. When nothing can handle
  the intent, Chrome may send the user to the fallback. "Chrome won't launch an external app when the intent
  is initiated without a user gesture."
- The iOS Gmail scheme `googlegmail:///co?to=&subject=&body=` is undocumented. Community sources (MacStories,
  B4X, Stack Overflow) report that line breaks in `body` do not survive and that the app does not reliably
  open the compose screen. **Not used:** a draft that loses its paragraphs is not the draft the user
  approved.
- `mailto:` (RFC 6068) is documented by Apple ("Mail Links") and opens the default mail app's compose
  screen. Since iOS 14 that can be Gmail, if the user made it the default.

**Before:** every device got the web compose URL. The console tried `window.open` straight after the decide
round trip. On a phone the user gesture is gone by then, and an app link needs a tap.

**Changed** (`lib/send/handoff.ts`, `lib/client/device.ts`, `components/Console.tsx`, `lib/copy.ts`):
- The server builds two more links from the same recipient-checked address list:
  - `mailtoUrl`: each address percent-encoded in the path; `subject` and `body` encoded; line breaks as
    `%0D%0A`.
  - `androidIntentUrl`: the mailto data, `package=com.google.android.gm`, and the web compose URL as the
    single encoded `S.browser_fallback_url`.
  - In copy mode, every link carries To and Subject only.
  - The recipient lock is unchanged. A recipient outside the thread headers gets no link on any path
    (tested).
- Feature detection picks the path (`handoffPath`):
  - Not touch-first, or a hovering pointer: `gmail-web`, today's behaviour.
  - Touch-first with no hover: the platform picks the app, from `navigator.userAgentData.platform` where it
    exists (UA string only as the fallback). Android gets `gmail-app`; everything else gets `mail-app`.
  - A wrong guess still works: the phone's hand-off panel always lists every link it has, plus Copy draft.
- The phone never auto-opens a link. The links wait in the panel for a tap, as a user gesture.
- The consequence line is true per path:
  - Computer: "Opens Gmail. You press send."
  - Android: "Opens the Gmail app. You press send."
  - Other phones: "Opens your mail app. You press send."
  - "If you approve" uses the same three tails.
- Threading: no path sets In-Reply-To. The web compose URL never did. Every path carries the same
  "Re: …" subject, so threading is as good as the desktop path, and no better.

**Device only:**
1. iPhone in Safari and in the installed app: whether `mailto:` opens Mail or Gmail, with To, Subject and
   paragraph breaks intact.
2. Android Chrome and the installed app: whether the intent opens Gmail's compose filled in, and whether
   the fallback opens the web compose when Gmail is not installed.
3. Whether "Open Gmail in the browser" on a phone keeps the compose fields.

## 3. iOS web push: installed app only, iOS 16.4+, from a gesture

**Claim:** WebKit blog 13878 (read 2026-11-07):
- "Now with iOS and iPadOS 16.4, we are adding support for Web Push to Home Screen web apps."
- Permission has to be requested "in response to direct user interaction".
- A site counts as a Home Screen web app when its manifest `display` is `standalone` or `fullscreen`.

**Before, and confirmed:**
- `lib/client/device.ts pushSupport()` returns `ios-too-old` below 16.4 and `ios-needs-install` in a Safari
  tab without `PushManager`. Otherwise it returns `supported` when `serviceWorker`, `PushManager` and
  `Notification` all exist.
- `turnOn()` calls `Notification.requestPermission()` first, inside the tap handler.
- The manifest is `display: standalone`.
- `/settings` shows the install steps on iOS.

**Changed:** nothing in detection. Settings gained the Devices list (see "Connect to computer").

**Device only:** a real push through APNs to an installed iPhone, and the iOS permission prompt itself.

## 4. Keyboard, viewport, insets, feedback

**Claims** (MDN VisualViewport, read 2026-11-07):
- "User-interface features like the on-screen keyboard (OSK) can shrink the visual viewport without
  affecting the layout viewport."
- `resize` and `scroll` fire on the visual viewport; `offsetTop` and `height` locate it.

**Before:** the action bar was `position: sticky; bottom: 0`. On iOS it stays under the keyboard while the
draft is edited. The sheet used `100vh` with a `100dvh` override, and `60vh` on the source text. iOS
showed its default grey tap flash. There was no `overscroll-behavior`.

**Changed:**
- `components/PhoneShell.tsx` sets `--k-kb` to `innerHeight - (visualViewport.height + offsetTop)` on
  visual-viewport resize and scroll, and to 0 while pinch-zoomed. `.actionbar { bottom: var(--k-kb, 0px) }`.
- The viewport sets `interactive-widget=resizes-content`, so Android resizes the layout and the inset reads
  0 there.
- `100dvh` only; `60svh` on the source text.
- Inputs were already 16 px and the draft editor 18 px. The QA baseline measured 0 inputs under 16 px.
- Safe areas: the install card adds `max(16px, env(safe-area-inset-left/right))`. The top bar, status band,
  action bar and splash already had their insets, each commented for a 0px reading.
- `-webkit-tap-highlight-color: transparent`, plus a pressed background under `(hover: none)` on every
  control, and `.btn` keeps its 0.98 press. A passive `touchstart` listener turns on `:active` in iOS.
- `overscroll-behavior` is contained on the tab strip and the source text, and set to `none` on the page in
  the installed app.
- No hover-only affordance: every hover rule sits under `@media (hover: hover)`.

**Device only:**
- The bar above the iOS keyboard while editing a draft.
- Safe areas on a notched iPhone, portrait and landscape.
- The Android keyboard with `resizes-content`.

## 5. Flaky network

**Before:**
- An Offline banner, with every action disabled.
- A reload on `online`.
- Approve disabled while `busy`. That is React state, so two taps inside one frame could both send.

**Changed:**
- A `deciding` ref makes a second tap during a decide a no-op.
- A decide whose answer is lost reloads the queue and says "Couldn't reach Keel. Nothing was sent from
  here. Check the queue, then try again." If the first request did land, a retry gets `already_decided`
  (part 5c) and no second hand-off.
- The version poll skips while offline, so no failed request lands in the console.
- `online` clears the banner and reloads.
- The offline shell is now 200, no-store, `X-Keel-Offline: 1` (QA KP-09), not 503.

**Device only:** a real cellular dropout mid-Approve.

## 6. Standalone mode: leaving the app, the status band, back

**Before, and confirmed:**
- Every sub-screen (`SubPage`, privacy, profile) has the lockup link and a "Queue" button back. iOS
  standalone has no back button, and nothing strands the user.
- The status band (`.statusbar-scrim`, standalone only) keeps the night color under the iOS status text.
- Links that leave Keel (the Gmail original, the web compose, the Calendar event) are `target=_blank` with
  `noopener noreferrer`. iOS opens them in an in-app browser sheet, and Android in a Custom Tab, with Keel
  still under them.
- Sign-in and Reconnect are same-window navigations (trap 1).
- The new app links (`mailto:`, `intent:`) open in the same window, so the OS hands them to the app.

**Changed:**
- On a phone the queue list follows the card, and the card has Previous and Next (QA KP-04). Moving between
  decisions never leaves the page.
- The Android back gesture from the console leaves the app. That is the root screen, and nothing above it
  is an overlay.

**Device only:**
- The iOS in-app sheet for Gmail and Calendar links, from the installed app.
- Android back from the console.

---

## Connect to computer (G3)

- **Sessions.** `createSession` inserts a new row on every sign-in and revokes nothing else. Sign-out
  revokes only its own session. A phone and a computer stay signed in at once (tested in
  `tests/phone-sync.test.ts`, with two sessions racing).
- **The poll.** `GET /api/queue/version` returns `{ version }` and is private, no-store. The version is a
  hash of three small RLS reads (`lib/queue/sync.ts`):
  - every open, held or 24-hour-recent decision's id, status, draft version and hold-due flag;
  - the run count plus the newest run's state;
  - the connection's status and scopes.
  It makes no model call and no Google call. The console checks it every 30 s while visible and online, on
  window `focus`, and reloads on `visibilitychange` and `online`. It loads `/api/queue` only when the
  version moved.
- **Decided elsewhere.** When the open card leaves the queue without a tap on this device, the console
  parks and shows "Decided on another device or window: Killed. Nothing was sent from here."
- **The race.** Decide refuses a decision that is no longer open. The route then reads its status and answers
  409 `already_decided`, for example "Already decided on another device or window: In Gmail. Keel opened
  nothing new, and nothing was sent.", with no hand-off links, so Gmail opens once. Only `decision_invalid`
  and `approval_invalid` can become this answer. `send_disabled` keeps its own answer.
- **Settings > Devices.** It lists every `push_subscriptions` row for the account: the label from the stored
  User-Agent (for example "Safari on iPhone"), when it was added, and when a push last reached it. The page
  gets a 16-character sha256 tag of the endpoint, never the endpoint itself. The device hashes its own
  endpoint with Web Crypto to mark "This device". Remove runs `DELETE /api/push/devices/[id]`: same-origin,
  session-checked, under RLS and with `user_id` in the WHERE. Another user's id removes nothing and answers
  404, the same as a missing id. "Push off" for this device is the existing switch. For another device,
  Remove is the off switch. Turning pushes back on happens from that device, because a push subscription
  belongs to the browser that made it. No migration was added.
- **The computer's card.** "Use Keel on your phone" shows only on hover devices, and never in the installed
  app. It gives the app's address, Copy the address, the iPhone steps and the Android steps. There is no QR
  code: no QR library is installed, and none was written by hand.
- **Keys.** The desktop keeps Shift+A, H and K. The phone keeps the thumb-zone bar (Kill, Hold, then Approve
  on the right).
