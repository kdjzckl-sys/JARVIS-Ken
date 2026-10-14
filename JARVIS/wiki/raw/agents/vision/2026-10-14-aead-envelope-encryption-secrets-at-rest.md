---
agent: vision
query: Authenticated encryption and envelope key management for secrets at rest in Postgres — AES-GCM nonce-reuse catastrophe, AEAD associated data to bind a ciphertext to its row, KMS/DEK envelope design, and rotating keys without downtime (OAuth refresh tokens, client credentials)
date: 2026-10-14
mode: concept
domain: crypto
top_finding: AES-GCM fails catastrophically on one repeated (key, IV) pair; it gives up the plaintext XOR and the GHASH key, so forgeries follow. AAD is what stops a ciphertext from being valid in someone else's row. In Kenneth's stack, no repo encrypts anything at the application layer. Alt. Ego's google_oauth_tokens stores Google refresh tokens as plaintext `text`, no code path ever reads them, and the table fills the moment GOOGLE_CALENDAR_SCOPE=1 is flipped.
applies_to: [alt-ego, jarvis, auctus]
connects_to: [cryptographic-misuse, supabase-auth-model, 2026-10-09-postgres-backup-pitr-restore-drills, 2026-09-22-least-privilege-secret-loading-in-process, 2026-09-12-oauth-scope-token-lifetime-trust-boundary, 2026-09-10-signature-attestation-claim-provenance-credentials]
---

# Authenticated encryption + envelope key management for secrets at rest

## Mode
Concept. This is a technique Kenneth will implement, not a single CVE or RFC. It needs the mechanics, the misuse modes, and a concrete landing on the one table in his stack that needs it.

## Answer
Encrypt long-lived credentials in the application, before they reach Postgres. Use AES-256-GCM (an AEAD) with a fresh random 96-bit IV per encryption, a full 128-bit tag, and associated data that names the row and column. Wrap the data key with a key-encryption key (KEK) held outside the database, and store a key id next to every ciphertext so rotation is a background re-wrap, not an outage. GCM's one unforgiving rule: **never let a (key, IV) pair repeat.** NIST calls that requirement "almost as important as the secrecy of the key" [1]. One repeat leaks the XOR of the two plaintexts and lets an attacker recover the integrity key [1][2].

Measured against today's code, Kenneth has **zero application-layer encryption in any repo** (verified below). The highest-value target is Alt. Ego's `public.google_oauth_tokens.refresh_token`, a plaintext `text` column. Right now it is latent and write-only. Encrypt it, or stop storing it, before `GOOGLE_CALENDAR_SCOPE=1` is ever set.

## How it works

**1. AEAD contract (RFC 5116).** Encrypt(K, N, P, A) → C. Decrypt either returns P or fails. The associated data A is "authenticated, but not encrypted" [2 §2.1]. Every nonce given to the encryption operation under one key "MUST be distinct" [2 §2.1]. GCM outputs a ciphertext the length of the plaintext plus a tag T. NIST recommends supporting only 96-bit IVs [1 §5.2.1.1]. Tag length t ∈ {128,120,112,104,96}, plus 64/32 only under Appendix C limits [1 §5.2.1.2].

**2. Why nonce reuse is catastrophic, not a degradation.** GCM is CTR-mode encryption plus a GHASH polynomial MAC keyed by H = E_K(0¹²⁸).
- Same (K, IV) twice means the same keystream, so C₁ ⊕ C₂ = P₁ ⊕ P₂. Knowing or guessing one plaintext reveals the other [2 §5.1.1].
- Two tags under the same IV give a polynomial equation in H. Solving it recovers H, and after that the attacker forges arbitrary ciphertext/tag pairs [2 §5.1.1][1 §8, App. A]. NIST's appendix states the outcome: the adversary "essentially could control the plaintext output of the authenticated decryption function" [1 App. A].
- **Lab-verified on this box (Node v24.13.1, own data, 2026-10-14):** two refresh-token-shaped plaintexts encrypted under one key+IV; XORing both ciphertexts with plaintext #1 recovered plaintext #2 byte for byte (`true`).

