---
agent: vision
query: Fail-closed configuration design — why gating security on `NODE_ENV === 'production'` inverts the safe default, the explicit-opt-in-token pattern for degraded modes, and why this class has now recurred four times in Kenneth's stack
date: 2026-09-08
mode: concept
domain: secure-coding
top_finding: Alt. Ego's P1-2 is still live at 2026-09-08 — `AUTH_MODE` still defaults to `'dev'`, `assertAuthConfig()` is still wrapped entirely in `if (NODE_ENV === 'production')`, and `ALLOW_DEV_AUTH` appears nowhere in the repo. The remediation that did land shipped a *second copy of the same predicate* at `_auth.js:154`, which is the recurrence mechanism in one line: Alt. Ego now has **nine** executable `NODE_ENV` gates reading **one** variable, so they are not nine controls, they are one control with nine copies and a single point of failure. Separately, Ultron's stated reachability premise is wrong on the specific platform — Render's own docs set `NODE_ENV=production` on the Node.js native runtime — but the same table says Docker services get nothing, and the Node value is "runtime only," which is exactly where the auctus-portal seed bug lived.
applies_to: [alt-ego, auctus, jarvis, general]
connects_to: [2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution, 2026-07-31-fail-closed-gates-over-llm-written-data, 2026-08-20-trusted-hop-client-ip-derivation, 2026-08-31-layered-limits-against-a-hard-external-quota, 2026-08-27-schema-code-drift-startup-assertions, 2026-08-17-nextjs-app-router-authorization-boundaries, owasp-top-10-2021, alt-ego, auctus-systems-and-ops, jarvis, supabase-rls, spec-code-drift]
---

VERIFY: three claims worth an adversarial pass before Kenneth writes code against them. **(1)** Alt. Ego's 2026-08-17 P1-2 is **unfixed as of 2026-09-08** — read from working-tree source: `server/routes/_auth.js:34` is still `(process.env.AUTH_MODE || 'dev')`, `assertAuthConfig()` at `:37-49` is still one `if (process.env.NODE_ENV === 'production')` block, and `grep -rn ALLOW_DEV_AUTH` over the repo (excluding `node_modules`) returns **zero hits**. **(2)** Ultron's reachability sentence — *"Render does not set `NODE_ENV=production` on a dashboard-created service"* — is **refuted** for Render's Node.js native runtime: Render's own default-environment-variables table lists `Node.js → NODE_ENV → production (runtime only)`. The same table says for Docker: *"Render does not provide additional environment variables on top of what's listed under All runtimes"* — so the finding stands for Docker services and for build-time commands, not for the native Node runtime at runtime. **(3)** Alt. Ego contains **nine** executable `NODE_ENV` branches across four files (plus two comment references), and **exactly one** of them (`credentials.js:189`) requires a second, independently named opt-in token.

---

# Fail-closed configuration design: gate on the thing, not on the label

## Mode

**concept** — this is a class Kenneth has now been bitten by four times across three surfaces, so the goal is retention and a structural fix, not another finding. It carries dossier density in two places: I read the actual guard sites out of both live repos rather than trusting the audit text, and I went to Node's and Render's own docs to test whether the *reachability* argument in the original P1 was even true. It turned out to be half wrong, which changes the fix.

## Answer

`if (NODE_ENV === 'production') { enforce }` is a **degraded-mode gate keyed on the absence of a string**. Absence is the cheapest thing in the universe to produce: an unset var, a typo, `Production`, a Docker image, a build-time script, a new platform. Saltzer and Schroeder named the defect in 1975 — *"A design or implementation mistake in a mechanism that gives explicit permission tends to fail by refusing permission, a safe situation, since it will be quickly detected. On the other hand, a design or implementation mistake in a mechanism that explicitly excludes access tends to fail by allowing access, a failure which may go unnoticed in normal use"* [1]. MITRE files it twice: CWE-636 *Not Failing Securely ('Failing Open')* [5] and CWE-1188 *Initialization of a Resource with an Insecure Default*, whose fix is literally *"explicitly initializing variables to secure values (e.g., setting `$authorized = false`)"* [6].

`NODE_ENV` is a uniquely bad predicate to hang this on, and the strongest evidence is from Node itself. Node's official learn doc opens with *"There is no difference between development and production in Node.js, i.e., there are no specific settings you need to apply to make Node.js work in a production configuration"* and its own section header is **"Why is NODE_ENV considered an antipattern?"** [2]. Node core assigns the variable no meaning at all. Whatever meaning it has was put there by a framework, a platform, or your own `if`. So a security control reading `NODE_ENV` is reading **a claim made by whoever launched the process** — the same category of evidence as `X-Forwarded-For`, and the same fix applies: *it is evidence only if something you control wrote it* [[2026-08-20-trusted-hop-client-ip-derivation]].

