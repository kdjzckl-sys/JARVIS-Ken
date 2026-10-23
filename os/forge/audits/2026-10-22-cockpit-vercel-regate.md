---
agent: ultron
mode: audit
surface: jarvis
date: 2026-10-22
scope: Re-gate of the 24/7 read-only Vercel cockpit build (os/forge/cockpit-vercel at HEAD d9dad6ba, tree clean for that path; REPORT.md untracked). Exporter, both schemas and both validators, canary + byte backstop, store SQL, the auth surface in web/, plus the runbook (SETUP.md) as the deploy path. Against ruling os/forge/audits/2026-10-21-cockpit-offbox-state-classes.md.
verdict: SHIP-WITH-FIXES. The code is sound; no route, schema hole or auth flaw leaks state. Two runbook steps would break the ruling the moment Kenneth runs them, so fix SETUP.md (P1-1, P1-2) before any Vercel project or Neon role exists. P2-1 before the command channel goes live.
p0_count: 0
p1_count: 2
p2_count: 1
p3_count: 6
vision_topics: 2
top_finding: SETUP.md step 3 connects Vercel to the whole private JARVIS repo through Git integration. Root Directory scopes the build, not the clone, so every push would copy deals.json, the suppression list, 567 contact files, compass.md and memory.md into Vercel's build infrastructure. That is Class A leaving the box through the deploy path, in a build whose entire premise is that no Class A leaves the box.
---

# Vercel cockpit: security re-gate, 2026-10-22

## Verdict

**SHIP-WITH-FIXES.** The thing the ruling cared most about holds, and I verified it rather than reading it off the report: no free string can reach the snapshot. Every string leaf of a snapshot built from the box's real sources is an enum member or a timestamp. The auth surface leaks nothing anonymously, including RSC, prefetch and the known middleware-bypass headers. The two P1s are both in the **deploy runbook**, not in the code: one would ship the Class A repo to Vercel, the other would leave the "read-only" and "insert-only" Neon roles as members of `neon_superuser`. Fix SETUP.md first; nothing in the code needs to change for either.

Kenneth's deploy go is still required. This gate does not give it.

## Scope

Audited the working tree at HEAD `d9dad6ba`; `os/forge/cockpit-vercel` had no uncommitted changes. Read in full: `exporter/*.py`, `schema/*.json` (byte-identical to `web/lib/schema/*.json`), `web/lib/{env,auth,session,passkey,state,validate}.ts`, `web/middleware.ts`, all five route handlers, `app/{page,layout,login/page,enroll/page}.tsx`, `next.config.ts`, `store/{schema,roles}.sql`, `SETUP.md`, `tests/{run_sweep.mjs,anon_sweep.mts,test_no_write_paths.py}`. Followed the exporter's child processes into `os/forge/command-channel/src/command_channel/{cli,lanes,ledger,common,stepup}.py`, `os/self/nonneg.py` and `bin/revolver/guard-payload.mjs`.

**Re-run by me, not taken from REPORT.md:**

| Check | Result |
|---|---|
| `python -I -B -m unittest discover -s tests -p "test_*.py"` | 53 tests OK. Hermetic: nothing under `%LOCALAPPDATA%\jarvis` changed. |
| `python -I -B exporter/export_snapshot.py check` | `code: none`, 11,963 bytes, 4,774 markers, 0 hits, guard clean; `brief` and `calendar` absent. Matches the report. No `cockpit` state dir was created and no repo file changed. |
| Real-source snapshot, every string leaf enumerated (scratch script) | 79 distinct non-timestamp strings, **all of them schema enum members**. Floats are costs, probabilities and bp only. |
| `next build` (free RAM 1.98 GB) | Clean; every route dynamic. No secret, connection string or canary in `.next/static`. |
| `node tests/run_sweep.mjs` | `{"checks":107,"failures":0}`. The server was stopped and port 3062 freed. |
| My own 23 extra anonymous probes on `next start` (port 3063, then stopped) | 0 leaks. Covered `/_next/image?url=/` (400); `x-middleware-subrequest`, both variants (CVE-2025-29927; 307 to /login); `x-invoke-path`, `x-matched-path` and `x-now-route-matches`; `//`, `/./`, `/%2e/`, `/index`, `/page`; `?_rsc=` with `RSC: 1`; `/login` RSC with a forged `Next-Router-State-Tree` and with segment prefetch; HEAD; OPTIONS (405); a non-`__Host-` cookie name; static traversal. |

