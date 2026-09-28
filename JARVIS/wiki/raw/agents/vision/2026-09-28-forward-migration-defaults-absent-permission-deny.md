---
agent: vision
query: Forward-migration defaults in jsonb document stores — separating shape defaults from capability defaults, and the rule that an absent permission field always resolves to deny
date: 2026-09-28
mode: concept
domain: secure-coding
top_finding: A read-time default on a permission field is not a migration. It is a grant to every record that already exists, and it takes effect the moment the deploy lands, with nobody taking any action. In auctus-portal it doesn't stay a read-time value either. Both storage drivers write the normalized document back on their next update (the file driver rewrites the whole store on every update; Postgres rewrites any client row that changed). An inferred `signable:true` becomes a stored `true` that the later `?? false` fix can never undo, because `??` only fires on absence. Schema languages rule this bug class out by construction: Avro and proto3 defaults are fixed constants declared in the schema, never computed from sibling fields. The original `normalizeDoc` computed its default from `kind`, which is a policy decision hidden inside a shape function.
applies_to: [auctus, alt-ego, jarvis, general]
connects_to: [2026-09-18-allowlist-vs-denylist-fail-direction, 2026-09-08-fail-closed-configuration-design, 2026-07-30-shape-validation-at-trust-boundaries, 2026-08-27-schema-code-drift-startup-assertions, 2026-08-06-app-level-multi-tenancy-fail-closed-tenant-resolution, 2026-08-22-auctus-portal-payments-signing, 2026-08-23-auctus-portal-payments-signing, stateful-authorization-effects, spec-code-drift, auctus-systems-and-ops, alt-ego, jarvis]
---

# Forward-migration defaults: shape vs capability, and absent-means-deny

## Mode
Concept. This is a design rule Kenneth has already paid for once (auctus-portal P1-2, 2026-08-22). The goal is to make it reusable across every document store he runs, not to dig deeper into one bug.

## Answer
When code reads a record written before a field existed, the default fills in what the old record meant. For **shape** fields (`amountUsd`, `terms`, `esign`), that is a translation and a sensible value is correct. For **capability** fields (`signable`, `payable`, and any "may this principal do X"), the true answer is that nobody ever decided. That has to resolve to **deny**, as the constant `false`, with no inference from other fields. A read-time default isn't applied at some later date. It applies to every existing record at once, the moment the build ships. Any computed default on a capability is therefore a mass grant that no operator made. The fix has three parts: a constant `false` in the normalizer, a named admin write that is the only way to grant, and a test that fails if anyone adds inference back.

## How it works

**1. Where defaults fire.** Kleppmann's framing of schema evolution: a field can be added "provided that you also give it a default value… so that when a reader using the new schema parses a record written with the old schema (and hence lacking the field), it can fill in the default instead" [4]. That is *backward compatibility*: new code reading old data. It is exactly the seam `normalizeDoc` implements, and exactly where P1-2 lived.

**2. Absence is ambiguous, so you have to pick one meaning.** In proto3, "once a message is parsed there's no way of telling whether that field was explicitly set to the default value (for example whether a boolean was set to `false`) or just not set at all" [5]. jsonb behaves the same way. `->`/`->>` "return NULL, rather than failing… if no such key… exists" [6], and in JS a missing key is `undefined`. The store cannot tell "never decided" from "decided no" unless you model the difference explicitly. So every consumer ends up reading whatever the default says, and the default *is* the policy.

**3. Schema systems allow only constant defaults.** Avro's `default` is "only used when reading instances that lack the field for schema evolution purposes," it must be a literal that fits the field's type, and a reader field with no default and no writer field "signals an error" [7]. Proto3's default for a bool is `false`, the type's zero value [5]. Neither can say "default to `true` if `kind === 'invoice'`." The original portal line `signable: raw.signable ?? (!legacySigned && kind in [...])` did something no schema language permits: it made an access decision inside a normalizer, using data (`kind`, `signedAt`) that says nothing about whether the operator ever offered the document for signature. (inference) That is the structural signature to review for: **a computed default is policy; a constant default is shape.**