**3. The IV budget.**
- NIST's uniqueness bound: the probability of a repeated IV under one key on distinct inputs must be ≤ 2⁻³² [1 §8].
- Random IVs: total invocations per key "shall not exceed 2³²" [1 §8.3].
- Deterministic (counter) IVs avoid that cap, but need an atomic counter that survives restarts and concurrent writers. That is exactly the cross-process state Kenneth's ledger keeps catching (TOCTOU, lost updates).
- **Use random IVs** from `crypto.randomBytes(12)` and stay far below 2³².
- (inference) Alt. Ego load: 1,000 calendar-connected users × 24 hourly access-token refreshes ≈ 24k encryptions/day, so 2³² ≈ 4.29×10⁹ lasts ~490 years per key. The bound is not the risk. The risk is *code* that reuses an IV: a constant, `Buffer.alloc(12)`, an IV derived from `user_id`, or a counter reset on deploy.

**4. Associated data binds the ciphertext to its row.** Without AAD, a valid ciphertext is valid *anywhere*.
- Attack: someone with SQL **write** but not the key (SQLi, a leaked `DATABASE_URL`, an agent with `run_sql`) copies the victim's `refresh_token` ciphertext into their own row. The app decrypts it under the attacker's session and reads the victim's calendar.
- AAD = `altego:google_oauth_tokens:refresh_token:v1:<user_id>` makes that decrypt fail.
- **Lab-verified:** ciphertext made with AAD for user-A threw `Unsupported state or unable to authenticate data` when decrypted with AAD for user-B. The same ciphertext encrypted without AAD decrypted fine after being "moved."
- AWS gives the same rule: the encryption context is "cryptographically bound to the encrypted data so that the same encryption context is required to decrypt" [5]. AAD is **not secret**: it is stored and logged in clear [5]. Never put the token in it.

**5. Tag-length trap in Node (version-specific).**
- Node's `decipher.setAuthTag()` accepts any NIST-legal length unless `authTagLength` is pinned [4].
- A truncated tag in a stored row (an attacker-written 4-byte tag) cuts forgery cost from 2¹²⁸ to 2³² tries.
- **Lab-verified on v24.13.1:** a 4-byte tag was ACCEPTED, with only a `DEP0182` deprecation warning. With `{ authTagLength: 16 }` it threw `Invalid authentication tag length: 4`.
- Node v26.0.0 makes this an error by default [4]. Kenneth's box runs v24, so **always pass `authTagLength: 16`** to `createDecipheriv`.

**6. Envelope encryption.**
- Data is encrypted with a data encryption key (DEK). The DEK is encrypted ("wrapped") by a KEK. The wrapped DEK is stored next to the ciphertext [3][5][6].
- Google's guidance: generate DEKs locally, never store a plaintext DEK, and "the KEK never leaves Cloud KMS" [6]. KMS `Encrypt`/`Decrypt` input is capped at 64 KiB, so bulk data is encrypted locally [6].
- OWASP: store the KEK separately from the DEK. When both are reachable together, as on shared hosting, the value is "limited" [3]. Also: "Avoid storing keys in environment variables" [3], though OWASP's stated reason is accidental dumps (phpinfo). (inference) On Render/Vercel the platform's encrypted env store is the realistic stage-1 home for a KEK, as long as it is a *different* secret from the DB URL. The point is that one leak (a `pg_dump`, a Neon PITR branch, an MCP `run_sql`) yields ciphertext only.

**7. Key commitment, the subtle one.**
- Plain AES-GCM is not key-committing. A crafted ciphertext can decrypt validly under two different keys to two different plaintexts [5].
- The AWS Encryption SDK's default suite adds HKDF plus a commitment string for this reason [5].
- (inference) This matters for multi-recipient or multi-key designs, and much less for one server-held key encrypting its own tokens. Don't build multi-KEK decrypt-with-any logic on raw GCM without it.

