# Keel phone matrix (`e2e/phone-matrix.mjs`)

The phone QA lane. It drives the **production build** (`next start`) of Keel on three phone viewports and one desktop,
in dark and light, and records every defect it can measure. It never edits product code and never signs in to a real
account: it uses the FIXTURE dev login (`rae@example.com`, an invented person) only.

## Run it

Heavy steps follow the box rules: the shared lock (`mkdir "$LOCALAPPDATA/jarvis/heavy.lock"`), then
`py -3 -I os/forge/bench/preflight.py --json` from the JARVIS root (GO or DEGRADED only), and the render-queue PAUSE file
only if it does not already exist. Release everything when the step ends.

```sh
# from os/forge/ventures/keel/v1
npx --no-install next build

# start the production server with the local-only switches (process env wins over .env.local)
export KEEL_FINGERPRINT_SECRET="$(node -e 'process.stdout.write(require("crypto").randomBytes(32).toString("hex"))')"
KEEL_DEV_LOGIN=true KEEL_APP_URL=http://localhost:3070 KEEL_MODEL_PROVIDER=stub KEEL_SEND_ENABLED=true \
KEEL_PGLITE_DIR=.keel-data-e2e npx --no-install next start -H 127.0.0.1 -p 3070

# in a second shell
node e2e/phone-matrix.mjs                       # everything
node e2e/phone-matrix.mjs --only=iphone-390-dark,g3,perf
node e2e/phone-matrix.mjs --base=http://localhost:3070
```

- Open the app at `http://localhost:3070`, never `127.0.0.1`: `KEEL_APP_URL` is localhost, so the same-origin guard
  answers 127.0.0.1 with 403, by design.
- `KEEL_SEND_ENABLED=true` only reaches the phase-1 **fake** executor (fixture decisions only; the DB refuses any other
  executor). Nothing is sent anywhere.
- `KEEL_PGLITE_DIR=.keel-data-e2e` keeps the run's database out of the dev database. It is gitignored
  (`.keel-data-*/`, `.keel-data*.lock`). Delete it after the run, with the server stopped.
- `KEEL_MODEL_PROVIDER=stub`: drafts come from the stub model; no model call leaves the box.
- `KEEL_FINGERPRINT_SECRET`: production mode (`next start`) has no fallback for it, and a `.env.local` made before
  `scripts/init-env.mjs` added it lacks it, so every worker pass 500s. Give the server an ephemeral value (above); never
  print it or write it anywhere.
- Stop the server when the run ends.

Env overrides: `KEEL_PLAYWRIGHT_CORE` (path to a playwright-core package; default the JARVIS `mcp-servers` install),
`KEEL_CHROMIUM` (a chrome.exe; default the newest `%LOCALAPPDATA%/ms-playwright/chromium-*`, else system Chrome),
`KEEL_E2E_URL`, `KEEL_E2E_OUT`.

Output: `%LOCALAPPDATA%/jarvis/keel-e2e/<run-id>/report.json` plus one folder of screenshots per project, OUTSIDE the
repo so the auto-commit hook never picks them up. **Exit 0 only when there are zero defects**, 1 when there are defects,
2 when the harness could not run (target down, or the target is `next dev`).

## Projects

| id | viewport | dpr | input | UA |
|---|---|---|---|---|
| `iphone-390-{dark,light}` | 390x844 | 3 | touch, isMobile | iOS 18 Safari |
| `android-360-{dark,light}` | 360x800 | 3 | touch, isMobile | Android 14 Chrome |
| `phone-414-{dark,light}` | 414x896 | 2 | touch, isMobile | iOS 18 Safari |
| `desktop-1280-{dark,light}` | 1280x900 | 1 | mouse + keyboard | Chromium default ("the computer") |
| `g3` | iphone-390 light + desktop dark | | two contexts, one account | |
| `reduced-motion` | iphone-390 dark, `reducedMotion: reduce` | | | |
| `perf` | iphone-390 dark, CDP 4x CPU + slow 4G | | | |
| `install` | each device above, persistent (non-incognito) profile | | | |

Installability runs in its own persistent profile per device (under the run folder, deleted after): every ephemeral
Playwright context is incognito, and Chromium always answers `in-incognito` there.

Phones see the queue the way a phone user does. Since KP-04 the queue list sits below the card under 900 px, so a
phone opens any decision from the list (the run measures whether the list is shown on that context and only then treats
every decision as reachable); without the list a decision opens from its tab. The run records it as a P1 when a pending
decision can't be opened at the current width.

Slow 4G is the Lighthouse devtools preset: 562.5 ms RTT, 1.47 Mbps down, 675 kbps up. The perf pass seeds a queue in a
throwaway context and measures a cold first visit (cookie only: no service worker, no HTTP cache), a second visit and a
warm visit. It reports LCP, time-to-queue (first `.card` / `.ledger` in the DOM) and load time; LCP over 2.5 s is a P2.

