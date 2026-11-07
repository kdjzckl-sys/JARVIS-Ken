---
agent: ultron
mode: audit
surface: other
date: 2026-11-07
scope: Keel v1 (os/forge/ventures/keel/v1) re-gate of stark's 2026-11-07 morning pass (15:30-17:15), the six STARK-MORNING-PASS-BRIEF items that close this morning's P2-1 and P3-1..4. That covers publish-repo.mjs and .gitignore, the console poll's idle backoff, POST /api/auth/signout-all and Settings > Devices, Vercel Schedules replacing the Cloudflare Worker with a `{ ok }`-only cron route, DEPLOY-READY / prod-env / privacy.md, and the ISRG X1+X2 CA bundle. 36 files changed since c7ded03b. Checks re-run under the box rules.
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 1
vision_topics: 0
top_finding: SHIP. P2-1 is closed in code, tests, mutants (pr7-pr17 11/11 RED) and against real git 2.53. Step 3 (the first publish-repo --apply, then the push) is cleared. One new P3, publish-repo's last belts: a renamed, unfilled keel-prod.env passes every layer, and a pre-existing target's foreign history rides along on a push. Fix it before a second publish or any --target=, not before step 3.
---

# Keel v1: morning-pass re-gate (2026-11-07)

**VERDICT: SHIP.** No P0, P1 or P2. All five findings from this morning's gate (P2-1, P3-1..P3-4) close as specified, and
the new surfaces open nothing at P2 or above. **Step 3 is cleared:** both the first `--apply` and the second `--apply` that
pushes. One new P3 (P3-1 below) is belt-level hardening for later publishes. No deploy and no push follows from this file;
Kenneth decides.

## What I could not resolve

- **Vercel Schedules itself.** The box rules barred any call to Vercel, so the `schedules` field names, `requestMethod`,
  the `Authorization: Bearer <CRON_SECRET>` header on path targets, whether a Sensitive `CRON_SECRET` is still sent, and the
  Hobby limits all rest on stark's 2026-11-07 WebFetch of vercel.com/docs. Every failure mode is loud: a wrong `vercel.json`
  fails the deploy, and a missing header means a 401 on every run, which step 10's "one logged 200" requirement catches.
  Schedules is in public beta.
- **Whether a duplicate delivery counts against Hobby's 5,000 runs per period.** `*/15` uses about 2,976 in a 31-day month.
  Manual runs count too, which leaves a margin of about 2,000.
- **Neon's chain today.** I made no Neon call. X2 in the bundle now covers Let's Encrypt's ECDSA root, so a move from X1 to
  X2 is no longer an outage.
- **X2's provenance.** It is DER-identical to the ISRG Root X2 in Node 24.13.1's bundled (Mozilla-derived) root store, and
  its computed SHA-256 equals the pin. I did not fetch letsencrypt.org either.
- **Real devices:** Sign out everywhere on two real phones, the new Settings control's tap target in WebKit, and G12 live.
- **182 of the 215 mutants.** I ran the 33 I was dispatched for. The full run is scheduled separately (see Notes on pr1-pr6).

## Scope and method

