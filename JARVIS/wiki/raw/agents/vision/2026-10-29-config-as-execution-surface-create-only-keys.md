---
agent: vision
query: Configuration as an execution surface - how creating a new env var (NODE_OPTIONS, npm_config_* / .npmrc, enabled-when-present app flags) becomes code execution or auth bypass, and why create-only semantics don't make a key safe
date: 2026-10-29
mode: concept
domain: secure-coding
top_finding: Create-only protects the values that already exist; it says nothing about what a NEW key means to the programs that read it. jarvis-mcp-vercel's N-2 fix is shipped and green (control-key denylist on every target, empty production allowlist, value shown to the approver; selftest 52/0 today), but a name-pattern denylist fails open on app-semantic switches - AUTH_MODE, SUPABASE_JWT_SECRET and CRON_SECRET all pass it on preview/development - and the HKCU VERCEL_TOKEN that bypasses the MCP entirely is still PRESENT.
applies_to: [jarvis, alt-ego, auctus]
connects_to: [jarvis, alt-ego, auctus-systems-and-ops, 2026-10-22-overwrite-as-delete-secret-stores, 2026-09-18-allowlist-vs-denylist-fail-direction, 2026-10-21-ambient-authority-vs-capability-scoping, 2026-10-26-fail-open-guard-hooks-onfailure, 2026-09-22-least-privilege-secret-loading-in-process]
---

# Configuration as an execution surface

VERIFY: Gap A's reach - which Vercel projects on the alt-ego team actually read AUTH_MODE, ADMIN_TOKEN or SUPABASE_JWT_SECRET. That one fact moves Gap A from latent to live.

## Mode

concept - one class of technique, grounded in a live Ultron finding (2026-10-19, P1, N-2) and re-verified against the shipped code today. Not a dossier on one CVE.

## Answer

