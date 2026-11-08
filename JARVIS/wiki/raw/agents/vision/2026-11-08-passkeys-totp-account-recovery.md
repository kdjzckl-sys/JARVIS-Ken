---
agent: vision
query: Passkeys/WebAuthn, TOTP (RFC 6238) and account recovery - origin binding and why passkeys are phishing-resistant, TOTP replay windows, recovery codes, and why the recovery flow is usually the weakest auth path
date: 2026-11-08
mode: concept
domain: secure-coding
top_finding: A passkey resists phishing because the browser, not the user, writes the origin into the signed clientDataJSON and the key is scoped to an rpIdHash; a TOTP code is a bearer value a relay proxy can spend inside its 30-90 s window. Single-use counters do not stop relay - an executed probe of stepup.py shows a relayed code is ACCEPTED and Kenneth's own identical code is then REFUSED as "replay", which is the only tell. Every Kenneth surface degrades at recovery time to a weaker bearer secret (cockpit: enroll token + Vercel env; Alt. Ego: email inbox; auctus-portal: env admin key).
applies_to: [jarvis, alt-ego, auctus]
connects_to: [2026-09-30-magic-link-passwordless-threat-model, 2026-10-18-revocation-rolling-jwt-sessions-request-time-authz, 2026-10-02-cookie-prefixes-domain-scoping-session-fixation, 2026-09-12-oauth-scope-token-lifetime-trust-boundary, 2026-11-04-email-sender-auth-spf-dkim-dmarc-arc, 2026-06-15-password-hashing-bcrypt-argon2id-work-factors]
---

# Passkeys, TOTP and account recovery

## Mode
concept - three linked techniques Kenneth already runs (a passkey login, a TOTP step-up, and env-var/email recovery), shaped for retention and landed on the actual code.

What was executed vs only read, up front (lessons les-00031/32): EXECUTED - a throwaway-key probe through the real exported `command_channel.stepup.verify_and_spend` (relay, replay, skew, lockout), the shipped `tests/test_stepup.py` (16/16 pass), a repo grep of `altego-wt/` and `auctus-portal/` for webauthn/passkey/totp/recovery-code (0 hits each), and a Vercel MCP `list_projects search=cockpit` (0 projects). READ ONLY - `cockpit-vercel/web/lib/passkey.ts` and `env.ts` (never run; no Next server started), `teams_channel.py` TotpGate constants, `muse-mcp/server.py:615`. Spec text came from search extracts of the official pages, not full-page fetches; two exact numbers are flagged below.

## Answer
A passkey is a WebAuthn public-key credential: the private key never leaves the authenticator, it is scoped to one RP ID, and every assertion signs over `authenticatorData` (which carries `SHA-256(rpId)`) plus `SHA-256(clientDataJSON)` (which carries the origin the *browser* observed) [1]. A phishing page cannot ask for a credential scoped to a domain it is not under, and if it relays the ceremony, the signed origin is the phishing origin and the server's exact origin check fails. That is why NIST 800-63B-4 classes it as phishing-resistant and explicitly says manually-entered OTPs are not [2]. TOTP's single-use rule (RFC 6238 s5.2) stops *replay after* a successful use, not *relay before* it [3]. And the recovery flow is usually the weakest path because it is, by definition, an alternate way to authenticate that exists for when the strong factor is gone - so it falls back to a bearer secret (email link, recovery code, support call, env var) [4][5].

## How it works

**WebAuthn origin binding (why passkeys resist phishing)** [1][6]
- Registration: the authenticator mints a key pair for `rpId`, returns the public key. The RP stores it (plus, per L3, the backup-eligible BE flag).
- Authentication: the browser refuses to use a credential whose `rpId` is not the caller's origin or a registrable suffix of it. So `evil-cockpit.com` cannot request a credential scoped to the real host at all.
- The browser builds `clientDataJSON` = `{type:"webauthn.get", challenge, origin}` itself. The user never types it, so the user cannot be tricked into supplying the wrong one.
- The authenticator signs `authData || SHA-256(clientDataJSON)`. `authData` = `rpIdHash` (32 bytes) + flags (UP, UV, BE, BS) + 32-bit `signCount`.
- RP verification (L3 s7.2): type, challenge, exact origin, `rpIdHash == SHA-256(expected rpId)`, UP set, UV set if required, BE consistent with the stored value, signature valid, then the counter rule (only enforced when either stored or new counter is nonzero; new must exceed stored) [1].
- Relay case: an AitM proxy at `evil.com` forwarding the ceremony gets a signature over `origin: "https://evil.com"`. The real server's `expectedOrigin` check rejects it. No user vigilance required.
- Synced passkeys (iCloud Keychain, Google Password Manager) usually report `signCount = 0`, so clone detection is effectively off for them, and the trust root moves to the sync account and *its* recovery. NIST 800-63B-4 admits syncable authenticators at AAL2 but not AAL3 (non-exportability) [2][7].

