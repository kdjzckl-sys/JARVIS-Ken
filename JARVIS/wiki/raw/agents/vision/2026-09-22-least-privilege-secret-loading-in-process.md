```yaml
---
agent: vision
query: Least-privilege for secret loading inside a process — whole-.env over-read, template expansion as an exfiltration primitive, and capability-confinement patterns
date: 2026-09-22
mode: concept
domain: secure-coding
top_finding: A process's secret table is a capability set, and any string-interpolation feature reading that table is an egress primitive — the fix is a two-sided allowlist (which names may load, which names may interpolate) plus host/scheme pinning at the seam; sanitizing the output never works.
applies_to: [jarvis, alt-ego, auctus]
connects_to: [2026-09-18-allowlist-vs-denylist-fail-direction, 2026-09-11-structured-logging-redaction-by-construction, 2026-07-11-lethal-trifecta-account-scoped-mcp-isolation, 2026-06-22-ssrf-confused-deputy-llm-browser-agents, 2026-08-11-child-process-argv-safety-node-powershell-windows, 2026-09-08-fail-closed-configuration-design, 2026-09-12-oauth-scope-token-lifetime-trust-boundary, 2026-07-06-code-tool-data-egress-boundaries, jarvis, cryptographic-misuse]
---
```

# Least-privilege for secret loading inside a process

`VERIFY:` (1) **The 2026-08-17 revolver P1-3 is fixed in source but the security ledger still reads `open`** — closing a P1 on my word is an action, verify by reading `bin/revolver/lib/keys.mjs:66-101` and `revolver.mjs:105-148` yourself. (2) **A `.env` file loaded via `node --env-file` executes arbitrary code via `NODE_OPTIONS`** — I proved this on your box, Node v24.13.1; re-run it before you trust it. (3) **The revolver's `chamber.host` pin does not survive an HTTP redirect** — a 307 forwards the full POST body to a new origin.

## Mode

**concept** — this is a reusable failure *class* Kenneth needs as a mental model, not a single artifact, but it has a dossier-grade anchor (his own revolver finding) and three near-identical CVEs to calibrate against. Pure `dossier` would over-index on one file; `litreview` would lose the stack landing.

## Answer

A process's loaded secrets are not "configuration" — they are a **capability set**, and every one of them is reachable by every line of code in that process, including code written later by someone who didn't know the secret was there. `dotenv.config()` and `node --env-file` both default to dumping an entire file into the global `process.env` namespace [1][2], which means a component that needs nine credentials routinely holds a hundred. That over-read is harmless right up until the process grows a **string-interpolation feature that reads the same table** — a template expander, a URL builder, a log format string, an error message. At that moment the secret table becomes an exfiltration primitive: a config edit (not a code change, not an RCE) turns into "send my live bearer token to an attacker's host." This is a named, repeatedly-exploited class — listmonk CVE-2025-49136 (CVSS 9.0, `{{ env }}` in Sprig templates readable by any campaign-permissioned user) [5], LangChain `secretsFromEnv` defaulting to `true` (CVE-2025-68665, CVSS 8.6) [6], and Claude Code CVE-2026-21852, where a repo-controlled `ANTHROPIC_BASE_URL` in `.claude/settings.json` redirected API traffic and the Authorization header went along in plaintext [7]. **The correct fix is two allowlists and a pin, never output sanitization**: an allowlist of names the process may *load*, a separate allowlist of names that may be *interpolated*, and scheme + host validation on the parsed URL at the egress seam.

## How it works

### 1. The process boundary is the real trust boundary for a secret

A secret's blast radius is exactly "every line of code that runs in the process that holds it, plus every process that inherits it." Two mechanics set that radius:

**Whole-file loading widens it on entry.** `dotenv.config()` "will read your `.env` file, parse the contents, assign it to `process.env`" [1] — all of it, into a global namespace, with no consumer named. Node's own `--env-file` does the same: "Loads environment variables from a file relative to the current directory, making them available to applications on `process.env`" [2]. Neither asks *which* variables *which* component needs. That's a capability-widening default in the precise NIST AC-6 sense — least privilege applies to "processes acting on behalf of users," and NIST's discussion extends it explicitly to system processes operating "at privilege levels no higher than necessary" [3]. OWASP ASVS 5.0 **13.3.2** (L2) states it flatly: *"Verify that access to secret assets adheres to the principle of least privilege"* [4]. The unit of "access" there is the process, not the human.