The diff is `git diff c7ded03b HEAD` over keel/v1 (36 files; c7ded03b is the last commit before this morning's gate).
I read every changed source and config file except a one-line CSS rule and the two `.d.mts` type stubs. The tests for
publish-repo, signout-all, boundary and cron-worker I read in full or by diff; phone-sync, prod-env and personal I judged
through their mutants.

My probes live in the session scratchpad (`regate/`). I printed no secret. I read `.env.local` only inside the scan script,
for names and value comparison, and never printed JARVIS's own origin URL. I edited nothing under keel/v1.

Box: preflight before every heavy step, GO each time (free 2,463-3,050 MB, commit 81.8-83.2 %, C: about 3.4 GB). I took the
shared `heavy.lock` around each heavy step and released it after; chunks ran 122-191 s, all under the 8-minute tree-kill.
No install, no git writes (read-only `ls-files`, `check-ignore`, `-c ... remote get-url` and `config --get` only), no
wrangler, and no call to Neon, Vercel, Cloudflare, Google or GitHub. The pitch-seat CLERK in `keel/council/2026-11-07/` was
left alone. At the end, no lock was held and no `keel-mutants-*` copy was left.

## Threat model

1. **The deploy path.** A production secret lands in a git history, or the code reaches the wrong repo (`kdjzckl-sys/keel`),
   through one slip. No attacker is needed. This is what step 3 exercises.
2. **Someone holding a lost or borrowed phone.** They have a live 30-day session and an installed app. Kenneth's control
   now is Sign out everywhere plus Remove.
3. **Anyone who learns `/api/cron/worker` exists.** They try to trigger passes, or to learn something about the user base
   from the response.

## What I re-ran

| Check | Result |
|---|---|
| `tsc --noEmit --incremental false` (node_modules/typescript, `-p` keel/v1) | **exit 0** (16 s) |
| `mutation-check --baseline` for the subset's 7 test files, on the unmutated temp copy | **7/7 GREEN, 113/113 tests** (boundary 18, cron-worker 9, prod-env 6, phone-sync 31, publish-repo 22, signout-all 6, personal 21; 139 s) |
| Mutants `--only`, temp copies, 3 chunks: pr7-pr17, ca1-ca4, pe5, vs1, vs2, cw6, cw7, cr1, x1 / so1-so5, pv1 / pl1-pl4, ph20 | **33/33 RED** (22 in 122 s, 6 in 142 s, 5 in 191 s). Each mutant failed 1 to 4 targeted tests, never a whole-file crash, so each was caught for its own reason. so1 failed 3, including the cross-account test. No temp copy left. |
| `publish-repo.mjs` dry run on the real tree, default target | 186 tracked files, 1,538 KiB, scan clean, 8 agent briefs left out; `keel-deploy` does not exist and was not created; no origin, so no push |
| Refusal dry runs on throwaway targets | A non-empty folder that is not a repo is refused in the dry run and in `--apply` (exit 1), and left untouched. An empty folder passes. A target inside JARVIS is refused and never created. |
| Real git 2.53 probe of `originUrls` + `checkRemotes` (read-only `-c` overrides on JARVIS's own .git) | **6/6 as intended.** JARVIS-Ken refused. Fetch rewritten to keel-app with push following: ok. pushInsteadOf to `kdjzckl-sys/keel`: refused by name. Explicit pushurl to `kdjzckl-sys/keel`: refused. pushurl to a lookalike host: refused. Two pushurls, keel-app then keel: refused. |
| pr1-pr6 behaviours on this tree (direct calls, no mutation) | **12/12 PASS**: keel refused by name (https + ssh), another repo refused, keel-app accepted, PEM refused, cert passes, `.env`/`.env.local` refused, `.env.example` passes, only keel/v1 files with briefs out, target inside JARVIS refused |
| Tracked-set scan: exactly publish-repo's own `planFiles` over `git ls-files`, 11 rules (publish-repo's 7 plus other GitHub token forms, `vercel_`, 64-hex, `n:`+base64 token keys, secret-name assignments with a value), each proved on a planted probe first | **0 rule hits in 186 files.** Of the 7 `.env.local` values of 16+ characters, only the localhost `KEEL_APP_URL` and the default VAPID mailto appear (10 files, neither secret). The 5 secret values appear nowhere. 0 tracked symlinks. Email domains are fixtures only. |
| `git check-ignore --no-index -v`, 13 paths | `keel-prod.env`, `KEEL-PROD.ENV`, `.dev.vars`, `.dev.vars.production`, `.wrangler/x`, `deploy/cron-worker/.wrangler/state/x`, `.env.production`, `.env.local` and `.env` are all ignored by keel/v1/.gitignore; `.env.example` is kept by its negation. `keel-prod.env.txt` and `secrets.txt` are **not ignored** (P3-1). |
| `git ls-files -ci --exclude-from=keel/v1/.gitignore` | 0 tracked keel files match the target's ignore rules, so step 3's index check will not trip on today's tree |
| CA bundle (`scripts/ca-bundle.mjs`) | X1 and X2: each pin equals the computed SHA-256, and each is DER-identical to Node 24.13.1's bundled root (X1 1,391 B, valid to 2035-06-04; X2 543 B, valid to 2040-09-17). A wrong X2 pin is refused. `tls.createSecureContext({ ca: bundle })` accepts it. |
| Global git config (names only) | No `core.hooksPath`, no `init.templateDir`, no insteadOf rules, so a fresh `git init` in keel-deploy runs no hooks |

Not re-run by me: `next build` and the bundle scan (stark's two green builds; the only client change is Settings UI with
no env read); the other 20 vitest files (stark: 342/342); the phone matrix; live `next start` probes. Sign out everywhere
uses the unchanged `clearSessionCookie` that this morning's live probe already covered through `/api/auth/signout`.

## Verified in code

- **P2-1 (1): the remote** (`publish-repo.mjs` 63-84, 133-146, 231-235):
  - `parseRemote` matches only `https://github.com/`, `git@github.com:` and `ssh://git@github.com/`, anchored at
    `^...$` with no multiline flag. Lookalikes, `user:token@`, `github.com.evil` and embedded newlines all parse to null.
  - `originUrls` returns the fetch URL plus every `get-url --push --all` URL. `checkRemotes` refuses unless there is at
    least one URL and every one passes.
  - The check runs before anything is written and again right before `git push origin HEAD:main`, after the commit (and
    its hooks) ran. `push` names `origin` explicitly, so `pushDefault`/`pushRemote` cannot redirect it. There is no
    `--force` anywhere.
  - `kdjzckl-sys/keel` is refused by name, ahead of the generic refusal.
- **P2-1 (2): the target** (149-173, 216-220):
  - A folder that exists, is not a repo and is not empty stops in the dry run and in `--apply` (proven).
  - After `git add -A`, `ls-files -z` must equal the tracked list both ways, or nothing is committed.
  - A target with no origin commits and never pushes, even if a hook adds an origin later, because the push decision
    uses the first read.
- **P2-1 (3): the belts:**
  - `secretPath` adds `*.env`, `.dev.vars*` and any `.wrangler` segment, case-insensitive.
  - `CONTENT_RULES` adds `GOCSPX-`, a postgres URL with a password (`i` flag) and `npg_`.
  - keel/v1/.gitignore carries `.env.*`, then `!.env.example`, then `*.env`, `.dev.vars*` and `.wrangler/`, in that
    order. Proven above.
- **P3-1, the poll** (`lib/client/poll.ts`, `Console.tsx`):
  - The 30 s interval asks `shouldPoll` first, and goes quiet after 10 min with no pointerdown, keydown or touchstart.
  - Focus and a return to the tab always check, and count as use. The first input after an idle stretch checks at once.
  - The clock is created once per mount (a ref). Availability only, no security surface.
- **P3-2, Sign out everywhere** (`app/api/auth/signout-all/route.ts`, `lib/auth/session.ts:59-65`, `NotificationSettings.tsx`):
  - CSRF has three layers. `isSameOrigin` refuses any `Sec-Fetch-Site` other than same-origin (same-site subdomains
    included), and refuses a missing Origin unless `Sec-Fetch-Site` is same-origin. The body must be `application/json`
    and exactly `{ confirm: "everywhere" }` (strictObject); a cross-site form cannot produce that, and a cross-site fetch
    with that content type needs a preflight the route never grants. The cookie is SameSite=Lax.
  - The user id comes only from `sessionFromRequest`, never from the request. The service-role update is
    `where user_id = $1 and revoked_at is null`, behind `isUuid`. Another account's sessions stay live (test and so1).
  - `resolveSession` queries the table on every request and nothing caches it, so revocation takes effect at the next
    request on every device.
  - The cookie is cleared with the same name, `Path=/`, HttpOnly, and Secure in production with no Domain, which is a
    valid `__Host-` deletion. `Clear-Site-Data: "cache"` is sent too.
  - **Push rows left intact, accepted.** Every payload builder (`lib/push/notify.ts`, `sender.ts`) sends counts only:
    no name, subject, address or action token, and the URLs are app-relative. A signed-out device cannot re-register,
    because subscribe needs a session. The UI says "Remove it above, then sign out everywhere... counts, never content".
  - The Remove copy is now honest (so5).
- **Vercel Schedules + `/api/cron/worker`:**
  - Only `GET` is exported, matching `requestMethod` (vs1). `checkCronAuth` is unchanged: it fails closed under 32
    characters and compares with `safeEqual` after `Bearer ` (x1 RED).
  - A cross-site GET carries no Authorization header, so it gets a 401.
  - The 200 is `{ ok }` with `Cache-Control: no-store` (cr1, and a test that drafts first so there are counts to leak).
    The 503 bodies are fixed strings.
  - `vercel.json` has the schedule and no legacy `crons` (cw6), so there is no second trigger.
  - **A double fire is idempotent at four layers:**
    - `claimRunSlot`: a unique running slot per user, `on conflict do nothing`.
    - Inbox items are claimed `for update skip locked`, and decisions are unique per `(user, item, kind)`.
    - `notification_log` is claimed with `insert ... on conflict do nothing returning` before any push is sent.
    - `weekly_receipts` is `on conflict (user_id, week_key) do nothing`.
    A late run that lands beside the next one (the 15-minute jitter makes that normal, not rare) drafts and pushes each
    item once.
- **P3-3:**
  - DEPLOY-READY step 8 marks every variable Sensitive and deletes `keel-prod.env`; prod-env prints the same reminder (ca4).
  - privacy.md drops Cloudflare and says Vercel runs the timer (pv1).
  - The Worker is marked UNDEPLOYED FALLBACK in its README and source, with `workers_dev = false`,
    `preview_urls = false` and a 70 s abort (cw7). `deploy/` is in `.vercelignore`.
  - Appendix A brings the privacy line back if the Worker is ever deployed.
- **P3-4:** `KEEL_DB_CA_PEM` is X1 then X2. Each root is checked against its SHA-256 pin and its CN, the count must be
  exact, and prod-env refuses to write otherwise (ca1-ca3, pe5). `client.ts`'s `PEM_CERT_RE` accepts the bundle and
  `rejectUnauthorized: true` is unchanged. X2 is the same operator (ISRG) and host verification still applies, so the
  bundle does not meaningfully widen trust. The runbook says "TLS error on connect = check Neon's chain first", and never
  "turn off verification".

## Findings

### P0: none. P1: none. P2: none.

### P3

#### [P3-1] publish-repo's last belts are still denylists: a renamed secrets file and a pre-existing target's history get past them

- **Where:** `scripts/publish-repo.mjs` lines 33-52 (`secretPath`, `CONTENT_RULES`) and 189-238 (`publishTo`), plus
  `keel/v1/.gitignore`.
- **What:**
  1. **A renamed, unfilled `keel-prod.env` clears every layer** (proven). `keel-prod.env.txt` is not ignored (check-ignore
     exit 1) and is not a secret path. None of the 7 content rules matches what prod-env generates: the 64-hex cookie,
     fingerprint and cron secrets, the `1:`+base64 token keys, and the VAPID private key. Once Kenneth fills
     `DATABASE_URL` or the Google secret, the postgres, `npg_` or `GOCSPX-` rules catch it. Before that, nothing does.
     (`*.env.bak` happens to be caught by the JARVIS root .gitignore; `.txt` is not.)
  2. **The push sends HEAD's whole history, but publish-repo only index-checks its own newest commit.** Two cases get
     through: an existing repo target with no origin and someone else's history, or a commit made by hand in keel-deploy.
     The first also passes `inspectTarget`, has every non-keel file in its working tree deleted as "stale", and its old
     history goes to keel-app on the first push.
  3. The scan reads the keel files in `main()`, but the copy reads them again later. A file rewritten in between is
     committed unscanned. The window is milliseconds.
- **Why it's P3:** every leg needs a slip, and two of them need more than one. Step 3 as written (the default target,
  which does not exist today, then the same folder for the push) meets none of them. It matters for the second and later
  publishes and for any `--target=`.