The only `dangerouslySetInnerHTML` in the rendered HTML is Next's built-in not-found `<style>`; there is none in app code.

**Not touched:** Vercel, Neon, deploys, env. **Not written:** anything outside this file.

## Threat model

1. **Opportunistic scanner** on a `*.vercel.app` hostname. It probes for unauthenticated RSC payloads, middleware-bypass headers and leaked env, and wants anything it can resell or use for phishing.
2. **A box-side agent or malware running as Kenneth.** The fleet runs as him with Bash. It can read the DPAPI blob, the sources and the git tree. The cockpit can't defend the sources from it. What matters is how much *more* the cockpit hands it: an off-box write credential, or a new place where Class A is copied.
3. **A third-party platform as a data sink.** Vercel's build infrastructure, its GitHub App and Neon's console. These aren't adversaries. They are places Class A must not land, and that is the ruling's whole boundary.

## Findings

### P1: fix before any Vercel project or Neon role is created

#### [P1-1] The runbook ships the whole Class A repo to Vercel through Git integration
- **Where:** `SETUP.md:46-47` ("New project from this repo. Root Directory: `os/forge/cockpit-vercel/web`").
- **What:** A Vercel project created "from this repo" installs Vercel's GitHub App on `kdjzckl-sys/JARVIS-Ken` (private) and clones the **whole repository** into Vercel's build environment on every push. Root Directory only decides where the build runs. These are tracked in that repo today: `areas/auctus/lambo/deals.json`, `areas/auctus/cruise/suppression.txt`, `areas/auctus/lambo/log.csv`, 567 files under `areas/network/contacts/`, `compass.md` and `memory.md`. Second effect: the auto-commit hook pushes all day, so every agent edit under `cockpit-vercel/web/` would build and promote to **production** with no gate. "Ultron re-gates, Kenneth approves" would turn into "whatever is on main."
- **Why it matters:** The ruling's single premise is "no Class A off-box in v1." This step puts all of it in a new third party's build cache and gives that party's GitHub App read access to the repo. It bypasses every control in the build (schema, backstop, canary) because it never passes through the exporter.
- **Fix:** Deploy from a directory upload. Never connect Git. Replace SETUP §3 step 1 with:
  ```
  # one time, from os/forge/cockpit-vercel/web (Kenneth's own CLI login, NOT VERCEL_TOKEN)
  vercel link --project cockpit           # creates the project; do NOT connect a Git repository
  # each deploy (after the Python suite + ultron gate):
  vercel deploy --prod
  ```
  Add `web/.vercelignore` as an allowlist, so the upload is only what the build needs and never `.env*.local` or `.preview-state*` (today those hold only a local fake session secret and fake data, but the upload must not depend on that staying true):
  ```
  /*
  !/app
  !/components
  !/lib
  !/public
  !/middleware.ts
  !/next.config.ts
  !/package.json
  !/package-lock.json
  !/postcss.config.js
  !/tailwind.config.ts
  !/tsconfig.json
  ```
  In the Vercel project settings, confirm under Git that no repository is connected. If a repository was connected by accident, disconnect it **and** uninstall or rescope the Vercel GitHub App in GitHub settings. The alternative fix is to move `web/` into its own repo; it costs more and buys nothing over the CLI upload.
- **Effort:** XS (runbook text plus one file).