**TOTP (RFC 6238 over RFC 4226)** [3][8]
- `code = Truncate(HMAC-SHA1(K, floor(unixtime / 30)))` mod 10^6. Shared symmetric secret K; RFC 4226 requires >= 128-bit K, recommends 160 [8].
- Skew: verifiers accept a small window (RFC 6238 recommends at most one step back for network delay); +-1 step = 3 live codes = a 60-90 s usable window.
- Single use: RFC 6238 s5.2 - the verifier MUST NOT accept a second attempt of the same OTP after a successful validation (snippet retrieved truncated at "MUST NOT accept"; remainder from the RFC text as commonly quoted - see Uncertain).
- Why that is not phishing resistance: the code is a bearer value typed by a human. A reverse proxy (Evilginx-class) collects password + code and spends it *first*, inside the window. Single-use then rejects the victim's own submit. NIST: authenticators that need manual entry of an output "SHALL NOT be considered phishing-resistant" [2].
- Brute force is bounded only by throttling. One guess against a +-1 window succeeds with p = 3/10^6. RFC 4226 s7.3 requires throttling; NIST 800-63B rev 3 capped consecutive failures at 100 per account (rev 4 final figure not re-read this pass) [2].

**Account recovery (why it is the soft spot)** [2][4][5]
- OWASP MFA cheat sheet: recovery is an alternate authentication path and must be no weaker than regular authentication; options are one-time recovery codes issued at enrollment, multiple enrolled factors, mailed replacement, or a rigorous support check [4].
- Recovery codes are NIST "look-up secrets": not phishing-resistant, must be single-use, stored hashed like passwords [2][5].
- NIST 800-63B-4: a recovery event always notifies the subscriber; CSPs SHOULD encourage at least two authenticators so recovery is rare [2].
- The structural reason it is weakest: the strong factor's whole property (device-bound key, origin binding) is exactly what is missing at recovery time, so recovery must fall back to something transferable - and a transferable secret can be phished, leaked or socially engineered. OWASP's passkey sheet warns specifically against email/SMS recovery silently bypassing a stronger policy on high-risk accounts [5].
- Corollary Kenneth already paid for: recovery must also *revoke* what the lost factor minted (see auctus-portal P1, 2026-08-17, below).

## How this applies to Kenneth's stack

**1. JARVIS command channel TOTP - `os/forge/command-channel/src/command_channel/stepup.py` + Teams `TotpGate` (live).**
What is right, verified by the probe and 16/16 tests: RFC 6238/4226 exact (`stepup.py:91-95`), >= 16-byte seed (`:59`, `teams_channel.py:160`), constant-time compare (`:230`), a single persisted `last_counter` shared by Teams unlock, approvals and Muse, spent with fsync + atomic replace *before* success is returned (`:266-274`), under the cross-process `<state>.lock` that closed the 2026-10-22 ledger race (one code accepted by both Teams unlock and approval). Probe output, throwaway key, real exported function:

```
attacker relays fresh code    -> ACCEPT step 60000000
kenneth types same code       -> REFUSE replay | locked_count 1
older step t-1 code           -> REFUSE replay | locked_count 2
next step t+1 code (30s on)   -> ACCEPT step 60000001
after 12 junk guesses: ('hard_locked', 14)
valid code after hard lock    -> REFUSE hard_locked | locked_count 15
P(guess hit per attempt)=3.0e-06  per day(10)=3.00e-05  per year=1.089%
```

Three things follow.
- (a) Relay is not stopped, and the only tell is a `replay` refusal on a code Kenneth just typed. Today that refusal lands in the same Locked tally as a fat-finger (`ALERT_AT = 4`, `stepup.py:60`). Proposed: surface a `replay` outcome as its own immediate alert line, not just a tally increment. Effort XS. Caveat (inference): Kenneth can self-trigger it by pasting one code into two gates inside one 30 s step, so it is high-signal, not zero-false-positive.
- (b) The daily hard lock is a deliberate availability-for-integrity trade. Executed: 10 junk codes lock out a *valid* code until the next ET day. Who can submit codes is anyone holding Kenneth's SHU Teams identity - the ledger's 2026-10-21 accepted risk (unlock window is per-identity, not per-session). Bound: at 10 guesses/day an attacker burning the full budget every day for a year has ~1.1% success, and would lock Kenneth out daily, which is itself the detection. Muse is capped at 3 of the 10 (`muse-mcp/server.py:615`). Keep it.
- (c) Recovery here is strong: the seed is in `JARVIS_TEAMS_TOTP_SEED`, re-enrollment is `teams-front-door/totp_enroll.py` on the box, so recovery requires box access. The residual is that K is symmetric - anything that reads the Teams process env before the startup pop, or a cloud-synced authenticator-app backup, can mint codes. Check which authenticator app holds the seed and whether it cloud-syncs (unverified).