- **Fix (XS):**
  ```js
  // secretPath: add (keeps the existing lines): any ".env" segment, not only a suffix
  if (/\.env(\.|$)/.test(base) && base !== ".env.example") return "env file";
  // CONTENT_RULES: add. The values prod-env itself generates. I ran these exact rules over the 186 published
  // files: 0 hits, so they block nothing today.
  ["64-hex secret (cookie, fingerprint, cron)", /(?<![0-9a-fA-F])[0-9a-f]{64}(?![0-9a-fA-F])/],
  ["token key (n:base64)", /(?<![A-Za-z0-9+/])\d+:[A-Za-z0-9+/]{43}=/],
  ["secret env assignment", /\b(?:CRON_SECRET|KEEL_COOKIE_SECRET|KEEL_FINGERPRINT_SECRET|KEEL_TOKEN_KEYS|VAPID_PRIVATE_KEY|ANTHROPIC_API_KEY|DATABASE_URL)[ \t]*=[ \t]*["']?[A-Za-z0-9+/_:=.@-]{16,}/],
  ```
  ```js
  // publishTo, right after inspectTarget: an existing repo may hold only publish-repo's own commits.
  if (t.isRepo) {
    let subjects = [];
    try { subjects = run(target, ["log", "--format=%s", "HEAD"]).split(/\r?\n/).filter(Boolean); } catch { /* no commits yet */ }
    const foreign = subjects.filter((s) => !s.startsWith("keel: publish "));
    if (foreign.length) throw new PublishStop(`${target} holds ${foreign.length} commit(s) publish-repo did not make; nothing copied or deleted. Use a fresh folder.`);
  }
  // after the copy, before `git add -A`: scan the bytes that will be committed
  const late = scanFiles(target, files);
  if (late.length) throw new PublishStop(`${late.length} copied file(s) look like secrets (first: ${late[0][0]}); nothing committed.`);
  ```
  Add `*.env.*` to `keel/v1/.gitignore` **above** `!.env.example`, so the negation still wins. The existing fakeGit returns
  `""` for `log`, so current tests keep passing. Add tests for `keel-prod.env.txt`, each new content rule (fixtures built by
  concatenation), a target whose `log` returns a foreign subject (refused, nothing deleted) and a late-changed copy, plus
  one mutant each.