The correct shape is **two independent affirmatives for every degraded mode**: a *capability* check derived from the thing being protected (`usingDb()`, `process.env.VERCEL`, "is a DB URL configured"), **and** a named opt-in token in a closed vocabulary (`PORTAL_ALLOW_DB_SEED=1`, `ALLOW_DEV_AUTH=1`, `allow_insecure_no_token: true`). Never gate a degraded mode on the *absence* of anything. Kenneth already shipped this correctly twice — `scripts/seed.mjs` and `jarvis-voice`'s `allow_insecure_no_token` — and it is still missing on Alt. Ego, the bigger bet.

And the fourth-occurrence question has a specific answer that is **not** "add another guard." It recurs because the nine Alt. Ego guards are **correlated**: they read one variable, so they are one control with nine copies. The structural fix is to resolve the posture **once**, at boot, into a frozen object over a closed vocabulary, print it, and refuse to boot on an unrecognized value — then ban the raw variable from auth and script paths in CI. That converts a distributed convention into a single auditable object plus a mechanical check.

## How it works

### 1. The polarity error, stated as a table

Every degraded-mode gate is a predicate. What matters is not its accuracy but its behaviour when the predicate is *absent or wrong*:

| Guard shape | Var unset | Var typo'd (`Production`) | New platform / Docker | Build-time script |
|---|---|---|---|---|
| `if (NODE_ENV === 'production') enforce` | **degraded** | **degraded** | **degraded** | **degraded** |
| `if (NODE_ENV !== 'production') allowInsecure` | **insecure** | **insecure** | **insecure** | **insecure** |
| `if (!ALLOW_INSECURE) enforce` | enforce | enforce | enforce | enforce |
| `if (usingDb() && !ALLOW_DB_WRITE) refuse` | refuse | refuse | refuse | refuse |

Rows 1 and 2 are the same bug written two ways. Rows 3 and 4 are the same fix written two ways. The bug rate is identical across all four; only the **direction of the failure** differs, and that is the entire security property. NIST states it as a design principle rather than a coding rule — SA-8(23) *Secure Defaults*: *"the default configuration of a system … reflects a restrictive and conservative enforcement of security policy … follow[ing] a 'deny unless explicitly authorized' strategy"* [12]. SA-8(24) *Secure Failure and Recovery*: *"neither a failure in a system function or mechanism nor any recovery action in response to failure leads to a violation of security policy"* [12]. SC-24 *Fail in Known State* is the operational control: *"Fail to a [known state] for the following failures … while preserving [state information] in failure"* [11].

Worth one precision note, because the vocabulary is routinely swapped: CNSSI 4009-2022 defines **fail-safe** as *"a mode of termination … that prevents damage to specified system resources and system entities … (but the failure still might cause a security compromise)"* and **fail-secure** as *"a mode of termination … that prevents loss of secure state … (but the failure still might cause damage to some system resource)"* [10]. So what everyone including Saltzer calls "fail-safe defaults" is, in the formal vocabulary, **fail-secure**: you accept the loss of availability to preserve the security property. Say "fail-closed" and you skip the ambiguity.

### 2. Why `NODE_ENV` specifically, and where it is and isn't reliable

This is the part that is genuinely version- and platform-specific, and where I had to refute the original audit.

**Node core: zero semantics.** *"There is no difference between development and production in Node.js"* [2]. Node never sets it, never reads it, never validates it.

**Next.js: reliable at runtime, unreliable outside it.** *"If the environment variable `NODE_ENV` is unassigned, Next.js automatically assigns `development` when running the `next dev` command, or `production` for all other commands"* [3]. That is a real guarantee — but it is scoped to *Next.js commands*. `node scripts/seed.mjs` is not a Next.js command. **That gap is precisely the auctus-portal P1-1.** The same page also flags the build-time inlining trap: `NEXT_PUBLIC_` values are *"frozen with the value evaluated at build time"*, so a config value that looks like a runtime switch is actually baked into the client bundle — a second way a config field can be a document rather than a control.

**Render: set for native Node, *not* for Docker, and *not* at build time.** Verified verbatim from Render's default-env-var table [4]:

- All runtimes: `IS_PULL_REQUEST`, `RENDER`, `RENDER_*` — *"Unless otherwise noted, these environment variables are available at both build time and runtime."*
- **Docker: *"Render does not provide additional environment variables on top of what's listed under All runtimes."***
- **Node.js: `NODE_ENV` → `production` (runtime only)**

So Ultron's sentence — *"Render does not set `NODE_ENV=production` on a dashboard-created service"* — is **wrong for the native Node.js runtime**, which is what Alt. Ego runs (`render.yaml: startCommand: npm start`, `rootDir: server`). The live deploy is very likely enforcing today *whether or not `render.yaml` is used*.

That does **not** rescue the design; it relocates the exposure, and the relocation is instructive:

- A **Docker** service on Render gets no `NODE_ENV` — Render's own table says so.
- **Build-time** commands on Render get no `NODE_ENV` — "(runtime only)". A migration or seed run in `buildCommand` is the auctus-portal bug on a different box.
- `npm start` on a VPS, Fly, Railway, or a local box gets nothing (`server/package.json: "start": "node server.js"` — no `NODE_ENV=production` prefix, verified).
- And the load-bearing point: **the safety of Alt. Ego's entire auth posture currently rests on a row in a third-party vendor's default-variable table** — a value Kenneth does not set, does not test, and cannot version-pin. Render can change that table. `RENDER=true` is the platform fact Kenneth *could* key on if he wanted a platform predicate; `NODE_ENV` is a convention.