**2. Cockpit passkey login - `os/forge/cockpit-vercel/web/lib/passkey.ts` (built, NOT deployed: REPORT.md "Nothing was deployed, linked, set on Vercel"; Vercel MCP sees 0 cockpit projects).**
Code-read, correct against L3: `userVerification: "required"` on both ceremonies, exact `expectedOrigin` + `expectedRPID` (`passkey.ts` loginVerify), `env.ts` fails closed unless the origin's host is the rpId or a subdomain of it and is https, one `allowCredentials` entry, `Sec-Fetch-Site: same-origin` required, enrollment refuses once `COCKPIT_PASSKEY` is set. Accepted: challenge cookie is not server-side single-use (ultron 10-22 P3-1, noted in the file header). Before the deploy go, settle the recovery path, because it is where this login's assurance actually lives:
- (a) Exactly one credential, no in-app recovery. Lose the passkey and the SETUP.md runbook is the recovery: clear `COCKPIT_PASSKEY`, set a new `COCKPIT_ENROLL_TOKEN`, redeploy, `/enroll`. During that window the *only* gate on enrollment is a >= 32-char bearer header (`enrollGate`, compared constant-time) - not phishing-resistant, and anyone who holds it first enrolls *their* key. Permanently, anyone who can write Vercel env and redeploy can swap `COCKPIT_PASSKEY` for their own public key. Ledger lesson les-00029 already found a Vercel token that was ambient, team-scoped and non-expiring and reached auctus-portal's 11/11 sensitive vars; if cockpit lands on that team, that token is the cockpit's real lock. Fixes: (i) accept two credentials (`COCKPIT_PASSKEY` as an array: daily device + a hardware key kept offline) so a lost device never triggers recovery - NIST's two-authenticator advice [2]; (ii) passkey on the Vercel account itself; (iii) no team-wide token that can write this project's env; (iv) open the enroll window only for minutes, delete the token immediately. Effort S.
- (b) Counter stored in env and never updated; BE flag not stored at enrollment, so the L3 BE-consistency check cannot run. P3. Real choice: a synced passkey makes the cockpit's root of trust Kenneth's Apple/Google account and its recovery flow; a device-bound hardware key does not. Pick on purpose.

**3. Alt. Ego - Google OAuth + magic link only (ledger 2026-09-30); executed grep of `altego-wt/` finds no passkey/TOTP/recovery-code code.**
Recovery and login are the same path: the user's email inbox. Normal for a consumer beta, but it means the three open ledger findings - open redirect in OAuth `returnTo` (P1), `altego://` custom-scheme interception of the magic-link token (P1), token left in URL history (P2) - all sit on the single path every account depends on. When passkeys arrive in the Capacitor app, the RP ID must be a domain the native app proves it owns (iOS Associated Domains `webcredentials`, Android Digital Asset Links) - the same ownership proof as the custom-scheme P1's Universal Links / App Links fix, so do them together (inference; Capacitor WebAuthn plugin path not verified this pass). Add-a-passkey and remove-a-passkey must sit behind a fresh re-auth and send a notification, per NIST [2].

**4. Auctus portal - client magic link + `PORTAL_ADMIN_KEY` admin (no passkey/TOTP per grep).**
The 2026-08-17 P1 *was* a recovery-path bug: the admin cookie carried no binding to the admin key, so rotating the key (the recovery action after a leak) did not revoke outstanding admin sessions - "the broken recovery path OUT of the P0". Fixed and re-verified at 5c8e326. The general rule it teaches: a recovery action must invalidate everything the old factor minted. The admin factor is still a bearer key (>= 16 chars, now rate-limited); the cockpit's ~180-line SimpleWebAuthn pattern is a drop-in upgrade for a single-operator admin.

## How this connects to the wiki
- Strengthens: `[[2026-09-30-magic-link-passwordless-threat-model]]` - magic link is Alt. Ego's login AND recovery; this brief explains why that path is the one to harden first.
- Strengthens: `[[2026-10-18-revocation-rolling-jwt-sessions-request-time-authz]]` - recovery must revoke; the auctus-portal admin-cookie P1 is the worked example.
- Strengthens: `[[2026-11-04-email-sender-auth-spf-dkim-dmarc-arc]]` - when email is the recovery root, email-channel integrity is authentication infrastructure.
- Strengthens: `[[2026-09-12-oauth-scope-token-lifetime-trust-boundary]]` - an ambient Vercel token is a recovery path into every project whose auth lives in env.
- Strengthens: `[[2026-10-02-cookie-prefixes-domain-scoping-session-fixation]]` - origin/RP-ID scoping is the same "who is this bound to" question as cookie scoping.
- New page worth writing: `[[phishing-resistant-authentication]]` - origin binding as the definition, OTP/push/email as the non-examples.
- New page worth writing: `[[account-recovery-weakest-path]]` - recovery = alternate authentication; must notify, must revoke, should be rare (two authenticators).