- **Effort:** XS. **When:** before a second publish or any `--target=`. Not before step 3.

## Ruled out

- **Sign out everywhere leaving push subscriptions as a lost-phone leak.** Every payload is counts only, with no name,
  subject, address or action token. The device cannot re-register once its session is gone, and the copy tells the user
  to Remove it.
- **Sign out everywhere ending another account's sessions, or being forced cross-site.** The user id comes from the
  session only, the WHERE names it, and there are three CSRF layers. so1, so2 and so4 are RED.
- **A thief pressing Sign out everywhere first.** It ends the thief's own session too, and Kenneth signs back in with
  Google. It is a nuisance, with no escalation.
- **`GET /api/cron/worker` as a CSRF or cache target.** The Bearer is required, a cross-site GET carries no Authorization
  header, the 200 is `{ ok }` no-store, and the route is `force-dynamic`.
- **A Vercel double fire running a pass or a push twice.** Four dedup layers (Verified in code).
- **The 24 h body purge depending on a beta scheduler.** The purge runs inside every pass, and ingest only happens inside
  a pass, so new bodies arrive only when a purge runs too. A stalled schedule shows as a stale "Last read at" in the
  console and on Connections (`Console.tsx:758`, `Connections.tsx:101`), and section 5 item 4 checks the execution
  history. This is the same single-trigger dependency the Worker had.