**4. Deny-by-default is the governing principle, and it has primary backing.**
- OWASP Authorization Cheat Sheet, "Deny by Default": "Even when no access control rules are explicitly matched, the application cannot remain neutral"; "explicitly justify why a specific permission was granted… rather than assuming access to be the default position" [1].
- ASVS 5.0.0 V8 requires access "restricted to consumers with explicit permissions" at function (8.2.1, L1), data-item (8.2.2, L1) and field level (8.2.3, L2) [2]. A permission inferred from `kind` is not an explicit permission.
- Saltzer & Schroeder's fail-safe defaults: permission-based designs fail by refusing, which is safe and gets noticed; exclusion-based designs fail by allowing, which goes unnoticed [10]. This quote comes from the 09-18 brief and was not re-fetched this run.
- CWE names the class. CWE-1188, Initialization of a Resource with an Insecure Default [8]. Its child CWE-453, Insecure Default Variable Initialization, uses an uninitialized `$authorized` as its example, fixed by explicitly setting `$authorized = false` [9]. That is the same fix as `?? false`. CWE-636, Not Failing Securely, covers falling back to "the most permissive access control restrictions" [11].
- NIST caveat: SP 800-53 **AC-3 does not itself state default-deny**. It says "enforce approved authorizations" [12]. The literal "deny by default, allow by exception" wording is SC-7(5), and it is scoped to network traffic [13]. Citing "NIST AC-3 says deny by default" would overstate the source. The accurate version is that AC-3 requires *approved* authorizations, and an inferred flag is not approved.

**5. The same bug in SQL.** In Postgres 18, `ADD COLUMN` with a non-volatile `DEFAULT` stores the value in the table metadata, "where it will be returned when any existing rows are accessed" [3]. So `alter table docs add column payable boolean not null default true` is P1-2 in one statement: instant, retroactive, every legacy row allowed. The fix is asymmetric. `SET DEFAULT` "only appl[ies] in subsequent INSERT or UPDATE commands; it does not cause rows already in the table to change" [3]. Loosening a default is retroactive; tightening it is not. A denormalizing read-then-write loop has the same asymmetry (see §6).

**6. Write-back turns a read-time default into stored data.** This is verified in auctus-portal source at `1d3e749`:
- `lib/store-file.ts` `mutate()` does `readStore()` (which returns the normalized store), runs `fn`, then `writeStore(store)`. The whole normalized store is written back on every update, whatever the update was about.
- `lib/store-pg.ts` `mutate()` compares the normalized before/after state per client and upserts the full normalized `doc` jsonb for any client that changed.
- Consequence: if the inferred build had served a single update (a posted message, a milestone edit), each touched legacy doc would have stored `signable: true` explicitly. The later `raw.signable ?? false` fix would not revoke it, because the key is no longer absent. **Once written back, a default can only be revoked by a data repair, not a code revert.** That makes the pre-deploy gate the only cheap point to catch this class.
- (inference, from `git log -S legacySigned`) The inference form only ever existed in the working tree. The string first appears in `8ac53a0`, as the explanatory comment. So no grant was written back. The local `data/clients.json` currently holds 2 docs, and both have `signable` and `payable` **absent**, so the absent-means-deny rule is doing all the protecting today. The Neon store was not checked.

**7. How to tell shape from capability.** A field is a capability if any code path reads it to decide whether a principal may do something: render a control, accept a request, start a payment or signature. The quick test: *"If this defaulted to `true` on every existing record, could someone do something today they couldn't do yesterday?"* If yes, only a constant `false` is allowed. Shape defaults can be computed. `notifiedAt ?? at` is fine because it grants nothing.

**8. When you need "undecided" as a real state.** Use protobuf's pattern: an enum whose zero value is `*_UNSPECIFIED`, "to indicate the default carries no semantic meaning" [5]. Then the gate treats `UNSPECIFIED` as deny *and* the admin UI shows "undecided," so the operator can see work outstanding instead of getting a silent `false`. The portal's P1-2 had two halves: a bad default, and no admin control to clear the flag. A visible undecided state fixes the second half.

## How this applies to Kenneth's stack

