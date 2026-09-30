---
agent: vision
query: What makes an e-signature survive a hostile challenge under ESIGN/UETA — which audit fields must be server-authoritative, and the signed-nonce pattern for a provable client-observed timestamp
date: 2026-09-29
mode: dossier
domain: secure-coding
top_finding: A client-observed time is never provable — only an interval bounded below by a verifier-issued value and above by a third-party clock. auctus-portal's view token proves the lower bound against the SIGNER but nothing against Auctus (who holds the HMAC key and the only copy of the record); what wins a challenge is a custodian's process declaration plus a counterparty-held copy, not crypto on the certificate.
applies_to: [auctus, alt-ego, general]
connects_to: [auctus-systems-and-ops, cryptographic-misuse, stateful-authorization-effects, 2026-09-10-signature-attestation-claim-provenance-credentials, 2026-08-20-trusted-hop-client-ip-derivation, 2026-09-08-fail-closed-configuration-design, 2026-08-25-regression-tests-that-can-fail, 2026-09-24-webhook-exactly-once-claim-vs-lease-ack-semantics]
---

VERIFY: (1) that ESIGN §101(c) consumer-consent disclosures do not reach Auctus's B2B engagements (§106(1) "consumer" = personal/family/household); (2) that New York's ESRA — not UETA — governs NY clients and is not displaced by ESIGN §102; (3) that an *Espejo*-style custodian declaration is the evidence that decides attribution in NJ/NY courts (the case law read is Californian, persuasive only). **A NJ/NY lawyer should confirm all three before Kenneth relies on the certificate in a dispute. This brief is not legal advice.**

# E-signature evidence that survives a hostile challenge — server-authoritative audit fields and the signed-nonce pattern