- **X2 widening trust.** It is the same CA operator, and hostname verification and `rejectUnauthorized` are unchanged.

## Not checked

- Vercel's real Schedules behaviour, a Sensitive `CRON_SECRET` being sent, and the run-count accounting: no Vercel call
  (above). Neon's current chain: no Neon call.
- GitHub Dependabot, code-scanning and secret-scanning alerts: GitHub calls were barred. The machine-wide `gh` token
  still has no per-agent isolation (standing note). `package.json` is not in this diff, so the 11-06 `npm audit`
  (0 advisories) still applies.
- `publish-repo.mjs --apply` against a real repo: git writes are barred. Its behaviour comes from code, 22/22 tests with
  an injectable git, 11 mutants, the real-git URL probe and the refusal dry runs.
- 182 mutants, 20 vitest files, `next build`, the bundle scan, the phone matrix and live server probes, for the reasons
  given above.

## For Vision (knowledge-gap topics)

None new. P3-1 is the same class as this morning's topic (allowlist by parsing, and keeping scanners in step with
every secret-bearing file a tool creates), which is already emitted. One residual edge is not a new mental model.

## Notes for Kenneth's steps (not findings)

- **Step 3: cleared.** Run it exactly as written. Use the default target (it does not exist today), add origin with the
  printed command, then run `--apply` again. Never commit by hand inside `keel-deploy`. If either run stops with "not
  staged" or "staged ... not tracked", stop and send ultron the message. Neither trips on today's tree (proven).