#### [P1-2] Console-created Neon roles stay in `neon_superuser`; the read-only reader can write
- **Where:** `store/roles.sql:6-12, 25-31`; `SETUP.md:31-33` ("Branch, then Roles, then New role").
- **What:** Neon's docs say: "Any user created with the Neon Console, Neon API, or Neon CLI is also assigned the `neon_superuser` role." SQL-created roles are not. `roles.sql` creates the roles in the console and then tries `revoke neon_superuser from ...` as `neondb_owner`. Neon doesn't document that this works. On Postgres 16+, a REVOKE issued by a role that isn't the grantor only raises a WARNING and leaves the membership in place, and the transaction still commits. `ALTER ROLE ... NOINHERIT` on a role the owner didn't create can be refused for the same reason. Even where NOINHERIT does apply, it doesn't stop `SET ROLE neon_superuser`.
- **Why it matters:** If the revoke silently fails, `cockpit_reader` on Vercel can run `SET default_transaction_read_only = off` and then INSERT, DELETE or DROP. `cockpit_writer` on the box can read and delete. The ruling's structural guarantees are "the Vercel credential is read-only, so even a compromised function cannot write" and "the writer's blast radius stays at 'can write a fake snapshot.'" Both would be decoration. The verify block at the end of `roles.sql` *would* catch this (`pg_has_role(...,'member')` returns true), but the runbook gives no path forward when it does, which invites "close enough, deploy."
- **Fix:** Create both roles **in SQL** so they never join `neon_superuser`, and drop the console step. In `roles.sql`, replace the two `alter role` lines and the two `revoke neon_superuser` lines with:
  ```sql
  -- Generate each password locally first:  python -c "import secrets; print(secrets.token_urlsafe(32))"
  -- Paste it here, run, then clear the editor. Never put it in the repo or in chat.
  create role cockpit_writer login password '<generated>' nosuperuser nocreatedb nocreaterole noinherit nobypassrls connection limit 3;
  create role cockpit_reader login password '<generated>' nosuperuser nocreatedb nocreaterole noinherit nobypassrls connection limit 10;
  ```
  Build each connection string by hand: `postgresql://cockpit_writer:<pw>@<pooler-host>/neondb?sslmode=require`. Then extend the verify block so it fails loudly:
  ```sql
  -- membership in ANY role: both must return zero rows
  select r.rolname from pg_auth_members m join pg_roles r on r.oid = m.roleid
   where m.member in ('cockpit_writer'::regrole, 'cockpit_reader'::regrole);
  ```
  Add two live negative tests to SETUP §1. Each must end in `permission denied`. As the reader: `set default_transaction_read_only = off; insert into cockpit.heartbeats values (1, now(), true, 'none', now());`. As the writer: `select * from cockpit.snapshots;` and `delete from cockpit.heartbeats;`. Do not run the exporter or set `COCKPIT_READER_URL` until all of them refuse.
- **Effort:** S.

### P2: fix before the command channel goes live

#### [P2-1] The exporter's `JARVIS_CC_STATE` override makes `cc.py` skip the off-box anchor check, and it creates state dirs
- **Where:** `exporter/sources.py:760` (`env["JARVIS_CC_STATE"] = str(cc_state)`). This interacts with `command_channel/common.py:60-63` (`state_overridden()`) and `ledger.py:208-213` (`anchor_dir()`).
- **What:** cc treats *any* set `JARVIS_CC_STATE` as a test or scratch run. It then verifies the actions ledger against `<state>/anchors`, an empty local dir that it creates, instead of the pushed `os/forge/command-channel/anchors/` that real enforcement uses. So the cockpit's view of the lanes skips the truncation and rewrite detection that the anchors exist for. Real cc would report a lane killed ("chain broken"), and the cockpit would show the same lane `up` / `live`. The same path is why `%LOCALAPPDATA%\jarvis\command-channel\` now holds **four** empty dirs (`lanes`, `ledger` at 13:35 and `anchors` at 14:38), not the three REPORT.md says. It's latent today: no repo anchors exist yet and the ledger is empty.
- **Why it matters:** Same-day truth about the send lanes is the most valuable thing on this page (ruling, Actions ledger row). A tampered ledger is the exact event the anchors were built to catch, and the cockpit would hide it.
- **Fix:** Set the override only when the exporter is pointed somewhere other than the default:
  ```python
  # sources.py, cc_lane_status()
  lad = os.environ.get("LOCALAPPDATA", "")
  default = (Path(lad) / "jarvis" / "command-channel") if lad else None
  if default is None or Path(cc_state).resolve() != default.resolve():
      env["JARVIS_CC_STATE"] = str(cc_state)      # tests / scratch only
  ```
  Then add a test asserting the child env carries no `JARVIS_CC_STATE` for the default path. Delete the four empty dirs; they're also why `approvals.queue` reads 0 instead of null today (see P3-2).
- **Effort:** XS.

### P3: backlog