There is a cleaner way to say the whole thing, and it generalizes past this variable: **`NODE_ENV` describes the shell the process was launched in. A security control needs a predicate derived from the resource it protects.** The seed script's fixed comment says it as well as I could: *"GATE ON THE DESTINATION, NOT THE SHELL"* (`scripts/seed.mjs:29`).

### 3. The three questions that catch this before an audit does

For any guard you are about to write:

1. **What does this actually protect?** (a database, an identity, a credential, a spend path)
2. **Is the predicate derived from *that thing*, or from a *label about the context*?** `PORTAL_DB_URL is set` is derived from the destination. `NODE_ENV === 'production'` is a label. `process.env.VERCEL` is a label too, but it is a label the platform writes and the caller cannot — which is the distinction that made the auctus-portal P2-3 fix legitimate.
3. **Which way does it fail when the predicate is absent, misspelled, or wrong-cased?** If the answer is "the insecure branch," you have CWE-636 regardless of how correct the happy path is.

Ultron's own root-cause read from the 2026-08-29 career audit is the same sentence from a different angle: *"guards in this repo keep constraining the DESCRIPTION of a thing rather than the thing"* — `SUBMIT_RE` guarded a label not an element, `--url-contains` guarded a string not a host, the revolver class gate guarded a literal `'A'` not membership in an allowed set. `NODE_ENV` is that pattern applied to the deployment itself.

### 4. The allowlist half, because it is the same bug

The revolver class gate is worth separating out because it is the *dual* of the `NODE_ENV` shape. `if (cls === 'A') deny; else allow` is an **inverted denylist**: CWE-184 *Incomplete List of Disallowed Inputs*, whose mitigation is blunt — *"Do not rely exclusively on detecting disallowed inputs. There are too many variants … there is a high likelihood of missing some"* [8]. Three ungoverned lanes leaked Class A because they carried a class that simply wasn't `'A'`. The fix is membership in a positive set: `if (!ALLOWED_CLASSES.has(cls)) deny`. Note the second-order trap CWE-183 *Permissive List of Allowed Inputs* names: an allowlist that is *too broad* is its own weakness [7] — so a closed vocabulary needs an exhaustive match with a `never`-typed default, not a loose `includes`.

`NODE_ENV === 'production'` is structurally the same object: a denylist of exactly one element (`{everything that is not the literal 'production'}` is treated as safe-to-degrade), and every value outside it fails open.

### 5. Direction is a per-control decision, not a global one

The one place the "always fail closed" slogan is wrong, and Kenneth already has the counterexample shipped. auctus-portal's `rateLimit` carries an explicit **`failClosed` per-call-site option**: `adminLogin` sets it, because there the limiter *is* the authentication control and a DB outage must not hand out unlimited guesses; the client magic-link path deliberately stays fail-**open**, because there the limiter is anti-spam and a DB blip should not lock every client out of the portal. Both directions were verified against a simulated Postgres outage. That is the correct model — **the failure direction belongs to the control, decided by asking "what does an outage of my dependency hand the attacker?"** — and it is the strongest in-repo example of the reasoning.

The honest caveat recorded with that fix is the important part: **`failClosed` is inert on the file driver** (no DB to fail), so it only bites on the Postgres path. A control whose *effect* depends on the storage driver has a mode where it is a document, not a control — the same shape as `profile.yml`'s `submit_policy`, which names three tiers and has no code implementing any of them. Same class as `ratified_by_kenneth: false`: the day something reads it, a config field becomes a security boundary, and it needs an audit *before* that, not after.

### 6. Why this keeps recurring — the structural read

Four occurrences, three surfaces, fourteen months. The pattern is not carelessness. There are four compounding mechanisms:

**(a) Correlated predicates masquerading as defence in depth.** Alt. Ego has nine executable `NODE_ENV` branches across four files. Measured this pass:

| Site | Direction | Effect if `NODE_ENV` is unset |
|---|---|---|
| `_auth.js:38` (`assertAuthConfig` whole body) | adds requirement in prod | **boot guard is a no-op; `AUTH_MODE` default `'dev'` stands** |
| `_auth.js:154` (`requireAuth` dev branch 503) | adds requirement in prod | **`x-dev-user: <anything>` is the identity** |
| `server.js:61` (`DATABASE_URL` required) | adds requirement in prod | **silently serves the flat-file store** |
| `server.js:107` (CORS allowlist required) | adds requirement in prod | `*` or empty allowlist permitted at boot |
| `auth.js:41` (`APP_BASE_URL` required) | adds requirement in prod | **magic-link base derived from the `Host` header** |
| `server.js:228` (no-sign-in-method warning) | informational in prod | warning suppressed |
| `_mail.js:54` | opens degraded path when not prod | **live magic link printed to stdout** |
| `auth.js:431` (`emailReady`) | opens degraded path when not prod | `/api/auth/config` reports `email: true` when it isn't |
| `credentials.js:189` (`COMPLETION_PROOF_MODE`) | opens degraded path when not prod | **requires a second named token — the only correct one of the nine** |