## Scenarios (every phone project, and desktop)

1. Sign-in screen and privacy, signed out.
2. Sign in (fixture), first read (`Run a worker pass now`); installability via CDP `Page.getInstallabilityErrors`.
2a. Queue list + Previous / Next (KP-04): the `All N decisions` heading matches the pending count and is visible on a
    phone; one row per pending decision; on a phone the list sits below the card; the LAST decision opens from the list;
    Next is disabled at the end and Previous at the start; Previous / Next open the neighbours.
2b. Hand-off path + "Use Keel on your phone": the harness imports the product's own `handoffPath` from
    `lib/client/device.ts` (Node strips the types) and feeds it the signals the emulated browser reports
    (`pointer: coarse`, `hover: hover`, `userAgentData.platform`, UA). iPhone / 414 must get `mail-app`, Android
    `gmail-app`, desktop `gmail-web`. The desktop must show the card with the app's own origin, iPhone and Android
    steps, a working Copy the address (clipboard permission granted, read back) and Hide that survives a reload;
    phones must not show it.
3. Push: CDP `ServiceWorker.deliverPushMessage` with the server's follow-up payload shape. The notification must carry
   the text as sent, a count, no fixture name or subject, and the deep link `/?focus=nudge`; a hostile `url` must be
   stored as `/`. The deep link must open the Nudge card.
4. Approve round: one reply, one calendar move, one nudge. Phones tap the buttons; desktop uses `Shift+A` (after
   checking that an early `Shift+A` and a bare `A` only explain). After Approve no card may open by itself.
5. Fill-in lock: Approve stays locked with the reason in the status line until the blank is edited out; then it approves.
6. Injection card: the first Approve only arms "Confirm approve" (and on desktop `Shift+A` cannot confirm).
7. Hold round and Kill round on a fresh queue (desktop: `H` and `K`); the kill round clears the queue to the empty ledger.
   On phones the first Hold is a double tap: two `click()`s in one task, before React re-renders, so only the ref
   guard can stop the second; exactly one decide request for that card (P0 otherwise).
8. Settings: a kind switch, quiet hours, and `POST /api/push/test` (no subscription exists locally).
8a. Settings > Devices: one synthetic subscription is registered through the app's own `POST /api/push/subscribe`
    (an FCM-shaped endpoint no push service knows, random keys; it lives only in the local PGlite). The list API and the
    page HTML must never carry the endpoint or keys (P0), the tag is 16 characters, the label matches the UA
    (`Safari on iPhone`, `Chrome on Android`, `... on Windows`), `Remove` deletes it and the empty line returns, and a
    second DELETE of the same id is a deliberate 404 probe. The device is removed in the same scenario (and again in a
    `finally`), before any worker pass or test push could try to reach it: `.env.local` has VAPID keys, so a leftover
    endpoint would make the server call FCM.
9. Connections. 10. Profile view, edit, delete. 11. Weekly receipt, privacy signed in.
12. Offline: the console's Offline banner with every action disabled, then `context.setOffline(true)` + navigation shows
    the service worker's offline shell with no account data, answered 200 with `cache-control: no-store` and
    `x-keel-offline: 1` (KP-09).
13. Delete everything from the UI, the old session must 401, sign in again to an empty queue, sign out.

G3 (`g3`): the phone and the computer on the same fixture account. A kill on the computer must show on the phone within
35 s with no reload, and immediately when the phone returns to the tab; a hold on the phone must show on the computer
immediately on window focus; Approve racing on both must succeed exactly once, checked through `/api/queue` and the two
decide responses, never by reading the database.

G3 also checks (round 1 additions):
- `GET /api/queue/version`: 200 with exactly `{ version }`, `no-store`, 401 signed out, and a new version after a kill.
- Continuity: the phone has the killed card OPEN when the computer kills it. The phone must not reload (a marker on
  `window` survives), must reach the change through at least one version poll with at most one full `/api/queue` load,
  must park (no other card opens) and must show exactly "Decided on another device or window: Killed. Nothing was sent
  from here."
- Race loser: 409 `already_decided`, no `handoff` in the body, no window opened, no hand-off buttons, and an "Already
  decided on another device or window: ..." line.
- Lost answer: the phone's Approve reaches the server (`route.fetch`), then the answer is dropped
  (`route.abort("connectionreset")`). The phone must say "Couldn't reach Keel. Nothing was sent from here.", its reload
  must drop the card, `/api/queue` must hold exactly one recent row, and a retry of the same decide must be 409
  `already_decided` with no hand-off. The dropped request and Chromium's log line for it are registered probes.
  After the reload no other card may be open (P1 `lost-answer-auto-advance`) and the tapped card's title with the
  retry line must still be on screen.