## Mode
Dossier — one concrete system (auctus-portal's signing rail, read at HEAD `1d3e749`) measured against primary statute text, NIST's timeliness scheme, and RFC 3161.

## Answer
Under ESIGN and UETA, *validity* is nearly free — an electronic signature is any "electronic sound, symbol, or process… executed or adopted by a person with the intent to sign" [1][4], and nobody seriously loses on validity. Disputes are lost on **attribution** ("the act of the person" [4 §9; 6 NJ 12A:12-9]) and **integrity/retention** (the record must be "accurately reproduced… by all parties" [1 §101(d)–(e)]). Courts decide attribution from a custodian's explanation of the *process* — *Ruiz* lost because the declarant could not explain how the name and timestamp got onto the form; *Espejo* won by walking through unique credentials, the signing steps, and the date/time/IP stamps [9][10]. The load-bearing rule for audit fields is therefore: **every field the certificate asserts must come from state the signer cannot write, and any field the server cannot observe must render as "not captured" rather than a placeholder.** The signed-nonce pattern (NIST SP 800-102 §5 [13]) gives a *lower bound* — a verifier-supplied nonce proves the signature came *after* it was issued — and a third-party timestamp gives the *upper bound*; together they bracket an interval, and nothing proves the client-observed instant itself. auctus-portal has the lower bound, correctly built; it has no upper bound that holds against Auctus itself.

## How it works

**1. The legal layers — and what each actually asks of the code**

- **Validity (easy).** ESIGN §101(a): a signature or record may not be denied legal effect "solely because it is in electronic form" [1]. UETA §2(8)/§7 is identical in effect [4]; NJ enacted UETA as P.L.2001 c.116, C.12A:12-1 to -26, approved 2001-06-26 [6]; NY State Technology Law §304 gives an e-signature "the same validity and effect as the use of a signature affixed by hand" [7].
- **Agreement to transact electronically (easy for B2B).** UETA §5(b): "determined from the context and surrounding circumstances, including the parties' conduct" [4]. ESIGN §101(b)(2) does not require anyone to agree to electronic records — but does not force a consent ceremony either [1].
- **Consumer disclosure — ESIGN §101(c).** Triggers only where a law requires information be given *to a consumer* in writing; it then demands a clear statement of paper-copy rights, withdrawal, scope, hardware/software requirements, and consent given "in a manner that reasonably demonstrates that the consumer can access information" [1]. "Consumer" = obtaining products or services "primarily for personal, family, or household purposes" [2]. (inference) Auctus's AI-ops engagements with businesses fall outside §101(c). **Lawyer needed** if Auctus ever signs a sole proprietor, or a regulated disclosure rides inside the agreement.
- **Attribution — the fight.** UETA §9(a): "attributable to a person if it was the act of the person… may be shown in any manner, including a showing of the efficacy of any security procedure" [4]; NJ 12A:12-9 verbatim [6]. The official comment matters: the strength of a security procedure "only affects the weight" of the evidence, not admissibility; attribution can be rebutted by "evidence of forgery"; and intent is separate (a fax letterhead has been held both to be and not to be a signature, depending on intent) [4 cmt. 3–4].
- **Retention and reproduction.** ESIGN §101(d): the record must "accurately reflect" the information and "remain accessible to all persons" entitled to it, "capable of being accurately reproduced" [1]; §101(e) permits legal effect to be denied if the record cannot be retained and reproduced "by all parties" [1]. UETA §8(c) (NJ 12A:12-8): if "a sender inhibits the ability of a recipient to store or print an electronic record, the electronic record is not enforceable against the recipient" [4][6]. The NJ Supreme Court in *Skuse v. Pfizer*, 244 N.J. 30 (2020), treated clickwrap as a "writing" *because* it is "printable and storable" [11].
- **Evidence mechanics.** FRE 902(13)/(14) (eff. 2017-12-01): records generated by an accurate electronic process, and data authenticated by hash, may self-authenticate on a qualified person's certification [12]. NJ's evidence-rule analog not verified here (unverified). In every regime a *person* explains the process — the certificate page is an exhibit, not a witness.

**2. What the case law punishes (California UETA, Civ. Code §1633.9 — identical text to §9; persuasive only in NJ/NY)**
- *Ruiz v. Moss Bros.*, 232 Cal.App.4th 836 (2014): declarant "never explained how" the printed e-signature "or the date and time printed next to it" came to be on the document → not authenticated [9].
- *Espejo v. SCPMG*, 246 Cal.App.4th 1047 (2016): authenticated — the declaration covered unique credentials, the steps required to sign, and "the date, time and IP address" stamps, showing only the credential holder could have signed [10].
- *Fabian v. Renovate America*, 42 Cal.App.5th 1062 (2019): a "DocuSigned by" stamp on the page failed — there was no evidence of who sent it, how it was sent, how the signature was placed, or how identity was verified [9][10].
Pattern: a bare label never wins; a described procedure does. A certificate field that the process cannot account for is a liability in the declaration.

**3. The signed-nonce pattern — NIST SP 800-102 §5 (withdrawn 2025-07-01 in favour of ANSI X9.95 / ISO/IEC 18014; the logic stands) [13][14]**
- Baseline claim: a signed message containing its own purported time "provides no assurance… unless the accuracy of the time can be trusted" [13 abstract] — the viewedAt=1970 bug, stated in general form.
- §5.1: B (verifier) sends a fresh nonce; A signs (M, Nonce). B then knows the signature "was generated at some time after the Nonce was received" [13]. → **lower bound**.
- §5.2: A timestamps that signature with a TTA; B then has evidence it was generated "between the time that the Nonce was sent… and the time indicated in the timestamp" [13]. → **interval**.
- RFC 3161 supplies the upper bound: a TSA hashes only the imprint, uses "a trustworthy source of time," does not identify the requester, and signs the token; a timestamp proves "a datum existed before a particular time." The RFC 3161 *request* nonce exists for client replay protection — it says nothing about client observation [15].
- Mapping to a web e-signature (the signer has no private key): the "nonce" is a server-MAC'd render token (unforgeable by the signer); "A signs (M, Nonce)" becomes an authenticated POST under A's session carrying the token and the document hash — weaker than a real signature, because the session cookie is a bearer credential. (inference) A WebAuthn assertion over (docHash, token) would restore the literal §5.1 form.
- **The asymmetry that matters.** An HMAC key is shared by issuer and verifier, so the token is unforgeable *by the signer* and freely forgeable *by Auctus*. Against the signer's lawyer arguing "Auctus fabricated the record," only something outside Auctus answers — a TSA token, or a copy the counterparty holds. This is the 09-10 brief's "an HMAC proves the server said it, not that it is true" applied to time ([[2026-09-10-signature-attestation-claim-provenance-credentials]]).

**4. Field-by-field classification — who can write each one**

| Field | Must be | Why |
|---|---|---|
| signedAt | server clock at commit | signer must not set it |
| viewedAt / "opened" | server-issued, round-tripped, MAC'd | lower bound only; label what it measures |
| docHash | recomputed server-side from stored bytes | the signer's echoed hash is only a staleness comparator |
| signer identity (email) | derived from the authenticated session | never from the request body |
| IP | trusted-hop derivation, or null + "not captured" | a constant placeholder reads as evidence and is worse than nothing |
| typed name / drawn mark | client-supplied — correctly | it is the *symbol* adopted; its value is intent, not proof |
| user agent | client-supplied; label as reported | attacker-controlled; bound its length |
| consent | server-refused-unless-true boolean + the *exact disclosure text version* shown | "consented to what?" is the challenge |

## How this applies to Kenneth's stack

**auctus-portal (`C:\Users\lionelke\Downloads\auctus-portal`, HEAD `1d3e749`, live at portal.auctussystemsops.com) — code read, not the ledger.**

**Ledger P2-1 is FIXED in code, and the fix is correct as far as it goes.** It shipped inside `8ac53a0` (`git log -S readViewToken` and `-S capturedIp` both resolve there), so the 08-22 audit ran against the pre-commit tree and the ledger's "(open)" status is stale.
- `lib/auth.ts:167-170` mints `{t:"v", doc, at, exp: +6h}` via the shared `mint()`/`verify()` (HMAC-SHA256, `timingSafeEqual`, exp enforced; `auth.ts:76-106`); `readViewToken` at `auth.ts:173-178` re-checks `t === "v"` and `p.doc === docId`.
- Minted server-side at render (`app/portal/paperwork/[docId]/sign/page.tsx:150`), after the session gate; `SignForm.tsx` only carries it (comment `:17-24`).
- The route takes viewedAt only from the token (`app/api/sign/[docId]/route.ts:111-114`); the raw body has no `viewedAt` key at all (`:76-83`).
- IP: `capturedIp()` maps the `"local"` / `"unknown"` / `"untrusted-chain"` sentinels to `null` (`route.ts:29-31, 119`); the certificate prints "Not captured on this deployment" (`certificate/page.tsx:156-159`) and drops "from where" from its prose when IP is null (`:224-237`). On Vercel, `clientIpFrom` reads `x-vercel-forwarded-for` (`lib/deliver.ts:240-243`), so **production does capture a real IP**; the null path covers only self-hosted/local (`deliver.ts:191-195, 247`).
- Regression tests exist and can fail: `scripts/smoke-flows.mjs:62-63, 395-456` — a forged viewedAt is ignored; a cross-document token replay is rejected. Matches [[2026-08-25-regression-tests-that-can-fail]].

**What the view token proves:** the server rendered this document's signing page at time `at` to a request holding a valid session for the client that owns `docId`, and the POST that committed the signature carried that page's token — so it came after `at`, and at most 6h later.

**What it does not prove:** that anyone read the document (for file-backed docs the file "opens as a download", `sign/page.tsx` ~`:124-129`, so "Document opened" (`certificate/page.tsx:144`) really means *signing page rendered*; downloads are not logged); that the human is the named contact; that the rendering device is the submitting one (the token is a bearer value); or anything at all against Auctus, which holds `PORTAL_SECRET` and can mint any `at`.

**Candidate findings for Ultron (inference from reading code — none executed):**
1. **(P3) The viewedAt fallback contradicts the IP fix's own principle.** When the token is missing or expired, `sign.ts:171` stores `now`, so the certificate says "Document opened" at the moment of signing and "0 seconds under review." The code comment calls this conservative; the certificate's own comment at `page.tsx:150-155` says the opposite — "a placeholder that looks like data is worse than nothing." A signer who reads for >6h gets a certificate claiming zero review. Fix: store `viewedAt: null`, render "Not captured (signing page older than 6h)", suppress "Time under review."
2. **(P3) Token is bound to docId, not document version.** Admin edits keep the docId. A ≤6h-old token from v1 submitted with v2's `seenHash` passes `buildSignature` (the hash check compares seenHash, not the token), recording an "opened" time from before v2 existed. Fix: mint `h: payload.hash` into the token (the page already holds `payload` at `:56`) and require `p.h === expected.hash`; optionally `sub: client.id` for defence in depth.
3. **(P3) Certificate timestamps carry no year and no time zone.** `fmtDateTime` (`lib/view.ts:102-111`) prints month/day/hour/minute only, rendered server-side in UTC on Vercel (Vercel's default TZ is from memory, unverified). "Sep 29, 3:04 PM" is ambiguous exactly where a hostile reader looks. Fix: full ISO-8601 UTC plus local time with zone.
4. **(P2 — retention/tamper-evidence) The signer receives nothing at signing time.** `notifyOperator` sends only to `PORTAL_OPERATOR_EMAIL` (`lib/notify.ts:209`); the record lives in one mutable `jsonb` row per client (`db/schema.sql:12-18`); `verifyIntegrity` compares Auctus-held bytes against an Auctus-held hash (catches accidental swaps, not an operator swap); inline-terms docs have no download at all — the certificate offers one only when `doc.file` (`certificate/page.tsx:242-246`). The counterparty's only copy sits behind a session Auctus controls. That is close to §101(d)(1)(B) "remains accessible to all persons" and the UETA §8(c) no-inhibit rule. **Cheapest strong fix:** email the signer a receipt at commit — certificate ID, docHash, full ISO signedAt, and the terms text or signed PDF — so the counterparty holds an independent copy Auctus cannot later rewrite. **Lawyer needed** on whether the current setup falls short of §101(d).
5. **(Attribution note, not a bug) The attribution ceiling dropped.** Magic-link TTL went from 20 min to **24 h** in `d3c2b49` (`auth.ts:34-39`, whose own comment admits the residual risk); the session is 14 days. Attribution = "controlled the inbox within 24h, or this device within 14 days." Shared inboxes (`info@`) at small-business clients are the realistic hole. Defensible, but the declaration must say it plainly — and the memory file's "20-min" figure is stale.

**What to do, in order:** (a) write `docs/signing-process.md` now — the *Espejo* declaration in advance: link issuance, single-use jti, session, render token, hash, consent refusal, versioned by commit. This is exactly what lost *Ruiz*. (b) The signer receipt (finding 4). (c) Fixes 1–3, each under an hour. (d) Optional: an RFC 3161 request to a public TSA over SHA-256 of the canonical certificate JSON at commit, storing the TST — the upper bound, in a form Auctus cannot fake; it matters less than (b) at Auctus's scale, since a counterparty-held copy already defeats "Auctus rewrote it." (e) Version the consent copy (`SignForm.tsx:146-149`) — store a hash/version of the disclosure text in `audit`, so "consented to what" has an answer.

**OpenSign path.** For externally executed signatures, the certificate correctly drops the local audit fields (`certificate/page.tsx:51-63`). *Fabian* is why the provider's own audit trail must be retained and producible — confirm the OpenSign completion certificate is stored alongside the PDF (not verified here).

**Alt. Ego.** The same field-provenance rule applies to any consent capture (ToS, data-processing consent under Neon auth): record the disclosure version and a server timestamp, never a client one.

## How this connects to the wiki
- Strengthens: [[2026-09-10-signature-attestation-claim-provenance-credentials]] — "an HMAC proves the server said it," extended to time: the MAC is unforgeable by the signer, forgeable by the issuer.
- Strengthens: [[2026-08-20-trusted-hop-client-ip-derivation]] — `capturedIp` is its sentinel→null rule applied to evidence rather than rate limiting.
- Strengthens: [[2026-09-08-fail-closed-configuration-design]] — unknown should render as unknown; finding 1 is where the code does not yet.
- Strengthens: [[cryptographic-misuse]] — symmetric MACs give no non-repudiation against the key holder.
- Strengthens: [[auctus-systems-and-ops]] — the signing rail is the hour-zero onboarding artifact.
- Contradicts: the security ledger's "P2-1 (open)" for auctus-portal — fixed since `8ac53a0`. Also the memory file's "20-min magic link" — 24h since `d3c2b49`.
- New page worth writing: [[e-signature-evidence-model]] — the four legal layers (validity, agreement, attribution, retention), the field-provenance table, the case pattern.
- New page worth writing: [[trusted-timestamping-rfc3161]] — lower/upper bounds, the TSA trust model, nonce vs TSA.

## Where we're uncertain
- **Case law is Californian and read through practitioner summaries.** CourtListener, Justia, and courts.ca.gov all blocked fetches; the *Ruiz*/*Espejo*/*Fabian* holdings rest on multiple agreeing law-firm summaries (trade tier), not opinion text. No NJ or NY case on e-signature attribution authentication was found. *Skuse* (NJ, read from full text) is about assent, not attribution.
- **NY.** ESRA = State Technology Law Art. 3 and NY's non-adoption of UETA are confirmed; that NY is the *only* non-UETA state rests on one vendor source (Adobe) — unverified against the ULC map. Whether ESRA survives ESIGN §102(a)(2) ("consistent" and "technology neutral") is unresolved. **Lawyer.**
- **§101(c) inapplicability to B2B** is inference from the §106(1) definition, not tested against case law.
- **NJ Rules of Evidence** analogs to FRE 902(13)/(14) not checked.
- **SP 800-102 is withdrawn** (2025-07-01); cited for unchanged logic, not as current guidance. ANSI X9.95 and ISO/IEC 18014 are paywalled and were not read.
- Candidate findings 1–3 were not executed — code reading, not reproduction.

## If Kenneth wants to push further
- **Passkey-bound signing.** A WebAuthn assertion over `(docHash, viewToken)` turns the bearer-session POST into the literal SP 800-102 §5.1 "A signs (M, Nonce)", raising attribution from "controls the inbox" to "controls this authenticator."
- **Hash-chained append-only signature log.** Each entry hashes the previous one; the head is periodically RFC 3161-stamped. Tamper-evidence against the operator without relying on per-signature emails.

## Sources

Accessed 2026-09-29. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **15 U.S.C. §7001 (ESIGN §101).** https://www.law.cornell.edu/uscode/text/15/7001 — (a), (b)(2), (c)(1), (d)(1), (e). Tier: primary.
2. **15 U.S.C. §7006 (definitions).** https://www.law.cornell.edu/uscode/text/15/7006 — "consumer," "electronic signature." Tier: primary.
3. **15 U.S.C. §7002 (preemption exemption).** https://www.law.cornell.edu/uscode/text/15/7002 — UETA-as-approved vs consistent, technology-neutral alternatives. Tier: primary.
4. **Uniform Electronic Transactions Act (1999) with Official Comments, ULC final act.** https://scs.nevada.edu/wp-content/uploads/2020/07/FED_Act99.pdf — §2(8), §2(14), §5, §8(c), §9 + comment, §12. Full text read via pdftotext. Tier: primary.
5. **Code under review: auctus-portal @ `1d3e749`** — `lib/sign.ts`, `lib/auth.ts`, `app/api/sign/[docId]/route.ts`, `components/SignForm.tsx`, `app/portal/paperwork/[docId]/{sign,certificate}/page.tsx`, `lib/deliver.ts`, `lib/notify.ts`, `lib/view.ts`, `db/schema.sql`, `scripts/smoke-flows.mjs`. Tier: primary.
6. **N.J. P.L.2001, c.116 (NJ UETA, C.12A:12-1 to -26).** https://pub.njleg.gov/bills/2000/PL01/116_.HTM — 12A:12-2, -8, -9, -12. Tier: primary.
7. **NY State Technology Law §304 (ESRA).** https://www.nysenate.gov/legislation/laws/STT/304 — same validity as a handwritten signature. Tier: primary.
8. **Adobe, "E-signature laws: United States."** https://helpx.adobe.com/legal/esignatures/regulations/united-states.html — NY non-adoption of UETA. Tier: scraped (vendor; orientation only).
9. **Seyfarth / AALRR / Hudson Cook summaries of *Ruiz v. Moss Bros.* (2014) and *Fabian* (2019).** https://www.seyfarth.com/news-insights/electronic-agreement-to-arbitrate-bytes-employer.html ; https://aalrr.com/EdLawConnectBlog/electronic-signatures-must-be-properly-authenticated ; https://www.hudsoncook.com/article/california-court-finds-business-could-not-verify-consumers-electronic-signature-despite-docusign-markers/. Tier: trade.
10. **SHRM / Orrick summaries of *Espejo v. SCPMG* (2016).** https://shrm.org/topics-tools/employment-law-compliance/california-appeals-court-provides-guidance-use-electronic-signatures ; https://infobytes.orrick.com/2016-05-06/california-court-appeals-rules-evidentiary-standard-attributing-esignature-signer/. Tier: trade.
11. **Skuse v. Pfizer, Inc., 244 N.J. 30 (2020), full text.** https://www.mccarter.com/wp-content/uploads/2020/10/Skuse-v-Pfizer-Inc.pdf — email/clickwrap assent; clickwrap is a writing because printable and storable. Tier: primary.
12. **Federal Rules of Evidence 902(13), (14) + 2017 committee note.** https://www.law.cornell.edu/rules/fre/rule_902 — hash-based self-authentication. Tier: primary.
13. **NIST SP 800-102, Recommendation for Digital Signature Timeliness (2009).** https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-102.pdf — §5.1/§5.2 verifier-supplied nonce and TTA interval. Full text read. Tier: primary (withdrawn).
14. **NIST CSRC, "NIST Withdraws SP 800-102."** https://csrc.nist.gov/news/2025/nist-withdraws-sp-800-102 — withdrawal and successor standards. Tier: primary.
15. **RFC 3161, Time-Stamp Protocol (TSP).** https://www.rfc-editor.org/rfc/rfc3161 — TSA requirements, nonce purpose, "existed before a particular time." Tier: primary.

### Triangulation notes
- **Attribution is decided by a process declaration, not by marks on the page** — UETA §9 comment [4] (security-procedure strength goes to weight), *Ruiz*/*Fabian* [9] (unexplained stamps fail), *Espejo* [10] (explained procedure + date/time/IP succeeds). Converge; caveat — all cases Californian, read via summaries.
- **Self-asserted time is worthless without a trusted clock** — SP 800-102 abstract [13], RFC 3161 TSA model [15], and the portal's own P2-1 reproduction (1970 / 2099 stored verbatim). Converge.
- **The counterparty must be able to retain and reproduce the record** — ESIGN §101(d)–(e) [1], UETA §8(c)/§12 (NJ 12A:12-8, -12) [4][6], *Skuse* "printable and storable" [11]. Converge; whether session-gated access meets it is unresolved — lawyer.
- **NY outside UETA** — ESRA existence confirmed [7]; non-adoption from one vendor source [8]. Not triangulated to the bar; marked unverified.

Save to: JARVIS/wiki/raw/agents/vision/2026-09-29-esign-audit-field-provenance-signed-nonce.md
