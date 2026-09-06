# Alt. Ego — beta readiness

**Measured 2026-09-05.** Everything below was verified by running the real server
against the real Neon project, not read off the code.

---

## The headline

**The backend works. It has never been used.**

The auth + data layer shipped 2026-08-17. Today it passed the repo's own deploy
gate **18/18**, including every hard security property it claims. And the
production database has **zero users**.

```
Neon project Alt-Ego (mute-wave-97764949), default branch, 2026-09-05:

  courses                6      <- the seed ran
  users                  0
  profiles               0
  auth_magic_links       0      <- /magic/request has NEVER once succeeded
  oauth_identities       0
  google_oauth_tokens    0
  credentials            0
  course_completions     0
  module_completions     0
  course_assignments     0

  compute_last_active_at 2026-08-18   <- idle 18 days
```

Not one person has ever signed up — not even Kenneth. This is the same shape as
the reels factory (209 produced, 0 posted) and the network CRM (145 contacts, 0
sends): **built, correct, never fired.**

---

## What is proven green

Run against a throwaway Neon branch, with the server booted exactly as
production would boot it (`AUTH_MODE=neon`, real `DATABASE_URL`).

| Check | Result |
|---|---|
| Server boots on Neon, `/api/health` | **200**, `dataLayer: postgres` |
| `POST /api/auth/magic/request` | **200**, link issued, row written |
| `POST /api/auth/magic/verify` | **200**, user created with a real UUID |
| `GET /api/profile` with that session | **200**, scoped to the right user |
| `npm run smoke:auth` (the repo's own gate) | **18/18 pass**, exit 0 |

The 18 include the properties that actually matter: a protected route 401s
without a token; `x-dev-user` is rejected in neon mode; known and unknown
addresses are indistinguishable (no enumeration oracle); a magic link cannot be
used twice; a tampered token is rejected; a validly-signed but unissued `jti` is
rejected; **five concurrent exchanges of one link yield exactly one session**;
and an epoch bump kills both the old token and a refreshed one.

That is a well-built auth system. Nothing about it is the blocker.

---

## Why it has never been used: one file

`server/.env` is dated **Aug 11**. The migration landed **Aug 17**.

It still carries `AUTH_MODE=supabase` and the three dead `SUPABASE_*` keys, and
is missing every variable the migration introduced: `DATABASE_URL`,
`AUTH_SESSION_SECRET`, `RESEND_API_KEY`, `AUTH_MAIL_FROM`, `APP_BASE_URL`,
`GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `PGSSLMODE`.

With no `DATABASE_URL`, `dbEnabled` is false — and **every auth route returns 503
immediately**:

```js
router.post('/magic/request', async (req, res) => {
  if (!dbEnabled) return res.status(503).json({ ok: false, error: 'auth_unavailable' });
```

Courses and credentials fall back to flat files, so the app *looks* like it
works. Auth does not fall back, and cannot. **The front door has been bolted
shut on the only machine that could open it.** The empty tables are not a
discipline problem; they are a config file that predates the code by six days.

---

## The one real bug found, and fixed

**A production deploy with no mail transport reported itself ready while 100% of
sign-ins failed silently.**

`/api/auth/magic/request` swallows send errors *on purpose* — surfacing them
would turn the endpoint into an "is this person a user?" oracle. So with no
`RESEND_API_KEY`, `sendMagicLink` throws, the catch logs it, and the caller still
receives `{ok:true}`. The visitor is told to check an inbox that will never
receive anything.

Nothing surfaced it. `/api/auth/config` computed `ready: secretOk && dbEnabled`
— mail was not part of readiness — and the client never fetches that endpoint at
all.

**Fixed 2026-09-05** in `server/routes/auth.js` and `server/server.js`:

- `ready` now means *a human can actually get in*:
  `secretOk && dbEnabled && (emailReady || googleEnabled)`.
- Booting in production with neither Resend nor a Google client pair now prints a
  three-line `✖ NO SIGN-IN METHOD IS USABLE` error naming the exact variables.

Verified both ways: dev (link logged) reports `ready:true`; production with
neither method reports `email:false, ready:false` and the boot error fires.
`smoke:auth` still passes 18/18 after the change.

**The client half shipped too.** The fix above only made the server honest; the
app never asked. `window.__altEgoAuth` now has a cached `config()` and both
sign-in methods gate on it. It fails OPEN on unknown (a missing or unreachable
`/api/auth/config` proceeds as before, so a failed probe cannot lock everyone
out) and CLOSED on known-bad (a server that says `ready:false` is believed).

Verified in a real browser (Playwright) against the real app served by the real
server, both directions:

| Server state | `config()` | Email sign-in | Google |
|---|---|---|---|
| prod, no mail, no Google | `ready:false, email:false` | *"Sign-in is temporarily unavailable. Nothing was sent."* — **zero server contact**, `auth_magic_links` unchanged | *"Google sign-in is not configured on this server."* |
| dev (link logged) | `ready:true, email:true` | proceeds, **row written to `auth_magic_links`** | n/a |

So the broken case now tells the truth and does not even reach the endpoint, and
the working case is untouched.

---

## What blocks the beta — all of it is secrets, none of it is code

In dependency order. Every item is Kenneth's hands.

1. **`RESEND_API_KEY` + `AUTH_MAIL_FROM`** — without these there is no way in.
   This is the single highest-value unblock: magic link is the only sign-in
   method currently configured (`google:false`).
2. **`DATABASE_URL`** into `server/.env` for local work, and into Render for
   prod. Until then local dev cannot exercise auth at all.
3. **`AUTH_SESSION_SECRET`** (32+ chars). Production refuses to boot without it.
4. **`APP_BASE_URL`** — the magic link is built from it; wrong value sends people
   to a dead callback.
5. **Delete `AUTH_MODE=supabase`** from `.env` and set `neon`. The `supabase`
   mode is deliberately retained in code as a half-migration escape hatch, so
   nothing stops a stale value from selecting a decommissioned backend.
6. *(optional)* `GOOGLE_CLIENT_ID` / `GOOGLE_CLIENT_SECRET` for the second method.

Then: `npm run smoke:auth --base <prod>` must exit 0 before the beta opens. It
is already written, already correct, and has never been run against anything.

---

## Also standing, not blocking

- **The Neon migration is uncommitted** — 14 files in the working tree with
  `server/routes/_supabase.js` deleted. Per the Auctus portal lesson, a deploy
  ships the working directory, so this is a real risk even though it currently
  works.
- **49 stale `Supabase` comments** across `server/routes/` and `server.js`
  describe storage that has moved. No live imports remain (`_supabase.js` is
  gone and nothing requires it), so this is documentation rot, not a crash — but
  it actively misleads anyone reading the data layer.

---

## How to re-run this

```bash
# with DATABASE_URL + AUTH_SESSION_SECRET set for the target
cd server && npm start                      # in one shell
npm run smoke:auth -- --base http://localhost:3000
```

Use a Neon **branch** for anything that writes, never the default branch.

---

## Update — 2026-09-05, evening

**The local front door is open.** `server/.env` was rewritten for the Neon layer:
`AUTH_MODE=neon`, a generated `AUTH_SESSION_SECRET`, `APP_BASE_URL`, and a
`DATABASE_URL` pointed at the Neon **branch** `smoke-signup-2026-09-05` — never
the default branch, so local sign-ups cannot touch production data. The three
dead `SUPABASE_*` keys are gone. Existing `ANTHROPIC_API_KEY` (empty),
`CREDENTIAL_SIGNING_SECRET` and `ADMIN_TOKEN` were preserved.

Booted and verified:

```
/api/health       {"ok":true,"dataLayer":"postgres"}
/api/auth/config  {"ok":true,"mode":"neon","google":false,"email":true,"ready":true}
npm run smoke:auth -- --base http://localhost:3050   ->  18/18, exit 0
```

Branch now holds 2 users / 1 profile / 6 magic links. The chain writes.

**Correction to this document's own blocker list.** It said "Every item is
Kenneth's hands." Four of the six were not: `DATABASE_URL` was retrievable from
the Neon control plane, `AUTH_SESSION_SECRET` was locally generatable,
`APP_BASE_URL` was a documented literal, and `AUTH_MODE` was a one-word edit.
Only `RESEND_API_KEY` + `AUTH_MAIL_FROM` genuinely require Kenneth — `_mail.js`
is Resend-only by design, with no SMTP path. Google remains blocked on Cloud.
Grouping blockers by *kind* ("these are secrets") is not the same as assigning
them to an *actor*.

**Port 3000 is not available** — Rev Engine's Next.js app owns it permanently.
Local Alt. Ego runs on **3050**; `PORT` and `APP_BASE_URL` must move together
or magic links point at a dead callback.

**The migration is now committed** — `da8a733`, 25 files, on branch
`deploy/altego-backend-render`. **Not pushed, and not on `main`.** Per the
Auctus portal lesson, a deploy ships the working directory and `render.yaml`
has `autoDeploy: true` on the connected branch — so an unmerged deploy branch
is still a live risk until Kenneth decides where it lands.

**One thing this created and then caught.** The `.env` backup written beside the
original (`server/.env.bak-pre-neon-2026-09-05`) matched no `.gitignore` pattern
and would have committed the old Supabase service-role key to a repo with a live
GitHub remote. A prefix-based secret scan missed it because a service-role key is
a JWT. Backup moved out of the repo; `.gitignore` now covers `.env.bak*`.

**Still the only thing between here and a real beta user: a Resend API key.**
On the free tier without a verified sending domain, Resend delivers only to
Kenneth's own account address — enough to make him user #1 tonight, not enough
to open the door to anyone else. Domain verification at `resend.com/domains` is
a second, separate milestone.

---

## P0 found 2026-09-05, late — the app's own CSP blocks its own dependencies

**First time Alt. Ego has been loaded in a browser served the way production
serves it** (`SERVE_STATIC=1`, same-origin, which is exactly `render.yaml`).
The sign-in screen renders correctly. Underneath, two of the app's scripts
never load.

`alt-ego-app.html` carries an inline CSP:

```
script-src 'self' 'unsafe-inline';
```

and then loads two libraries from a CDN:

```
https://cdn.jsdelivr.net/npm/luxon@3.4.4/...
https://cdn.jsdelivr.net/npm/astronomy-engine@2.1.19/...
```

`'self'` blocks both. Measured in the page, not inferred:
`typeof window.luxon === 'undefined'`, `typeof window.Astronomy === 'undefined'`.

**CORRECTED 2026-09-05, later the same night.** The first version of this
section claimed chart computation "returns null forever" and that there is no
fallback. **Both were wrong**, and the correction changes which library is the
problem.

Chart computation is a three-tier cascade, all three implemented
(`alt-ego-app.html` ~6416):

1. `GOLDEN_CHARTS` precomputed lookup
2. `computeChartFromAstronomyEngine` — high precision (~1" Sun/Moon,
   <=0.01 deg outer planets)
3. `computeChartFromEphemeris` — **a real Meeus low-precision ephemeris**,
   implemented inline (Sun ch.25, Moon ch.47, GMST ch.12)

So with astronomy-engine blocked, tier 3 runs and the chart computes. The
result is labelled honestly (`source: 'meeus'`). That is a graceful,
correctly-designed degradation — not a break.

### The actual defect is luxon, and it is worse than a precision loss

`luxon` does the IANA timezone conversion for the birth timestamp (~6066):

```js
let tzSource = 'fallback (local-as-UTC)';
let utcOffsetMinutes = 0;
if (typeof window !== 'undefined' && window.luxon && tz && tz !== 'UTC') {
  ...  // convert local birth time -> UTC using the real zone
}
```

With luxon blocked, the offset stays **0** and the birth time is treated as
local-as-UTC. For a New Jersey birth that is a **4-5 hour error in the input
timestamp**. That does not reduce precision — it computes a **different chart**:

- The Ascendant advances roughly 1 deg per 4 minutes, so a 5-hour error moves
  it by ~75 deg — several whole signs. The house system here is Whole Sign,
  which is Ascendant-derived, so every house placement shifts with it.
- The Moon moves ~2.5 deg in 5 hours.

The archetype assignment is derived from the chart. A wrong Ascendant can
therefore produce a **different primary archetype** — an identity product
returning the wrong identity, with no error and no warning.

It is labelled (`tzSource: 'fallback (local-as-UTC)'`), so the value is
recorded. Nothing surfaces it to the user, and no health check reads it.

### Severity, restated honestly

| Library blocked | Real effect |
|---|---|
| `astronomy-engine` | Precision drops to Meeus low-precision. Graceful, labelled, acceptable. |
| **`luxon`** | **Wrong birth timestamp -> wrong chart -> possibly wrong archetype.** Silent. |

The fix is the same for both, and it is now clearly worth doing.


**It ships this way.** The CSP is a `<meta>` tag inside the HTML, so it travels
with the file to Render and into the Capacitor bundle identically.

**Origin:** commit `36ecb92 feat(security): Supabase JWT auth + operator gate +
security hardening pass`. A hardening pass tightened `script-src` to `'self'`
and did not notice it had just blocked the app's own two dependencies.

### The fix is vendoring, not widening the CSP

Adding `https://cdn.jsdelivr.net` to `script-src` would work in a browser and is
the wrong call, because **this app also ships to iOS/Android via Capacitor**:

- A packaged app that fetches its chart engine from a CDN is broken offline.
- The shipped bundle is a static file on a device the attacker owns — a remote
  script source is a supply-chain surface inside the threat model Ultron already
  applies to this app.

Vendor both libraries into the repo, load them with `'self'`, and leave the CSP
as it is. Pin the exact versions already in use (luxon 3.4.4,
astronomy-engine 2.1.19).

### Also observed on the same load

- `connect-src` still allows `https://api.anthropic.com` and
  `https://api.openai.com` **from the browser** — a leftover from the
  frontend-stub era. `llm.js` states the key "lives ONLY in process.env"; this
  policy line contradicts that intent and should be dropped.
- `frame-ancestors 'none'` is ignored when delivered via `<meta>` (browser says
  so explicitly). It needs to be a response header to do anything.
- `ws://localhost:3050//ws` 404s — note the double slash. Dev-only noise, but
  it is a malformed URL.
- The "Continue with Google" button renders even though `/api/auth/config`
  reports `google:false`. It errors on click rather than being hidden — worth
  confirming that is intended, since the config gate was added precisely so the
  UI could tell the truth before the user acts.

---

## Where this stands — end of 2026-09-05

**Backed up.** `deploy/altego-backend-render` is now on origin (18 commits that
existed only on the local box until tonight — Capacitor shell, touch-target
pass, Brotherhood attestation, world accents, the Neon migration, the CSP fix).
Pushing that branch triggers no deploy.

**`main` deliberately not pushed.** The branch is 18 ahead / 0 behind, so it is
a clean fast-forward whenever you want it. Holding because `render.yaml` has
`autoDeploy: true` and prod's env vars predate the Neon migration — a deploy now
would likely boot into `NO SIGN-IN METHOD IS USABLE` and serve a live site whose
front door honestly reports itself shut. There is no cost to waiting now that
the work is on origin.

### The sequence, in order

1. **Resend** — create a free API key at `resend.com/api-keys`. Without a
   verified domain it delivers only to your own address, which is enough to make
   you user #1 and not enough for anyone else.
2. **Render dashboard** — set every `sync: false` var in `render.yaml`:
   `DATABASE_URL` (Neon **default** branch, pooled — not the smoke branch that
   local uses), `AUTH_SESSION_SECRET`, `APP_BASE_URL`, `RESEND_API_KEY`,
   `CREDENTIAL_SIGNING_SECRET`, `ADMIN_TOKEN`, `ANTHROPIC_API_KEY`, and
   `CORS_ORIGIN` — the last must be an explicit allowlist; `*` or empty is a
   hard boot error in production.
3. **Push `main`.** Fast-forward, one move.
4. **`npm run smoke:auth -- --base <prod>`** must exit 0. It is written, correct,
   and has still never been run against a deployed instance.
5. Then sign up as yourself against prod, for real.

### Proven tonight, locally

Real user through the full chain on the Neon branch, no Resend key needed —
dev logs the link instead of sending it:

```
user    a252345f-ec84-427c-bca0-afc5f9e2fb0f  kenneth.lionel73@gmail.com
profile auto-created, onboardingComplete:false
session identifies the right user; link reuse -> invalid_link
```

Production still has zero users. That is the only number that counts.

### Still open

- **Vendoring fixed the symptom; the gap that hid it is still open.** Every
  backend gate was green while the app's timezone math was silently wrong,
  because no gate loads the page. One test that renders the app and fails on any
  console CSP violation would have caught this weeks ago. That test does not
  exist yet.
- `connect-src` still permits browser-side calls to `api.anthropic.com` /
  `api.openai.com` — stale, contradicts `llm.js`'s own stated design.
- `frame-ancestors` needs to move from `<meta>` to a response header.
- The "Continue with Google" button renders despite `google:false`.

---

## The gate gap is closed — `smoke:browser` (2026-09-06)

`server/scripts/smoke-browser.mjs`, wired as `npm run smoke:browser`. Sibling to
`smoke:auth`, same conventions, non-zero exit so it gates a deploy.

Supersedes the "Still open" item above: the test that would have caught the CSP
bug now exists.

**Verified in both directions**, which is the only thing that makes a test
worth anything:

| against | result |
|---|---|
| the fixed app | **14/14, exit 0** |
| the CDN `<script>` tags deliberately restored | **11 failures, exit 1** |

The failing run trips on all three layers at once — CSP block, missing globals,
external scripts present, and the timezone assertions — which is what a
regression should look like.

**The third layer is the one that matters.** It does not assert "luxon is
loaded"; it asserts the conversion gives the right answer — `America/New_York`
must be `-240m`, and `14:30` local must resolve to `18:30Z`, not `14:30Z`.
Written in terms of the defect, so it fails for any cause: blocked, un-vendored,
renamed, or upgraded badly.

**It caught something real on its first run.** The initial CSP matcher flagged
`'frame-ancestors' is ignored when delivered via a <meta> element` as a
violation. It is not one — nothing was blocked, a directive is simply inert. The
fix was to make the check precise rather than loosen it: real blocks
(`Refused to load…`) fail the gate; advisories print as `note` lines. Both
matter, and failing on an advisory would have trained everyone to ignore the
gate — which is how the original bug survived in the first place.

### Remaining, still open

- `connect-src` permits browser-side calls to `api.anthropic.com` /
  `api.openai.com` — stale, contradicts `llm.js`'s own design statement.
- `frame-ancestors` needs to move from `<meta>` to a response header (the gate
  now prints this every run, so it will not be forgotten).
- The "Continue with Google" button renders despite `google:false`.
