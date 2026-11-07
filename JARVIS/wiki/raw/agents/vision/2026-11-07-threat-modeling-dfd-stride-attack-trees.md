---
agent: vision
query: Threat modeling as a pre-build method - data-flow diagrams, trust boundaries, STRIDE per element, attack trees, and turning a past Ultron audit into a reusable threat model for the next feature
date: 2026-11-07
mode: concept
domain: secure-coding
top_finding: Scored against Kenneth's own security ledger, STRIDE-per-element on a boundary-level DFD would have prompted 21-26 of the 45 fixed defects (47-58%, single-labeler inference). The 12 it structurally misses (27%) are controls that fail open on error, absence, retry or expiry, so Kenneth's threat model needs a control-failure pass plus misuse cases on top of STRIDE, not instead of it.
applies_to: [alt-ego, auctus, jarvis]
connects_to: [jarvis, alt-ego, supabase-rls, 2026-05-20-ultron-jarvis-config-hygiene, multi-agent-routing-security, cross-domain-multi-agent-security, 2026-05-25-vision-supabase-row-level-security]
---

# Threat modeling as a pre-build method: DFDs, trust boundaries, STRIDE per element, attack trees

VERIFY: (1) The 45-defect labels (element type, STRIDE category, zone) are one labeler's judgment (mine, this run). The 58% / 27% split moves if a second labeler disagrees on more than about 5 rows. (2) The STRIDE-per-element matrix used comes from a 2007 Microsoft SDL engineer's blog plus one secondary source. Shostack's book, the canonical statement, was not read this run.

## Mode
Concept. Threat modeling is a method Kenneth needs to run himself before each feature, so this brief teaches the technique and then tests it against his own audit history. A survey of methodologies would not tell him whether the method fits his bugs.

## Answer
Threat modeling is answering four questions before you build: what are we working on, what can go wrong, what are we going to do about it, and did we do a good enough job [5][6]. The standard software-centric way to answer question 2 has three steps. Draw a data-flow diagram (DFD) of external entities, processes, data stores and data flows. Mark the trust boundaries where data changes privilege level. Then walk every element through STRIDE (Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege), limited to the categories that apply to that element type [1][2][3]. Attack trees answer a different question: what is the cheapest path to one high-value attacker goal [4]. I ran the method retrospectively over the 45 fixed defects in `areas/learning/security-ledger.md`. It covers the boundary bugs well: 26 of 45 sit on a trust-boundary crossing a DFD would draw. It is structurally blind to the class Kenneth hits most after that: 12 of 45 are a control that exists and fails open. The reusable model is therefore DFD + STRIDE + a control-failure pass + misuse cases, checked against the ledger as its regression corpus.

## How it works

**The four questions.** Shostack's frame [6], adopted by OWASP [2] and the Threat Modeling Manifesto [5]. The wording has drifted since the 2014 book ("we" instead of "you", "did we do a good *enough* job"). The point of the last question is improving the system, not producing a document [6]. NIST SSDF makes it a named practice: PW.1.1, "Use forms of risk modeling - such as threat modeling, attack modeling, or attack surface mapping - to help assess the security risk for the software" [7].

**Question 1: the DFD.** Four element types, plus boundaries [2][3]:
- **External entity (EE)**: anything you do not control. A user, a browser, a mail scanner, Vercel's edge, an LLM provider.
- **Process (P)**: code that transforms data. A route handler, a Server Action, an agent run, the Postgres engine when it enforces policy.
- **Data store (DS)**: data at rest. A table, `deals.json`, a log, `~/.claude/projects`.
- **Data flow (DF)**: data in motion. An HTTP request, an email, an env var passed to a child process.
- **Trust boundary**: a line where the same data is trusted differently on each side. Every flow that crosses one needs a check on the receiving side. OWASP: the model must give "a clear view of trust boundaries, data flows, data stores, processes, and the external entities", because these "often represent possible attack points" [2].

**Question 2: STRIDE, and why "per element".** Each STRIDE letter is the violation of one property: S breaks authentication, T integrity, R accounting (non-repudiation), I confidentiality, D availability, E authorization [2][1]. "Per element" prunes the search, because not every threat makes sense on every element type. Osterman's 2007 Microsoft SDL table [3]:

| Element | Valid STRIDE categories | Why (per [3]) |
|---|---|---|
| External entity | S, R | You can spoof a human, and a human can repudiate. You cannot "tamper" with something you do not run. |
| Process | S, T, R, I, D, E | All six. |
| Data store | T, I, D, plus R | No EoP ("a data store simply holds data, it operates at no privilege level"). R matters when the store is a log: attackers flood or wipe the log so a repudiation succeeds, and the log is almost always the mitigation for R. |
| Data flow | T, I, D | |

A secondary tool vendor's table matches the data-flow row (T, I, D) [9]. Microsoft's Threat Modeling Tool applies the same categories as question prompts ("How can an attacker change the authentication data?") [1].

**Question 3: responses.** For each threat: mitigate, eliminate (remove the feature), transfer (contract or insurance, which does not reduce the harm itself), or accept [2]. "Accept" is a legitimate answer only if it is written down.

**Attack trees.** Schneier, 1999 [4]. The root is one attacker goal. Children are ways to reach it: OR nodes are alternatives, AND nodes are steps that must all happen. You assign values to the leaves, either Boolean (possible/impossible, needs special equipment or not) or continuous (dollar cost, probability), and propagate them up. The tree then answers "what is the cheapest attack", and lets you play "what if": add a countermeasure, raise a leaf's cost, and see whether the goal's cost moves [4]. One goal per tree, with shared subtrees allowed [4].

**When STRIDE is the wrong tool.** OWASP's selection table [2] uses STRIDE for a technical design, attack trees for "a high-value attacker goal or multi-step attack", and misuse/abuse cases for "abuse of a valid workflow or business rule", where you "explore actions performed out of order, repeatedly, concurrently, or for an unintended outcome". LINDDUN covers privacy harms STRIDE does not represent. The same source warns: "Do not add techniques only to make the model appear comprehensive" [2].