**8. Rotation without downtime.**
- Store `key_id` with every row and keep old keys decrypt-only. Write new rows under the current key, then re-encrypt lazily on the next write plus a batch sweep. Retire the old key only after `count(*) where key_id = old` = 0, and keep it long enough to read old backups [3].
- Google: a new DEK per write means "you don't need to rotate the DEKs". Rotate KEKs regularly and after an incident [6]. With envelope encryption, KEK rotation is a **re-wrap of DEKs, not a re-encrypt of data**.

**9. Why not pgcrypto.** `pgp_sym_encrypt(data, key)` runs inside the server, so "all the data and passwords move between pgcrypto and client applications in clear text". You must "trust both system and database administrator", and "if you cannot, then better do crypto inside client application" [7]. The key also travels as a SQL parameter: into statement logs on error, `pg_stat_activity`, and any tool with query visibility. It defends against nothing that a DB-only compromise brings.

## How this applies to Kenneth's stack

The code was inspected on 2026-10-14 by an Explore pass, and the load-bearing lines were re-read directly. The application layer has zero `createCipheriv`/`setAAD`/`pgp_sym_encrypt`/Fernet across auctus-portal, Alt. Ego, and JARVIS code dirs. The only `pgcrypto` hit is `Alt.-Ego-/server/migrations/neon/0001_init.sql:42`, used for `gen_random_uuid()`. Crypto in use is HMAC only (`auctus-portal/lib/auth.ts:77`, `Alt.-Ego-/server/routes/_tokens.js:29,46` with `timingSafeEqual` at `:65`). So there is **no IV-reuse bug today, because there is no encryption to misuse.** The task is to build it right once.

**Alt. Ego — `google_oauth_tokens` (the real target).**
- `0001_init.sql:131` says *"SENSITIVE: refresh_token is a long-lived key to a user's calendar"*. `:136` declares `refresh_token text not null`; `:137` `access_token text`.
- `server/routes/auth.js:362-369` upserts `tok.refresh_token` raw. `:373-376` updates `access_token` raw.
- **No code anywhere in the repo reads this table.** Grep for `refresh_token|oauth_tokens` excluding node_modules hits only the schema, these two writes, and `DEPLOY_RUNBOOK.md:174`. A credential nothing reads is pure liability. OWASP's strongest control is "not storing sensitive data at all" [3].
- **Latent, gated.** The scope is requested only when `GOOGLE_CALENDAR_SCOPE === '1'` (`auth.js:202,207,275`). Locally it appears only in `server/.env.example`. The prod (Render) env value is unchecked.
- Since Neon replaced Supabase, the connection string is the whole boundary. Anything that holds it (a dump, a PITR branch, the Neon MCP `run_sql` this very session exposes, the off-account `pg_dump` the 2026-10-09 PITR brief recommended) holds every user's calendar key in plaintext. That last one matters most: **the backup recommendation multiplies plaintext copies unless this ships first.**
- **Order of operations:**
  1. Don't flip `GOOGLE_CALENDAR_SCOPE` until a reader exists *and* (2) lands.
  2. Change the columns to `refresh_token_ct bytea`, `refresh_token_iv bytea`, `refresh_token_tag bytea` (or one versioned blob `v1|key_id|iv|tag|ct`), plus `key_id text not null`.
  3. Encrypt with `aes-256-gcm`, `randomBytes(12)`, AAD `altego:google_oauth_tokens:refresh_token:v1:${user.id}`, and decrypt with `{authTagLength:16}`.
  4. Stage-1 KEK: `TOKEN_KEK_<id>` in the host env, distinct from `DATABASE_URL`. Stage 2: wrap per-row DEKs with GCP KMS. Google OAuth already means a GCP project exists. (inference: no GCP KMS setup was verified.)
  5. Don't persist `access_token` at all. It lives 1 hour; mint it from the refresh token on demand.
  6. On suspected compromise, encryption is not the remedy: revoke the grants at Google.