**auctus-portal (the real incident). Verified at `1d3e749`, 2026-09-28:**
- **Holding:** `lib/store-shape.ts:106-107` reads `signable: raw.signable ?? false`, `payable: raw.payable ?? false`, under a comment block that states the shape-vs-capability split in so many words. The file's header argument for normalizing on read is correct: rollbacks, restored backups and older instances writing mid-deploy all bring the old shape back. Keep normalize-on-read **for shape only.**
- **Holding:** grants come only from operator writes. `addDoc` needs the checkbox *and* a file or terms (`actions.ts:409`). `setDocFlags` requires a file or terms, and no existing signature, for `signable`, and `amountUsd > 0` for `payable` (`actions.ts:463-467`). `isPayable()` separately refuses `payment.status==="paid"` and `status==="paid"` (`lib/pay.ts:71-76`), so pay has a second check independent of the flag.
- **Gap 1: sign has no second check.** `/api/sign` checks `doc.signature`, then `doc.signable`, and never `doc.status` (`route.ts:63-73`). The flag is the single control. Pay has `isPayable()`; sign has no equivalent. (inference) Add an `isSignable(doc)` that also requires a status in an allowlist (e.g. `awaiting_signature`) and no `esign` envelope in flight. Then a wrongly set flag on a `shared` review copy or a DocuSign'd doc still fails. This is the allowlist direction from the 09-18 brief.
- **Gap 2: `version` is a constant, so nothing can tell old data from new.** `normalize()` returns the literal `version: 1` no matter what was read (`store-shape.ts:23`). Nothing can know whether a record predates the capability fields, so no explicit migration can be gated on it. The durable pattern is to keep the version that was read and bump it only in an explicit migration step. That step writes `signable:false, payable:false` explicitly onto every doc missing them, so the stored data carries the decision. Any later change to the normalizer then cannot flip existing records. This doesn't replace normalizing on read; it makes the deny a stored fact instead of a code-path fact.
- **Gap 3: an automatic re-grant.** The Stripe webhook sets `doc.payable = true` on a full refund (`webhooks/stripe/route.ts:403-406`). This is a capability granted by an automated event, not an operator. If a refund was issued because the engagement was cancelled, the client gets a live Pay button back. (inference; open design question, not a finding) Consider leaving `payable` false on refund and letting Kenneth re-enable it with `setDocFlags`.
- **Regression test.** The repo has no test runner but does use `scripts/*-test.mjs`. Add `scripts/capability-defaults-test.mjs` that runs `normalize()` on a doc with every capability key missing, for every `kind` × `status` combination, and asserts all are `false`. It must be a test that can fail (per the 08-25 brief): run it once against the old inference line to see it go red. A matching ESLint `no-restricted-syntax` rule banning `??` on capability keys unless the right side is the literal `false` is possible, but I did not test the esquery selector, so the script is the reliable gate.
- **Review rule for Ultron:** any `??`, `||`, `!== false` or `.get(k, True)` on a key that gates an action is a finding unless the fallback is the literal deny value.

**Alt. Ego (Neon):** `profiles.data jsonb not null default '{}'` is commented as "catch-all for frontend state" (`server/migrations/neon/0001_init.sql:165`). A grep of `server/` found no capability or entitlement keys read from it today, but the grep was keyword-based. The risk arrives with the first entitlement (tier, an unlocked world, Brotherhood verification). Rules for that day: never put an entitlement in the client-shaped catch-all. Give it a typed column `NOT NULL DEFAULT false` or its own table. Treat `ADD COLUMN … DEFAULT true` on a permission as P1 by definition [3]. This follows the 08-08 entitlement brief: entitlement is billing state, read server-side at use time.

**JARVIS file state:** the outbound autosend gate reads `authorized_at` with a `""` fallback (`bin/outbound/auctus_autosend.py:210`) and compares it against run start, so it fails closed. That is the correct shape. The revolver's `normalizeClass()` (absent maps to `A`) is the fixed precedent from 09-18. One same-shape default is still live: `os/auctus/gaas/plan.py:96` `get("usable_for_claims", True)`. It gates *claims*, not access, so it's low severity, but absent currently means usable. For deals.json and `runtime/*`, apply the same test before any new boolean field gates a send, dial or publish.

## How this connects to the wiki
- Strengthens: `[[2026-09-18-allowlist-vs-denylist-fail-direction]]`: the absent/undefined input is where fail direction gets chosen. This brief applies that to *schema evolution*, where "absent" happens on every legacy record at once.
- Strengthens: `[[2026-09-08-fail-closed-configuration-design]]`: the same recurring class ("absent/unknown resolves to allow"), with data taking the place of env vars.
- Strengthens: `[[2026-07-30-shape-validation-at-trust-boundaries]]`: `normalizeDoc` spreads `...raw` and keeps unknown keys, the strip-unknown trap that brief warned about. This brief adds that a shape guard must not carry policy.
- Strengthens: `[[2026-08-27-schema-code-drift-startup-assertions]]`: the constant `version: 1` is one more instance of the portal having no discriminator between schema versions.
- Strengthens: `[[2026-08-22-auctus-portal-payments-signing]]`, `[[2026-08-23-auctus-portal-payments-signing]]`: re-verified at `1d3e749`; adds the write-back mechanism and the missing status check on the sign route.
- Related: `[[stateful-authorization-effects]]`: the refund webhook's automatic re-grant is an effect-lifecycle question.
- Entities: `[[auctus-systems-and-ops]]`, `[[alt-ego]]`, `[[jarvis]]`, `[[spec-code-drift]]`.
- New page worth writing: `[[capability-vs-shape-defaults]]`, the classification test (§7) plus the rule "a computed default is policy," as a concept page Ultron can cite.
- New page worth writing: `[[insecure-default-initialization]]`, covering CWE-1188/453/636 in one place, since this class has now recurred at least five times across the ledger.

