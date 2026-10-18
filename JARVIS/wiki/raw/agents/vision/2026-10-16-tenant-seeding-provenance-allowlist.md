---
agent: vision
query: Seeding new tenants from a shared reference dataset — separating operator-owned data from public reference data by provenance, and testing the boundary in the direction it leaks (primary → new tenant), not only tenant → tenant
date: 2026-10-16
mode: concept
domain: secure-coding
top_finding: A tenant-seeding clone is a declassification step, so its filter must be a provenance allowlist (copy only rows positively tagged as a public source) and never a denylist of known-private writers. The shipped WSO fix (844c45e) is a denylist and is clean against today's one private writer, but it copies 5/5 canary rows from writers it doesn't name. 10 of the 32 live contacts carry no provenance at all, so you can't safely switch to the allowlist until the writer that creates them (`ingestCandidates`) stamps a source.
applies_to: [general]
surface: wall-street-os (feat/accounts-connectors @ e2a6e66, local only)
connects_to: [supabase-rls, llm-agent-isolation-taxonomy, 2026-09-18-allowlist-vs-denylist-fail-direction, 2026-09-28-forward-migration-defaults-absent-permission-deny, 2026-10-10-property-based-testing-fuzzing-validators]
---

# Seeding new tenants from a shared reference dataset: provenance, declassification, and testing the leak direction

## Mode
Concept. This is a design technique, and it's grounded in a specific finding Kenneth already shipped a fix for: Ultron wall-street-os 2026-10-15, P1-1. A survey of the field wouldn't add much. The useful work is checking the shipped fix against the principle.

## Answer
When a new tenant is seeded from the operator's book, data crosses from one trust sphere into another. The guarantee you need is about the **origin** of each row, not its **shape**. MITRE files the failure as CWE-212 ("stores, transfers, or shares a resource that contains sensitive information" without removing it), a child of CWE-669, incorrect resource transfer between spheres [1][2]. The correct control is a **provenance allowlist**. A row is copied only if a public-source label was attached when the row was written (NIST AC-16 calls this binding attributes to information [3]). Any row without a label, or with an unknown label, stays behind. The fix that shipped in WSO (`lib/db/localStore.ts:153-169` @ e2a6e66) works the other way round: it removes the private writers it knows about (`co_imp_*` ids, `source === "import"`). That's correct today, because import is the only private writer that reaches a cloned collection. It fails open the day someone adds a second private writer, and the regression test is coupled to that same writer, so it wouldn't notice. The leak-direction test should be a **classification census plus a canary in every writer**, not a re-run of the one exploit.

## How it works