- **pr1-pr6** (the older publish-repo mutants: refused by name, keel-app only, PEM, env files, keel files only, outside
  JARVIS) were outside my dispatched subset. I proved their behaviours directly on this tree (12/12) instead. If ANVIL
  wants their verdicts before step 3, `--only=pr1,pr2,pr3,pr4,pr5,pr6` is one chunk of about a minute. Otherwise they
  land with the full 215 run.
- **The full 215 run** is regression cover for the app, not for the publish. It should be green before **step 8** (the
  first deploy). It does not need to come before step 3.
- **Step 8:** paste, mark Sensitive, deploy, then delete `keel-prod.env`. Don't keep a renamed copy "just in case" (P3-1).
- **Step 10:** a 401 in the execution history means Vercel is not sending the Bearer (or `CRON_SECRET` is missing).
  That would be the first sign the docs read was wrong. The fallback is Appendix A, with a fresh secret.

## Ledger lines (for Kenneth or ANVIL to paste into `areas/learning/security-ledger.md`; this run wrote only this file)

The ledger still has no Keel entry: neither the 11-06 nor this morning's lines were pasted. This is the consolidated set,
which supersedes this morning's.

Under `## Confirmed vuln classes`:
- 2026-11-07 | keel-v1 | no .vercelignore: a CLI deploy could upload .env.local and .keel-data (11-06 D-1) | fixed | .vercelignore + Git integration from keel-app; Source-tab check in DEPLOY-READY 5.0
- 2026-11-07 | keel-v1 | push: no per-user device cap, and notifyUser had no deadline (11-06 D-2) | fixed | cap 10 under pg_advisory_xact_lock, deadline threaded through every caller; d2a-d2e RED
- 2026-11-07 | keel-v1 | push: stale-VAPID subscription re-posted forever (11-06 D-3) | fixed | key compare in refresh(), drop + tell the user; d3a/d3b RED
- 2026-11-07 | keel-v1 deploy path | publish-repo remote allowlist was an unanchored substring on the fetch URL (pushurl/pushInsteadOf unchecked); non-repo target committed unscanned; secret rules + .gitignore missed keel-prod.env, .dev.vars, .wrangler/, GOCSPX-, postgres-with-password, npg_ (11-07 P2-1) | fixed | host-anchored parse; fetch + every push URL checked before write and before push; non-empty non-repo refused; index must equal tracked list; pr7-pr17 RED; real git 2.53 probe 6/6
- 2026-11-07 | keel-v1 | queue poll had no idle backoff, so a visible tab kept Neon awake (11-07 P3-1) | fixed | interval check only within 10 min of input; focus/visibility still immediate; pl1-pl4 RED
- 2026-11-07 | keel-v1 | Remove was not revocation and there was no sign-out-everywhere (11-07 P3-2) | fixed | POST /api/auth/signout-all: same-origin, session, strict JSON confirm, user_id from session; honest Remove copy; so1-so5 RED
- 2026-11-07 | keel-v1 | keel-prod.env outlived its use; the trigger got counts back while privacy.md said a status code (11-07 P3-3) | fixed | Vercel Schedules + `{ ok }`-only route; step 8 Sensitive + delete; Cloudflare out of privacy.md; cr1, ca4, pv1 RED
- 2026-11-07 | keel-v1 | Neon CA pin was ISRG Root X1 only (11-07 P3-4) | fixed | X1 + X2 bundle, both SHA-256 pins checked, DER-identical to Node 24.13.1 roots; ca1-ca3, pe5 RED

