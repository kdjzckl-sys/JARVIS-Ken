---
agent: vision
query: Unicode security in human-review controls — bidi overrides, zero-width and homoglyph attacks (Trojan Source, CVE-2021-42574), where to normalize, and why "the human reads it before approving" stops being a control without it
date: 2026-08-04
mode: dossier
domain: secure-coding
top_finding: The shipped `stripUnicodeControls` closes the bidi/zero-width half and nothing else — measured, it misses 14 of the Default_Ignorable code points including the U+E0020–E007F tag block (LLM ASCII-smuggling) and U+061C ALM (a bidi control per UAX #9 rev 51), and it is structurally blind to homoglyphs, which survive NFC and NFKC unchanged. The general rule the measurements produced: a control written as "does untrusted text MATCH this dangerous pattern" is Unicode-fragile; a control written as "is this value truthy / in a closed allowlist" is not — which is why `blockReason`'s frontmatter half is homoglyph-immune and its prose half is not.
applies_to: [jarvis, alt-ego, auctus]
connects_to: [jarvis, alt-ego, auctus-systems-and-ops, 2026-08-02-hitl-approval-queue-trust-contract, 2026-07-31-fail-closed-gates-over-llm-written-data, 2026-07-30-shape-validation-at-trust-boundaries, 2026-06-06-input-validation-vs-output-encoding, 2026-07-14-safe-redirect-validation, 2026-05-27-prompt-injection-tool-use-authorization, 2026-07-15-dependency-supply-chain-lockfile-scanners]
---

# Unicode security in human-review controls

`VERIFY: (1) The shipped UNICODE_CONTROLS regex is written with LITERAL invisible code points in the source file, not \u escapes — codepoint dump confirms 200b 2d 200f 202a 2d 202e 2066 2d 2069 feff between the brackets. (2) 14/14 probed Default_Ignorable characters outside that range pass the shipped strip, including the U+E0000 tag block. (3) Cyrillic homoglyphs survive NFC and NFKC unchanged and defeat the placeholder gate at every stage — only a UTS #39 skeleton catches them.`

## Mode

**dossier** — this is a deep file on one concrete artifact class (the Trojan Source attack family and the two CVEs) measured against one concrete shipped defense (`network-parse.mjs:125-137`). I read the specs (UAX #9 rev 51, UTS #39 rev 32, UTS #55 rev 5), both NVD entries, CERT/CC VU#999008, the Rust advisory, and the shipped JARVIS source line-level, then ran the defense against 30 probe strings in Node to produce measured tables rather than asserted ones.

## Answer

Kenneth's 2026-08-02 fix is correct and it closes **one of two** halves of this attack class. `stripUnicodeControls` removes bidi controls and zero-width characters at the parse choke point — that defeats the Trojan Source reordering attack (CVE-2021-42574) on this surface. It does **not** touch homoglyphs (CVE-2021-42694), and no amount of normalization will: I measured Cyrillic `Т` (U+0422), `а` (U+0430), `е` (U+0435) surviving NFC *and* NFKC identically, because they are distinct characters with distinct semantics, not encoding variants [1]. Confusable detection is a completely separate mechanism — UTS #39's `skeleton()` algorithm over `confusables.txt` [2] — and it is not in the codebase.

There is also a **coverage gap inside the half he did fix**. The shipped range set catches 15 code points. Measured against 14 other characters carrying `Default_Ignorable_Code_Point=Yes`, all 14 pass: U+061C ARABIC LETTER MARK (which UAX #9 rev 51 explicitly classifies as a bidi formatting character [3] — so this is a miss in the bidi set itself), U+00AD, U+2060–U+2064, U+FE0F, U+115F, U+3164, and the entire **U+E0000 tag block** — the channel used for LLM ASCII smuggling, which is the single most relevant one for a pipeline whose upstream writer is an LLM. `/\p{Default_Ignorable_Code_Point}/gu` is supported natively in Node and catches all of them in one line.

On ordering: NFKC and the invisible-character strip **commute** on the ignorable set (verified: `strip(NFKC(x)) === NFKC(strip(x))`), so that ordering is safe. The dangerous ordering is different and real — **any predicate that runs before NFKC is bypassable, and any normalization that runs after the approval hash reintroduces the exact divergence the hash exists to prevent.** Measured: `ＴＢＤ` (fullwidth) passes the placeholder gate raw and after the shipped strip, and is only blocked after NFKC; `ＨＡＲＤ ＲＵＬＥ` misses `blockReason`'s prose match until NFKC; `ａ／．．／ｅｔｃ` NFKC-normalizes to `a/../etc`; `ﷺ` (U+FDFA) NFKC-expands from 1 code point to 18, so a length cap applied before normalization is not a length cap.

## How it works

### The two CVEs are two different attacks with one shared premise

Boucher and Anderson's premise (USENIX Security 2023): source is encoded so it "appears different to a compiler and to the human eye," producing "vulnerabilities that cannot be perceived directly by human code reviewers" [4]. CERT/CC VU#999008 states the same in generic terms — the gap between "visually rendered source code as a human reviewer would see it" and the raw bytes the machine evaluates [5]. Substitute "approval card" for "compiler" and the premise transfers without modification.

The two CVEs split on mechanism:

- **CVE-2021-42574 (bidi)** — CVSS v3.1 8.3 HIGH, `AV:N/AC:H/PR:N/UI:R/S:C/C:H/I:H/A:H`, CWE-94, published 2021-11-01, status DISPUTED [6]. The bidirectional algorithm "permits the visual reordering of characters via control sequences." UAX #9 rev 51 (2025-08-13) defines the full character set: embeddings LRE/RLE (U+202A/B), overrides LRO/RLO (U+202D/E), PDF (U+202C), isolates LRI/RLI/FSI/PDI (U+2066–U+2069), and the implicit marks LRM/RLM/**ALM** (U+200E, U+200F, **U+061C**) [3]. Scope: "All explicit directional embeddings, overrides and isolates are completely terminated at the end of each paragraph," max depth 125 [3] — which is why a single unterminated RLO reorders the rest of a line and nothing further.
- **CVE-2021-42694 (homoglyph)** — same score, same vector, same CWE, same dates, also DISPUTED [7]. Different mechanism entirely: identifiers built from characters that "render visually identical to but are distinct from a target identifier." Nothing is hidden; the bytes are honest. The reader's *eye* is the failure.

The DISPUTED status on both is an attribution argument (Unicode's position is that bidi reordering is inherent to the algorithm, not a spec defect), not a dispute about whether the divergence occurs. Don't cite the dispute as if it weakened the mechanism.

### Why stripping cannot solve the homoglyph half — measured

Normalization (UAX #15) maps *encoding variants of the same character* to one form. `а` U+0430 CYRILLIC SMALL LETTER A and `a` U+0061 are not variants of one character; they are two characters that happen to share a glyph. Measured across NFC and NFKC:

| input | NFKC output | equals Latin? |
|---|---|---|
| `а` U+0430 | `а` (unchanged) | no |
| `ο` U+03BF | `ο` (unchanged) | no |
| `е` U+0435 | `е` (unchanged) | no |
| `Ꭰ` U+13A0 Cherokee | unchanged | no |

UTS #39 rev 32 (2025-09-04) supplies the actual mechanism — `skeleton(X)`: **NFD → remove `Default_Ignorable_Code_Point` → map each character through `confusables.txt` to its prototype → NFD again.** Two strings are confusable iff `skeleton(X) == skeleton(Y)` [2]. Note step 2: the invisible-character strip Kenneth shipped is *step 2 of a four-step algorithm*. He has one quarter of the primitive.

UTS #39 also supplies the cheaper control that usually beats confusable-matching in practice — **restriction levels and mixed-script detection**. "X and Y are mixed-script confusables if and only if they are confusable but their resolved script sets have no elements in common," canonical example `paypal` vs `pаypаl` [2]. The six levels run ASCII-Only → Single Script → Highly Restrictive → Moderately Restrictive → Minimally Restrictive → Unrestricted [2]. For identifier-shaped fields, *rejecting mixed-script* is a one-pass check needing no `confusables.txt` at all, and it catches the entire `pаypаl` class.

Worth crediting: `isSafeSlug` is `^[a-z0-9][a-z0-9-]{0,79}$` — that is UTS #39 **Restriction Level 1 (ASCII-Only)**, the strongest level, already applied to the one identifier that indexes files and decision keys. That control is Unicode-complete today.

### Measured: what the shipped strip covers

`network-parse.mjs:125` (dumped by code point, not read by eye):

```
codepoints: 2f 5b 200b 2d 200f 202a 2d 202e 2066 2d 2069 feff 5d 2f 67
             /  [  200b -  200f 202a -  202e 2066 -  2069 feff ]  /  g
```

Two things follow. First, coverage. Probed against 14 other `Default_Ignorable` characters:

| character | shipped strip | `\p{Default_Ignorable_Code_Point}` |
|---|---|---|
| U+061C ARABIC LETTER MARK (**a bidi control** [3]) | MISSED | caught |
| U+00AD SOFT HYPHEN | MISSED | caught |
| U+180E MONGOLIAN VOWEL SEPARATOR | MISSED | caught |
| U+2060 WORD JOINER | MISSED | caught |
| U+2061–U+2064 INVISIBLE TIMES / PLUS / etc. | MISSED | caught |
| U+FE0F VARIATION SELECTOR-16 | MISSED | caught |
| U+115F, U+3164 HANGUL FILLERs | MISSED | caught |
| U+1D173 MUSICAL FORMAT | MISSED | caught |
| **U+E0001, U+E0041, U+E007F (tag block)** | **MISSED** | caught |

The tag block is the one that matters most here. `"Approve this" + tag-encoded("DELETE")` passes the shipped strip byte-for-byte unchanged; the DI strip reduces it to `Approve this`. This is the standard LLM ASCII-smuggling channel, and the writer upstream of this parser (extro) is an LLM reading attacker-reachable web pages.

Second, and this is the finding I did not expect: **the regex is written with literal invisible code points in the source file rather than `\u200B`-style escapes.** Nobody reading `network-parse.mjs:125` in an editor can see what the character class contains — it renders as roughly `/[-‏-⁩]/g`. Worse, this line is now the most fragile line in the file: any formatter, git filter, editor "remove invisible characters" action, or copy-paste through a sanitizing surface silently degrades it, and the degraded version still compiles as a valid regex. GitHub has warned on hidden Unicode in files since 2021 and broadened that warning on 2025-05-01 explicitly noting such text "can cause code to appear one way and be interpreted another way, **especially by AI**" [8][9]. The anti-invisible-character control written in invisible characters is a genuine own-goal, and it costs nothing to fix.

### Measured: how the gates behave under this attack class

Both surviving controls from the 2026-08-02 fix pass are **pattern-match** controls — they trigger when untrusted text *matches* a dangerous pattern. That polarity is what makes them Unicode-fragile. `blockReason`'s prose section-title match, `/hard rule|do not (contact|send|touch)/i`, on title strings only:

| section title | raw | shipped strip | strip+NFKC | DI-strip+NFKC |
|---|---|---|---|---|
| `HARD RULE` | match | match | match | match |
| `HАRD RULE` (Cyrillic А) | **MISS** | **MISS** | **MISS** | **MISS** |
| `HAРD RULЕ` (Cyrillic Р, Е) | **MISS** | **MISS** | **MISS** | **MISS** |
| `ＨＡＲＤ ＲＵＬＥ` (fullwidth) | MISS | MISS | match | match |
| `HA<U+200B>RD RULE` | MISS | match | match | match |
| `HA<U+00AD>RD RULE` (soft hyphen) | **MISS** | **MISS** | **MISS** | match |

MISS = the hard block fails open. And `isUnresolvedGateValue`'s placeholder match:

| gate value | raw | shipped strip | strip+NFKC |
|---|---|---|---|
| `TBD` | blocked | blocked | blocked |
| `ТBD` (Cyrillic Т) | **PASSES** | **PASSES** | **PASSES** |
| `ＴＢＤ` (fullwidth) | PASSES | PASSES | blocked |
| `T<U+200B>BD` | PASSES | blocked | blocked |
| `ＵＮＫＮＯＷＮ` | PASSES | PASSES | blocked |

Three separate lessons in those two tables. (a) The shipped strip meaningfully improved both gates — the ZWSP rows flipped to safe. (b) NFKC adds real, distinct coverage the strip cannot: every fullwidth row. (c) **Neither closes the Cyrillic rows.** Only a UTS #39 skeleton or a mixed-script rejection does.

Now contrast `blockReason`'s *frontmatter* half. It is truthiness over a closed set of types — `typeof raw === "string" && raw.trim()`, `raw === true`, `Array.isArray(raw)`. A homoglyph in `blocked_by: emily-wоod.md` is still a non-empty string, so it still blocks. **That half is Unicode-immune by construction.** This is the generalizable rule and it is the same polarity lesson as `[[2026-07-31-fail-closed-gates-over-llm-written-data]]`, arriving from a new direction: *a control that fires on matching a dangerous pattern inherits the full ambiguity of Unicode; a control that fires on failing to match an allowlist, or on a value simply being present, does not.*

### Where to normalize, and the two orderings that bite

The architecturally correct answer is **two lanes, and NFKC never touches the stored form.**

NFKC is lossy and semantically destructive — it flattens fullwidth CJK, ligatures (`ﬁ`→`fi`), superscripts, `℀`→`a/c`, `㏂`→`a.m.`, and expands `ﷺ` from 1 code point to **18**. Running it over a draft body corrupts legitimate content. So:

- **Storage / render / queue lane** — at `clean()`: strip `Default_Ignorable_Code_Point`, then **NFC** (canonical, idempotent, non-destructive), then normalize CRLF. This is the byte sequence the card renders, the queue stores, and the prior brief's `body_sha256` covers.
- **Comparison / gate lane** — derive a *fold* used only by predicates, never stored, never rendered, never queued: DI-strip → NFKC → case-fold → (for identifier-shaped fields) UTS #39 skeleton and mixed-script check. Run `isUnresolvedGateValue`, `blockReason`'s prose match, and `classifyChannel` over the fold.

Two orderings reintroduce a bypass:

1. **Predicate before NFKC.** Every "PASSES → blocked" flip in the tables above is exactly this. Corollary: length caps must run *after* normalization or the U+FDFA 18× expansion defeats them, and a *denylist* evaluated before NFKC is worse than useless — `ａ／．．／ｅｔｃ` sails through a `/` denylist and NFKC-reconstitutes to `a/../etc` downstream. (`isSafeSlug` is safe here only because it is an anchored ASCII *allowlist*, not a denylist. Verified: the fullwidth form fails it both before and after normalization.)
2. **Any normalization downstream of the approval hash.** The moment the CDP consumer, `urlencode`, or a paste target normalizes the approved bytes, rendered ≠ consumed returns and the hash goes stale. The stored form must be final: normalize once at parse, hash that, and forbid normalization anywhere downstream.

Order within the ignorable set itself is *not* a problem — verified `strip(NFKC(x)) === NFKC(strip(x))` for all 15 shipped code points. The ordering risk is entirely about predicates and about downstream normalization, not about strip-vs-normalize.

### What the ecosystem actually did

Worth calibrating against, because it shows how partial every real defense is. Rust 1.56.1 (2021-11-01) shipped two deny-by-default lints that "prevent source code files containing those codepoints from being compiled" — one for string literals, one for comments — and stated homoglyphs were already mitigated as of 1.53.0, noting Rust 1.0–1.52.1 was never affected "due to the lack of support for non-ASCII identifiers" [10]. That last clause is the honest summary of the whole field: **ASCII-only was the effective defense, and everything since is retrofitting.** CERT/CC's recommendation is bluntly to "ban the use of text directionality control characters both in language specifications and in compilers"; as of the 2024-12-10 revision, three vendors confirmed affected, two not affected, and **sixteen still Unknown** [5]. UTS #55 rev 5 takes the softer editor-appropriate line — don't prohibit, provide automatic removal tooling and an option to make ignorables visible [11]. That is right for an editor and wrong for an approval card, because an approval card has no "the user will spot it" fallback; the user *is* the last check.

## How this applies to Kenneth's stack

This is a JARVIS finding first, concretely on `/network`. Four changes, in effort order.

**1. Rewrite the character class with escapes and widen it to `Default_Ignorable`.** One line, closes 14 measured gaps including the tag block and U+061C, and makes the control legible to the next reviewer:

```js
/**
 * Default_Ignorable_Code_Point covers the whole invisible repertoire — bidi
 * controls incl. U+061C ALM (UAX #9), zero-widths, U+00AD, U+2060-2064,
 * variation selectors, and the U+E0000 tag block used for ASCII smuggling.
 * Written with escapes deliberately: the previous version embedded the literal
 * invisible characters, so nobody could read what it covered and any formatter
 * could silently gut it.
 */
const UNICODE_CONTROLS = /\p{Default_Ignorable_Code_Point}/gu;
```

Then in `clean()`: strip, then `.normalize("NFC")`, then CRLF. Add a unit case per row of both measured tables above to `network-parse.test.mjs` — those tables are the regression suite.

**2. Add the comparison fold and run every predicate over it.** A `fold(s)` helper (DI-strip → NFKC → `toLowerCase()`), used by `isUnresolvedGateValue`, `blockReason`'s prose branch, and `classifyChannel`. Never stored, never rendered. This flips every fullwidth row in the tables to safe and costs ~5 lines.

**3. Mixed-script rejection on the identifier-shaped fields — this is the homoglyph half.** The five gate fields, plus any email address or URL host in `channelNote` or a draft body, get a Restriction-Level check: reject anything that is not ASCII-only, and where non-ASCII is legitimately needed, reject mixed-script per UTS #39 [2]. The realistic attack here is not a Cyrillic `HARD RULE` (extro has no reason to write one) — it is **a homoglyph in a recipient domain**: `chris@sеton-hall.edu` with U+0435, which Kenneth reads as correct on the card and a future CDP consumer resolves as a domain the attacker owns. That is the live path, and it is exactly why `[[2026-08-02-hitl-approval-queue-trust-contract]]`'s rule — **recipients come from a human-maintained registry the agents cannot write** — is the actual fix. Unicode hardening reduces the blast radius; the registry removes the surface. Do the registry.

**4. Make the residue visible on the card.** UTS #55's "make default ignorables visible" [11], applied to the review UI: if `clean()` stripped anything, or if any field is non-ASCII or mixed-script, render a badge on the approval card. The parse boundary should already have removed it — but the badge means an *unexpected* strip is information Kenneth sees rather than a silent event. Cheap, and it converts a denylist into a denylist plus an alarm.

**Full-repo sweep.** `/network` is one parser among many. The same class applies anywhere an LLM-written string reaches a human decision surface or a matcher: the `/pipeline` and `/dash` cockpits, `hermes-mail` triage classification (inbound email is the highest-volume untrusted Unicode source in the fleet, and its verdicts are pattern matches), the goal-runner's checkbox and blocked-state parsing, the Rev Engine's five-stage evidence gate, and the `deals.json` / `leads.csv` paths where a homoglyph company name silently forks a dedupe key into two records. Worth one grep for the shipped literal-character regex and one for every gate predicate that matches on prose.

**Alt. Ego** inherits this at three points the day Brotherhood ships: display names and handles (**mixed-script rejection at signup, enforced in Postgres with a `CHECK` plus a skeleton-uniqueness index — not in the client**, because a confusable display name is impersonation inside a small trust network and that is precisely the product's thesis); any invite or notification body assembled from user text; and Supabase RLS policy predicates that compare strings, where a homoglyph is a policy evasion rather than a cosmetic issue. Store NFC, index on the skeleton, compare on the fold.

**Auctus** carries the same shape on `cdp_draft.py` — `emails.json` `to` values reaching a Gmail compose URL. A homoglyph domain in a client-outreach address is a real-money failure and the file has no validator. ASCII-only on the address is the correct restriction level and is one regex.

**The line to remember:** *stripping fixes what you cannot see; normalization fixes what is encoded differently; only a skeleton fixes what looks the same. And a control that matches on dangerous patterns needs all three — a control that requires a positive assertion needs none of them.*

## How this connects to the wiki

- **Strengthens:** `[[2026-08-02-hitl-approval-queue-trust-contract]]` — this is the promised deep pass on that brief's Property 1. It sharpens the recommendation: the strip is a denylist over an evolving repertoire (14 measured gaps prove that within four weeks of shipping), so `body_sha256` is not belt-and-braces, it is the load-bearing control. Adds the constraint that brief did not state: *nothing downstream of the hash may normalize.*
- **Strengthens:** `[[2026-07-31-fail-closed-gates-over-llm-written-data]]` — the same polarity lesson from a new angle, now with measurements. `blockReason`'s frontmatter half (truthiness over a closed type set) is Unicode-immune; its prose half (pattern match over untrusted text) fails open on Cyrillic, fullwidth, and soft hyphen. Positive-assertion gating is not merely more robust to LLM sloppiness — it is more robust to Unicode.
- **Strengthens:** `[[2026-06-06-input-validation-vs-output-encoding]]` — supplies the missing third axis. Canonicalization is neither validation nor encoding; it is the step that must precede both, and NFKC-after-validation is the canonical bypass.
- **Strengthens:** `[[2026-07-14-safe-redirect-validation]]` — host comparison over unnormalized, unrestricted Unicode is a confusable-domain hole; the same mixed-script check applies to redirect targets.
- **Strengthens:** `[[2026-07-30-shape-validation-at-trust-boundaries]]` — a string that is the *right shape* and the *wrong characters* passes every schema check ever written. Zod validates shape; UTS #39 validates repertoire.
- **Contradicts (partially):** the ledger entry for the 2026-08-02 fix, which reads as closed. It is closed for bidi and zero-width and **open** for the tag block, U+061C, soft hyphen, and the entire homoglyph half. Recommend reopening as a narrowed P3 rather than leaving it FIXED.
- **New page worth writing:** `[[unicode-security-in-human-review]]` — already proposed in the 2026-08-02 brief and now has its two sources. Should carry the two measured tables and the storage-form-vs-comparison-form rule.
- **New page worth writing:** `[[canonicalization-before-validation]]` — the ordering rule as a standalone concept, since it recurs on redirects, RLS predicates, dedupe keys, and length caps, not just review cards.
- **New page worth writing:** `[[lethal-trifecta]]` — still missing, now referenced by five findings and four Vision briefs. Highest-value gap in the security web.

## Where we're uncertain

- **No zero-dependency JS confusable checker exists.** ICU exposes `uspoof` (USpoofChecker) in C/Java, and Node bundles ICU but does not surface it to JS. The options are: vendor `confusables.txt` from unicode.org and implement `skeleton()` (~40 lines, one data file, no dependency), or add an npm package — which is itself supply-chain surface and would need an Ultron pass per `[[2026-07-15-dependency-supply-chain-lockfile-scanners]]`. **Vendor the data file.** I did not benchmark either path.
- **Mixed-script detection needs the `Script` and `Script_Extensions` properties.** JS `\p{Script=Cyrillic}` escapes cover this natively for a coarse check; whether that is sufficient for UTS #39's *resolved script set* semantics (which use `Script_Extensions` and augmented sets) is `(inference)` — I did not verify the JS escapes against the augmented-script definitions. For an ASCII-only or reject-mixed-script check on Kenneth's fields, it does not matter; for a general implementation it would.
- **`Default_Ignorable_Code_Point` is not a superset of everything dangerous.** It misses U+2028/U+2029 (line/paragraph separators — JSON-relevant), the C0/C1 control ranges, and confusables entirely. "Strip DI" is a strictly better denylist, not a complete one. The hash remains the positive control.
- **Version rot.** UAX #9 rev 51 (2025-08-13), UTS #39 rev 32 / Unicode 17.0.0 (2025-09-04), UTS #55 rev 5 (2024-01-29). `confusables.txt` changes between Unicode versions, so a vendored copy needs a pin and a refresh cadence. UTR #36 is stabilized and unmaintained since 2014 — it is still cited by the NVD entries but should not anchor new work.
- **I did not measure the render path.** I verified the parser and the gate predicates against probe strings in Node. I did not drive the running cockpit and confirm the card renders the stripped form, nor that no React or Next.js layer re-introduces anything. Ultron's live-probe methodology is the right tool for that.
- **Exploitability is bounded and I want to be honest about it.** The prose-title evasion requires extro to write a homoglyph section title, which it has no reason to do — that row is a *robustness* finding, not a live exploit. The realistic paths are the tag block (an LLM copying invisible characters verbatim from a poisoned page is entirely ordinary) and the homoglyph recipient domain. Everything else is defense-in-depth.

## If Kenneth wants to push further

1. **Write the vendored `skeleton()` + restriction-level module once, in `lib/`, and use it everywhere.** ~40 lines plus a pinned `confusables.txt`. It closes the homoglyph half for `/network`, `cdp_draft.py`'s addresses, Alt. Ego signup handles, and every dedupe key in the lead pipelines simultaneously. This is the single highest-leverage item in the brief because it is one artifact serving four surfaces — and it makes the Alt. Ego identity-uniqueness constraint (a real product requirement for Brotherhood, not just a security control) expressible.
2. **A dossier on LLM ASCII smuggling as its own surface.** The tag block is the tip: hidden instructions in tool descriptions, in retrieved documents, in inbound email, in web pages extro reads — with the twist that the model *does* read what the human cannot. That connects `[[2026-05-27-prompt-injection-tool-use-authorization]]` and the MCP tool-poisoning cluster to this brief and is probably the correct next Vision topic. GitHub's May 2025 warning explicitly names the AI angle [9].

## Sources

Accessed 2026-08-04. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / peer-reviewed paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **Measured in Node 2026-08-04** — NFC/NFKC behavior over the 15 shipped code points, 14 additional `Default_Ignorable` probes, Cyrillic/Greek/Cherokee confusables, fullwidth compatibility forms, `U+FDFA` 1→18 expansion, `℀`→`a/c`, `㏂`→`a.m.`, `ａ／．．／ｅｔｃ`→`a/../etc`, and `strip(NFKC(x)) === NFKC(strip(x))` commutation. Scripts at `C:\Users\lionelke\AppData\Local\Temp\uni-test.mjs` and `uni-test2.mjs`. Tier: **primary** (own measurement).
2. **Unicode Technical Standard #39 — Unicode Security Mechanisms, rev. 32, Unicode 17.0.0 (2025-09-04).** https://www.unicode.org/reports/tr39/ — `skeleton()` (NFD → remove Default_Ignorable → confusables.txt prototypes → NFD); the six restriction levels; "X and Y are mixed-script confusables if and only if they are confusable but their resolved script sets have no elements in common"; `Identifier_Status`/`Identifier_Type`; ZWJ/ZWNJ moved to `Identifier_Type=Default_Ignorable`, `Identifier_Status=Restricted` in Unicode 15.0. Tier: **primary**.
3. **Unicode Standard Annex #9 — Unicode Bidirectional Algorithm, rev. 51 (2025-08-13).** https://www.unicode.org/reports/tr9/ — the full formatting-character set including **U+061C ALM as an implicit directional formatting character**; "All explicit directional embeddings, overrides and isolates are completely terminated at the end of each paragraph"; max_depth 125. Tier: **primary**.
4. **Boucher & Anderson, "Trojan Source: Invisible Vulnerabilities."** 32nd USENIX Security Symposium (2023); arXiv:2111.00169. https://arxiv.org/abs/2111.00169 — source that "appears different to a compiler and to the human eye," producing "vulnerabilities that cannot be perceived directly by human code reviewers." Tier: **primary**.
5. **CERT/CC Vulnerability Note VU#999008** (published 2021-11-09, last revised 2024-12-10). https://www.kb.cert.org/vuls/id/999008 — the rendered-vs-raw gap; recommendation to "ban the use of text directionality control characters both in language specifications and in compilers"; vendor status: 3 affected (Atlassian, Rust, LLVM), 2 not affected, **16 Unknown**. Tier: **primary**.
6. **NVD — CVE-2021-42574** (bidi). https://nvd.nist.gov/vuln/detail/CVE-2021-42574 — CVSS v3.1 8.3 HIGH `AV:N/AC:H/PR:N/UI:R/S:C/C:H/I:H/A:H`, CWE-94, published 2021-11-01, last modified 2026-06-17, DISPUTED. Tier: **primary**.
7. **NVD — CVE-2021-42694** (homoglyph). https://nvd.nist.gov/vuln/detail/CVE-2021-42694 — identifiers using homoglyphs that "render visually identical to but are distinct from a target identifier"; same CVSS/CWE/dates as [6]; DISPUTED. Tier: **primary**.
8. **GitHub Changelog — "Warning about bidirectional Unicode text" (2021-10-31).** https://github.blog/changelog/2021-10-31-warning-about-bidirectional-unicode-text/ — warning on file contents containing bidi text; recommends reviewing in an editor that displays hidden characters. Tier: **primary** (vendor doc).
9. **GitHub Changelog — "GitHub now provides a warning about hidden Unicode text" (2025-05-01).** https://github.blog/changelog/2025-05-01-github-now-provides-a-warning-about-hidden-unicode-text/ — broadened from bidi-only to hidden Unicode generally; "This can cause code to appear one way and be interpreted another way, especially by AI." The specific character categories are not enumerated in the changelog. Tier: **primary** (vendor doc).
10. **Rust Security Advisory — CVE-2021-42574 (2021-11-01).** https://blog.rust-lang.org/2021/11/01/cve-2021-42574/ — "Rust 1.56.1 introduces two new lints to detect and reject code containing the affected codepoints"; deny-by-default, "will prevent source code files containing those codepoints from being compiled"; homoglyphs mitigated since 1.53.0; "Rust 1.0.0 through Rust 1.52.1 is not affected due to the lack of support for non-ASCII identifiers." Lint names not given in the advisory text. Tier: **primary**.
11. **Unicode Technical Standard #55 — Unicode Source Code Handling, rev. 5 (2024-01-29).** https://www.unicode.org/reports/tr55/ — do not prohibit directional formatting characters; provide tooling that automatically removes spurious ones; provide an option to make `Default_Ignorable_Code_Point` characters visible. Tier: **primary**.
12. **JARVIS source, read line-level 2026-08-04.** `jarvis-ui/apps/web/lib/network-parse.mjs:113-158` (`UNICODE_CONTROLS`, `stripUnicodeControls`, `clean`, `stripInlineMd`), `:430-490` (`isUnresolvedGateValue`, `blockReason`, `parseContact`). Code-point dump of `:125` confirming literal invisible characters in the regex source. Tier: **primary**.
13. **Ultron — `/network` cockpit security audit, 2026-07-29.** `JARVIS/wiki/raw/agents/ultron/2026-07-29-network-cockpit.md` — P2-3 (bidi survives the parser), P2-4 (present ≠ resolved), P1-1 (gate fails open on type), and the queued Vision topic this brief answers. Tier: **primary** (code-verified internal audit).
14. **Vision — the trust contract for a human-in-the-loop approval queue, 2026-08-02.** `JARVIS/wiki/raw/agents/vision/2026-08-02-hitl-approval-queue-trust-contract.md` — the three properties, `body_sha256`, the recipient-registry rule this brief defers to. Tier: **primary** (internal).

### Triangulation notes

- **"Bidi controls make rendered text diverge from encoded bytes"**: triangulated across UAX #9's normative character definitions and paragraph-termination scope [3], the NVD entry [6], the peer-reviewed paper [4], and CERT/CC [5]. Full convergence on mechanism. The only disagreement is attribution — NVD carries DISPUTED because Unicode considers reordering inherent to the algorithm rather than a spec defect. Operationally irrelevant.
- **"Homoglyphs are a separate attack requiring a separate defense"**: converges across the distinct CVE [7], UTS #39's separate `skeleton()`/confusables machinery [2], Rust's separate and earlier mitigation timeline (1.53.0 vs 1.56.1) [10], and my own measurement that NFC/NFKC leave Cyrillic homoglyphs unchanged [1]. Four independent lines, no disagreement. This is settled.
- **"The shipped strip misses 14 Default_Ignorable characters including the tag block"**: single-source in the sense that I measured it, but it is directly reproducible and the ground truth (the DI property) is normative in UTS #39 [2] and enforced by V8's own `\p{}` implementation. I tried to refute it by checking whether `clean()` applies anything else — it does not; `clean()` is BOM-slice → `stripUnicodeControls` → CRLF, and `stripInlineMd` calls the same helper. Confirmed.
- **"Normalization order can reintroduce a bypass"**: the specific claim is measured [1] and the mechanism is normative in UAX #15 (NFKC's compatibility mappings). What I could **not** confirm is any case where DI-stripping before vs after normalization differs — measured identical for all 15 shipped code points, so I state the ordering risk as being about *predicates and downstream normalization*, not about strip-vs-normalize. That narrowing is deliberate; the broader "order always matters" framing would have been folklore.