- **[P3-1] "Single-use" challenge is single-use only in the browser.** `web/lib/session.ts:5`, `web/lib/passkey.ts:145-148`. The challenge cookie is stateless and signed, and nothing server-side records that it was spent. A captured pair of challenge cookie and assertion header replays for up to 5 minutes. Anyone in a position to capture both could take the 12-hour session cookie directly, so this adds no real risk. Fix the comment to say "single-use by the client, 5-minute replay window server-side." Don't add state for it. Effort XS.
- **[P3-2] Two zeros that mean "no evidence."** (a) `sources.py:557` makes the approval queue non-null whenever the cc state dir exists, so it reports `cold-email: 0 pending` for a lane whose approvals never pass through cc. Today the whole queue is zeros only because of the stray dirs from P2-1. (b) `ns_self` sends BALLAST `0/6` held for a week with no check-ins; the store's newest row is 2026-09-21, and `nonneg.py` itself calls that UNKNOWN, not MISSED. The main row (`board.tsx:64-69`) shows the 0 with no stale mark; only the sheet shows the source age. Fix: drop `cold-email` from the cc queue (or make it null), send `value: null` when the week has no rows, and put `<Stale>` on the OS row. Effort S.
- **[P3-3] The writer credential can wedge the store with a huge `seq`.** `store/schema.sql:15, 29`: `heartbeats.seq` has no upper bound. Inserting `seq = 9223372036854775807` makes every later real write fail with `seq_regression`. The board then goes red ("box down"); it doesn't go falsely green. Add `check (seq <= 9007199254740991)` to both tables, matching the JSON schema. Effort XS.
- **[P3-4] The egress guard can silently get thinner.** `backstop.py:163-172` ignores `denylistProblems`. A denylist that failed to build still returns "clean." The schema is the primary control, so this is low impact. Treat a non-empty `denylistProblems` as `guard_unavailable`. Effort XS.
- **[P3-5] The no-write-paths grep is a unittest, not a build gate.** That is acceptable because middleware returns 405 on every non-GET, which is the structural control. Make "Python suite green" step 0 of every `vercel deploy` in SETUP §3; with P1-1's CLI deploy, the build runs from Kenneth's own box. Effort XS.
- **[P3-6] Logout is a GET.** `/api/auth/logout` can be triggered by a top-level cross-site navigation. Nuisance only (re-unlock with the passkey). Accept.

## Stark's nine open questions

1. **`cc.py lane status` in a child, step-up key.** The premise is wrong in a safe direction. The child gets an 8-variable env allowlist (`sources.py:758-760`), and `JARVIS_TEAMS_TOTP_SEED` is not in it. The variable isn't set at User, Machine or Process scope on this box either. `stepup.load_key()` returns None, so any `KILL_CLEAR` is "unverifiable" and the lane reads **killed**: fail-closed, false-red. Keep it that way; the exporter must never hold the seed. The real defect in this path is P2-1.
2. **GET ceremony, header-borne assertion, counter not persisted.** Accepted. CSRF is not reachable: a custom header forces a CORS preflight that nothing answers, `Sec-Fetch-Site: same-origin` is a forbidden header, the challenge cookie is `__Host-`, SameSite=Strict and purpose-bound, and an assertion is useless without Kenneth's authenticator. The assertion stays out of the URL. Not persisting the counter loses cloned-authenticator detection; synced passkeys report 0 anyway. Accept for v1. Replay window: see P3-1.
3. **CSP `style-src 'unsafe-inline'`, script nonce plus `strict-dynamic`.** Accepted. There is no injection sink: all values are enums and numbers rendered as React text, and labels are hardcoded. CSS injection needs attacker markup, and none can arrive. The nonce reaches Next's inline scripts because every route is dynamic.
4. **Is DPAPI CurrentUser enough?** Yes, **after P1-2**. It is the same boundary as every JARVIS secret, and anything running as Kenneth can already alter the sources the snapshot is built from. While the writer role is still in `neon_superuser`, the answer is no, because the blast radius isn't "INSERT-only."
5. **Seq regression in the store trigger and exporter, not the reader.** Accepted. The reader is stateless by design. The trigger plus `snapshot_seq_matches`, plus the reader's own `seq_mismatch` and future-timestamp checks, cover replay. Add P3-3's bound.
6. **Lanes carry `mode`; loops omit `consecutive_failures`, `breaker`, `gate_ok`.** Ruled as an allowlist amendment. `mode` is a 4-value enum of lane state, not Class A, so it needs no /board; the /board trigger in the ruling is Class A. Leaving out fields that have no source is correct, and it's better than inventing them.
7. **Backstop is exact-substring only.** Accepted. I enumerated every string leaf on real data, and the payload vocabulary is closed. The backstop can only hit on a coincidental number; a hit refuses the push, which is fail-safe. Fix the thinning in P3-4.
8. **No Ed25519 signing.** Still optional. The signing key would sit under the same DPAPI boundary as the writer credential, so signing buys little against the realistic attacker (code running as Kenneth). Revisit only if the writer credential ever lives anywhere but this box.
9. **Unmapped usage-log names count under kernel / "other."** Accepted. Names never cross; the only effect is a slightly wrong attribution of counts.

