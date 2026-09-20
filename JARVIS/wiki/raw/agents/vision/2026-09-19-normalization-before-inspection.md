---
agent: vision
query: Unicode normalization as a mandatory pre-step for any content-inspection filter — NFKC, zero-width and bidi controls, homoglyph confusables, and why a regex filter that skips normalization is defeated by ordinary copy-paste
date: 2026-09-19
mode: concept
domain: secure-coding
top_finding: The rule is not "normalize" — it is an ORDERED pipeline (decode → strip invisibles → NFKC → confusable-fold → match) run to a fixed point, and `bin/revolver/lib/guard.mjs` currently has two of those steps in the wrong order and composes its decoded views as a fan-out rather than a closure. Measured live today: `Rene<U+200B><U+0301>e` defeats an identity term `Renée`, `<U+1E030>uctus` defeats `Auctus`, and a percent-encoded Cyrillic homoglyph defeats both. All six of Ultron's 2026-08-17 bypasses are CLOSED — the P1 ledger entry is stale.
applies_to: [jarvis, alt-ego, auctus]
connects_to: [jarvis, alt-ego, auctus-systems-and-ops, 2026-08-04-unicode-security-human-review-controls, 2026-08-17-revolver-egress-lane, 2026-08-02-hitl-approval-queue-trust-contract, 2026-07-31-fail-closed-gates-over-llm-written-data, 2026-06-06-input-validation-vs-output-encoding, 2026-07-30-shape-validation-at-trust-boundaries, supabase-rls, supabase-auth-model]
---

# Normalization before inspection: the ordered pipeline, not the single call

`VERIFY: (1) The six Ultron 2026-08-17 bypasses are all CLOSED in the shipped guard as of 2026-09-19 — the ledger's P1/OPEN status is stale. (2) guard.mjs runs NFKC BEFORE the invisible-strip, which is the wrong order and produces a live bypass the moment any identity term contains a precomposed accented character. (3) Node 24.13.1 computes NFKC against Unicode 17.0 while this box's Python 3.11.15 computes it against Unicode 14.0 — the same "normalize" step returns different strings in the two languages, measured on U+1E030.`

## Mode