**Anti-patterns worth knowing** (Manifesto [5]): *Hero Threat Modeler* (it should not depend on one person's mindset), *Admiration for the Problem* (analysis with no fix), *Tendency to Overfocus* ("avoid exaggerating attention on adversaries, assets, or techniques"), and *Perfect Representation* (keep several views, because no single diagram is right). The Manifesto values "continuous refinement over a single delivery".

## How this applies to Kenneth's stack

### Probe 1: the method against his own ledger (executed)

**What ran.** The population is every entry under `## Confirmed vuln classes` in `areas/learning/security-ledger.md` as of 2026-11-07: 48 entries, minus 3 clean certifications (#2 leadsignal RLS cert, #6 wow-cockpit cert, #19 portal TOCTOU false-positive), leaving M = 45 real, fixed defects. Ids are 1-based positions among the `- 20..` lines of that section. I labeled each defect with the element type it lived in, its primary STRIDE category, and a zone. `score.py` then computed the counts and applied the per-element table above mechanically. **The labels are inference; the arithmetic is executed.** No second labeler was used.

Zones:
- **B**: an unchecked crossing of a trust boundary, which a boundary-level DFD draws.
- **L**: logic inside one control (predicate, error path, idempotency, expiry), which the DFD does not show.
- **W**: workflow or business-rule abuse.
- **H**: a store or flow the builder did not know existed.
- **S**: a dependency below its fix line.
- **N**: a non-security compliance gate.

Results:
- **Elements:** P 26, DF 10, DS 7, EE 2. **STRIDE:** T 12, E 10, S 8, I 6, D 5, R 2, no category fits 2.
- **Zones:** B 26 (58%), L 12 (27%), W 2, H 2, S 2, N 1.
- **The per-element table admits the category at the labeled element for 38/45.** That number is inflated: 24 of those 38 sit on processes, where the table prunes nothing.
- **It fails to admit 5, all real bugs:**
  - **4 are spoofing on a data flow:** #5 cockpit proxy CSRF, #34 ten WSO routes missing `crossSiteDenied`, #20 Alt. Ego OAuth `returnTo` + login-CSRF, and #23 Alt. Ego X-Forwarded-For rate-limit bypass. DF admits only T, I, D [3]. These are caught only if the *identity claim* the flow carries (Origin, XFF, `returnTo`, a cookie) is drawn as an external entity on the far side of a boundary.
  - **1 is EoP on a data store:** #1 PropSignal "RLS-only tenant boundary". The table says stores have no privilege level. With RLS, Postgres is a *process* enforcing authorization. Draw it as a data store and the tenant boundary disappears from the model. (Same lesson as [[supabase-rls]].)
- **No STRIDE category fits 2:** #18 the CAN-SPAM footer check and #33 `next` below the GHSA fix line. Those belong to compliance and SCA, not to the model.
- **Honest recall on this corpus:** 21/45 (47%) prompted as labeled; 26/45 (58%) if identity claims are modeled as EEs and the RLS engine as a process. **The other 19/45 (42%) need passes STRIDE does not drive.**

**The L class is the finding.** The 12 are #7, #8, #9, #13, #14, #21, #25, #30, #35, #36, #47 and #48:
- **8 are a gate that exists and fails open:** #7 approve gate on truthy `blocked_by` forms; #9 the same gate checking PRESENT, not RESOLVED; #8 `readDecisions` resetting to `{}`; #36 WSO `readRaw` turning any error into an empty doc; #35 `currentWorkspaceId` falling back to primary on throw; #25 the egress gate keyed on the wrong term; #14 the stale authorized set sent after the gate denied; #47 the spend guard failing open after its window.
- **2 are a double effect on retry:** #13 the auctus double send; #48 the reels lost-response double post.
- **1 is revocation timing:** #30 the rolling JWT.
- **1 is a process crash:** #21 an unhandled rejection exiting Node.

A DFD shows that a gate sits on the flow, so the mitigation looks present and the box gets ticked. What the DFD cannot show is what the gate does on an error, an absent value, an unexpected shape, a retry, or after its window. Misuse cases [2] ("out of order, repeatedly, concurrently") cover 3 of the 12 directly (#13, #48, #14). That leaves 9 that no cited method targets. (inference) The fix is a fourth pass over the *mitigations themselves*, below.

**Surface split:** jarvis B 11 / L 4 / H 2; wall-street-os B 4 / L 3 / W 2 / S 1; auctus B 4 / L 2 / N 1; alt-ego B 3 / L 1. Both H items are JARVIS: #28 `claude -p` session persistence and #43 the bot secret inherited through `os.environ`. A diagram drawn from what you *think* the agent runtime does misses them. You find them by diffing the filesystem and environment, which is the still-queued Ultron topic on agent-runtime data at rest.

### Probe 2: one past Ultron audit turned into a reusable model (static mapping, not executed)

Source: `JARVIS/wiki/raw/agents/ultron/2026-08-17-auctus-portal-auth-files.md` (master @db604c6 plus the re-verification @5c8e326). This was the one audit I read this run; the other 56 Ultron briefs were not read. Its `## Threat model` section is **adversary-centric**, with three personas: URL-only stranger, client of another engagement, forwarded-email recipient. That worked for the headline: persona 1 is exactly who wins P0-1. Mapping its 10 findings onto a DFD:

- **B, 7:** P0-1 layout-as-gate (P, E); P2-1 leftmost XFF (identity claim, S); P2-2 no admin lockout (P, S); P3-2 `addDoc` file field bypasses `safeName` (P, T); P3-3 CSP `unsafe-inline` / no HSTS (DF, T); P3-4 key-length leak (P, I); P3-5 login-CSRF on `/api/auth/verify` (identity claim, S).
- **L, 2:** P1-1 the admin cookie survives key rotation (revocation binding, same class as ledger #30); P3-1 the limiter fails open on a Postgres error.
- **Assumption, 1:** P2-3 `x-vercel-forwarded-for` trusted off-Vercel. The P2-1 *fix* introduced it.

P2-3 is the argument for a living model over a one-time audit. The fix moved trust onto a header whose safety depends on an unstated assumption: "Vercel's edge strips the client copy". A DFD with an explicit **Assumptions** list, re-run on the fix diff, turns that into a checkable line. An adversary list cannot express it, which is the Manifesto's "Tendency to Overfocus" [5] in practice.

**Reusable auctus-portal DFD** (copy as the starting model for the next portal feature):

- **External entities:**
  - EE1 anonymous browser (URL only)
  - EE2 client browser (session cookie)
  - EE3 operator browser (admin cookie)
  - EE4 mail scanner / forwarded recipient
  - EE5 Vercel edge. Assumption A1: it strips client-supplied `x-vercel-forwarded-for`. Valid only when deployed on Vercel.
  - EE6 identity claims riding on requests: Origin, XFF, `returnTo`, cookies. Drawn as entities so S is prompted.
- **Processes:**
  - P1 route handlers + Server Actions (auth request/verify, files, admin actions)
  - P2 RSC page render. A **separate process from the layout**, which is the P0-1 lesson.
  - P3 Postgres engine (Neon): advisory locks, constraints
  - P4 magic-link mailer
- **Data stores:** DS1 client records; DS2 `bytea` documents; DS3 rate-limit table; DS4 magic-link / burn rows; DS5 audit/events log (R lives here [3]).
- **Boundaries:**
  - TB1 internet to edge
  - TB2 edge to app (rests on A1)
  - TB3 app to DB (the connection string is the boundary)
  - TB4 client A to client B inside DS1 and DS2 (logical; composite keys)
  - TB5 client to operator privilege
- **Regression prompts** (each one is a past finding, so the model has to keep asking it):
  - P2 E: "does the page check authorization itself, or only the layout?" (P0-1)
  - EE6 S: "which header supplies the client IP, and who can set it?" (P2-1, P2-3)
  - P1 S/D: "is every credential-checking action rate-limited?" (P2-2)
  - DS4/P1: "does rotating the root secret revoke derived sessions?" (P1-1)
  - DS3 control-failure: "what does the limiter do when Postgres errors?" (P3-1)
  - TB4 I: "is every lookup keyed by the composite (client, doc)?" (verified clean, keep asking)

**Attack-tree check on the same audit** (illustrative, values from the audit's own findings). Goal: read another client's signed agreement. It has four OR branches:

| Branch | Leaves | Value before 5c8e326 |
|---|---|---|
| (a) Anonymous request renders an admin page | single leaf, P0-1 | cost 0, possible |
| (b) Client tampers `docId` | single leaf | impossible (verified clean) |
| (c) Steal a magic link | AND: link forwarded or scanned, link not yet burned, prefetch burns nothing | defended (GET did not burn; verify single-use) |
| (d) Steal the admin session | OR: brute-force the 16-char-floor key (P2-2); replay a cookie that survives rotation (P1-1) | possible |

Propagating costs ranks (a) first at zero cost. That matches the ordering the live probing produced. In other words, a 10-minute tree would have predicted the P0 before anyone opened a terminal (inference: the tree was drawn after the fact, with hindsight).

### The method to run before each feature (Kenneth's adapted version)

This is (inference) built from the cited primitives plus the ledger probe above.

1. **What are we working on?** A DFD at the boundary level. Draw identity claims as external entities, a policy-enforcing DB as a process, and every log as a data store. Write an **Assumptions** list: each line is something outside the code that must stay true, such as A1 above, "Neon role has no BYPASSRLS", or "this agent runs with `--tools ''`".
2. **What can go wrong?** Four passes, each a short checklist, not a ceremony:
   - (a) STRIDE per element [3]. Covers the 26 B-class bugs.
   - (b) **Control-failure pass.** For every mitigation on the diagram: what happens on throw, on an absent value, on a placeholder value, on an unexpected shape, on retry or double delivery, after its window, after the secret it derives from rotates? The required answer is "fails closed". Covers L, 12/45.
   - (c) **Misuse cases** for multi-actor workflows [2] (invites, approvals, sends): out of order, repeated, concurrent. Covers W and the double-effect bugs.
   - (d) **Hidden-element diff** for anything agent-run. List files written, env vars inherited and listeners opened, before vs after one run. Covers H.
3. **What are we going to do about it?** For every threat, one of mitigate / eliminate / transfer / accept [2], with "accept" written down.
4. **Did we do a good enough job?** Replay the ledger. For each ledger class on this surface, can you point to the element plus prompt in the new model that would have surfaced it? A class you cannot point to is a hole in the model, not just in the code. This is how the ledger, which Ultron already maintains, becomes an eval set for threat models instead of only a record of past bugs.

**Where it lives** (inference, Kenneth's call): one `threat-model.md` per repo next to the code (auctus-portal, alt-ego, jarvis-ui), so a feature PR updates the diagram and the assumptions in the same diff. Stark drafts it at scaffold time, and Ultron's audit then starts from it instead of re-deriving personas. That is the "Hero Threat Modeler" anti-pattern [5] removed: the model survives the session that wrote it.

## How this connects to the wiki
- Strengthens: [[supabase-rls]] and [[2026-05-25-vision-supabase-row-level-security]]. An RLS-enforcing Postgres is a process with a privilege level, not a passive store. Model it as one, or the tenant boundary vanishes from STRIDE (ledger #1).
- Strengthens: [[2026-05-20-ultron-jarvis-config-hygiene]], whose "durable threat model" for the `.claude` config is the earliest instance of this practice in the vault.
- Strengthens: [[multi-agent-routing-security]] and [[cross-domain-multi-agent-security]]. Agent hand-offs are data flows across trust boundaries, and both H-class ledger bugs live on JARVIS agent runs.
- Strengthens: [[jarvis]] and [[alt-ego]], as the surfaces where the 45-defect split was measured.
- Related raw briefs, not yet ingested: `raw/agents/vision/2026-10-26-fail-open-guard-hooks-onfailure.md` (the L class seen from the hook side) and `raw/agents/vision/2026-10-21-ambient-authority-vs-capability-scoping.md`.
- New page worth writing: `[[threat-modeling]]`, a concept page covering the four questions, the DFD elements, the STRIDE-per-element table, attack trees, and when to switch technique.
- New page worth writing: `[[control-failure-pass]]`, the ledger-derived checklist for mitigations that fail open (fail-open on error, absence, placeholder, retry, expiry, rotation).

## Where we're uncertain
- **Labels are single-rater inference.** Borderline rows: #10 (bidi in the outbound body: boundary validation or content logic?), #26 (agent-editable `chambers.json`: B or L?), #32 and #38 (workflow vs authorization), #44 (three bugs in one entry, labeled by the first). Moving those 5 changes B by at most 5 (11 points).
- **Survivorship.** The corpus contains only defects an audit found. It measures how well the method fits Ultron's findings, not true recall against bugs nobody found.
- **Per-element table provenance.** Osterman 2007 [3] plus one vendor table [9] agree. Shostack's *Threat Modeling: Designing for Security* (Wiley, 2014) [8] is the canonical source and was not read. Some later write-ups add S to data flows, which would close 4 of the 5 misses by fiat. I did not adopt that, because it puts the threat on the wire instead of on the claim.
- **Probe 2 is a static mapping.** No auctus-portal code was opened or executed this run. The finding labels come from the audit text.
- **The control-failure pass is not from a primary source.** It is derived from this ledger. No cited method names it as a separate pass, though OWASP's misuse cases cover the retry/concurrency part [2].
- **Anthropic's threat-model skill** (`anthropics/defending-code-reference-harness`, `.claude/skills/threat-model`) is linked from Shostack's README [6] and was **not read**. No claim here rests on it.

## If Kenneth wants to push further
1. Have Stark draft `threat-model.md` for the next Alt. Ego feature at scaffold time using the 4-pass method, then have Ultron audit against it and report which findings the model missed. That is the first real out-of-sample recall number, instead of this retrospective one.
2. Review Anthropic's threat-model skill through Ultron (supply-chain gate per CLAUDE.md section 6). If it is sound, vendor a JARVIS version whose step 4 replays `security-ledger.md`.

## Sources

Accessed 2026-11-07. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **Microsoft, "Microsoft Threat Modeling Tool threats" (Learn, last updated 2022-08-25).** https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats - STRIDE category definitions as used in the SDL tool, and question-style prompts. Tier: primary.
2. **OWASP, Threat Modeling Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html - four questions, DFD elements and trust boundaries, STRIDE-to-property table, technique-selection table (attack trees, misuse cases, LINDDUN, PASTA), and the response options. Tier: primary.
3. **Larry Osterman (Microsoft), "Threat Modeling Again: What does STRIDE have to do with threat modeling?" (MSDN archive blog, Sep 2007).** https://learn.microsoft.com/en-us/archive/blogs/larryosterman/threat-modeling-again-what-does-stride-have-to-do-with-threat-modeling - the STRIDE-per-element table and the rationale for each row, including log stores as the repudiation special case. Tier: trade (SDL practitioner on Microsoft's own archive).
4. **Bruce Schneier, "Attack Trees," Dr. Dobb's Journal, December 1999.** https://www.schneier.com/academic/archives/1999/12/attack_trees.html - AND/OR nodes, Boolean and continuous leaf values, propagation, cheapest-attack and what-if countermeasure analysis. Tier: primary.
5. **Threat Modeling Manifesto.** https://www.threatmodelingmanifesto.org/ - values, patterns, and anti-patterns (Hero Threat Modeler, Admiration for the Problem, Tendency to Overfocus, Perfect Representation). Tier: primary.
6. **Adam Shostack, Four Question Frame (README).** https://raw.githubusercontent.com/adamshostack/4QuestionFrame/master/README.md - the current wording of the four questions, how they changed since the 2014 book, and adoption list (links Anthropic's threat-model skill). Tier: primary.
7. **NIST SP 800-218, Secure Software Development Framework v1.1 (February 2022), task PW.1.1.** https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf - threat modeling as a named SSDF task (quoted verbatim from the PDF text). Tier: primary.
8. **Adam Shostack, *Threat Modeling: Designing for Security*, Wiley, 2014.** - canonical source for STRIDE-per-element and STRIDE-per-interaction. **Not read this run**; cited only as the origin that [3] and [9] relay. Tier: primary.
9. **Schematex threat-model docs.** https://schematex.js.org/docs/threatmodel - secondary per-element table, consistent with [3] on the data-flow row (T, I, D). Tier: scraped.
10. **OWASP, Threat Modeling Process (community page).** https://owasp.org/www-community/Threat_Modeling_Process - orientation on the same four-question process. Tier: primary.
11. **Internal: `areas/learning/security-ledger.md`** (Confirmed vuln classes, 48 entries as of 2026-11-07) and **`JARVIS/wiki/raw/agents/ultron/2026-08-17-auctus-portal-auth-files.md`** - the probe corpora. Tier: primary (Kenneth's own audit record).

### Probe appendix: labels used (id: element / STRIDE / zone)
1 DS/E/B; 3 P/T/B; 4 P/S/S; 5 DF/S/B; 7 P/E/L; 8 DS/T/L; 9 P/E/L; 10 DF/T/B; 11 DF/I/B; 12 DS/T/B; 13 P/T/L; 14 P/E/L; 15 P/E/B; 16 P/T/B; 17 P/T/B; 18 P/-/N; 20 DF/S/B; 21 P/D/L; 22 EE/S/B; 23 DF/S/B; 24 DF/I/B; 25 P/I/L; 26 DS/T/B; 27 P/E/B; 28 DS/I/H; 29 DF/I/B; 30 P/E/L; 31 P/D/B; 32 P/E/W; 33 P/-/S; 34 DF/S/B; 35 P/E/L; 36 DS/T/L; 37 P/D/B; 38 P/E/W; 39 P/T/B; 40 P/R/B; 41 P/D/B; 42 DS/R/B; 43 DF/I/H; 44 P/S/B; 45 EE/S/B; 46 DF/T/B; 47 P/D/L; 48 P/T/L. Excluded as clean certifications: 2, 6, 19. Scoring: the per-element table in "How it works" applied mechanically; recall is reported both as labeled (21/45) and with claims-as-EE plus RLS-as-process (26/45).

Save to: JARVIS/wiki/raw/agents/vision/2026-11-07-threat-modeling-dfd-stride-attack-trees.md - ready to /ingest after save.