**1. The clone is a declassification step.** Every row in the primary book belongs to one of two classes: public reference data (an SEC filing, an SBA FOIA row, a state registry record) or operator-owned data (a client's spreadsheet, a contact Kenneth typed in, a buyer mandate). Seeding a new tenant means writing primary rows into a lower-trust sphere. Denning's lattice model [4] (CACM 1976) gives the rule: data may flow from class A to class B only if A ≤ B, and anything derived from inputs takes the **join** (the least upper bound) of their classes. So a row built partly from private input counts as private. Copying a row is a flow, and so is copying a *score computed from* rows. Denning frames this as a property you can check, not a judgment call.

**2. A denylist answers the wrong question.** "Is this row one of the private kinds I know about?" and "Is this row positively known to be public?" give the same answer only while the list of private writers is complete. A new writer breaks the first and leaves the second intact. That's the general argument from the allowlist-vs-denylist brief ([[2026-09-18-allowlist-vs-denylist-fail-direction]]). Here it applies to data rather than requests.

**3. Absent provenance has to resolve to "not public".** Same rule as [[2026-09-28-forward-migration-defaults-absent-permission-deny]]: when a permission-bearing field is missing, deny. Provenance is the permission to cross the boundary. The live store has a field named `Contact.source?: string`, and it's optional "so records written before provenance existed still load" (`lib/domain/types.ts:248`). Under the current denylist predicate `c.source !== "import"`, a missing source counts as *allowed*. That's the inverted default.

**4. Label at creation, not at the boundary.** NIST SP 800-53 r5 AC-16 requires that attribute associations be "made and retained with the information", and AC-16(1) asks for association "as information is created and combined" [3]. In practice, each writer stamps provenance when it writes, and the type system makes the stamp mandatory. A boundary filter that tries to *infer* provenance after the fact (from an id prefix, say) is guessing. CWE-212's implementation mitigation says the same thing: "Use naming conventions and strong types to flag sensitive data" [1].

**5. Classify the whole inventory and fail on anything unclassified.** The OWASP Multi-Tenant Security Cheat Sheet [5] has three rules that carry this over directly from RLS coverage:
- Classify every stored object as "global, tenant-scoped, or user-scoped".
- Give intentionally shared entries "an explicit global namespace and document why they are safe to share".
- In tests, "Derive the expected tenant-scoped table inventory from the schema or an explicit classification", and fail on anything unclassified.

Apply the third rule at the granularity of the *provenance value* and you get the census test in §"Fix" below.

**6. Test in the direction it leaks.** Most isolation tests check that A's write doesn't reach B. The seeding bug flows **primary → new tenant** at creation time. Nothing is read across tenants at runtime, so an A↔B matrix never exercises it. Ultron's P1-1 [6] was this exact case: the smoke test checked that an import into B stayed out of A, and never checked primary → new workspace. The direction to test is the one the **copy** goes.

## How this applies to Kenneth's stack

**Wall Street OS: the shipped fix, re-checked from source and the live book (read-only)**

What I opened: `lib/db/localStore.ts` (clone at :153-169, `load()` at :171-202, `ingestCandidates` at ~:600-728, `ingestContacts` at ~:760-805, `importRecords` at :808-889, `ingestBuyers` at :1001-1030), `lib/domain/types.ts:100-250`, `lib/db/types.ts:22-48`, `lib/score/recompute.ts`, `lib/integrations/sync.ts:50`, `scripts/check-accounts.ts:256-274`. Branch `feat/accounts-connectors`, HEAD e2a6e66.

- **Today's verdict: clean against today's writers.** The only things that put private data into a *cloned* collection are `importRecords`, which writes `co_imp_*` companies, `source:"import"` contacts, and activities, plus the mail reply-sync, which writes only activities (`sync.ts:50` → `logActivity`). Activities, outreach, snapshots and outcomes are all reset to `[]` in the clone. When an import matches an existing public company, it doesn't edit that company's fields. It adds only a contact (dropped) and an activity (dropped). `recomputeDealScores` is computed per company from that company's own signals and matches, with no aggregation across the book (`recompute.ts:28-36`). So copied scores don't carry any private input today, and the join-of-classes rule holds.
- **Live census of the primary book** (`data/dataset.json`, 2026-10-02):
  - companies: 100 `co_src_*`, 0 `co_imp_*`
  - signals by source: sec 15, sba 45, registry 39, usaspending 81, gleif 9
  - buyers: 20, all `sec:form-d:*`
  - contacts: registry 20, cslb 2, **undefined 10**

  None of the 10 untagged contacts has an evidence string. They're `Registered Agent` rows (e.g. `ct_co_src_0xsg01f_0`) written by `ingestCandidates`, which builds `newContacts` without a `source` field (localStore.ts ~:700-712). They're public, but nothing in the record proves it.
- **Lab (an in-memory mirror of the clone predicate at e2a6e66, run against a copy of the live book; nothing was written).** I injected one canary row from each of five plausible future writers: a `source:"manual"` contact, an untagged contact, a `source:"gmail-sync"` contact, a manually added buyer with a confidential `notes` field, and a `co_crm_*` company.

  | Clone predicate | Canaries leaked | Live contacts kept |
  |---|---|---|
  | Denylist (as shipped) | **5/5** | 32/32 |
  | Provenance allowlist | **0/5** | 22/32 |

  The allowlist drops the 10 untagged registered-agent contacts. That's the correct fail-closed result, and it tells you the precondition: stamp provenance in `ingestCandidates` *before* switching the clone to the allowlist. The 5/5 is a statement about **hypothetical** writers. None of them exists today (see above).
- **Why the shipped regression test can't catch this.** `check-accounts.ts:256-274` seeds the primary book through `importRecords`, the one writer the denylist names, and asserts that the import doesn't cross. It's a correct test of the bug that was found. It's also coupled to the fix: add a "log a contact" route or a buyer-mandate form, and the test stays green while the clone leaks. This is the false-green shape from the regression-test brief (2026-08-25): the test discriminates the old code from the new code, but not the *class* of bug.
- **Buyers are copied wholesale** (`buyers: src.buyers`), and `Buyer.notes` is free text. Today all 20 notes are generated Form D summaries ("Target band … Source: SEC Form D …"). The first time a human adds a buyer with a mandate note, it goes to every new workspace. The clone has no buyer filter at all, so a denylist wouldn't catch it either.
- **The two backends behave differently.** `pgStore` has no clone path (grep: zero hits for `clone` or `workspace` in `lib/db/pgStore.ts`). A new pg org starts empty and scoped by `org_id`. So the seeding boundary exists only on the local backend, which is the one actually running. That's not a leak, but it means a pg-backend test run says nothing about this boundary.

**Fix, in order (all S/XS, all inside WSO):**
1. **Make provenance required at write.** Turn `Contact.source` into a closed union (`ContactSource | "import" | "manual" | …`), required on new writes. Stamp it in `ingestCandidates`, deriving it from the candidate's leg (e.g. `"registry"` for these registered agents). Backfill the 10 live rows from their company's signal source. Do the same for `Buyer.source`, which is already populated on 20/20 rows but optional in the type.
2. **Switch the clone to an allowlist over a classification table:**
   ```ts
   // lib/db/provenance.ts: the ONE place a source is declared shareable
   const CLASS = {
     sec: "public", sba: "public", registry: "public", cslb: "public", website: "public",
     usaspending: "public", gleif: "public", "sec:form-d": "public",
     import: "operator", manual: "operator",
   } as const satisfies Record<string, "public" | "operator">;
   export const isPublic = (src: string | undefined) =>
     !!src && (CLASS as Record<string, string>)[src.split(":").slice(0, 2).join(":")] === "public";
   ```
   Then copy only companies with a public origin (or with ≥1 public signal and no operator-written fields), only `isPublic` signals, contacts and buyers, and **recompute** scores and matches in the clone instead of copying them. Recomputing is cheap, and it means derived data can't carry a class the clone never checked.
3. **Replace the single-exploit test with two tests:**
   - **Census:** every row in the primary book has a provenance value that appears in `CLASS`. An unknown value fails the build, so a new writer can't ship until someone classifies it. This is OWASP's "fail on unclassified" [5].
   - **Canary per writer:** for each store method that writes (`importRecords`, `ingestContacts`, `ingestBuyers`, `logActivity`, any future route), write a uniquely tagged canary into primary, create `ws_<fresh>`, and grep the serialized clone for every canary. Target 0 hits. Unlike the A↔B matrix, this test runs in the leak direction.

**Where else this shape lives (forward-looking).** Any time one sphere is built by copying from another: a demo or onboarding workspace cloned from a real account, a staging DB seeded from a prod dump, a "duplicate this CRM" button, an export bundle. The JARVIS `/network` CRM switch between 4 CRMs via `?crm=` uses scopes and an override sidecar. I didn't check whether it ever copies across scopes (unchecked, not a finding).

## How this connects to the wiki
- Strengthens: [[supabase-rls]]. RLS answers who can *read* a row. Provenance answers whether a row may be *copied* into another tenant. The two controls don't overlap, and an RLS-clean schema can still leak through a seeding job running under a service role.
- Strengthens: [[llm-agent-isolation-taxonomy]]. "Classify the data before you decide what crosses the boundary" applies to agent context windows just as much as to tenant books.
- Builds on: `2026-09-18-allowlist-vs-denylist-fail-direction` and `2026-09-28-forward-migration-defaults-absent-permission-deny` (Vision briefs, raw/agents/vision). This brief applies both rules to *data flow* instead of request gating.
- New page worth writing: [[declassification-boundary]]. Any copy from a high-trust sphere to a lower one (tenant seed, prod→staging, export, demo account) as one concept, with the allowlist-plus-census pattern as the defense.
- New page worth writing: [[wall-street-os]]. There's still no wiki entity page for WSO, despite 3 Ultron briefs and now 3 Vision topics sourced from it.

## Where we're uncertain
- The lab mirrors the predicate. It doesn't import the real `cloneMarketBook`, which isn't exported. The mirror is copied line for line from e2a6e66 (`:154-162`), but a change after that commit invalidates the numbers.
- The live census reads `data/dataset.json` as of 2026-10-02. The running instance's `WSO_STATE_DIR` book may differ if a re-source has run since. I didn't read workspace books.
- I didn't verify whether any UI route edits company fields in place (I found no PATCH/PUT under `app/api/companies`, but I didn't read every route under `app/api/pipeline/*`). If a stage-notes or field-edit route exists, `{ ...c, stage: "new" }` copies those edits. That makes it the highest-priority item to check next.
- The OWASP Multi-Tenant cheat sheet text was read via a fetch summarizer. The quoted lines are as returned and weren't checked against the raw page. Azure's storage-data guide (updated 2026-08-21) has **no** guidance on shared or reference data. I checked, and that's a real gap in the primary literature, not something I missed.
- Denning [4] is paywalled at ACM. The summary of the lattice/join rule comes from the abstract plus standard course material (the Duke reading copy), not a fresh read of the full paper this run.