An environment variable name is an instruction to every program that reads it, and some of those readers run before your code does. "Create-only" (no overwrite, no delete) protects the values that already exist; it puts no constraint on what a *new* key means. Three classes turn "add a key" into an attack. (1) **Toolchain control keys**: Node reads `NODE_OPTIONS` as extra command-line options for every node process, including module preloading, and npm reads `npm_config_*` as configuration. A new key of this kind changes what code the build and runtime load, with every secret already in `process.env`. (2) **App switches that are "on when present"**: code where an absent key means "off" (Alt. Ego's `ADMIN_TOKEN` guard returns 503), so whoever creates the key turns the feature on *and* picks its credential. (3) **Approver blindness**: the key name looks harmless; the value is the payload. The structural fix is an **allowlist of keys the app owns** (fail-closed), with a name-pattern denylist only as a backstop. Class 1 can be listed by prefix; class 2 can't, because only the app knows which of its keys are switches.

Where Kenneth stands today: Ultron's N-2 fix shipped and passes (52/0). When I ran the shipped denylist against switch names from Alt. Ego's own code and ledger, 7 of 7 passed it on preview/development. The larger residual is the carried P1-3: the ambient `HKCU VERCEL_TOKEN` is still present, and it reaches the Vercel env API without going through any of these checks.

## How it works

### 1. The readers decide the risk, not the value

- **Node.js.** `NODE_OPTIONS` is "a space-separated list of command-line options" that every node process picks up (added in v8.0.0). The docs' own examples use `--require` to preload a file [1]. Every `next build`, every npm script and every Node serverless function is a node process. A preload runs before application code, so an app-level guard never sees it. Node limits `NODE_OPTIONS` to an allowlist of flags [1], but preloading is on that allowlist on purpose, because it's the documented use.
- **npm.** npm treats environment variables that start with `npm_config_` as configuration [2] *(not re-fetched this run; the doc fetch timed out, and Ultron's 2026-10-19 brief relies on it)*. Registry and install behavior are config keys, so one new env key changes where the build pulls dependencies from. That supply-chain path needs no write to the repo.
- **The same shape elsewhere**: dynamic-linker preload variables, shell startup variables (`BASH_ENV`), interpreter path variables (`PYTHONPATH`), git command variables. Kenneth's denylist already names all of these (`lib/shape.mjs:254-259`). CWE files the class as CWE-15, External Control of System or Configuration Setting [3].
- **Why `sensitive` secrets don't help.** Vercel's `sensitive` type blocks reading a value back through the API. The value is still decrypted into the build and runtime environment so the app can use it [4]. A preloaded module runs in that same process.

### 2. Off-when-absent is a grant waiting to happen

- **The pattern:** `if (!process.env.X) disable(); else require(input === process.env.X)`. It fails closed for an operator who never sets X. It is open to anyone who can create X with a value they know: one write both enables the feature and chooses its credential.
- **Mode switches:** `AUTH_MODE` picks which identity path runs. The ledger has an open P2 on Alt. Ego's legacy `AUTH_MODE=supabase` branch, which verifies an HS256 JWT against `SUPABASE_JWT_SECRET` with no user re-read, no epoch check and no disabled check [6]. Creating both keys, the mode plus a secret the creator knows, is a token-forging path. *(inference: the code path comes from the ledger; how far it reaches depends on which deployment reads those keys, see uncertainty.)*
- **Comparing against an unset value:** a cron or webhook check that compares a header to a string built from an unset variable is really comparing against a constant. *(inference: a common pattern, not checked in Kenneth's code this run.)*

### 3. Create-only answers a different question

- Create-only and compare-and-set (the 2026-10-22 brief [7]) stop an existing value from being destroyed. That's the right fix for overwrite-as-delete. It says nothing about new names. Ultron rejected the 2026-10-19 deviation "every write prompts and overwrite is impossible" for exactly this reason [4].
- **The approval prompt is part of the control.** If it shows only the key, the approver is judging the harmless half. The 2026-10-19 hook withheld the value. The hook now shows it (`vercel-write-gate.py:44-45`) [5].

### 4. Denylist vs allowlist in practice

- **The name-pattern denylist (shipped):** it blocks class 1 by prefix and catches part of class 2 by keyword (`ADMIN|BYPASS|DEBUG|SKIP_AUTH|DISABLE_AUTH|AUTH_DISABLED|INSECURE`). Any switch not spelled with those words gets through. The 2026-09-18 brief's rule applies: when a denylist fails, it fails toward "allow" [8].
- **The allowlist (shipped for production only):** `VERCEL_PROD_ENV_KEYS`, empty by default, so no production key can be created from the MCP. This one fails closed.
- **The right shape:** a per-project allowlist, declared by the app (ideally generated from the app's env schema so the two can't drift), applied to **every** target. Keep the denylist as a second layer for toolchain keys.

## How this applies to Kenneth's stack

### JARVIS: jarvis-mcp-vercel (the surface Ultron flagged, P1 N-2)

Verified this run by reading the source and running the test:

- **Shipped:** `controlKeyReason` refuses runtime, toolchain, platform and admin-keyword keys on every target (`lib/shape.mjs:246-264`). set_env calls it first (`index.mjs:588-589`). Production is refused unless the key is in `VERCEL_PROD_ENV_KEYS` (`index.mjs:590-592`; empty means none). The key shape `^[A-Za-z_][A-Za-z0-9_]*$` is enforced (`index.mjs:573`), so whitespace and punctuation variants can't slip past the anchored patterns. The hook shows the value (`vercel-write-gate.py:44-45`). The hook entry carries `onFailure: "block"` (`.claude/settings.json:122`). `node selftest.mjs`: **52 passed, 0 failed** (2026-10-29), including the N-2 cases at `selftest.mjs:368-381`.
- **Gap A (P2; how far it reaches is unverified).** I ran `controlKeyReason` against switch names that appear in Kenneth's code or ledger. **Allowed:** `AUTH_MODE`, `SUPABASE_JWT_SECRET`, `CRON_SECRET`, `ALLOW_SIGNUPS`, `MAINTENANCE_MODE`, `OPERATOR_EMAILS`, `SEED_ON_BOOT`. **Refused:** `NODE_OPTIONS`, `npm_config_registry`, and `NEXT_PUBLIC_ADMIN_URL` (an over-block, harmless). Preview and development builds run with preview secrets, so on those targets the denylist is the only wall. The selftest's own "allowed" case (`FEATURE_FLAG_X`) is the class this gap describes. **Fix:** a per-project allowlist on every target, with the denylist kept as layer two. Then add selftest cases for `AUTH_MODE`, `SUPABASE_JWT_SECRET` and `CRON_SECRET`, so the test proves the class rather than the list. Effort S.
- **Gap B (P1, carried from Ultron P1-3, verified present today).** `HKCU VERCEL_TOKEN` is **PRESENT**, and `.mcp.json` still passes `${VERCEL_TOKEN}` (there is no `VERCEL_TOKEN_FILE`). Every check above lives inside the MCP server. A Bash-capable agent in bypass mode can use the token against the Vercel API directly, and none of them run. Per les-00029 this outranks Gap A: rank on the credential's reach, not on the tool fix. For context: `VERCEL_WRITE_PROJECTS` isn't set in `.mcp.json`, so the MCP has no writable project today. The token does.
- **What to do, in order:** (1) close P1-3: file-held token, delete the HKCU var, revoke the old token. Kenneth has to do this by hand. (2) Move set_env from the denylist to a per-project allowlist. (3) Add the class-2 selftest cases.

### Alt. Ego

- **`ADMIN_TOKEN` guard** (`server/routes/_admin-guard.js`, per Ultron 2026-10-19; not re-read this run): absent means 503. That's correct when the key was never set, but the switch's safety now depends on who can create env keys on that deployment, not on the code.
- **The `AUTH_MODE` legacy branch** (ledger 2026-08-17 P2-3, open): a config switch that changes the identity path. The clean fix is to delete the branch, not to guard it, so no key value can select it. Until then it's a class-2 key the Vercel denylist lets through.
- **Reach caveat:** les-00021 notes that Alt. Ego's server runs on Render. This run did not verify whether any Vercel project on the alt-ego team reads `AUTH_MODE`, `ADMIN_TOKEN` or `SUPABASE_JWT_SECRET`. That's the VERIFY line above.

### Auctus

- auctus-portal is off the MCP allowlist (Ultron C4), but the ambient token reaches it (P1-3). Its admin key is the same class. What keeps a short, newly created key from working there is the `ADMIN_KEY_MIN_LENGTH` floor (ledger 2026-08-17).
- Streamlit client deliverables read config from `STREAMLIT_*` environment variables *(unverified this run; check the docs before relying on it)*. On any client host where someone else can set env, the XSRF and CORS toggles are class-2 keys.

### The review question for any new feature

For every `process.env.X` or `os.environ["X"]` read, ask: **what happens if X goes from absent to present with a value I didn't choose?** If the answer is "a feature turns on" or "a different auth path runs", X is a control key. Either delete the switch, or make its existence a deploy-time decision (an allowlist), never a runtime env edit.

## How this connects to the wiki

- Strengthens: `[[jarvis]]`: the Vercel write lane's remaining walls, and the one credential that skips them.
- Strengthens: `[[alt-ego]]`: `AUTH_MODE` and `ADMIN_TOKEN` are class-2 control keys, and deleting the legacy branch beats guarding it.
- Strengthens: `[[auctus-systems-and-ops]]`: the ambient token still reaches auctus-portal's env.
- Strengthens: `[[2026-10-22-overwrite-as-delete-secret-stores]]`: create-only closed the overwrite half; this brief covers the creation half.
- Strengthens: `[[2026-09-18-allowlist-vs-denylist-fail-direction]]`: a live instance, where the shipped denylist let all 7 app switch names tested through.
- Strengthens: `[[2026-10-21-ambient-authority-vs-capability-scoping]]`: the HKCU token is the ambient authority that bypasses every per-tool check here.
- Strengthens: `[[2026-10-26-fail-open-guard-hooks-onfailure]]`: `onFailure: "block"` verified on the vercel hook entry.
- New page worth writing: `[[configuration-as-execution-surface]]`: the three classes plus the absent-to-present review question.
- New page worth writing: `[[env-schema-as-allowlist]]`: generate a deploy allowlist from the app's env schema so the allowlist and the code that reads env can't drift.

## Where we're uncertain

- **The npm `npm_config_*` behavior** wasn't re-fetched this run (timeout). It rests on Ultron 2026-10-19 and npm's documented config sources. Needs a primary re-check against the npm v10/v11 docs.
- **Vercel decrypting `sensitive` vars into build and runtime** comes from Ultron 2026-10-19, not re-fetched from Vercel's docs this run.
- **How far Gap A reaches** depends on which Vercel projects read the allowed switch names. Not checked: the Alt. Ego source path wasn't located within this run's budget (the filesystem search timed out).
- **The NODE_OPTIONS allowlist** was checked only in the current Node docs, not against the Node version in Vercel's build image.
- **The Streamlit env-to-config mapping** is from memory and unverified.
- External primary sources: only [1] was fully fetched and read this run. [2] and [3] are cited, not re-read. The brief's load-bearing claims about Kenneth's surface rest on source code and a test run [5], which are primary.

## If Kenneth wants to push further

- Treat the env schema as the single source of truth: a zod-style env schema that generates both the app's typed `env` object and the deploy allowlist, so a new switch can't exist without being declared.
- Sweep Alt. Ego for every `process.env` read used inside a conditional, and classify each as value or switch. That's the focused Ultron mini-audit dispatched with this brief (Wire 2).

## Sources

Accessed 2026-10-29. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade**, **scraped**.

1. **Node.js CLI documentation, `NODE_OPTIONS`.** https://nodejs.org/api/cli.html#node_optionsoptions - "A space-separated list of command-line options"; added in v8.0.0; `--require` examples. Fetched this run. Tier: primary.
2. **npm Docs, config.** https://docs.npmjs.com/cli/v10/using-npm/config - `npm_config_*` environment variables as configuration. Not re-fetched this run (timeout). Tier: primary (unverified this run).
3. **MITRE CWE-15, External Control of System or Configuration Setting.** https://cwe.mitre.org/data/definitions/15.html - the class name. Page reached this run; body not parsed. Tier: primary.
4. **Ultron, 2026-10-19 jarvis-mcp-vercel re-verify,** ruling (b) and N-2. `JARVIS/wiki/raw/agents/ultron/2026-10-19-jarvis-mcp-vercel.md:239, 255-272`. Tier: primary (internal audit).
5. **jarvis-mcp-vercel source at HEAD:** `lib/shape.mjs:246-264`, `index.mjs:569-592`, `selftest.mjs:368-381`; `.claude/hooks/vercel-write-gate.py:44-45`; `.claude/settings.json:122`. Selftest run 2026-10-29: 52/0. A direct `controlKeyReason` probe of 11 key names, run this session. Tier: primary (source + execution).
6. **Security ledger,** `areas/learning/security-ledger.md` lines 307 and 312 (2026-10-19, N-2) and 363 (2026-08-17, AUTH_MODE P2-3). Tier: primary (internal).
7. **Vision 2026-10-22,** overwrite-as-delete in secret stores. Tier: internal.
8. **Vision 2026-09-18,** allowlist vs denylist fail direction. Tier: internal.
9. **Vision 2026-10-21,** ambient authority; **Vision 2026-10-26,** fail-open guard hooks. Tier: internal.

Save to: JARVIS/wiki/raw/agents/vision/2026-10-29-config-as-execution-surface-create-only-keys.md - ready to /ingest after save.