## Where we're uncertain
- NIST 800-63B-4 final (2025-07-31) exact failed-attempt cap for non-biometric authenticators not re-read; 100 is the rev-3 text and appears in rev-4 drafts (unverified for final).
- RFC 6238 s5.2 sentence retrieved truncated after "The verifier MUST NOT accept"; the completion is the widely quoted text, not re-read this pass.
- WebAuthn L3 steps were read from search extracts of w3.org/TR/webauthn-3, not a full fetch; numbering differs between L2 and L3 (L2 had a known step-numbering gap).
- Cockpit claims are code-read only; no ceremony was executed. Whether the installed `@simplewebauthn/server` version enforces BE consistency without a stored BE value was not checked.
- That `vercel.app` is on the Public Suffix List (so a cockpit on `*.vercel.app` gets a project-specific rpId) is recalled, not re-verified.
- Whether the Teams TOTP seed sits in a cloud-synced authenticator app is unknown.

## If Kenneth wants to push further
- Hands-on: add a second credential to the cockpit's `COCKPIT_PASSKEY` parser and run both ceremonies against `localhost` with a real authenticator - that turns section 2 from code-read into executed.
- Next topic: device-bound session credentials (DBSC) and token binding - what stops a stolen *session cookie* after a perfect passkey login, which passkeys alone do not.

## Sources

Accessed 2026-11-08. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **W3C, Web Authentication Level 3 (Recommendation).** https://www.w3.org/TR/webauthn-3/ - rpIdHash, flags incl. BE/BS, signCount rule, s7.2 assertion verification. Tier: primary.
2. **NIST SP 800-63B-4, Digital Identity Guidelines: Authentication and Authenticator Management (final 2025-07-31).** https://pages.nist.gov/800-63-4/sp800-63b.html ; record https://csrc.nist.gov/pubs/sp/800/63/B/4/final - phishing resistance definition, OTP excluded, AAL2 must offer a phishing-resistant option, recovery notifications, two-authenticator advice, syncable authenticators. Tier: primary.
3. **RFC 6238, TOTP: Time-Based One-Time Password Algorithm.** https://www.rfc-editor.org/info/rfc6238/ - step size, skew window, s5.2 single-use. Tier: primary.
4. **OWASP Multifactor Authentication Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html - recovery as alternate authentication, no weaker than primary; recovery options. Tier: primary (OWASP guidance).
5. **OWASP Passkey Security Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Passkey_Security_Cheat_Sheet.html - recovery codes as secrets, email/SMS recovery bypass warning. Tier: primary (OWASP guidance).
6. **MDN, AuthenticatorAssertionResponse.** https://developer.mozilla.org/docs/Web/API/AuthenticatorAssertionResponse - what the assertion signs. Tier: trade.
7. **WorkOS, account recovery under NIST 800-63B-4.** https://workos.com/blog/security-questions-nist-800-63b-4-account-recovery - orientation on rev-4 recovery methods; not load-bearing. Tier: scraped.
8. **RFC 4226, HOTP.** https://www.rfc-editor.org/rfc/rfc4226 - s4 R6 key length, s7.3 throttling (cited from `teams_channel.py:160` and the RFC; not re-read this pass). Tier: primary.
9. **Kenneth's source (read and, where stated, executed):** `os/forge/command-channel/src/command_channel/stepup.py`, `tests/test_stepup.py`, `os/forge/teams-front-door/src/teams_channel.py:156-164`, `os/forge/muse-mcp/server.py:207,615`, `os/forge/cockpit-vercel/web/lib/passkey.ts`, `web/lib/env.ts`, `REPORT.md`, `SETUP.md`. Tier: primary (source).
10. **`areas/learning/security-ledger.md`** entries 2026-08-17 (auctus-portal admin cookie / lockout), 2026-09-30 (Alt. Ego magic-link P1/P1/P2), 2026-10-21 (Teams window per-identity), 2026-10-22 (TOTP cross-process race), lesson les-00029 (Vercel token reach). Tier: primary (own audit record).

Save to: JARVIS/wiki/raw/agents/vision/2026-11-08-passkeys-totp-account-recovery.md - ready to /ingest after save.