## What I tried to break and could not

- **Schema holes.** Both validators reject unknown keywords, require `additionalProperties: false` on every object, treat `oneOf` as exactly one branch, and anchor patterns identically (Python rewrites `$` to `\Z`). Every builder emits strings only through `_enum()` or `iso()`. Calendar titles, brief prose, `kill.reason`, the cc `reasons` and usage-log `brief=` paths are read, but none of them reaches an output field.
- **Anonymous rendering.** Two gates: middleware, and `requireSession()` as the first line of `app/page.tsx`. The login and enroll pages are client components with no data. Preview deploys serve 503 because the env is Production-only and `COCKPIT_SOURCE=file:` is refused under `VERCEL`.
- **Exporter writes.** `check` writes nothing, confirmed by reading the code and by the filesystem: there is no `mkdir` before `cmd_run`, `nonneg.score_week()` only reads, and `guard-payload.mjs` doesn't write. The exporter cannot write or create command-channel *state*: `lanes.status()` calls `check(enforce=False)`, which never trips. It can create empty subdirs; see P2-1.
- **Secrets.** Nothing committed. `git log --all` shows no `.env*` or `.preview-state*` ever tracked under this path. `.env.development.local` holds only a local session secret and a placeholder passkey, and no Neon string. `.gitignore` covers both preview dirs. The writer URL lives in env or the DPAPI blob, the CLI reads it with input hidden, and it is never logged.
- **Dependencies.** next 15.5.22 and react 19.2.8 are past CVE-2025-29927 (middleware bypass) and the December 2025 RSC fixes. `@simplewebauthn/server` 14.0.3 and `@neondatabase/serverless` 1.2.0 are exact-pinned.

## Not checked