- Lost Kill (r2, KQ-R1-01): same drop, on a Kill pressed with the draft editor open and at least 2 pending decisions
  (else not testable: "no other card" cannot be told from "nothing left"). A Kill the server answers steps to the next
  card; a lost one must park on the tapped card, close the editor, keep its title and the retry line, and leave
  exactly one recent row.

"A fresh queue" = `POST /api/account/delete` from the page (the app's own route), sign in again, one worker pass.

## Checks on every audited page and state

| check | defect when | severity |
|---|---|---|
| console | any `console.error` (P2) or `console.warning` (P3) | P2/P3 |
| page errors | any uncaught exception | P1 |
| failed requests | any `requestfailed`, or a response >= 400 that is not a registered deliberate probe | P1 for `/api/`, else P2 |
| external requests | any request off `localhost:3070` (only off-origin requests are intercepted; aborted, then recorded) | P1 |
| aborted after response | a request whose 2xx response arrived, then `net::ERR_ABORTED` because the page navigated before reading the body | P3 |
| horizontal overflow | `documentElement.scrollWidth > clientWidth + 1` | P1 phone, P2 desktop |
| off-screen content | a text leaf or control outside `0..innerWidth` that is not inside a scroller (the page clips `overflow-x`, so page-level overflow alone can't see it) | P1 phone, P2 desktop |
| clipped text | a visible element with text, `scrollWidth > clientWidth + 1`, under `overflow` hidden/clip or `text-overflow: ellipsis`; `.sr-only` excluded | P2 |
| tap targets | a visible `a, button, input, select, textarea, summary, [role=button], [tabindex]` under 48x48 CSS px; inline links inside a sentence of prose are exempt (WCAG 2.5.8) | P2 |
| input font | a text-entry control under 16 px (iOS zooms on focus) | P2 phone |
| accessible name | an interactive or focusable node with an empty name in Chromium's accessibility tree | P2 |
| installability | any `Page.getInstallabilityErrors` entry | P1 |

Deliberate probes (not defects): the 401 from `/api/queue` after Delete everything, the 409 for the losing side of
the Approve race, the 409 for the retry after a lost answer (and the dropped answer itself), and the 404 for removing an
already-removed device. Each is registered just before it is made and consumed once. During the offline scenario, failed
requests and the offline shell are expected; console errors in that window are still recorded, as P3.

### Interpretations (not exemptions)

- An element with `tabindex="-1"` that is not otherwise interactive (a heading focused by script) is not a pointer target
  and is not measured.
- An input wrapped by, or tied to, a `<label>` is measured as the larger of its own box and the label's box, because
  tapping the label operates it.
- `<summary>` is measured too (stricter than the spec list).
- Input font: only text-entry controls (text-like inputs, time/date, textarea, select) are measured.
- Headless Chromium never hides a page, so "back to the tab" is simulated by redefining `document.visibilityState` and
  dispatching `visibilitychange`, and "focus" by dispatching a window `focus` event.

### Allowlist

None. An entry needs its reason written here and in `ALLOWLIST` in the script (which copies it into the report). Never
weaken a check to make a run pass.

## Severity

P0 a broken flow, data or security problem. P1 a flow that is wrong on a phone. P2 a visual or a11y defect. P3 polish.

## Not testable here (always reported as such, never as passed)

iOS 16.4+ home-screen install; a real push through APNs/FCM (and so the Settings "Send a test push" button, which needs a
subscription); the Gmail app hand-off; Google sign-in inside the installed app; safe areas on a notched phone; WebKit
layout (this box drives Chromium with an iOS UA); the Permissions panel and onboarding (Google accounts only); a
real-source hand-off URL and the per-path hand-off buttons (`Open in the Gmail app` intent:, `Open in your mail app`
mailto:, web compose, Copy draft): fixture decisions run on the fake executor and never hand off, so `HandoffActions`
never renders locally; the URL checker runs whenever a Gmail URL appears, and the device path that picks the buttons is
checked through the product's own `handoffPath` (2b); clicking a notification (CDP cannot; the stored deep link is
opened instead).

## Add a scenario

1. Write an `async` block inside `runProject` (or a new `runX(browser)` called from `main`) wrapped in
   `await scenario(H, "name", async () => { ... })`. A throw becomes a P0 `flow-broken` defect; a scenario passes only
   when it adds no defect.
2. Drive it through the UI with `H.press(locator)` (tap on touch projects, click on desktop), or through the app's own API
   with `page.evaluate(fetch(...))`. Never read or write the database.
3. Call `await H.audit(page, "state-name")` at every state worth measuring; it runs every G2 check and saves a screenshot.
4. Record findings with `defect(severity, H.label, H.route, kind, evidence, expected)`. A deliberate 4xx goes in
   `probesExpected` just before the request, with its reason. Anything this box cannot prove goes in `notTestable`.