**concept** — the deliverable is a transferable architectural rule (where normalization sits relative to the filter, the store, and the human's eyes) shaped for retention, not a file on one artifact. It carries dossier-grade measurement because the rule is only convincing with the counterexamples attached. The 2026-08-04 dossier `[[2026-08-04-unicode-security-human-review-controls]]` already owns the *human-review* angle and the bidi/homoglyph CVE pair; this is the distinct pass on **ordering and composition inside the filter itself**.

## Answer

"Normalize before you inspect" is under-specified advice, and under-specified advice is why this class has recurred four times in one repo. The correct statement is an **ordered pipeline run to a fixed point**: `decode (percent/base64/entities) → strip Default_Ignorable → NFKC → confusable-fold → match`, where each stage feeds the next and the whole thing repeats until the string stops changing (bounded depth). Every real defect I measured today in `bin/revolver/lib/guard.mjs` is an *ordering or composition* defect, not a missing step — the steps are all there, wired in a shape that lets ordinary text walk through.

Two facts carry the rest of the brief. **First: NFKC and the invisible-strip do not commute in general.** The 2026-08-04 brief verified commutation over the 15 shipped code points in isolation and concluded the ordering was safe; that test was incomplete. Place an invisible character *between a base letter and a combining mark* and the order decides the output: `e<U+200B><U+0301>` → NFKC-then-strip gives `U+0065 U+0301`, strip-then-NFKC gives `U+00E9`. Those are different strings, and a regex written with the precomposed character matches exactly one of them. **Strip must precede normalize.** The shipped guard has it backwards.

**Second: NFKC is lossy by design and the spec says so.** UAX #15 rev 58 (2026-08-12, Unicode 18.0.0): *"Normalization Forms KC and KD must not be blindly applied to arbitrary text… they may remove distinctions that are important to the semantics of the text"* [1]. That is the primary-source basis for the compare-lane/store-lane split: NFKC produces the string you *match against* and must never become the string you *store, hash, display, or send*. NIST tightened the same way — SP 800-63B rev 4 (2025-08-26) now says verifiers SHOULD apply **NFC** to passwords before hashing [2], not the NFKC/NFKD that rev 3 recommended and that most blog advice still repeats.

And the honest scoreboard: **all six of Ultron's 2026-08-17 measured bypasses are closed.** The fix landed the same day (commit `f4efb26a`). The ledger's P1/OPEN is stale. What is open is narrower, sharper, and was not in the original finding.

## How it works

### Why copy-paste, not an attacker, is the realistic input

Ultron's framing is correct and worth internalizing: the dangerous characters arrive through ordinary provenance, not through an adversary.

| provenance | characters it injects | what it breaks |
|---|---|---|
| Word / Google Docs autoformat | U+2013/U+2014 dashes, U+2018/U+2019 quotes, U+00A0 | literal `-` and `'` patterns, literal-space patterns |
| PDF text extraction | U+00AD soft hyphens (justification), U+FB01 `ﬁ` ligatures, U+2010 | word-boundary `\b` patterns, name matching |
| web copy (HTML/CSS layout) | U+200B, U+FEFF, U+00A0 | every `\b`-anchored rule |
| CJK / fullwidth IME | U+FF21–U+FF5A, U+FF20 `＠` | anything matching ASCII literals |
| LLM output copied from a poisoned page | U+E0000 tag block, ZWJ | everything, invisibly |

Measured against the shipped guard, the good news first: fullwidth `ＡＵＣＴＵＳ` blocks, math-bold `𝐀uctus` blocks, `ops＠acme.com` blocks, `call ２０１-555-0142` blocks, `alt<U+00A0>ego` blocks. NFKC is doing exactly the job it was added for — and note that NFC would do **none** of those. Measured: NFC leaves `U+FF21` and `U+1D400` and `U+FB01` untouched; only the compatibility fold collapses them [3]. **For a compare lane, NFKC is the right form and NFC is not sufficient.** That is the single most transferable technical fact here.

### Where NFKC stops, and why the third step is not optional

NFKC maps *encoding variants of one character* to one form. It does not touch *distinct characters that share a glyph*. Measured: Cyrillic `а` U+0430, Cherokee `Ꭺ` U+13AA, division slash `∕` U+2215, en-dash U+2013 all survive NFKC unchanged [3]. That is why a confusable-fold (UTS #39 `skeleton()`, or the hand-rolled maps this repo uses) is a **separate, mandatory third stage**, and why guard.mjs's dash-fold exists as its own line. Normalization and confusable-folding are not substitutes; they are consecutive.

### The three defects I measured in the shipped guard today

All three are the same root cause: **the pipeline is a fan-out of independent single transforms applied to the raw input, rather than a composed chain applied to its own output.**

`views()` builds `{literal: normalize(text)}`, `{deconfused: normalize(deconfuse(text))}`, `{urldecoded: normalize(decode(text))}`, `{base64: normalize(atob(m))}` — four branches, each starting from the raw string. Nothing composes.

**1. NFKC runs before the invisible-strip.** `normalize()` is `text.normalize('NFKC').replace(ZERO_WIDTH,'').replace(DASHES,'-')`. Measured live, with `Renée` as an identity term (exactly what `lib/denylist.mjs` would supply for a real prospect):

| payload | verdict |
|---|---|
| `contact Renée today` (precomposed) | BLOCK `identity.term@literal` |
| `contact Rene<U+0301>e today` (decomposed) | BLOCK `identity.term@literal` |
| `contact Rene<U+200B><U+0301>e today` | **PASS — leaked** |
| `contact Rene<U+00AD><U+0301>e today` | **PASS — leaked** |

Mechanism, verified by code-point dump: the ZWSP sits between `e` and the combining acute, so NFKC cannot compose them; the strip then removes the ZWSP, leaving `Rene` + U+0301 + `e`, which does not match a pattern containing precomposed U+00E9. Swap the order — `strip → NFKC` — and the same input yields `U+00E9` and blocks. Dormant on today's static `IDENTITY_TERMS_DEFAULT` (all ASCII); **live the moment a real prospect name with an accent enters the dynamic denylist**, which is the whole point of that module. A soft hyphen out of a PDF résumé is the ordinary-provenance version.

**2. `deconfuse()` runs on the raw text instead of on the NFKC-folded text.** Measured: `<U+1E030>uctus` PASSES. U+1E030 MODIFIER LETTER CYRILLIC SMALL A (Unicode 15.0) NFKC-folds to Cyrillic `а` U+0430, which *is* in the `CONFUSABLES` map. But `deconfuse(raw)` sees U+1E030, finds no entry, returns the string unchanged — so the `deconfused` view is never even constructed. Verified step by step: `normalize(raw)` → `"аuctus"`; `deconfuse(normalize(raw))` → `"auctus"`, which matches. One line of reordering closes it.

**3. Views are a fan-out, not a closure.** Measured bypasses, all PASS today:

| payload | why it walks |
|---|---|
| `%D0%90uctus` (percent-encoded Cyrillic А) | the `urldecoded` view is never deconfused |
| `ops%2540acme.com` (double-encoded) | `decodeURIComponent` is applied once; CWE-180 explicitly warns against this shape [4] |
| base64 of a `C:\Users\…` path, line-wrapped at 20 chars | the `\b[A-Za-z0-9+/]{24,}` extractor cannot match across `\n` |
| tag-block-encoded `Auctus` (U+E0041…) | not in the strip set |
| `A<U+2060>uctus`, `A<U+061C>uctus` | not in the strip set |
| `Ꭺuctus` (Cherokee U+13AA) | not in the 44-entry hand-rolled confusables map |

The last three are the same coverage gap the 2026-08-04 brief measured on `/network` — `\p{Default_Ignorable_Code_Point}` catches all of them and is supported natively here (verified on Node 24.13.1, ICU 78.2, Unicode 17.0).

### The honest limit: view explosion has no fixed point you can prove

Be clear-eyed about what step 1 can and cannot be. Decoding views is a **denylist over an open-ended encoding space** — percent, double-percent, base64, base64url, HTML entities, UTF-7, quoted-printable, gzip+base64, ROT-n, each composable with the others. You cannot enumerate it. CWE-180's own mitigation language ("canonicalize inputs before validation occurs, and avoid decoding the same input twice") [4] is guidance for a *parser with a known wire format*, not for a general content scanner.

So the correct position for an egress scanner is: **normalize-and-decode raises the cost of accidental bypass to near-certainty and the cost of deliberate bypass only somewhat — and the guard's actual security therefore has to come from elsewhere.** The guard's own header already says the right thing ("Class is asserted per WORKLOAD; this gate is asserted per PAYLOAD"). The payload gate is defense in depth over the workload classification, and `routing/policy.json`'s Class-A-never-leaves-Anthropic rule is the load-bearing control. A normalization fix does not change that, and the brief should not pretend otherwise. This is the same polarity lesson as `[[2026-07-31-fail-closed-gates-over-llm-written-data]]`: a control that fires on *matching something dangerous* inherits the full ambiguity of Unicode and of encoding; a control that fires on *failing a positive assertion* does not.

### Where normalization belongs relative to store and display — three lanes, not one

This is the part the ledger findings keep conflating, and it is where the design actually lives.

| lane | transform | rule |
|---|---|---|
| **compare / gate** | strip DI → **NFKC** → case-fold → confusable-skeleton | derived, ephemeral, never persisted, never rendered. NFKC lives here and only here. |
| **store / transmit** | strip DI → **NFC** → CRLF normalize | non-destructive, idempotent, safe to hash. This is what `body_sha256` covers and what goes on the wire. |
| **display / human review** | the stored bytes, plus a **visible badge** when anything was stripped or when any field is non-ASCII / mixed-script | never a third distinct string, or the approval card stops meaning what it says. |

The failure mode of getting this wrong is not theoretical, and there are two of them in opposite directions:

- **NFKC in the store lane silently corrupts the payload.** Measured: `U+FDFA` expands 1 → 18 code points; `℀` → `a/c`; `㏂` → `a.m.`; `Ⅷ` → `VIII`; `ﬁ` → `fi`. A credential, a password, or a legal name run through NFKC is *changed* — measured on a credential-shaped string, `Paßw<U+FF10>rd<U+2011>x` → `Paßw0rd<U+2010>x`, a different secret. This is exactly why NIST rev 4 moved to NFC for password hashing [2], and why a length cap applied *before* normalization is not a length cap. Note too that base64 and hex are pure-ASCII and therefore NFKC fixed points — measured — so normalizing never corrupts an encoded blob, only the human-meaningful text around it.
- **No normalization in the compare lane leaves the gate open**, which is the whole finding.

A fourth quiet trap: **none of the normalization forms are closed under concatenation** [1]. Measured counterexamples where both halves are already NFC-normalized but the join is not: `"a"` + `U+0301` → `U+00E1`; `U+1100` + `U+1161` → `U+AC00` (two Hangul jamo becoming one syllable). Consequence for this stack: a scanner that normalizes per-chunk on a streamed LLM response, or that scans an assembled prompt by segment, is not scanning what will exist after the join. **Normalize the whole payload, once, immediately before the scan — not the parts.**

### Why a correct fix in-tree did not propagate

This is the part worth generalizing, because it is an engineering-process answer, not a Unicode answer. There are now **six** divergent implementations of one primitive in this repo, all written independently, none importing another:

| site | invisibles | normalize | confusables | notes |
|---|---|---|---|---|
| `jarvis-ui/apps/web/lib/network-parse.mjs:148` | literal chars in source, no `U+00AD` | **none** | none | the original fix; still written with invisible characters, still unreadable in a diff |
| `bin/revolver/lib/guard.mjs:185` | escapes, `+U+00AD` | NFKC (**after** strip — wrong order) | 44-entry map | + dash fold + 4 decoded views |
| `bin/career/boards.py:51` | `+` C0/C1 range (only site that has it) | **none** | none | the only one that strips ANSI |
| `bin/career/attach.py:346` | `INVISIBLES_RE` | NFKC (**before** — correct order) | via NFKC only | |
| `bin/slop/_lib.py:226` | **none** | NFKC | 22-entry map | the only docstring that states the rule: *"for MATCHING only"* |
| `bin/crm/connections.py:75`, `bin/network/sheet_sync.py:114` | n/a | NFKD + strip marks | n/a | accent-fold for name matching — different purpose, same primitive |

Three different character sets, two different orderings, two different confusables maps of different sizes, one site with C0/C1 and five without. The fix propagated **by copy**, and each copy forked at the moment of copying and then drifted. `boards.py:48`'s own comment — *"Fourth place in this repo to need this"* — is the tell: the author knew it was a repeat and still wrote a fifth variant.

The structural cause is that there is **no shared artifact to import**. And the obvious fix — one module — is *not available across the JS/Python boundary*, which is where three of the six sites sit. Measured constraint: Python's stdlib `re` has no `\p{...}` support (`bad escape \p`), the `regex` package is not installed on this box, and `unicodedata` here reports **Unicode 14.0.0** while Node reports **17.0**. That version gap is live, not theoretical: `NFKC(U+1E030)` returns `U+0430` in Node and returns `U+1E030` unchanged in Python, because the character is unassigned in Python's tables. UAX #15's Normalization Process Stability policy names precisely this case [1].

So the propagation fix has to be **a shared specification plus a shared golden test-vector file, with one implementation per language, each required to pass the vectors in CI**, and the runtime's Unicode version asserted rather than assumed. Not one module — one *contract*.

## How this applies to Kenneth's stack

**JARVIS — `bin/revolver/lib/guard.mjs`, the egress scanner. This is the concrete surface; Kenneth hit it for real.**

First, correct the ledger. The 2026-08-17 P1 is **stale** — re-measured today, all six of its bypasses block (`A<U+200B>uctus`, `ops<U+200B>@example.com`, Cyrillic `Аuctus`, en-dash phone, `ops%40acme.com`, base64 Windows path). Leaving it OPEN trains the ledger to be ignored. Close it and open a narrower successor carrying the three measured defects below. This is the les-00004 discipline applied to a *ledger* entry rather than to a count: an inherited status is a claim to re-derive, not a fact.

Three changes to `guard.mjs`, in effort order, all small:

1. **Flip the order in `normalize()`** — strip first, then NFKC, then the dash fold. Three tokens moved. Closes the `Rene<U+200B><U+0301>e` class before the dynamic denylist ever carries an accented prospect name.
2. **Widen the strip to `/\p{Default_Ignorable_Code_Point}/gu`** and run `deconfuse()` **over the normalized text**, not the raw text. Verified available on this Node. Closes the tag block, `U+2060`, `U+061C`, and `U+1E030` in one edit.
3. **Compose the views instead of fanning them out.** Build a small chain — `decode → strip → NFKC → deconfuse` — and iterate it to a fixed point with a hard depth cap (3 is plenty) and a total-work cap so a decode bomb cannot hang the guard. Keep tagging findings with the view that produced them; that part of the current design is good and should survive. Then say in the header what step 1 above concedes: the decode set is a denylist over an open space, and the workload class is the real control.

Lock all of it with the tables in this brief as regression vectors. A guard whose bypasses are only ever discovered by an audit is a guard with no tests.

**JARVIS — the other five sites.** `network-parse.mjs:148` is still the weakest of the six: **no normalization at all**, so every fullwidth and compatibility-form evasion that `guard.mjs` catches walks straight into the approval card — and the character class is still written with literal invisible characters, which the 2026-08-04 brief flagged and which is still there today. That is the single highest-value one-line fix in the set, because `/network`'s card is a *human* control with no fallback behind it (`AwaitingPanel.tsx:92-97`). `boards.py` should keep its C0/C1 range — it is the only site that strips ANSI, and its terminal read is a human review step — but it needs the NFKC compare-fold it currently lacks. And `boards.py`'s C0/C1 range should propagate *back* to the JS sites: none of them strip ANSI escapes, and JARVIS prints agent output to a VT-enabled terminal constantly.

**Alt. Ego.** This lands on two surfaces the day Brotherhood ships, and the second one is a product requirement, not a security nicety. Display names and handles need the compare lane enforced **in Postgres, not the client** — store NFC, and build a uniqueness index over the *skeleton* (strip DI → NFKC → case-fold → confusable-fold), so `kenneth` and `kennеth` (Cyrillic е) cannot both exist. In a small, high-trust identity network, a confusable display name *is* impersonation, and impersonation is a direct attack on the platform's thesis. The same rule governs any `[[supabase-rls]]` policy predicate that compares a string: a homoglyph in a value compared inside a policy is a **policy evasion**, and RLS is the one place in that stack where a failed string comparison silently returns the wrong rows instead of erroring. Compare on the fold, store the NFC form, never let NFKC touch a stored legal name.

**Auctus.** Two places. Lead dedupe across `deals.json` / `leads.csv` — a homoglyph or a soft hyphen in a company name forks one prospect into two records, which is a data-quality bug that looks like a pipeline-yield problem and will never be diagnosed as Unicode. And client-facing deliverables: any Streamlit or Python filter Kenneth ships to a client that inspects text — a content classifier, a PII redactor, a compliance keyword check — inherits this entire brief, plus the Python-specific constraint that `\p{...}` needs the `regex` package and `unicodedata` may be several Unicode versions behind the Node side of the same product. Write the Unicode version into the deliverable's README and assert it at startup.

## How this connects to the wiki

- **Strengthens:** `[[2026-08-17-revolver-egress-lane]]` — supplies the re-measurement that closes its P1 and the three narrower defects that replace it.
- **Contradicts:** `[[2026-08-04-unicode-security-human-review-controls]]` — that brief states "`strip(NFKC(x)) === NFKC(strip(x))`, so that ordering is safe." **Measured false in general.** It holds for the ignorable characters *in isolation*; it fails when an ignorable sits between a base and a combining mark. That brief's conclusion ("the ordering risk is entirely about predicates and about downstream normalization, not about strip-vs-normalize") should be superseded: strip-vs-normalize order is itself load-bearing, and strip goes first. It also predates `guard.mjs`'s existence, so its "four sites" count is now six.
- **Strengthens:** `[[2026-08-02-hitl-approval-queue-trust-contract]]` — adds the concatenation-non-closure constraint to its hashing rule: hash the whole normalized payload, never a normalized segment, or the hash covers a string that never existed.
- **Strengthens:** `[[2026-07-31-fail-closed-gates-over-llm-written-data]]` — the decode-view explosion is the strongest version yet of the polarity argument: a match-the-dangerous-thing control cannot be made complete even in principle.
- **Strengthens:** `[[2026-06-06-input-validation-vs-output-encoding]]` — CWE-180 is the missing formal name for the third axis that brief was reaching for, and it is a named weakness class, not just a maxim [4].
- **Strengthens:** `[[2026-07-30-shape-validation-at-trust-boundaries]]`, `[[supabase-rls]]`, `[[supabase-auth-model]]` — the RLS-predicate-as-policy-evasion path above.
- **New page worth writing:** `[[canonicalization-before-validation]]` — proposed on 2026-08-04 and **verified still not written** (`pages/concepts/` has no such file). It should carry the three-lane table, the ordered pipeline, the CWE-180 anchor, and the concatenation rule. Its non-existence is itself part of the propagation failure: the rule had no home to be looked up in, so it was re-derived from memory five times.
- **New page worth writing:** `[[unicode-security-in-human-review]]` — also proposed 2026-08-04, also not written. Now has three briefs and four ledger findings behind it.

## Where we're uncertain

- **Severity of defect 1 is conditional.** The `Renée` bypass is dormant against today's static `IDENTITY_TERMS_DEFAULT` (entirely ASCII). I did not read `denylist.mjs`'s live output to confirm whether it currently emits non-ASCII names — I confirmed only its exports (`buildIdentityTerms`, `identityTerms`). Grade it P2-latent until someone dumps the live term list; grade it P1 the moment it does.
- **I did not test the JS/Python divergence beyond one character.** U+1E030 is a confirmed, reproduced divergence. How many *exploitable* divergences exist between Unicode 14.0 and 17.0 compatibility mappings is unmeasured, and I would not assert it is large.
- **Pinned versions and rot.** UAX #15 rev 58 (2026-08-12, Unicode 18.0.0); UAX #31 rev 45 (2026-09-01); NIST SP 800-63B rev 4 (2025-08-26); Node 24.13.1 / ICU 78.2 / Unicode 17.0; Python 3.11.15 / unicodedata 14.0.0. The NFC-vs-NFKC password guidance flipped between 800-63B rev 3 and rev 4 — cite the revision or the claim is folklore.
- **The provenance table is partly orientation-grade.** I verified the *mechanism* (which characters defeat which patterns) by measurement. I did not independently verify that each named producer — Word autoformat, a specific PDF extractor, a specific browser copy path — emits each listed character. Treat the left column as well-established practitioner knowledge, not as something I measured today.
- **I did not measure the live `/network` render path or the running revolver.** Everything here is measured against the modules in isolation via Node and Python on this box. Confirming the cockpit renders the stripped form, and that the revolver actually calls `scan()` on the exact bytes it puts on the socket, is Ultron's live-probe job and is the thing I would want before calling any of this closed.
- **UTS #39 `skeleton()` is still not implemented anywhere in this repo.** Both confusables maps (44 entries in `guard.mjs`, 22 in `slop/_lib.py`) are hand-rolled Cyrillic/Greek subsets. Cherokee U+13AA passes both. A vendored `confusables.txt` plus a ~40-line `skeleton()` remains the right answer and remains unwritten — that recommendation is now 6 weeks old.

## If Kenneth wants to push further

1. **Write the contract, not the module.** One `docs/unicode-contract.md` + one `tests/unicode-vectors.json` holding every row in this brief's tables as `{input, expect_compare_fold, expect_store_form}`, plus a required Unicode-version assertion. Then one implementation per language, each with a test that walks the vector file. That is the artifact that makes the seventh site impossible to get wrong, and it is the thing a shared module cannot be because three of the six sites are Python.
2. **A dossier on LLM ASCII smuggling (the U+E0000 tag block) as its own surface.** Still the highest-value open thread from 2026-08-04, now with a second confirmed unprotected site (`guard.mjs`) and a sharper hook: the guard's *own payloads* are LLM-authored prompts, so the tag block is a channel for exfiltrating through the very gate meant to stop exfiltration. That connects this brief to `[[semantic-hijacking]]` and the prompt-injection cluster.

## Sources

Accessed 2026-09-19. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **Unicode Standard Annex #15 — Unicode Normalization Forms, rev. 58 (2026-08-12), Unicode 18.0.0.** https://www.unicode.org/reports/tr15/ — the four forms and what compatibility decomposition loses; *"Normalization Forms KC and KD must not be blindly applied to arbitrary text… may remove distinctions that are important to the semantics of the text"*; idempotence of all four forms; **"None of the Normalization Forms are closed under string concatenation"** (all are closed under substringing); the Normalization Process Stability policy on unassigned characters. Tier: **primary**.
2. **NIST SP 800-63B rev. 4 — Digital Identity Guidelines: Authentication (2025-08-26), §3.1.1.2.** https://pages.nist.gov/800-63-4/sp800-63b.html — verifiers SHOULD accept Unicode in passwords; each code point counts as one character; **SHOULD apply NFC** before hashing (a change from rev 3's NFKC/NFKD). Tier: **primary**.
3. **Measured in Node 24.13.1 (ICU 78.2, Unicode 17.0) and Python 3.11.15 (unicodedata 14.0.0) on Kenneth's box, 2026-09-19.** Scripts at `C:\Users\lionelke\AppData\Local\Temp\gtest.mjs`, `nf.mjs`, `order.mjs`, `ord2.mjs` — all six Ultron 2026-08-17 bypasses re-run; the `Rene<U+200B><U+0301>e` ordering bypass; the `<U+1E030>uctus` deconfuse-ordering bypass; percent-encoded-Cyrillic, double-percent, line-wrapped-base64, tag-block, U+2060, U+061C, Cherokee view/coverage gaps; NFC-vs-NFKC deltas across 19 characters; U+FDFA 1→18 expansion; the credential-shaped NFKC mutation; three concatenation-non-closure counterexamples; `\p{Default_Ignorable_Code_Point}` availability in Node and unavailability in Python's stdlib `re`; the Node/Python Unicode-version divergence on U+1E030. Tier: **primary** (own measurement).
4. **CWE-180: Incorrect Behavior Order — Validate Before Canonicalize.** https://cwe.mitre.org/data/definitions/180.html — *"Inputs should be decoded and canonicalized to the application's current internal representation before being validated"*; consequence "Bypass Protection Mechanism"; mitigation includes *"avoid decoding the same input twice."* ChildOf CWE-179 (Early Validation); ParentOf CWE-647. Tier: **primary**.
5. **Unicode Standard Annex #31 — Unicode Identifier and Pattern Syntax, rev. 45 (2026-09-01), Unicode 18.0.0.** https://www.unicode.org/reports/tr31/ — NFC for case-sensitive identifiers, NFKC for case-insensitive (with XID_Start/XID_Continue closure modifications); UAX31-R4 equivalent normalized identifiers; Default_Ignorable and ZWJ/ZWNJ "do not work well in general-purpose identifiers"; explicitly defers spoofing defense to UTS #39, noting *"spoofing issues remain unless the mechanisms in… UTS #39 are utilized."* Tier: **primary**.
6. **Unicode Technical Standard #39 — Unicode Security Mechanisms, rev. 32 (2025-09-04), Unicode 17.0.0.** https://www.unicode.org/reports/tr39/ — `skeleton()` = NFD → remove Default_Ignorable → confusables.txt prototypes → NFD; the six restriction levels; mixed-script confusable definition. Carried forward from `[[2026-08-04-unicode-security-human-review-controls]]`; re-checked for revision, not re-derived. Tier: **primary**.
7. **Unicode Standard Annex #9 — Unicode Bidirectional Algorithm, rev. 51 (2025-08-13).** https://www.unicode.org/reports/tr9/ — the full explicit formatting set (LRE/RLE/LRO/RLO/PDF/LRI/RLI/FSI/PDI) plus the implicit marks LRM/RLM/**ALM U+061C**. Carried forward from the 2026-08-04 brief. Tier: **primary**.
8. **Boucher & Anderson, "Trojan Source: Invisible Vulnerabilities."** 32nd USENIX Security Symposium (2023); arXiv:2111.00169. https://arxiv.org/abs/2111.00169 — source that "appears different to a compiler and to the human eye." Basis for CVE-2021-42574 (bidi) and CVE-2021-42694 (homoglyph), both CVSS v3.1 8.3, CWE-94, both DISPUTED on attribution grounds only. Carried forward. Tier: **primary**.
9. **OWASP Input Validation Cheat Sheet — "Validating Free-form Unicode Text."** https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html — names normalization as the first step and recommends Unicode-category allowlisting; notably **does not** specify the ordering of canonicalization relative to validation, and defers to UAX #15/#31. Cited for what it omits as much as what it says — CWE-180 is the better anchor. Tier: **primary** (OWASP guidance).
10. **In-repo source, read 2026-09-19.** `bin/revolver/lib/guard.mjs` (317 lines; `normalize()` :181-187, `views()` :188-212, `CONFUSABLES` :129-171, `scan()` :241-305), `jarvis-ui/apps/web/lib/network-parse.mjs:148-160`, `bin/career/boards.py:45-69`, `bin/career/attach.py:344-346`, `bin/slop/_lib.py:215-238`, `bin/crm/connections.py:75`, `bin/network/sheet_sync.py:114`. Git history: `f4efb26a` and `e892c3d1` (both 2026-08-17) are the commits that closed the original P1. Tier: **primary** (source).
