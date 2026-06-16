---
agent: vision
query: Password hashing — bcrypt vs argon2id, work factors, and why fast hashes are the vuln
date: 2026-06-15
mode: concept
domain: crypto
top_finding: A password hash must be deliberately SLOW and memory-hard — the security comes from making each guess expensive, so a fast hash (MD5/SHA-256) is the vulnerability, not a weak choice; Argon2id (memory-hard) is the 2026 first choice, bcrypt (work-factor ≥10, 72-byte cap) is the acceptable legacy default, and Supabase Auth already does bcrypt cost-10 for you.
applies_to: [alt-ego, auctus, jarvis, general]
connects_to: [supabase-auth-model, supabase, alt-ego, propsignal-ai, secrets-hygiene]
---

# Password Hashing — bcrypt vs Argon2id, Work Factors, and Why Fast Hashes Are the Vuln

## Mode
**concept** — this is a craft fundamental Kenneth is learning, and the goal is the correct mental model + retention + landing it on his actual stack, not a one-off lookup. It sits directly under the auth bricks already in the wiki ([[supabase-auth-model]]).

## Answer
A password hash exists to do one job: make **each guess expensive enough that an attacker who steals your password database still can't crack it.** That means the algorithm must be *deliberately slow* and, ideally, *memory-hard*. This is the inversion that trips people up — for everything else in computing, faster is better; for password storage, **fast is the vulnerability.** MD5/SHA-1/SHA-256 are catastrophically wrong for passwords not because they're "broken" cryptographically (SHA-256 isn't) but because they're *fast*: a single GPU does billions of SHA-256/sec, so a stolen hash file falls in hours [1, OWASP]. The right tools are **purpose-built slow KDFs** with a tunable cost: **Argon2id** (the 2026 first choice — memory-hard, RFC 9106 [2]), then **scrypt**, then **bcrypt** (acceptable legacy, work factor ≥ 10), then **PBKDF2** only when FIPS-140 forces it [1, OWASP]. For Kenneth specifically: **Supabase Auth already does this correctly** — bcrypt with a per-user salt at cost 10, with automatic upgrade-on-login — so for Alt. Ego the rule is "don't roll your own and don't fight it." The danger zone is anywhere he stores credentials *outside* Supabase Auth: a Streamlit tool, a PropSignal interim login, a JARVIS channel password.

## How it works

**Why slow + salted + memory-hard is the whole game**
- **Salt** defeats precomputation. A per-password random salt (NIST: SHALL be ≥ 32 bits; OWASP/practice: 128 bits) means the attacker can't use rainbow tables or amortize one cracked hash across the whole database — every password must be attacked individually [1, OWASP; 5, NIST SP 800-63B]. Salt is stored *with* the hash; it's not secret. It's a uniqueness device, not a confidentiality device.
- **Slowness (work factor / iterations)** is the core lever. The KDF runs a tunable number of rounds so a single verification costs ~tens to ~hundreds of milliseconds on your server — imperceptible for one login, ruinous when an attacker needs to try 10 billion candidates. You tune the cost so legitimate auth stays fast and offline cracking stays expensive, and you **raise it over time** as hardware improves (NIST: cost "SHOULD be increased over time" [5]).
- **Memory-hardness** is the modern upgrade and the reason Argon2id beats bcrypt. bcrypt is CPU-slow but cheap on RAM, so attackers build GPU/FPGA/ASIC rigs with thousands of parallel cores to grind it. A *memory-hard* function (Argon2, scrypt) forces each guess to allocate a large block of RAM (Argon2id: tens of MiB to GiB), and RAM is the one resource you can't cheaply parallelize on a GPU/ASIC. So memory-hardness collapses the attacker's hardware advantage [2, RFC 9106 §; 1, OWASP].

**Argon2id — the 2026 default [2, RFC 9106]**
- Three variants: **Argon2d** (data-dependent memory access — max GPU resistance but vulnerable to side-channel timing; meant for crypto/PoW, *not* passwords), **Argon2i** (data-independent — side-channel safe), **Argon2id** (hybrid: runs as Argon2i for the first half-pass, Argon2d after). RFC 9106 makes **Argon2id the recommended default** because it's "optimized for more realistic settings, where the adversary can possibly access the same machine, use its CPU, or mount cold-boot attacks" — i.e. it gets both side-channel protection *and* the brute-force cost savings of data-dependent access.
- Parameters: `m` = memory (KiB), `t` = iterations/time cost, `p` = parallelism/lanes.
- **RFC 9106's two recommended configs:** (1) `t=1, p=4, m=2^21` (2 GiB RAM), 128-bit salt, 256-bit tag; (2) `t=3, p=4, m=2^16` (64 MiB RAM), 128-bit salt, 256-bit tag. The RFC targets high-security servers.
- **OWASP's floor** (more realistic for a web app server pool): minimum **m=19 MiB (19456 KiB), t=2, p=1**, with a tradeoff ladder up to m=47104, t=1, p=1 — all equivalent security, pick by what your hardware tolerates [1, OWASP]. Note OWASP's floor is far below the RFC's config #1; the RFC config assumes you can dedicate 2 GiB per hash, which a shared web server usually can't.

**bcrypt — acceptable legacy, with two sharp edges [1, OWASP]**
- Use **work factor (cost) ≥ 10.** Cost is logarithmic: each +1 doubles the work. Supabase's stored hashes show `$2a$10$…` — cost exactly 10 [4, supabase/auth #1750].
- **72-byte input truncation (the bug that bites):** bcrypt silently ignores everything past the first **72 bytes** of the password. So `"correct-horse-…[72 bytes]…-AAAA"` and `"…-BBBB"` hash identically. For most human passwords this never matters, but it breaks if you (a) allow very long passphrases, or (b) pre-hash. **Null-byte truncation** is the nastier cousin: some bcrypt implementations also truncate at the first `\0` byte.
- **Pre-hashing is dangerous, don't do it naively.** The common "fix" for the 72-byte limit is to SHA-256 the password first, then bcrypt the digest. OWASP flags this as **dangerous**: it enables **password shucking** (if the same SHA-256 is reused elsewhere, an attacker who has plaintext-or-cracked SHA hashes from another breach can "shuck" the bcrypt layer off cheaply) and reintroduces null-byte issues (a hex/raw digest can contain `\0`). If you must pre-hash, OWASP's safe construction is `bcrypt(base64(hmac-sha384(password, pepper)), salt, cost)` — base64 removes null bytes, and the HMAC pepper blocks shucking [1, OWASP].

**Pepper — defense in depth, not a substitute [1, OWASP; 5, NIST]**
- A **pepper** is a single secret value mixed into the hash (via HMAC) that is **NOT stored with the hash** — it lives in an env var / KMS / HSM, separate from the database. If the DB leaks but the pepper doesn't, every stolen hash is uncrackable without also breaching the secret store. NIST 800-63B frames this as the verifier "SHOULD perform an additional iteration of a keyed hashing or encryption operation using a secret key … stored and used within a hardware-protected area" [5].
- Pepper is *additive* — it never replaces salt + slow hash. And it has an operational cost: rotating a pepper invalidates every existing hash unless you version them.

**NIST SP 800-63B (the compliance bar) [5]**
- Salt SHALL be ≥ 32 bits and stored alongside the hash. Use an approved password hashing scheme taking (password, salt, cost) as inputs. Cost SHOULD be as high as practical and SHOULD increase over time. NIST notably does **not** mandate memory-hardness or a specific iteration count — it's outcome-oriented, which is why OWASP/RFC 9106 are the better sources for *concrete numbers*. OWASP > NIST for "what do I actually set."

**Why fast hashes are the vuln, stated plainly [1, OWASP]**
- "Fast hashing algorithms such as SHA-256 are not suitable for password storage because they allow attackers to perform large numbers of guesses quickly." A modern GPU does ~10^9–10^10 SHA-256/sec. An 8-char password from a 95-char alphabet is ~6.6×10^15 candidates — crackable in days unsalted, and rainbow-tabled instantly if there's no salt. The same password under Argon2id at OWASP's floor (~tens of ms + 19 MiB RAM per guess) is offline-uncrackable at scale because the attacker can't fit enough parallel memory blocks on the hardware. Same secret, same attacker, opposite outcome — the *only* variable is the deliberate cost of the function.

## How this applies to Kenneth's stack

**Alt. Ego (Next.js + Supabase) — you're already correct, the rule is "don't break it."**
- Supabase Auth (the GoTrue fork) hashes every password with **bcrypt + per-user random salt** into `auth.users.encrypted_password` (the column name is a misnomer — it's a hash, not encryption) [3, Supabase docs; 4, supabase/auth #1750]. The stored format `$2a$10$…` = bcrypt cost 10 = OWASP's minimum acceptable work factor.
- Two useful facts: (1) Supabase's verifier can *check* bcrypt, Argon2i/Argon2id, and Firebase scrypt hashes — that's the **migration path** if Alt. Ego ever imports users from another platform; and (2) `Authenticate` **detects outdated hashes and re-hashes on successful login** [3, Supabase docs]. So if Supabase raises the default cost later, existing users get upgraded transparently as they log in. The hashing brick under [[supabase-auth-model]] is therefore *managed* — Kenneth never touches the KDF.
- **What Kenneth must NOT do:** store any password himself in a Supabase *table* (e.g. a `profiles` or custom-credentials row). The moment a password leaves `auth.users` and lands in app-managed storage, RLS and the managed hashing both stop protecting it, and he's on the hook for the whole bcrypt/Argon2id discipline above. Keep all credentials in Supabase Auth.
- Minor watch: bcrypt cost 10 is the *floor*. If Alt. Ego ever holds sensitive persona/journaling data and Kenneth wants margin, the open question is whether Supabase exposes a cost-factor knob (it historically has not been user-tunable — see Uncertainty).

**PropSignal AI — this is where it actually bites.** The wiki already flags PropSignal as functionally single-tenant with **no real auth in front of the Streamlit URL**, and the gate to customer #2 is a real Supabase Auth rebuild ([[propsignal-ai]], [[2026-05-22-ultron-prop-signal-client-readiness]]). If, as an *interim* before that rebuild, Kenneth bolts on any homegrown login (a Streamlit `st.text_input` password check, a config-file credential), the rule is absolute: **never store a plaintext or fast-hashed password.** Either (a) wait and do it inside Supabase Auth, or (b) if forced to hand-roll for one interim user, use Argon2id via a vetted library (`argon2-cffi` in Python) at OWASP's floor (m=19 MiB, t=2, p=1) with a per-user salt — never `hashlib.sha256(password)`.

**Auctus deliverables (Streamlit/Python tools).** Same rule for any client tool with a login: use `argon2-cffi` (Argon2id) or `passlib`'s bcrypt, never SHA. A client-facing tool that stores SHA-256'd passwords is a finding Ultron would flag P0, and it's exactly the kind of thing that looks "done" but isn't.

**JARVIS.** Channel doorways (Slack/SMS/email allowlists) authenticate by *identity* (user-ID allowlist), not passwords — correct, no hashing needed there. But if any future JARVIS surface adds a shared password or API-style secret-comparison, remember: a *secret/token* comparison wants **constant-time equality** (`hmac.compare_digest`) to avoid timing leaks; a *user password* wants a **slow KDF**. Different tools for different jobs — don't slow-hash an API token, don't fast-compare a password.

## How this connects to the wiki

- **Strengthens:** [[supabase-auth-model]] — that page covers JWT/refresh/storage but is silent on *credential storage*; this is the missing brick (bcrypt cost-10, auto-rehash, the migration verifier). The two together = the complete Supabase Auth picture.
- **Strengthens:** [[supabase]] — adds the password-hashing fact to the platform hub.
- **Strengthens:** [[propsignal-ai]] — reinforces that the interim-auth temptation has a specific footgun (homegrown credential storage), not just "no auth."
- **Relates:** [[secrets-hygiene]] (2026-06-01 brief) — pepper storage is the same discipline as env/KMS secret handling; a pepper is a secret subject to all the rotation/exposure rules in that brief.
- **New page worth writing:** [[password-hashing]] — a concept hub (KDF families, work factors, memory-hardness, pepper, the fast-hash anti-pattern) that [[supabase-auth-model]] and any future credential-storage audit cite. Strong candidate for ingest into `pages/concepts/`.
- **New page worth writing (smaller):** [[key-derivation-functions]] — if Kenneth later does anything with encryption-at-rest or deriving keys from passwords, the KDF-vs-password-hash distinction deserves its own node.

## Where we're uncertain
- **Supabase bcrypt cost tunability:** confirmed Supabase uses bcrypt and stores cost-10 hashes [4]; I did **not** find primary confirmation that the cost factor is user-configurable, nor that Supabase plans to move new hashes to Argon2id. (inference) it is likely fixed at the GoTrue default and not exposed to project owners — verify in current Supabase Auth source/config if this matters for an Alt. Ego threat model.
- **OWASP vs RFC 9106 Argon2id numbers diverge by ~100x on memory** (OWASP floor 19 MiB vs RFC config 2 GiB). This is not a contradiction — RFC targets dedicated high-security servers; OWASP targets shared web infra. The right value is hardware-dependent; both are current as of their latest revisions (OWASP cheat sheet is continuously updated; RFC 9106 is Sept 2021).
- **NIST SP 800-63B revision:** I fetched the SP 800-63-4 / 800-63B-4 draft-or-final at pages.nist.gov. The keyed-hash/HSM "SHOULD" and 32-bit salt floor are stable across revisions, but exact section numbering may shift between the draft and final — treat the *requirements* as load-bearing, the citation anchor as approximate.
- **Password shucking** mechanics are summarized from OWASP's warning, not from the original shucking research; the defensive takeaway (don't naively pre-hash; if you must, HMAC-with-pepper then base64) is solid and primary-sourced via OWASP.

## If Kenneth wants to push further
1. **Hands-on calibration:** run `argon2-cffi`'s benchmark on his actual server hardware to find the m/t/p that yields ~250–500 ms per hash — the practical way to "set the work factor" rather than copying a number. Pairs well with a `[[password-hashing]]` page that records the chosen params.
2. **Dossier on password shucking + the bcrypt-pre-hash trap** — go to the original shucking talk/writeup and the bcrypt null-byte CVEs, so the "pre-hashing is dangerous" rule is understood at the exploit level, not just as an OWASP warning. Good Vision dossier candidate, and directly defensive for any future custom-credential surface.

## Sources

Accessed 2026-06-15. Tiers: **primary** (spec/RFC/source/official docs/CVE/paper), **trade** (established engineering journalism, conf talks, recognized practitioner writing), **scraped** (SO/blog/marketing/Wikipedia).

1. **OWASP Password Storage Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html — algorithm ranking + exact work factors (Argon2id m=19MiB/t=2/p=1; bcrypt cost≥10, 72-byte cap; scrypt 2^17; PBKDF2 600k SHA-256), pre-hashing/shucking warning, pepper construction, the fast-hash rationale. Tier: **primary** (OWASP guidance).
2. **RFC 9106 — Argon2 Memory-Hard Function for Password Hashing and Proof-of-Work.** https://www.rfc-editor.org/rfc/rfc9106.html — the three variants, why Argon2id is the default, the two recommended parameter configs (2 GiB and 64 MiB), memory-hardness rationale. Tier: **primary** (IRTF/IETF RFC, Sept 2021).
3. **Password security | Supabase Docs.** https://supabase.com/docs/guides/auth/password-security — bcrypt + per-user salt in `encrypted_password`; verifier supports bcrypt/Argon2i/Argon2id/Firebase-scrypt; auto re-hash of outdated hashes on login. Tier: **primary** (vendor official docs).
4. **supabase/auth issue #1750 (Firebase scrypt → Supabase bcrypt migration).** https://github.com/supabase/auth/issues/1750 — confirms stored format `$2a$10$…` (bcrypt cost 10) and the algorithm-mismatch migration limitation. Tier: **primary** (source/issue tracker).
5. **NIST SP 800-63B (Digital Identity Guidelines — Authentication).** https://pages.nist.gov/800-63-4/sp800-63b.html — salt ≥ 32 bits stored with hash; approved hashing scheme (password, salt, cost); cost as high as practical and increasing over time; optional keyed-hash in HSM. Tier: **primary** (NIST standard).

### Triangulation notes
- **"Use a slow, salted, memory-hard KDF; never a fast hash for passwords"**: triangulated across OWASP [1], RFC 9106 [2], NIST 800-63B [5]. They converge on slow+salted; OWASP and RFC 9106 add the memory-hardness requirement and the concrete numbers, NIST stays outcome-oriented and adds the HSM-keyed-hash layer. No disagreement on substance — only on *how specific* each is (OWASP most prescriptive, NIST least).
- **Argon2id as the 2026 first choice**: RFC 9106 designates it the default variant [2]; OWASP ranks it first among recommended algorithms [1]. Independent, converge.
- **Supabase = bcrypt cost-10, managed**: docs [3] + the live hash string in issue #1750 [4] independently confirm bcrypt at cost 10. Converge.