Nine guards, one variable. Their joint failure probability equals their individual failure probability. When `_auth.js:154` was added as a belt-and-braces backstop for `_auth.js:38`, it read *the same variable* — so it adds zero independence. **That is the recurrence mechanism, and it is exactly what "copy the guard again" produces.** Compare `credentials.js:189`, which is a genuine 2-of-2 because `COMPLETION_PROOF_MODE=trust-client` is an independent affirmative.

**(b) The safe branch is the never-exercised branch.** Saltzer's economy-of-mechanism paragraph says why this class survives review: *"design and implementation errors that result in unwanted access paths will not be noticed during normal use (since normal use usually does not include attempts to exercise improper access paths)"* [1]. Kenneth runs the *degraded* branch every day on his laptop. The strict branch runs only in prod, where nobody exercises the transition. So the code path that is well-tested is the insecure one, and the transition between them is tested never.

**(c) The guard is written by the person who wants the escape hatch.** Every one of the four occurrences was authored while building a local convenience: dev identity without a login, a seed script for UI review, a tokenless localhost channel, a default org so a query would run. The developer's incentive at authoring time is "let me through," and `NODE_ENV` is the cheapest string that satisfies it.

**(d) There is no mechanical check.** Every occurrence was caught by an audit — a human-in-the-loop review that costs a dispatch and fires on a surface Kenneth happens to ask about. Nothing in CI has ever failed on this class. That is the actual reason it reached four.

### 7. The structural fix, in leverage order

Not another copied guard. Five mechanisms, and only the last one closes the loop.

**(i) Gate on the destination or capability, never the label.** Already shipped in `scripts/seed.mjs`. The general form: derive the predicate from the resource. Destination writes → is a real DB URL configured. Trust-a-header → is the platform that strips it actually in front (`process.env.VERCEL`). Identity → is a signing secret present and long enough.

**(ii) Resolve the posture ONCE, at boot, into a frozen object.** This is the direct answer to nine copies of one predicate. One module exports a sealed result:

```js
// posture.js — the ONLY place NODE_ENV or AUTH_MODE is read.
const MODES = new Set(['neon', 'supabase', 'dev']);
const mode = (process.env.AUTH_MODE || '').toLowerCase();
if (!MODES.has(mode)) throw new Error(`AUTH_MODE must be one of ${[...MODES].join('|')} — got ${JSON.stringify(mode)}`);
if (mode === 'dev' && process.env.ALLOW_DEV_AUTH !== '1')
  throw new Error('AUTH_MODE=dev requires ALLOW_DEV_AUTH=1. Refusing to boot with header identity.');
export const posture = Object.freeze({ mode, devIdentity: mode === 'dev', store: process.env.DATABASE_URL ? 'postgres' : 'file' });
```

Every call site then reads `posture.devIdentity`, not `process.env`. The vocabulary is closed and exhaustive (in TS, the default branch takes a `never`, so adding a mode without handling it is a compile error). Nine distributed conventions become one auditable object. This is the same move as the shared comparator in `lib/leadOrder.mjs`: one implementation, not N copies that drift.

**(iii) Two independent affirmatives for every degraded mode.** A capability check the caller cannot forge, AND a named opt-in token. `usingDb() && PORTAL_ALLOW_DB_SEED !== '1'` → refuse. `mode === 'dev' && ALLOW_DEV_AUTH !== '1'` → refuse. `!token && !allow_insecure_no_token` → refuse to start. Never `if (!isProd) allowInsecure`.

**(iv) Print the resolved posture at boot and fail on unknown values.** This is the config-layer twin of [[2026-08-27-schema-code-drift-startup-assertions]]: the app asserts against the *reality it will serve*, not against a label upstream. A boot line reading `posture: mode=neon store=postgres devIdentity=false trustProxyHops=1` turns a silent downgrade into something visible in the first ten lines of a deploy log. Note that Alt. Ego's current boot logs `Data: flat-file (local dev fallback)` and print **no line at all about AUTH_MODE** — the loudest failure is the one that doesn't announce itself.

**(v) A CI rule banning the raw variable on security paths.** The only mechanism that catches occurrence #5 before Ultron does. A grep gate is enough: fail the build on `NODE_ENV` appearing anywhere under `server/routes/`, `lib/auth*`, or `scripts/`, with an allowlist of reviewed exceptions carrying a comment. Costs nothing, runs every commit, and is Class C — no model. OWASP A05:2021's prevention list ends on exactly this: *"an automated process to verify the effectiveness of the configurations and settings in all environments"* [9]. Note the failure mode this must avoid — a gate that structurally cannot fail is not a gate ([[2026-08-25-regression-tests-that-can-fail]]); write it so that reverting the seed fix turns CI red, then confirm it does.