- Same pattern, browser side: `alt-ego-app.html:8572` stores a user-pasted LLM `apiKey` raw in localStorage (gated by `PASTE_KEY_ALLOWED`, `:8662`). (inference) Client-side encryption can't help here, because the key would sit next to it in the same origin. The control is XSS hygiene (CSP brief 2026-09-13) plus keeping the flag off.

**JARVIS.**
- `jarvis-ui/apps/web/scripts/bootstrap-google-oauth.mjs:48-56` writes `GOOGLE_REFRESH_TOKEN` into `.env.local` via `fs.writeFile(ENV_PATH, next, "utf8")` with no `mode`. The Gmail bootstraps (`bootstrap-gmail-oauth.mjs:65`, `bootstrap-gmail-readonly.mjs:135`) do the same.
- `lib/reels.ts:293` shows the codebase already knows `mode: 0o600`. (inference) On Windows NTFS `mode` is mostly ignored. The real control there is the user-profile ACL plus least-privilege loading (2026-09-22 brief), not encryption. A DPAPI-backed store (Windows Credential Manager) is the "KEK outside the data" equivalent on this box.

**Auctus portal — adjacent hygiene finding, P1-shaped, not crypto.**
- `C:/Users/lionelke/Downloads/auctus-portal/.env.local.bak-20260825222303` contains a **live `STRIPE_SECRET_KEY`** (value not reproduced).
- `git check-ignore` returns exit 1 and `git status` shows `?? .env.local.bak-20260825222303`: untracked, **not ignored**. `.gitignore:19` `.env*.bak` doesn't match a name that *continues past* `.bak`. The comment at `:15-16` already names this exact suffix trap for `.env.local.bak` but missed the timestamped form.
- One `git add .` commits a live Stripe key. Fix XS: delete the file (or move it out of the repo), add `.env*.bak*` / `.env*-*`, and rotate the key if the file was ever copied off-box.
- No OAuth/API-key columns exist in auctus-portal. Client engagement docs (`db/schema.sql:17` `doc jsonb`) and uploads (`:67` `bytes bytea`) rely on Neon storage encryption plus RLS/revokes (`:124-137`). That is fine against disk theft and does nothing against a leaked connection string. (inference) Field-encrypt client uploads only if a client contract demands it. It is not today's highest-value move.

## How this connects to the wiki
- Strengthens: `[[cryptographic-misuse]]`. Adds the three concrete AEAD misuse modes (IV reuse, missing AAD, unpinned tag length), each lab-reproduced on Node 24.
- Strengthens: `[[supabase-auth-model]]`. Post-Neon, Alt. Ego holds the Google refresh tokens that Supabase used to hold (`0001_init.sql:129` "Supabase used to hold this; now we do"), and with them the duty to encrypt them.
- Strengthens: `[[2026-10-09-postgres-backup-pitr-restore-drills]]`. Off-account `pg_dump` + PITR = more plaintext copies of credentials until this lands. Encrypt before you replicate.
- Strengthens: `[[2026-09-22-least-privilege-secret-loading-in-process]]`. The KEK is one more secret that must be loaded only where the token decrypt happens.
- Strengthens: `[[2026-09-10-signature-attestation-claim-provenance-credentials]]`. HMAC proves origin; AEAD adds secrecy. Same "what does the primitive attest" frame.
- New page worth writing: `[[envelope-encryption]]`. DEK/KEK, key_id versioning, re-wrap vs re-encrypt.
- New page worth writing: `[[aead-associated-data-binding]]`. AAD as the row-binding control, with the row-swap attack.