**Child processes inherit it by default.** Node's `child_process` docs: for `spawn()`, `exec()`, and `fork()` alike, `env` is *"Environment key-value pairs. **Default:** `process.env`"* [8]. So the default is total inheritance. Passing an explicit object is the fix — but on Windows it is **not exact**, and I measured this rather than assuming:

| invocation | env entries in child |
|---|---|
| default (inherit) | **69** |
| `env: { GROQ_API_KEY: "only-this" }` | **12** |

The extra 11 are libuv's `required_vars` — `HOMEDRIVE, HOMEPATH, LOGONSERVER, PATH, SYSTEMDRIVE, SYSTEMROOT, TEMP, USERDOMAIN, USERNAME, USERPROFILE, WINDIR` — injected by `make_program_env` in `src/win/process.c` because *"winsock will fail to initialize if SYSTEMROOT is not defined"* [9]. Measured list matches the source array exactly. **Confirmed.** Two consequences: explicit env does strip every API key (69 → 12, the win is real), but it is a *floor*, not an exact set, and that floor includes `USERNAME` and `USERPROFILE` — Kenneth-identifying data, which is Class A input under CLAUDE.md §8 if it ends up in a prompt. Also note Node's Windows caveat: env keys are case-insensitive and Node "lexicographically sorts the `env` keys and uses the first one that case-insensitively matches" [8], so a minimal-env object with both `Path` and `PATH` silently drops one.

**A `.env` file is not inert data — under `--env-file` it is code.** Node's CLI docs say the environment variables that configure Node, *"such as `NODE_OPTIONS`, are parsed and applied"* [2]. I tested this on Node v24.13.1:

```
.env:  NODE_OPTIONS=--require ./pre.cjs
$ node --env-file=.env main.cjs
[PRELOAD RAN] cwd=...\envtest     <-- arbitrary module executed
main ran; APP_KEY=sk-live-abc
```

**Confirmed.** A writable `.env` plus `--env-file` is arbitrary code execution, not a credential-disclosure problem. Counterintuitively, **`dotenv` is safer on this one axis**: I ran the same file through `dotenv.config()` and the preload did *not* run — `process.env.NODE_OPTIONS` was set, but Node had already parsed its options at startup, so the value is inert. **Confirmed by measurement.** Don't generalize that into "dotenv is safe"; it's one axis.

### 2. Secret table + interpolation = exfiltration primitive

The general shape: a component holds a map `name → secret`, and somewhere else in the same component a string-building feature accepts a name and splices in the value. The attacker doesn't need code execution; they need **write access to whatever supplies the name** — a config file, a template body, a log format, a pagination URL from an upstream API, a model-generated tool argument.

Four surfaces, one bug:

- **Template expansion** — CWE-1336, *"uses a template engine to insert or process externally-influenced input, but does not neutralize… special elements or syntax that can be interpreted as template expressions"* [10]. listmonk shipped Sprig with `env`/`expandenv` enabled, so a low-privilege user wrote `{{ env "..." }}` into a campaign and read the server's environment. CVSS 9.0. **The fix was disabling the functions by default (v5.0.2), not escaping user input** [5].
- **URL builders** — the JARVIS revolver's own `base_url` templating, and Claude Code CVE-2026-21852: a repo-supplied `ANTHROPIC_BASE_URL` and *"every request included the authorization header – our full Anthropic API key, completely exposed in plaintext"* [7]. Note the shape: nobody injected a secret *into* the URL; they changed the *destination* and the credential followed automatically. Both variants belong to the class.
- **Log format strings** — CWE-532, *"The product writes sensitive information to a log file,"* mitigated at design time by "do not write secrets into the log files" [11]. Same primitive, different sink.
- **Serialization** — LangChain's `secretsFromEnv` defaulted to `true`, so serializing an object pulled credentials from `process.env`; the patch made it *"explicitly default to `false`, and a missing secret throws an error instead of being loaded from `process.env`"* [6]. That is fail-closed-by-default applied to the load step.