Under `## Open risks`:
- 2026-11-07 | keel-v1 deploy path | publish-repo belts are denylists at the edges: a renamed unfilled keel-prod.env (.txt) passes path, .gitignore and content rules; push sends a pre-existing target's foreign history (only the newest commit is index-checked); scan-then-copy window | open | P3; before a second publish or any --target=

Under `## Ruled-out false positives`:
- 2026-11-07 | keel-v1 | intent:/mailto: hand-off injection via ';' '#' '&' in subject/body | false-positive | every value encodeURIComponent'd, recipients from the thread allowlist only; ph13/ph14 RED
- 2026-11-07 | keel-v1 | /api/queue/version as a cross-site timing oracle | false-positive | no input, own state only, SameSite=Lax cookie absent on cross-site fetches
- 2026-11-06 | keel-v1.2 | push subscription takeover via the owner-level endpoint delete | false-positive | needs the victim's unguessable endpoint URL; a moved row cannot decrypt without the device keys
- 2026-11-07 | keel-v1 | sign-out-everywhere leaving push rows as a lost-phone leak | false-positive | payloads are counts only, no names/subjects/addresses/action tokens; a signed-out device cannot re-register; copy says Remove stops pushes
- 2026-11-07 | keel-v1 | Vercel Schedules double fire running a pass or push twice | false-positive | per-user unique running slot, skip-locked item claims, notification_log claimed before send, weekly_receipts unique per (user, week)
- 2026-11-07 | keel-v1 | GET /api/cron/worker as a CSRF or cache target | false-positive | Bearer CRON_SECRET required (x1 RED); a cross-site GET carries no Authorization; 200 is `{ ok }` no-store, force-dynamic

## Next pass

- The full 215-mutant run, before step 8.
- P3-1 with its tests and mutants, then one dry run against a throwaway target holding a foreign commit to see the refusal.
- After deploy: step 10's logged 200 from the schedule, G12 from the app, and on-device check 7 (Sign out everywhere on
  two real devices; the removed one cannot turn pushes back on).

This gate says nothing about demand: a hosted build is not demand. The council run in
`os/forge/ventures/keel/council/2026-11-07/` was left alone.