- Dependabot, code-scanning and secret-scanning alerts on `JARVIS-Ken` (not pulled this pass).
- Whether Neon actually honours `revoke neon_superuser` from `neondb_owner`. P1-2 removes the question instead of testing it, because testing it means touching Neon.
- Browser-side CSP enforcement and console errors on a real phone (stark's screenshots; not re-run).
- Whether the CLI `vercel deploy` respects `.vercelignore` as an allowlist on the installed CLI version. Run `vercel deploy --prod --debug` once and read the upload list.
- The `tsc --noEmit` re-run. `next build`'s type check passed, but `tsconfig.tsbuildinfo` exists, so the false-green trap in memory applies.

## For Vision (knowledge-gap topics)

- Postgres role membership on managed Postgres: how `neon_superuser`-style provider roles are granted, why REVOKE on Postgres 16+ only removes grants made by the current grantor, and why NOINHERIT does not stop SET ROLE. How to prove least privilege with negative tests instead of grant statements.  [ultron jarvis 2026-10-22 P1]
- What a PaaS Git integration actually ingests: a Vercel or Netlify "Root Directory" scopes the build, not the clone or the GitHub App's access. Directory-upload deploys and `.vercelignore` allowlists as a data-egress control for monorepos that hold sensitive data.  [ultron jarvis 2026-10-22 P1]

## Next pass

After P1-1 and P1-2 land in SETUP.md and P2-1 in `sources.py`: a 15-minute re-check of those three diffs only. Then, after Kenneth's deploy, run the SETUP §5 curl checks against production, plus the two Neon negative tests, and read the `vercel deploy --debug` upload list.

## Re-check 2026-10-22 (fix diffs)

**Verdict for the deploy runbook as written now: SHIP-WITH-FIXES.** Every finding was fixed as specified. Two runbook steps still need a text fix before Kenneth runs them, and both are my remediation's gaps, not ANVIL's. First, the `roles.sql` negative tests tell him to stop on a success the first statement always produces, and its documented recovery (`drop role`) fails. Second, `vercel link` may offer to connect Git with Yes as the default. Neither exposes anything today, because no Neon role and no Vercel project exist. Both are XS. Kenneth's deploy go is still his; this re-check does not give it.

**Scope.** The auto-commit hook folded ANVIL's fixes into `54be1323` together with this audit file, so `git diff` on the path is empty. I diffed `54be1323^..54be1323 -- os/forge/cockpit-vercel` instead: SETUP.md, `store/{roles,schema}.sql`, `exporter/{sources,backstop}.py`, `web/lib/passkey.ts`, and the new `web/.vercelignore` and `tests/test_regate_fixes.py`. No build, no servers, no Vercel, no Neon.

**Re-run by me:**

| Check | Result |
|---|---|
| `python -I -B -m unittest discover -s tests -p "test_*.py"` | **63 tests OK** (53 before + 10 new). |
| Same, with only `-p "test_regate_fixes.py"` | **ERROR**: `ModuleNotFoundError: exporter`. See R-5. |
| `python -I -B exporter/export_snapshot.py check` | `code: none`, 11,887 bytes, 4,774 markers, 0 hits. Guard clean, so `denylistProblems` is empty on this box. `brief` and `calendar` absent. `git status -- os/forge` is clean afterwards, and no repo `anchors/` dir was created. |
| P2-1 probe (scratch script, read-only) | `cc_child_state_env()` sets **no** override for the default path spelled as-is, with forward slashes, upper case, a trailing separator, or `x\..`; it keeps the override for a scratch path. 8.3: `GetShortPathNameW(%LOCALAPPDATA%)` returns the long form on this box, so that case is trivially equal. `cc_lane_status(default)` output is **identical** to a direct `cc.py lane status` with no `JARVIS_CC_STATE`: three lanes, `off`, "no ultron audit recorded". |

### Original findings

| ID | Status | Evidence |
|---|---|---|
| **P1-1** Git integration ships the repo | **Closed as specified** (residual R-1) | §3 now says never connect Git, deploy only by CLI upload, and confirm under Settings → Git. `.vercelignore` is the allowlist I specified plus `next-env.d.ts`. **Does it miss a build file?** No. Fonts are `next/font/google` (`app/layout.tsx:2`), fetched at build time, with no local font files. `public/` is empty. No import leaves `web/`. The schema JSONs are in `lib/schema/`. Tailwind content globs cover only `app/` and `components/`. `postcss.config.js`, `tailwind.config.ts`, `tsconfig.json` and the lockfile are all listed. **Does it let anything sensitive through?** No. The included dirs hold only source and the two schema files. `.env.development.local`, `.preview-state*`, `.next`, `node_modules`, `tsconfig.tsbuildinfo` and `.vercel/` are all outside it, and `.vercel/` is also in `web/.gitignore`. |
| **P1-2** console roles in `neon_superuser` | **Closed as specified** (residual R-2) | The roles are created in SQL with `nosuperuser … noinherit`, and the console step and the `revoke neon_superuser` lines are gone. The membership query filters on `m.member`. That is the right direction: PG16 auto-grants `neondb_owner` membership *in* the new roles, and those rows have the cockpit roles as `roleid`, so they correctly don't show. The heartbeats insert has 5 values for 5 columns, so it fails on the grant check, not at parse. |
| **P2-1** `JARVIS_CC_STATE` override skips anchors | **Closed** | See the probe row above. `resolve()` on both sides plus Windows' case-insensitive `Path` equality handles every spelling I tried. With the override gone, cc on the default path verifies against `os/forge/command-channel/anchors/`, the same as real enforcement, and nothing in the repo is created. A test pins the child env. The stray dirs are still there. My "delete them" is **withdrawn**: `common.state_dir(create=True)` recreates the base dir on every export now that cc runs on the default path, so deleting them buys nothing. |
| **P3-1** challenge replay comment | **Closed** | The comment now says what the code does. |
| **P3-2a** cold-email `0 pending` | **Closed** | The queue iterates `LANE_ENUM ∩ CC_LANES`. The `check` passes schema, so omission is legal. The three cc lanes still read 0 from a state dir with no approvals in it. They are `off` and have never queued anything, so 0 is true there. Accepted. |
| **P3-2b** BALLAST `0/6` with no evidence | **Closed in the exporter**; UI part open, accepted | `known_slots` is a real key in the same dict as `nonneg_held` and `n_nonneg` (`os/self/nonneg.py:203-204`). If the key is missing, `_int(None)` gives null, which is fail-to-null. The `<Stale>` mark on the OS row was not done. That leaves one gap: a week with *partial* coverage shows a low number with no stale mark. P3, backlog. |
| **P3-3** seq wedge | **Closed as specified; my remediation overclaimed** | The bound landed on both tables. It does **not** stop the wedge, and the new comment "a huge seq cannot wedge the store" is false. The writer can still insert `seq = 9007199254740991`. That value is valid under both the SQL check and the JSON schema. `retain_snapshots` then deletes the real row, and every later real write fails `seq_regression`. The outcome is unchanged and fails red: board stale, box shows down. That stays inside the accepted writer blast radius ("can write a fake snapshot"). What the bound actually buys is a seq the reader holds exactly as a JS number. Fix: correct the comment and add the recovery line in R-4. |
| **P3-4** guard thinning | **Closed, with a regression** (R-3) | A non-empty `denylistProblems` is no longer "clean", but the check runs *before* `returncode == 2`. See R-3. |
| **P3-5** suite as deploy step 0 | **Closed** | §3.4 makes it step 0. It is still a runbook step, not an enforced gate, which I accepted as such. |
| **P3-6** GET logout | **Accepted**, unchanged. | |

### New findings from the fix diffs

#### [R-1] P2: `vercel link` may connect Git by default; the only check is after the fact
- **Where:** `SETUP.md` §3 step 1 ("When it asks, **do not** connect a Git repository").
- **What:** `web/` sits inside a git repo with a GitHub remote. Recent Vercel CLI versions offer to connect a detected repository during `link`/project creation, **with Yes as the default**, and `--yes` accepts it silently. I could not verify this against the installed CLI version without touching Vercel. The runbook's Settings → Git check catches it, but only after it has happened. The auto-commit hook pushes all day, and the first push after an accidental connect triggers a Git deployment, which clones the whole Class A repo. That is P1-1 again, one Enter key away.
- **Fix:** make the control preventive, not detective. Add a step 0 to §3: *GitHub → Settings → Applications → Vercel → Configure → Repository access: "Only select repositories", and `JARVIS-Ken` is NOT selected. Confirm this before `vercel link`.* An accidental Yes then fails to connect. Change step 1 to: *"If it offers to connect a repository, answer **N** (the default is Y). Never pass `--yes` to `link` or `deploy`."* While there, make the first deploy a preview (`vercel deploy --debug`, no `--prod`). Previews have no env vars, so they serve 503 behind Vercel Authentication, and you read the upload list before anything reaches production. Reading the list after `--prod` means it has already gone up.
- **Effort:** XS.

#### [R-2] P2: the `roles.sql` verify procedure stops on a guaranteed success, and its recovery step fails
- **Where:** `store/roles.sql` VERIFY 1 and 3; `SETUP.md` §1 step 5.
- **What:** (a) The first reader statement, `set default_transaction_read_only = off;`, **always succeeds** (`SET`): a session GUC needs no privilege. The text says "every statement must end in permission denied … any success = stop". Read literally, that sends Kenneth into drop-and-recreate forever. In practice it trains him to wave a success through, which is the "close enough, deploy" habit P1-2 exists to kill. The wording traces to my own remediation, which put the SET in the same sentence as the tests. (b) The recovery `drop role cockpit_writer; drop role cockpit_reader;` **fails** once `roles.sql` has committed, with "cannot be dropped because some objects depend on it" (the grants on the database, the schema, both tables and the view). It fails closed: nothing is destroyed. But the runbook gives him no working way out of a failed verify. (c) No exit if a recreate fails again. (d) If console roles exist from the old runbook, `create role` aborts the whole transaction. That fails loudly and correctly, but it is undocumented.
- **Fix:** In VERIFY 3, as `cockpit_reader`:
  ```sql
  set default_transaction_read_only = off;   -- SETUP, expected output: SET
  insert into cockpit.heartbeats values (1, now(), true, 'none', now());  -- TEST: permission denied for table heartbeats
  set role neon_superuser;                    -- TEST: permission denied to set role
  ```
  Replace the recovery line in VERIFY 1 (and in SETUP §1.5) with:
  ```sql
  -- as neondb_owner, connected to neondb:
  drop owned by cockpit_writer, cockpit_reader;  -- revokes their grants; they own no objects
  drop role cockpit_writer;
  drop role cockpit_reader;
  ```
  `drop owned by` is safe here. These roles cannot create anything (no CREATE on `public` or `cockpit`), so it only revokes their grants and never touches `neondb_owner`'s objects. Type the two names exactly. Add: *"If verify fails a second time after a recreate, stop and route to ANVIL. Do not deploy."* Add: *"If `cockpit_writer` or `cockpit_reader` already exists from the old console step, delete it in the Neon console first."*
- **Effort:** XS.

#### [R-3] P3: P3-4's ordering downgrades a real guard block to `guard_unavailable` and drops the escalation
- **Where:** `exporter/backstop.py:168-173`, `export_snapshot.py` `cmd_run` (escalates only on `backstop_hit`).
- **What:** If the guard *blocks* (rc 2, a real PII finding) while the denylist also reported a problem, `run_guard` now returns `unavailable`. `scan()` then maps that to `guard_unavailable`, not `backstop_hit`. The push is still refused, so it fails closed. But the bus `escalate` record, the "Class A tried to leave" signal, is never written. Marker hits still escalate, so only the node guard's own findings lose escalation. Latent today: the denylist builds clean on this box.
- **Fix:** check `blocked` first:
  ```python
  if r.returncode == 2:
      return "blocked", rules
  if v.get("denylistProblems"):
      return "unavailable", rules
  if r.returncode == 0 and v.get("ok") is True:
      return "clean", rules
  return "unavailable", rules
  ```
  Then add a case to `GuardThinning`: `{"ok": False, "findings": [{"rule": "x"}], "denylistProblems": ["boom"]}` with rc 2 returns `"blocked"`.
- **Effort:** XS.

#### [R-4] P3: the P3-3 comment claims a guarantee the bound doesn't give
- **Where:** `store/schema.sql:18`.
- **Fix:** change the comment to *"keeps seq inside the JSON schema / JS safe-integer range. A writer can still wedge the store at this bound (fails red). Recovery, as owner: `delete from cockpit.snapshots where seq > <real seq>; delete from cockpit.heartbeats where seq > <real seq>;`"*. Put the same recovery line in SETUP's troubleshooting section. Accept the residual; it is inside the writer's ratified blast radius.
- **Effort:** XS.

#### [R-5] P3: `test_regate_fixes.py` only passes because of import order
- **Where:** `tests/test_regate_fixes.py:9-10`.
- **What:** It imports `exporter` without importing `_util`, which is what puts the package on `sys.path`. It passes in the full discover only because modules earlier in alphabetical order import `_util` first. Run alone, it errors. That is loud, not a false green, but the security regression tests should stand on their own.
- **Fix:** add `import _util  # noqa: F401  (puts the package on sys.path)` before the `exporter` imports.
- **Effort:** XS.

#### [R-6] P3: the reader and writer passwords are typed in plaintext into the Neon SQL editor
- **Where:** `store/roles.sql` `create role … password '<generated-…>'`.
- **What:** The plaintext password goes to Neon inside the statement. Neon's SQL editor keeps a query history, and the statement may be logged. I could not check either against this project without touching Neon. Anyone with Neon console access is already owner, so there is no privilege gain. Low.
- **Fix (optional):** create both roles with no password in `roles.sql`, then set each one from `psql`, connected as `neondb_owner`, with `\password cockpit_writer`. That sends only a SCRAM verifier, so the plaintext never leaves the box. If Neon refuses a pre-hashed password, keep the current path and delete the history entry.
- **Effort:** XS.

### Not checked
- What the installed Vercel CLI actually does on `link` (R-1), and whether it honours `.vercelignore` as an allowlist. Both need the `--debug` run, which is a Vercel action.
- Whether the Vercel GitHub App currently has access to `JARVIS-Ken`. The `gh` token is an OAuth token, which can't list app installations. Kenneth checks this in GitHub settings, and it is R-1's step 0.
- Neon SQL editor history and statement logging (R-6), the live negative tests, and `drop owned` behaviour on Neon specifically. All need Neon.
- How the UI renders a `lanes` approval queue without `cold-email`. No servers this pass. The schema accepts it.

### Next pass
After R-1 and R-2 land in SETUP.md and `roles.sql`, there is no need to re-gate before Kenneth runs §1 and §3. They are text fixes, and the verify steps they repair are the gate. After Kenneth's deploy: SETUP §5 curl checks, the live negative tests, and the preview `--debug` upload list.