The underlying CWE for what leaks is **CWE-522 Insufficiently Protected Credentials** — *"transmits or stores authentication credentials, but uses an insecure method susceptible to unauthorized interception and/or retrieval"* — a child of CWE-668 *Exposure of Resource to Wrong Sphere* [12]. "Wrong sphere" is the exact right frame: the credential didn't leak because crypto failed, it leaked because it was sitting in a sphere (the process's global env) that a benign feature could read.

*(Correction to the brief's framing prompt: CWE-1236 is CSV formula injection [13], not the relevant class here. The right IDs are CWE-1336, CWE-522, CWE-532, CWE-798.)*

### 3. Why sanitizing the output is the wrong fix

Two reasons, both structural.

**Sanitization is a denylist, and denylists fail open** — the direction argued in `[[2026-09-18-allowlist-vs-denylist-fail-direction]]`. "Strip anything that looks like a key from the URL" requires you to enumerate every key format that will ever exist; the one you forget ships.

**The dangerous property is the destination, not the string.** A URL containing no secret at all still exfiltrates, because the credential is attached by the client *after* the URL is built (the CVE-2026-21852 shape [7]). No amount of output scrubbing catches that. You have to validate the *parsed* URL's host.

And `startsWith("http")` is not validation. Measured against WHATWG URL parsing:

| candidate | `startsWith("http")` | `new URL(u).host` |
|---|---|---|
| `https://api.calendly.com/x` | true | `api.calendly.com` |
| `https://api.calendly.com.evil.test/x` | true | **`api.calendly.com.evil.test`** |
| `https://api.calendly.com@evil.test/x` | true | **`evil.test`** |
| `http://evil.test/x` | true | **`evil.test`** |
| `https://EVIL.test/x` | true | **`evil.test`** |
| `https://api.calendly.com:443/x` | true | `api.calendly.com` |
| `https://api.calendly.com:8443/x` | true | **`api.calendly.com:8443`** |

Six of seven pass the prefix check; only two are actually Calendly. Note the userinfo row — `https://api.calendly.com@evil.test/` reads as Calendly to a human and parses as `evil.test` [15]. Note also that `.host` correctly drops the default `:443` but *keeps* `:8443`, so comparing `.host === "api.calendly.com"` rejects off-port redirects for free. **Measured, Node v24.13.1.**

### 4. Confinement patterns, ranked by how much blast radius they actually remove

1. **The worker never sees the key (broker/proxy).** Highest-value and structurally different from the rest: if the credential lives in a separate process that signs outbound requests, no amount of interpolation inside the worker can leak it. This is ASVS **13.3.3** (L3): *"all cryptographic operations are performed using an isolated security module (such as a vault or HSM)"* [4].
2. **Two-sided allowlists.** A load allowlist (which names may enter the process) and an interpolation allowlist (which of those may be spliced into a string), maintained separately so adding a chamber requires two deliberate edits. Separation is the control — one list that serves both purposes silently grants interpolation to every new secret.
3. **Scheme + host pinning at the egress seam**, on the parsed URL, fail-closed (throw, don't fall back).
4. **Short-lived / narrowly-scoped credentials.** ASVS **13.3.4**: *"secrets are configured to expire and be rotated based on the application's documentation"* [4]. This is the bound on *cost when the other layers fail* — see `[[2026-09-12-oauth-scope-token-lifetime-trust-boundary]]`.
5. **Redaction-by-construction wrapper types** — a `Secret<T>` whose `toString()`/`toJSON()`/`inspect` return `"[redacted]"`, so the value can't be accidentally logged or serialized. Covered in `[[2026-09-11-structured-logging-redaction-by-construction]]`. This closes the log-format and serialization sinks but **not** the URL sink, since a URL builder deliberately unwraps.
6. **DPAPI / OS keychain over plaintext `.env`.** Real but the smallest win here: it protects secrets at rest against another user on the box. It does nothing about in-process over-read — once the process decrypts, the table exists all the same. Don't let it substitute for #1–#3.
7. **Process/user separation.** The `--env-file`/`NODE_OPTIONS` result above means file *write* permissions on a `.env` are code-execution permissions; separate accounts bound that.

### 5. Detection when you can't remove the pattern

- **Assert the negative at the seam.** After building the URL, iterate the loaded secret values and throw if any value of meaningful length appears in the string. Cheap, catches the case where an "allowed" var turns out to hold a credential.
- **Egress allowlist below the app** — a Windows Firewall outbound rule or a forward proxy with a host allowlist. The only control that survives a logic bug in the builder. The 2026-06-22 Ultron audit already concluded this for the redirect-bypass case.
- **Canary env vars.** Put a `JARVIS_CANARY_TOKEN` with a unique high-entropy value into the secret table and alert on any outbound byte containing it. Turns a silent class into a detectable one.
- **Count the table.** A boot-time assertion that `Object.keys(loadedSecrets).length <= N` converts silent scope creep into a startup failure. This is `[[2026-09-08-fail-closed-configuration-design]]` applied to secrets.

## How this applies to Kenneth's stack

### JARVIS — `bin/revolver` (the origin finding): **fixed in code, stale in the ledger**

I re-derived the finding from source rather than inheriting the ledger's status (lesson `les-00004`). The ledger at `areas/learning/security-ledger.md:45` still reads `open`, but **every element of prescribed "Fix S" is implemented**:

- `bin/revolver/lib/keys.mjs:66-101` — `ALLOWED_ENV` (14 names) is now applied *inside* `loadKeys()`, on both file parsing and the `process.env` fill. Everything outside it "is dropped before it is ever stored." Ambient `process.env` on this box is **69 entries** (measured); the revolver now holds at most 14.
- `revolver.mjs:124-148` — `resolveBaseUrl` enforces the second allowlist (`chamber.url_vars`, per-chamber, and 12 of 14 chambers declare `[]`), a `SECRETY = /KEY|TOKEN|SECRET|PASSWORD|PASS|CRED/` refusal so a credential name can never be templated even if allowlisted, `new URL()` parse, HTTPS-only except loopback, `u.host === chamber.host` pinning, and the assert-the-negative belt scanning the resolved URL for any loaded secret value. It **throws** rather than returning a degraded URL, and `select()` treats the throw as "chamber unusable" — fail-closed.
- `securityDigest()` (`revolver.mjs:42-50`) covers `base_url`, `url_vars`, `host`, `key_env`, and `request_extra` while deliberately excluding `routes[*].order`, so re-ranking doesn't invalidate ratification but editing a destination does.

This is a textbook implementation of the pattern above. **Action: update the ledger entry to `fixed` with the 2026-08-17/08-23 commit as evidence** — a P1 sitting falsely open is its own risk, because it trains you to discount the ledger.

**One residual I found that the fix does not cover.** `callChamber` calls `fetch(url, {...})` at `revolver.mjs:~287` with **no `redirect` option**, so it defaults to `follow`. I tested what that means on Node v24.13.1:

| redirect | method at new origin | Authorization | body |
|---|---|---|---|
| 302 | GET | **stripped** | dropped |
| 307 | POST | **stripped** | **`{"prompt":"CLASS-A-PII-PAYLOAD"}` forwarded** |

Good news: undici implements the Fetch spec's cross-origin Authorization stripping, so **the API key does not follow a redirect**. Bad news: on a 307, **the full request body does**. The `chamber.host` pin is enforced once, at URL-resolution time, and is silently void thereafter — a hostile or compromised chamber host can bounce the payload to any origin, which also defeats the `jurisdiction` policy (a chamber in an allowed jurisdiction can redirect into a denied one). The egress guard cleared those bytes for *content*, not for *destination*. **Fix: `redirect: 'error'` in the fetch options** (2 lines, fail-closed, no legitimate chamber needs a redirect on a POST). Severity is bounded because the revolver is Class-B-only today, but the jurisdiction policy is a stated control and this voids it.

### JARVIS — `jarvis-mcp-calendly` (P3): still open, and now a 7-case repro exists

`jarvis-mcp-calendly/index.mjs:61` is `pathOrUrl.startsWith("http") ? pathOrUrl : BASE + pathOrUrl`, and `:77` attaches `Authorization: Bearer ${TOKEN}` unconditionally. The table in §3 above is that exact function's input space. Fix is one line before the fetch:

```js
if (new URL(url).host !== "api.calendly.com") throw new Error("refusing to attach token to " + new URL(url).host);
```

`.host` (not `.hostname`) is correct — it rejects `api.calendly.com:8443` while accepting the default `:443`. The latent trigger is unchanged and getting closer: the moment any tool forwards a pagination `next_page` URL or a model-supplied argument into `pathOrUrl`, this is live token exfiltration. Same confused-deputy shape as `[[2026-06-22-ssrf-confused-deputy-llm-browser-agents]]`.

### JARVIS — `bin/agents/reel-nightly.ps1` (P0): still open, and it is the worst of the three

Line 146: `claude -p --max-turns N --dangerously-skip-permissions`, launched from PowerShell with **no environment scrubbing**, so the child inherits the full user env — Stripe, Calendly, Supabase, Groq — while reading agent- and web-influenced `state.md`. That is untrusted input + secrets + egress in one process: the lethal trifecta from `[[2026-07-11-lethal-trifecta-account-scoped-mcp-isolation]]`, with the permission gate explicitly disabled.

The prescribed "scrub secret env from child" is straightforward in PowerShell — `Start-Process`/`ProcessStartInfo` with `UseShellExecute=$false` and an explicitly-built `EnvironmentVariables` dictionary, or simplest, clear the sensitive names for the duration:

```powershell
$saved = @{}
foreach ($n in 'GROQ_API_KEY','STRIPE_SECRET_KEY','CALENDLY_TOKEN','SUPABASE_SERVICE_ROLE_KEY','JARVIS_HTTP_TOKEN','ELEVENLABS_API_KEY') {
  $saved[$n] = [Environment]::GetEnvironmentVariable($n,'Process')
  [Environment]::SetEnvironmentVariable($n, $null, 'Process')
}
try { $prompt | & claude @claudeArgs } finally {
  foreach ($kv in $saved.GetEnumerator()) { [Environment]::SetEnvironmentVariable($kv.Key, $kv.Value, 'Process') }
}
```

Note the shape: that's a **denylist**, which §3 says is the wrong direction. It's the pragmatic move here only because `claude` genuinely needs a broad env to function. The allowlist version — build the child env explicitly from `required_vars` + `PATH` + the handful `claude` needs — is better, and the 69→12 measurement above says it's achievable. Treat the denylist as a same-day mitigation and the allowlist as the fix.

### JARVIS — Claude Code itself: verified not vulnerable, worth recording

Kenneth runs **Claude Code 2.1.278** (checked) against a fix released in 2.0.65 [7], and `.claude/settings.json` contains no `env` block (checked). **CVE-2026-21852 does not apply to this box.** Recording the version is the point — this is exactly the "cite the version, security truth is version-specific" discipline. It also retroactively validates CLAUDE.md §7's rejection of OmniRoute and Headroom: both work by pointing `ANTHROPIC_BASE_URL` at a local gateway, which is *the literal mechanism of CVE-2026-21852*. That call was made on reasoning; it now has a CVE behind it.

### Alt. Ego and Auctus

**Alt. Ego (Next.js + Neon):** the Next.js server/client boundary is a second instance of this exact class. `process.env.FOO` referenced in a component that gets bundled client-side ships the secret to the browser; Next.js's `NEXT_PUBLIC_` prefix is a *name allowlist* for exactly this reason. Because Alt. Ego holds the credential-signing HMAC (the Pathway Mark key, per the open 2026-08-17 P1-3), the highest-value move is pattern #1: that HMAC should ideally never sit in the same process as user-influenced template or URL construction. **(inference)** — I haven't audited Alt. Ego's current key handling in this pass.

**Auctus (Streamlit / Python deliverables):** Streamlit's `st.secrets` is the same whole-file load, and Python f-strings and `str.format()` on a config dict are the identical interpolation primitive. Client deliverables are the place where "the log line had the key in it" becomes a reputational event, not a repo commit. Redaction-by-construction wrapper types earn their cost here more than anywhere else in the stack.

## How this connects to the wiki

- **Strengthens:** `[[2026-09-18-allowlist-vs-denylist-fail-direction]]` — the revolver fix is a clean field instance, and it shows the allowlist has to be *doubled* (load-time + interpolation-time), which the original brief doesn't cover.
- **Strengthens:** `[[2026-09-11-structured-logging-redaction-by-construction]]` — same table, different sink; a `Secret<T>` type closes logs and serialization but explicitly *not* URL builders. That boundary is worth adding there.
- **Strengthens:** `[[2026-06-22-ssrf-confused-deputy-llm-browser-agents]]` — the Calendly helper is the confused deputy with a bearer token attached, plus a measured 7-case repro of why prefix checks fail.
- **Strengthens:** `[[2026-08-11-child-process-argv-safety-node-powershell-windows]]` — argv is one channel into a child; **env is the other**, and this brief supplies the measured Windows numbers (69 vs 12, libuv's 11 `required_vars`).
- **Strengthens:** `[[2026-07-11-lethal-trifecta-account-scoped-mcp-isolation]]` — `reel-nightly.ps1` is the trifecta in one line of PowerShell, and env scrubbing is the cheapest leg to cut.
- **Strengthens:** `[[jarvis]]` — the revolver P1-3 is closed; the entity page should reflect it.
- **Contradicts:** `areas/learning/security-ledger.md:45` — status `open` is stale; source says fixed as of 2026-08-17/08-23. Not a wiki page, but it's the load-bearing record.
- **New page worth writing:** `[[secret-scope-in-process]]` — the concept page for "loaded secrets are a capability set," collecting CWE-522/1336/532, ASVS 13.3.x, the three CVEs, and the confinement ranking. Nothing in `pages/concepts/` covers this today; the nearest is `[[cryptographic-misuse]]`, which is about primitives, not scope.
- **New page worth writing:** `[[egress-seam-validation]]` — "validate the parsed destination, never sanitize the built string," joining this brief to the SSRF, safe-redirect, and IPv6-blocklist briefs which currently sit as three unconnected instances of one rule.

## Where we're uncertain

- **Node-version-bound.** Every measurement (`--env-file` + `NODE_OPTIONS`, spawn env counts, redirect behavior, URL parsing) is **Node v24.13.1 on Windows 11 26100**. The redirect-auth-stripping behavior in particular is undici implementation detail tracking the Fetch spec; I confirmed it empirically but could not pull the spec's §4.5 `HTTP-redirect fetch` step text directly (the fetch of the spec returned only earlier sections). That claim rests on measurement plus the spec's listing of Authorization as a forbidden request-header [14] — **treat as confirmed-by-test, not confirmed-by-spec.**
- **`--env-file` vs `dotenv` asymmetry.** I measured the difference on one Node version. Node could plausibly change *when* it parses `NODE_OPTIONS`; dotenv could plausibly add a `--require`-like hook. Re-test rather than inherit.
- **NIST AC-6 text** came from csf.tools (a mirror) plus corroborating search; the canonical NIST PDF fetch didn't return the control body. The wording matches across two sources but I did not read the PDF. Low stakes — it's a framing citation, not a decision.
- **Alt. Ego HMAC key co-location** is flagged `(inference)`. I did not read Alt. Ego source in this pass.
- **The 113-entry measurement** in the original finding I could not reproduce — the ambient env is 69 today and the merge code that produced 113 no longer exists. I'm taking 113 as historically accurate from the Ultron brief; the *shape* of the claim (over-read by ~10x) is confirmed by what's still reachable.
- **Not covered:** whether the JARVIS egress guard (`bin/revolver/lib/guard.mjs`) would catch a secret leaving via the URL path rather than the body. It scans "the literal bytes of the payload" per the module header — that reads like body-only. Worth a direct check.

## If Kenneth wants to push further

1. **Build the broker (pattern #1) for one credential and measure the cost.** Pick `GROQ_API_KEY` — it's the known-compromised, unrotated one from the 2026-08-17 P1, so it's the best candidate for "the worker should never hold this." A ~100-line local signing proxy that holds the key and enforces the host allowlist would let *every* Groq consumer in the fleet run keyless, and it converts rotation from a fleet-wide chase into a one-file edit. That directly attacks the "rotation is slow" problem the ledger already identified. This is the single highest-leverage follow-up.
2. **Write the two-line `redirect: 'error'` fix and a regression test that can actually fail.** Per `[[2026-08-25-regression-tests-that-can-fail]]`: stand up a local 307 redirector, assert the revolver refuses it. That test would have caught the residual I found, and it gives the `chamber.host` pin a property test instead of a code-reading argument.

## Sources

Accessed 2026-09-22. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **dotenv README (motdotla/dotenv, master).** https://raw.githubusercontent.com/motdotla/dotenv/master/README.md — `config()` assigns the whole parsed file to `process.env`; `processEnv` and `parse()` are the non-mutating escape hatches. Tier: primary.
2. **Node.js CLI documentation — `--env-file`, `--env-file-if-exists`.** https://nodejs.org/api/cli.html — variables are "made available to applications on `process.env`"; "environment variables which configure Node.js, such as `NODE_OPTIONS`, are parsed and applied." Unflagged experimental in v24.10.0/v22.21.0. Tier: primary.
3. **NIST SP 800-53 Rev. 5, AC-6 Least Privilege** (via csf.tools mirror). https://csf.tools/reference/nist-sp-800-53/r5/ac/ac-6/ — least privilege applies to "processes acting on behalf of users"; discussion extends it to system processes. Canonical PDF: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf. Tier: primary (mirror of primary; PDF body not directly read).
4. **OWASP ASVS 5.0, V13 Configuration.** https://raw.githubusercontent.com/OWASP/ASVS/master/5.0/en/0x22-V13-Configuration.md — 13.3.1 secrets manager (L2), **13.3.2 least privilege for secret assets (L2)**, 13.3.3 isolated security module (L3), 13.3.4 expiry/rotation (L3). Tier: primary.
5. **CVE-2025-49136 — listmonk Sprig template injection (OSV).** https://osv.dev/vulnerability/CVE-2025-49136 — `{{ env }}` readable by low-privilege users, v4.0.0–v5.0.1, fixed v5.0.2 by disabling `env`/`expandenv` by default. CVSS 9.0. The canonical "template expansion reads the secret table" case. Tier: primary.
6. **GHSA-r399-636x-v7f6 / CVE-2025-68665 — LangChain JS serialization injection.** https://github.com/advisories/GHSA-r399-636x-v7f6 — `secretsFromEnv` "now explicitly defaults to `false`, and a missing secret throws an error instead of being loaded from `process.env`." CVSS 8.6; patched @langchain/core 1.1.8 / 0.3.80. Fail-closed applied to the load step. Tier: primary.
7. **Check Point Research — CVE-2025-59536 / CVE-2026-21852, Claude Code project files.** https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files-cve-2025-59536/ — repo-controlled `ANTHROPIC_BASE_URL` in `.claude/settings.json`; "every request included the authorization header – our full Anthropic API key, completely exposed in plaintext." Fixed by gating requests behind the trust dialog. Tier: trade (vendor security research, names the CVEs).
8. **Node.js `child_process` documentation.** https://nodejs.org/api/child_process.html — `env` defaults to `process.env` for spawn/exec/fork; Windows case-insensitivity and lexicographic-first-match caveat; `undefined` values ignored; PATH lookup semantics when `options.env` is set. Tier: primary.
9. **libuv source, `src/win/process.c` (v1.x), `make_program_env` / `required_vars`.** https://raw.githubusercontent.com/libuv/libuv/v1.x/src/win/process.c — the 11 always-injected Windows env vars and the rationale ("winsock will fail to initialize if SYSTEMROOT is not defined"). Explains the measured floor of 12. Tier: primary.
10. **CWE-1336: Improper Neutralization of Special Elements Used in a Template Engine.** https://cwe.mitre.org/data/definitions/1336.html — mitigation is the engine's sandbox/restricted mode, i.e. limit what expressions can reach, not escape the input. Tier: primary.
11. **CWE-532: Insertion of Sensitive Information into Log File.** https://cwe.mitre.org/data/definitions/532.html — child of CWE-538; design-phase mitigation is "do not write secrets into the log files." Tier: primary.
12. **CWE-522: Insufficiently Protected Credentials.** https://cwe.mitre.org/data/definitions/522.html — class-level weakness under CWE-668 *Exposure of Resource to Wrong Sphere*; parent of CWE-260 (password in config file). Tier: primary.
13. **CWE-1236: Improper Neutralization of Formula Elements in a CSV File.** https://cwe.mitre.org/data/definitions/1236.html — checked and ruled out; CSV formula injection, not env/template leakage. Tier: primary.
14. **WHATWG Fetch Standard.** https://fetch.spec.whatwg.org/ — default redirect mode is "follow"; `Authorization` is a forbidden request-header. §4.5 HTTP-redirect fetch step text not retrieved. Tier: primary (partial).
15. **Node.js `process` documentation.** https://nodejs.org/api/process.html — `process.env` is case-insensitive on Windows; assignment coerces to string (deprecated); modifications don't propagate outside the process; Worker threads get their own copy unless `env` is specified. Tier: primary.
16. **Local measurements, Kenneth's box (Windows 11 26100, Node v24.13.1, Claude Code 2.1.278), 2026-09-22.** `--env-file` + `NODE_OPTIONS` preload execution; dotenv non-execution; spawn env counts 69 → 12; `startsWith("http")` vs `new URL().host` across 7 candidates; 302/307 cross-origin Authorization + body forwarding. Tier: primary (direct observation).
17. **JARVIS repo source read, 2026-09-22.** `bin/revolver/lib/keys.mjs:66-101`, `bin/revolver/lib/revolver.mjs:42-50,105-148,276-300`, `bin/revolver/chambers.json`, `jarvis-mcp-calendly/index.mjs:41,58-77`, `bin/agents/reel-nightly.ps1:140-156`, `areas/learning/security-ledger.md:45`. Tier: primary.

### Triangulation notes

- **"Whole-file env loading is a capability-widening default"**: triangulated across [1] (dotenv assigns all to `process.env`), [2] (Node's `--env-file` does the same and additionally applies `NODE_OPTIONS`), and [8] (children inherit `process.env` by default). Three independent official sources converge; none of them frames it as a security default, which is itself the point — the docs describe it as a convenience.
- **"Secret table + interpolation = exfiltration primitive"**: triangulated across [5] (listmonk, template → env read), [6] (LangChain, serialization → env read), [7] (Claude Code, config → destination change with credential auto-attached). Three vendors, three mechanisms, one class. They **converge on the fix**: all three patched by *removing the capability by default* (disable `env`/`expandenv`; default `secretsFromEnv` false; don't fire requests before trust), and **none** patched by sanitizing output. That convergence is the strongest evidence in this brief.
- **"Explicit `env` on Windows is a floor, not an exact set"**: triangulated across the measurement (12 entries, named) [16] and libuv source [9] (the `required_vars` array, identical 11 names). Exact match; **confirmed**.
- **"Cross-origin redirect strips Authorization but 307 forwards the body"**: measured [16] and consistent with [14]'s treatment of Authorization as forbidden/special, but the specific redirect step was not read. **Confirmed by test, single-sourced against spec** — do not treat the *absence* of key leakage as guaranteed across runtimes.
- **Revolver P1-3 status**: source [17] contradicts ledger [17]. Source wins — the code is the artifact, the ledger is a record of the code. This is the same failure mode as lesson `les-00004` (inherited claim treated as fact) pointing the opposite direction: here the stale record understates the fix rather than overstating a number.

Save to: JARVIS/wiki/raw/agents/vision/2026-09-22-least-privilege-secret-loading-in-process.md — ready to /ingest after save.