## Where we're uncertain
- Prod `GOOGLE_CALENDAR_SCOPE` value on Render is **unchecked**. If it is `1`, the table may already hold live plaintext refresh tokens and this moves from latent to live.
- Whether the stray `.env.local.bak-*` was ever synced off-box (OneDrive/iCloud/backup) is unknown. That decides whether rotation is required or just prudent.
- The ~490-year IV-budget figure is inference from an assumed refresh rate, not measured traffic.
- The full NIST 800-38D Appendix A text and Joux's original paper were read only via extracted fragments. The forgery claim is triangulated across [1][2], not re-derived.
- Key commitment's practical relevance to a single-key server design is inference. Partitioning-oracle attacks (Len–Grubbs–Ristenpart) were not read this pass.

## If Kenneth wants to push further
- Write `lib/sealed.ts` (seal/open with versioned blob, AAD builder, `authTagLength:16`) plus a property-based test using the 2026-10-10 pattern. Generators should include wrong-AAD, truncated tag, flipped IV bit and swapped rows, and the test must run against a deliberately broken implementation first to prove it can fail.
- A second pass on AES-GCM-SIV (RFC 8452, nonce-misuse-resistant) and XChaCha20-Poly1305 (192-bit nonces). These are the "make IV reuse survivable" alternatives, and what libsodium/Tink default to.

## Sources

Accessed 2026-10-14. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade**, **scraped**.

1. **NIST SP 800-38D, *Recommendation for Block Cipher Modes of Operation: GCM and GMAC* (Dworkin, 2007).** https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf. §5.2.1.1 96-bit IV, §5.2.1.2 tag lengths, §8 uniqueness ≤2⁻³², §8.3 2³² invocation cap, App. A forgery consequence, App. B authentication assurance. Tier: primary.
2. **RFC 5116, *An Interface and Algorithms for Authenticated Encryption* (McGrew, 2008).** https://www.rfc-editor.org/rfc/rfc5116.html. §2.1 AD definition and nonce MUST-be-distinct, §3.2 nonce formation, §5.1.1 GCM nonce-reuse loses confidentiality and the hash key. Tier: primary.
3. **OWASP Cryptographic Storage Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html. Authenticated modes first, DEK/KEK separation, key storage outside data, rotation by key-id tagging, "not storing" as strongest control. Tier: primary (standards body guidance).
4. **Node.js v26 `crypto` docs.** https://nodejs.org/api/crypto.html. `setAuthTag`/`setAAD` semantics; changelog: short GCM tags without `authTagLength` deprecated v22.0.0/v20.13.0, disallowed v26.0.0. Behaviour on installed v24.13.1 verified by lab run (DEP0182). Tier: primary.
5. **AWS Encryption SDK Developer Guide, *Concepts*.** https://docs.aws.amazon.com/encryption-sdk/latest/developer-guide/concepts.html. Envelope encryption, encryption context as bound non-secret AAD, key commitment rationale. Tier: primary (vendor official docs).
6. **Google Cloud KMS, *Envelope encryption*.** https://docs.cloud.google.com/kms/docs/envelope-encryption. Generate DEKs locally, KEK never leaves KMS, 64 KiB cap, new DEK per write, KEK rotation. Tier: primary (vendor official docs).
7. **PostgreSQL 18 docs, F.26 pgcrypto §F.26.8.3 *Security Limitations*.** https://www.postgresql.org/docs/current/pgcrypto.html. Server-side crypto means data and keys in clear to the server; "better do crypto inside client application." Tier: primary.
8. **Kenneth's source (inspected 2026-10-14).** `Alt.-Ego-/server/migrations/neon/0001_init.sql:42,131-141`; `Alt.-Ego-/server/routes/auth.js:202-207,275,357-377`; `jarvis-ui/apps/web/scripts/bootstrap-google-oauth.mjs:48-56`; `auctus-portal/.gitignore:11-21` + `git check-ignore`/`git status` on `.env.local.bak-20260825222303`. Lab PoC `/tmp/vision-gcm/poc.js` on Node v24.13.1. Tier: primary (source).

Save to: JARVIS/wiki/raw/agents/vision/2026-10-14-aead-envelope-encryption-secrets-at-rest.md — ready to /ingest after save.