## If Kenneth wants to push further
- **Tainted derived data.** When a score, match or embedding is computed from mixed-class inputs, can you track its class automatically (a label carried through `recompute`), or must you always recompute in the destination sphere? This matters as soon as WSO's learning layer trains weights on operator outcomes and those weights ship to every tenant.
- **Prod → staging seeding.** The same boundary for Neon branches: a branch of the Alt. Ego or portal DB is a full copy of every user row. Masking, synthetic data, or anonymization? And how do you prove the branch carries no PII? This pairs with the PITR/restore brief.

## Sources

Accessed 2026-10-16. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **MITRE CWE-212: Improper Removal of Sensitive Information Before Storage or Transfer.** https://cwe.mitre.org/data/definitions/212.html — The weakness class, plus its mitigations (define what's sensitive; use naming and strong types to flag it; separate sensitive from non-sensitive within structures). Tier: primary.
2. **MITRE CWE-669: Incorrect Resource Transfer Between Spheres** (parent of 212, per [1]). https://cwe.mitre.org/data/definitions/669.html — The sphere-transfer framing. Tier: primary (relationship read from [1]; the 669 page itself wasn't fetched separately).
3. **NIST SP 800-53 Rev. 5, AC-16 Security and Privacy Attributes, incl. AC-16(1).** https://csf.tools/reference/nist-sp-800-53/r5/ac/ac-16/ — Attributes "made and retained with the information"; binding enables policy enforcement; association "as information is created and combined". Tier: primary (read via the csf.tools mirror of the NIST text).
4. **Denning, D. E. "A Lattice Model of Secure Information Flow." CACM 19(5):236-243, May 1976. doi:10.1145/360051.360056.** https://courses.cs.duke.edu/spring15/cps210/readings/ifc-denning76.pdf — Security classes form a lattice, derived data takes the join of its inputs' classes, and flow is checkable. Tier: primary (paper; full text not re-read this run).
5. **OWASP Multi-Tenant Security Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html — Classify global/tenant/user scope; give shared data an explicit global namespace with a stated reason; derive the test inventory from an explicit classification and fail on unclassified; fail closed on missing tenant context; check tenant ownership before restoring shared backups. Tier: primary (OWASP guidance).
6. **Ultron audit: Wall Street OS accounts + connectors, 2026-10-15.** JARVIS/wiki/raw/agents/ultron/2026-10-15-wall-street-os-accounts-connectors.md — P1-1 finding, exploit path, the "test the leak direction" lesson. Tier: primary (internal audit with file:line evidence).
7. **Wall Street OS source @ e2a6e66** (`lib/db/localStore.ts`, `lib/domain/types.ts`, `lib/db/types.ts`, `lib/score/recompute.ts`, `lib/integrations/sync.ts`, `scripts/check-accounts.ts`) and the live `data/dataset.json` census, read-only. Tier: primary (source).
8. **Microsoft Azure Architecture Center: Architectural approaches for storage and data in multitenant solutions** (ms.date 2026-08-21). https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/approaches/storage-data — Isolation models and the RLS identity-propagation burden. It's included for the negative result: no guidance on seeding tenants from shared reference data. Tier: primary (vendor official docs).
9. **AWS Whitepaper: SaaS Tenant Isolation Strategies** (2020-08-01, marked "historical reference only"). https://docs.aws.amazon.com/whitepapers/latest/saas-tenant-isolation-strategies/saas-tenant-isolation-strategies.html — "Crossing this boundary in any form would represent a significant and potentially un-recoverable event". Included for the stakes framing only, and dated. Tier: trade.

Save to: JARVIS/wiki/raw/agents/vision/2026-10-16-tenant-seeding-provenance-allowlist.md — ready to /ingest after save.