## Where we're uncertain
- **Neon/Postgres store not inspected.** The "no grant was written back" claim rests on git history (the inference form was never committed) plus the local file store (2 docs, both flags absent). A `select count(*) from portal_clients, jsonb_array_elements(doc->'docs') d where d ? 'signable'` against prod would close it.
- The ESLint selector approach is untested (unverified).
- The status check on `/api/sign` and the refund re-grant are design recommendations (inference), not audited findings. Ultron should decide severity.
- Alt. Ego grep was keyword-based over `server/` only. The frontend may read capability-like keys from `profiles.data` client-side; not checked.
- The Saltzer & Schroeder wording comes from the prior Vision brief, not re-fetched this run.
- Doc versions: CWE 4.20 (April 2026), Postgres 18 docs, ASVS 5.0.0, Avro 1.12.0 spec, protobuf proto3 guide as of 2026-09-28.

## If Kenneth wants to push further
1. Write and run the `capability-defaults-test.mjs` red/green pair, then the one-shot migration that writes explicit `false` onto legacy docs and bumps a real version number. Ship it with the Neon count query as evidence.
2. A dossier on **expand/contract (parallel change) migrations** in Postgres: how to add a permission column, write it explicitly, then tighten to `NOT NULL`, without a window where absence means allow. This is the Alt. Ego-side version of this brief.

## Sources

Accessed 2026-09-28. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **OWASP Authorization Cheat Sheet: "Deny by Default", "Exit Safely when Authorization Checks Fail".** https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html. Deny-by-default wording. Tier: primary.
2. **OWASP ASVS 5.0.0, V8 Authorization (8.2.1–8.2.3).** https://raw.githubusercontent.com/OWASP/ASVS/v5.0.0/5.0/en/0x17-V8-Authorization.md. "Explicit permissions" at function, data and field level. Tier: primary.
3. **PostgreSQL 18 docs: ALTER TABLE (Notes; SET DEFAULT).** https://www.postgresql.org/docs/current/sql-altertable.html. A default on ADD COLUMN is returned for existing rows; SET DEFAULT does not change existing rows. Tier: primary.
4. **Kleppmann, "Schema evolution in Avro, Protocol Buffers and Thrift" (2012).** https://martin.kleppmann.com/2012/12/05/schema-evolution-in-avro-protocol-buffers-thrift.html. Defaults as the backward/forward-compatibility mechanism. Tier: trade (author of DDIA; the book chapter itself was not read).
5. **Protocol Buffers proto3 language guide.** https://protobuf.dev/programming-guides/proto3/. Bool default `false`; set-vs-unset ambiguity; `_UNSPECIFIED` zero enum. Tier: primary.
6. **PostgreSQL 18 docs: JSON functions and operators.** https://www.postgresql.org/docs/current/functions-json.html. A missing key returns NULL; `?` key-exists; `jsonb_set` create_if_missing. Tier: primary.
7. **Apache Avro 1.12.0 specification: schema resolution, field `default`.** https://avro.apache.org/docs/1.12.0/specification/. Defaults are literals used only for reader-side evolution; no default means error. Tier: primary.
8. **CWE-1188: Initialization of a Resource with an Insecure Default (CWE 4.20).** https://cwe.mitre.org/data/definitions/1188.html. Tier: primary.
9. **CWE-453: Insecure Default Variable Initialization (CWE 4.20).** https://cwe.mitre.org/data/definitions/453.html. The `$authorized = false` example. Tier: primary.
10. **Saltzer & Schroeder, "The Protection of Information in Computer Systems" (1975).** https://www.cs.virginia.edu/~evans/cs551/saltzer/. Fail-safe defaults (quoted via prior Vision brief 2026-09-18, not re-fetched). Tier: primary.
11. **CWE-636: Not Failing Securely ('Failing Open') (CWE 4.20).** https://cwe.mitre.org/data/definitions/636.html. Tier: primary.
12. **NIST SP 800-53 r5 AC-3 Access Enforcement (via csf.tools mirror).** https://csf.tools/reference/nist-sp-800-53/r5/ac/ac-3/. "Enforce approved authorizations"; no explicit default-deny. Tier: primary text via trade mirror.
13. **NIST SP 800-53 r5 SC-7(5) Deny by Default, Allow by Exception (via csf.tools mirror).** https://csf.tools/reference/nist-sp-800-53/r5/sc/sc-7/sc-7-5/. Network-scoped. Tier: primary text via trade mirror.
14. **auctus-portal source @ `1d3e749`:** `lib/store-shape.ts`, `lib/store-file.ts`, `lib/store-pg.ts`, `lib/pay.ts`, `app/api/sign/[docId]/route.ts`, `app/admin/actions.ts`, `app/api/webhooks/stripe/route.ts`, `lib/types.ts`, `data/clients.json`. Tier: primary (own source).
15. **Alt. Ego `server/migrations/neon/0001_init.sql`; JARVIS `bin/outbound/auctus_autosend.py`, `os/auctus/gaas/plan.py`.** Tier: primary (own source).

Save to: JARVIS/wiki/raw/agents/vision/2026-09-28-forward-migration-defaults-absent-permission-deny.md