## How this applies to Kenneth's stack

### Alt. Ego — the live one, and the bigger bet

The 2026-08-17 P1-2 is **not fixed** three weeks later. Working-tree state, read this pass:

- `server/routes/_auth.js:34` — `const AUTH_MODE = (process.env.AUTH_MODE || 'dev').toLowerCase();` The insecure mode is the **default**.
- `server/routes/_auth.js:37-49` — `assertAuthConfig()` is one `if (process.env.NODE_ENV === 'production')` block. Outside prod it asserts nothing.
- `ALLOW_DEV_AUTH` — **zero occurrences** in the repo.
- `server/routes/_auth.js:154` — the added `requireAuth` backstop reads the same variable, so it fails at the same instant as the guard it backs up.

What the platform check changes: on Render's Node native runtime, `NODE_ENV=production` is set regardless of `render.yaml` [4], so the *live* service is probably enforcing. That downgrades the urgency and it does **not** downgrade the fix, for three reasons. First, an audit's job is not to confirm the current deploy is lucky. Second, the three exposed paths are real and near: a Docker deploy on Render (Render's table: no extra vars), any build-time script (Render: "runtime only"), and `npm start` anywhere else. Third — and this is the argument that should land — **the security posture of your biggest bet currently depends on a row in a vendor's default-variable table that you do not set, do not test, and cannot pin.** That is not a boundary you own.

Ship mechanism (ii) + (iii): one `posture.js`, `AUTH_MODE` with no implicit default, `ALLOW_DEV_AUTH=1` required for header identity, and move the `DATABASE_URL` check from `NODE_ENV === 'production'` to `posture.mode === 'neon'` — a Neon-mode server running on flat files is a contradiction and should refuse to boot. Effort is XS; it has been XS for three weeks.

Two Alt. Ego specifics that raise the stakes above the original write-up:

**The flat-file fallback is the null-tenant bug wearing a different hat.** `_db.js:30` — `export const dbEnabled = !!DATABASE_URL`. When it's false, every route silently uses a different datastore, and downstream code cannot distinguish "we meant flat file" from "the connection string went missing." That is exactly the failure [[2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution]] identified in `resolveOrgId`: **the fallback occupies the same value space as the legitimate case, so the information "configuration failed" is destroyed at the boundary and no downstream check can recover it.** Same structural defect, different resource. It should be `posture.store`, resolved once, asserted against `posture.mode`, and printed.

**Since 2026-08-17 Alt. Ego is on Neon with a self-hosted auth seam and no RLS — the connection string IS the boundary.** There is no database-level net under an app-level mistake. On Supabase, a blown app check still hits RLS ([[supabase-rls]]). Here, `x-dev-user: victim` reaching `requireAuth`'s dev branch reads and writes that user's full persona record with nothing below it. That raises every guard on this surface from defence-in-depth to sole control, and it is also why the [[2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution]] finding matters here: Neon runs stock Postgres RLS, so the net is available — it is just not installed.

### Auctus portal — where the pattern was gotten right, twice

Both 2026-08-23 fixes are in the working tree, verified:

- `scripts/seed.mjs:44` — `if (usingDb() && process.env.PORTAL_ALLOW_DB_SEED !== "1")` → refuse. Gate on the destination, opt-in token for the degraded mode. This is the reference implementation; the comment block above it is worth keeping verbatim as in-repo doctrine.
- `scripts/db-import.mjs:41-48` — refuses demo records unless `--allow-demo`. Positive opt-in, loud refusal.

Two residuals worth knowing, neither a finding:

`lib/urls.ts:19` (`baseUrl` throws if `PORTAL_BASE_URL` unset **and** `NODE_ENV === "production"`) and `lib/deliver.ts:34` (logs the magic link when not production) are both `NODE_ENV`-keyed — but they sit on the Next.js runtime, where Next *does* guarantee the value for every non-`next dev` command [3]. I checked whether any `scripts/*.mjs` imports them; **none does** (they use `scripts/lib.mjs` and their own base derivation, and `PORTAL_BASE_URL` is present in `.env.local`). So the Next-runtime `NODE_ENV` uses are defensible *because of a documented framework guarantee*, and that guarantee should be written in a comment next to them — otherwise the next reader copies the shape into a `.mjs` script and reopens P1-1.

The trusted-hop fix is also in the tree and is the model for "label written by something you control": `lib/deliver.ts:191-194` — `const ON_VERCEL = !!process.env.VERCEL`, hops defaulting to `1` on Vercel and **`0` off it**, where `:247` `if (TRUSTED_PROXY_HOPS < 1) return "local"` means no forwarding header is evidence at all. Stricter off-platform, not weaker. That is what a correct platform predicate looks like, and it is the pattern Alt. Ego's `AUTH_MODE` still needs.

Keep the `rateLimit({ failClosed })` per-call-site design and keep the caveat with it: it is inert on the file driver. When the portal is on Postgres, `adminLogin` fails closed; on the file-driver / one-long-lived-box mode the README supports, that protection does not exist. Write that in the README next to the file-driver instructions, because a reader who sees `failClosed: true` in the code will assume it holds in both modes.

### JARVIS — the exemplar and the two open ones

`jarvis-voice` already ships the right shape: `allow_insecure_no_token: false` in `config.example.yaml:358` and `config.yaml:406`, typed at `config.py:198`, defaulted false at `config.py:494`, threaded through `http_channel.py:70`. That converted "forgot the token" from *silently wide open* to *won't start*. **Use this as the in-repo reference when writing Alt. Ego's `posture.js`** — it is the same pattern, already reviewed, already living in the repo.

Two still open:

- **The revolver class gate** — guarded the literal `'A'` rather than membership in an allowed set (CWE-184 [8]); three ungoverned lanes were already leaking Class A. Fold it into the same doctrine: closed vocabulary, positive membership, exhaustive match. It is staged pending Ultron's audit; it should not go live with a denylist-shaped gate.
- **`profile.yml`'s `submit_policy`** — names tiers that no code implements. It is the mirror image of the `NODE_ENV` problem: `NODE_ENV` is a value that looks like a label and gates security; `submit_policy` is a value that looks like a gate and gates nothing. Both are resolved by the same discipline — **every config field is either read by code that fails closed on an unrecognized value, or it is deleted.** The `NEXT_PUBLIC_` build-time inlining trap [3] is the third member of that family: a field that reads like a runtime switch and is actually frozen at build.

One cross-cutting note: [[2026-08-31-layered-limits-against-a-hard-external-quota]] argued for layering limits so no single counter is the whole control. The same argument applies here with a sharper edge — **layers only count if they are independent.** Nine guards on one env var are one layer with nine names.

## How this connects to the wiki

- **Strengthens:** [[2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution]] — the "sentinel occupies the same value space, so the failure is destroyed at the boundary" argument applies verbatim to Alt. Ego's `dbEnabled` flat-file fallback and to `NODE_ENV`'s unset case. Same defect, three resources.
- **Strengthens:** [[2026-07-31-fail-closed-gates-over-llm-written-data]] — that brief established *polarity over coverage* for LLM-written data; this one shows the identical polarity error over operator-written config, and that the answer is the same (closed vocabulary, positive assertion).
- **Strengthens:** [[2026-08-20-trusted-hop-client-ip-derivation]] — its durable rule (*a header is evidence only if something you control wrote it*) generalizes to env vars. `process.env.VERCEL` passes that test; `NODE_ENV` does not; `RENDER=true` would.
- **Strengthens:** [[2026-08-27-schema-code-drift-startup-assertions]] — the boot-time posture assertion is the config-layer instance of "assert against the reality you will serve, not against a label upstream."
- **Strengthens:** [[2026-08-31-layered-limits-against-a-hard-external-quota]] — with the correction that layers must be *independent*; correlated layers are one layer.
- **Contradicts:** [[2026-08-17-alt-ego-neon-auth]] (Ultron, P1-2) — the reachability sentence *"Render does not set `NODE_ENV=production` on a dashboard-created service"* is refuted for Render's Node.js native runtime by Render's own default-variable table [4]. The finding's severity and fix are unchanged; the *exposure surface* moves to Docker services, build-time commands, and non-Render hosts. Worth appending as a correction rather than a supersede.
- **Relates:** [[2026-08-17-nextjs-app-router-authorization-boundaries]] — the `NEXT_PUBLIC_` build-time inlining rule [3] belongs alongside the server/client boundary material there; a "runtime config" that is actually frozen at build is a boundary violation of the same family.
- **New page worth writing:** [[fail-closed-configuration-design]] — the doctrine page: gate on the destination not the shell, two independent affirmatives per degraded mode, resolve posture once into a frozen object, closed vocabulary with an exhaustive match, and the CI ban. Should carry the running occurrence count (now four) so the fifth is recognized on sight.
- **New page worth writing:** [[config-fields-that-are-documents-not-controls]] — `submit_policy`, `ratified_by_kenneth: false`, `failClosed` on the file driver, `NEXT_PUBLIC_` frozen at build. Small page, high recurrence.

## Where we're uncertain

- **Render's Docker scoping is inferred from placement, not from an explicit sentence.** The page says under Docker *"Render does not provide additional environment variables on top of what's listed under All runtimes,"* and `NODE_ENV` is listed under Node.js, not All runtimes. That reads unambiguously, but I did not deploy a Docker service to Render to confirm empirically. **(inference from primary docs, not measured.)**
- **I did not verify the live Alt. Ego service's actual `NODE_ENV`.** The claim that the deploy is currently enforcing rests on Render's documented default plus `render.yaml`. A one-line check settles it: hit a route with `x-dev-user` set and no bearer, and confirm a 401/503 rather than a persona record. Do that from a shell, not from an agent.
- **Fly, Railway, and Docker-on-anything were not checked** for whether they set `NODE_ENV`. The general claim (Node core sets nothing [2]) holds regardless; the per-platform claim is verified only for Render and Next.js.
- **ASVS numbering has moved.** Configuration was **V14** in ASVS 4.0.3 and is **V13** in ASVS 5.0 [13][14]. Anything in the vault citing "ASVS V14 (Configuration)" is on 4.0.3 numbering; V14 in 5.0 is Data Protection. Minor, but it is a live example of the "security advice rots, cite the version" rule.
- **ASVS has no requirement that names this exact defect.** The nearest are the V13 chapter statement (*"The application's default configuration must be secure for use on the Internet"*) and 13.4.2 (*"debug modes are disabled for all components in production environments"*) [13]. Neither says "do not key your control on the environment name." The binding primary sources for that are CWE-636/1188 [5][6] and NIST SA-8(23)/(24) [12], not ASVS.
- **A05:2021's mapped CWE list does not include CWE-636 or CWE-1188** [9] — it maps CWE-2, 11, 13, 15, 16, 260, 315, 520, 526, 537, 541, 547, 611, 614, 756, 776, 942, 1004, 1032, 1174. So "this is A05" is a reasonable *thematic* placement, not a CWE-mapping-backed one. Use CWE-636 as the load-bearing citation; A05 is context.
- **I did not re-read the Rev Engine `resolveOrgId` source this pass** — a repo-wide grep for `resolveOrgId`/`DEFAULT_ORG_ID` timed out and a targeted grep across `bin/`, `areas/`, and `jarvis-ui/apps` returned nothing, so it lives outside the JARVIS tree. Whether Ultron's throw-on-null fix actually landed is **unverified**; treat the null-tenant occurrence as "diagnosed," not "closed," until someone reads the file.

## If Kenneth wants to push further

1. **Write the CI grep gate first, before fixing Alt. Ego.** It is twenty minutes, it is Class C, and it is the only mechanism in this brief that prevents occurrence #5. Then fix Alt. Ego and watch the gate go red on the pre-fix commit — a gate that has never failed is not known to work ([[2026-08-25-regression-tests-that-can-fail]]).
2. **Run a posture inventory across all four surfaces** — Alt. Ego, auctus-portal, jarvis-voice, PropSignal — answering one question per config-reading branch: *what resource does this protect, and is the predicate derived from that resource?* The nine-row Alt. Ego table above is the format. That inventory is the raw material for the [[fail-closed-configuration-design]] page and would probably surface the fifth occurrence before an audit does.

## Sources

Accessed 2026-09-08. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **Saltzer, J. H. & Schroeder, M. D., "The Protection of Information in Computer Systems," Proc. IEEE 63(9), Sept 1975 — §I.A.3 "Basic Principles."** https://web.mit.edu/Saltzer/www/publications/protection/Basic.html — the canonical fail-safe-defaults paragraph, quoted verbatim; also the economy-of-mechanism note on why insecure paths go unexercised. Tier: **primary**.
2. **Node.js official docs, "Node.js, the difference between development and production."** https://nodejs.org/en/learn/getting-started/nodejs-the-difference-between-development-and-production — Node core assigns `NODE_ENV` no meaning; contains the section header "Why is NODE_ENV considered an antipattern?" The strongest single citation that this variable is not a boundary. Tier: **primary**.
3. **Next.js docs, "How to use environment variables in Next.js" (v16.3.4, page lastUpdated 2026-08-25).** https://nextjs.org/docs/app/guides/environment-variables — `NODE_ENV` auto-assigned `development` for `next dev`, `production` for all other Next commands; allowed values are exactly `production|development|test`; `NEXT_PUBLIC_` values are "frozen with the value evaluated at build time." Tier: **primary**.
4. **Render docs, "Environment Variables" — default environment variables table.** https://render.com/docs/environment-variables — "Unless otherwise noted, these environment variables are available at both build time and runtime"; Docker: "Render does not provide additional environment variables on top of what's listed under All runtimes"; Node.js: `NODE_ENV` → `production` (runtime only). The source that refutes the original audit's reachability premise. Tier: **primary**.
5. **CWE-636: Not Failing Securely ('Failing Open').** https://cwe.mitre.org/data/definitions/636.html — "its design requires it to fall back to a state that is less secure than other options"; parent CWE-657 Violation of Secure Design Principles, i.e. classified as a design defect. Tier: **primary**.
6. **CWE-1188: Initialization of a Resource with an Insecure Default.** https://cwe.mitre.org/data/definitions/1188.html — the `AUTH_MODE || 'dev'` shape exactly; fix is explicit initialization to the secure value. Tier: **primary**.
7. **CWE-183: Permissive List of Allowed Inputs.** https://cwe.mitre.org/data/definitions/183.html — the second-order trap: an allowlist that is too broad is itself a weakness. Tier: **primary**.
8. **CWE-184: Incomplete List of Disallowed Inputs.** https://cwe.mitre.org/data/definitions/184.html — "there is a high likelihood of missing some variants"; the revolver class gate's defect. Tier: **primary**.
9. **OWASP Top 10 A05:2021 – Security Misconfiguration.** https://owasp.org/Top10/2021/A05_2021-Security_Misconfiguration/index.html — 90% of apps tested, 4.51% average incidence, 208k occurrences; prevention list ends on automated verification of configuration across all environments. Note its 20 mapped CWEs exclude 636 and 1188. Tier: **primary**.
10. **NIST CSRC Glossary, "fail safe" and "fail secure" (CNSSI 4009-2022, from IETF RFC 4949 Ver 2).** https://csrc.nist.gov/glossary/term/fail_safe · https://csrc.nist.gov/glossary/term/fail_secure — the formal distinction: fail-safe prevents damage but may compromise security; fail-secure preserves secure state but may damage resources. Tier: **primary**.
11. **NIST SP 800-53 Rev. 5, SC-24 "Fail in Known State"** (read from the OSCAL catalog JSON, usnistgov/oscal-content). https://raw.githubusercontent.com/usnistgov/oscal-content/main/nist.gov/SP800-53/rev5/json/NIST_SP-800-53_rev5_catalog.json — statement and guidance quoted; also SC-7(18) "Fail Secure." Tier: **primary**.
12. **NIST SP 800-53 Rev. 5, SA-8(23) "Secure Defaults" and SA-8(24) "Secure Failure and Recovery"** (same OSCAL catalog) — "deny unless explicitly authorized"; "neither a failure … nor any recovery action … leads to a violation of security policy." The two controls that name this class directly. Tier: **primary**.
13. **OWASP ASVS 5.0, V13 Configuration.** https://raw.githubusercontent.com/OWASP/ASVS/master/5.0/en/0x22-V13-Configuration.md — "The application's default configuration must be secure for use on the Internet"; 13.4.2 debug modes disabled in production; 13.2.3 no default credentials. Tier: **primary**.
14. **OWASP ASVS 4.0.3, V14 Configuration.** https://raw.githubusercontent.com/OWASP/ASVS/v4.0.3/4.0/en/0x22-V14-Config.md — "Configuration of the application out of the box should be safe to be on the Internet." Cited to document the 4.0→5.0 renumbering. Tier: **primary**.
15. **Alt. Ego working tree, read 2026-09-08** — `server/routes/_auth.js:34,37-49,95-99,150-160`; `server/server.js:50-75,103-120,222-240`; `server/routes/auth.js:41,431`; `server/routes/credentials.js:189`; `server/routes/_mail.js:54`; `server/routes/_db.js:30`; `server/package.json`; `render.yaml:35-60`. All nine `NODE_ENV` sites and the zero-hit `ALLOW_DEV_AUTH` grep measured here. Tier: **primary (source)**.
16. **auctus-portal working tree, read 2026-09-08** — `scripts/seed.mjs:27-52`; `scripts/db-import.mjs:34-48`; `lib/deliver.ts:34,187-194,247,265-275`; `lib/urls.ts:15-27`; `scripts/magic-link.mjs`; `.env.local` key names only. Confirms both 2026-08-23 fixes and the `ON_VERCEL` / hops-default-0 remediation landed. Tier: **primary (source)**.
17. **jarvis-voice working tree, read 2026-09-08** — `config.example.yaml:358`, `config.yaml:406`, `jarvis_voice/config.py:198,494`, `jarvis_voice/http_channel.py:70`. Confirms `allow_insecure_no_token` shipped as the explicit-opt-in reference implementation. Tier: **primary (source)**.
18. **Ultron audit briefs (internal).** `wiki/raw/agents/ultron/2026-08-17-alt-ego-neon-auth.md` (P1-2, P1-3), `2026-08-23-auctus-portal-payments-signing.md` (P1-1), `2026-06-22-jarvis-http-text-channel.md` (P0-1), `2026-08-29-career-cdp-attach-surface.md` (root-cause read). Tier: **primary (internal audit)**.

### Triangulation notes

- **"`NODE_ENV` carries no security semantics and is not a boundary"**: triangulated across [2] (Node core defines nothing, calls the pattern an antipattern), [5]+[6] (MITRE classifies the resulting shape as a design defect twice over), and [12] (NIST SA-8(23) requires deny-unless-explicitly-authorized as the default configuration). All three converge; none disagrees. The in-repo evidence [15][16] shows the same predicate failing in two directions on two different runtimes.
- **"Render's default table refutes Ultron's reachability sentence"**: single-source by nature — Render's own docs are the only authority on Render's defaults [4]. I did not deploy to confirm empirically, so the refutation is **confirmed against the vendor's documentation and unverified against a live service**. Because it *reduces* the urgency of a finding, it should not be allowed to reduce it: the fix stands on [1][5][6][12] independent of any platform's defaults.
- **"Nine correlated guards, one variable"**: measured directly from the Alt. Ego working tree [15], not inherited from the audit text — per les-00004, the audit's count was re-derived rather than cited, and the current number (nine executable, plus two comment references) differs from what a reader of the 2026-08-17 brief would assume, because `_auth.js:154` was added *after* it.

Save to: JARVIS/wiki/raw/agents/vision/2026-09-08-fail-closed-configuration-design.md — ready to /ingest after save.
