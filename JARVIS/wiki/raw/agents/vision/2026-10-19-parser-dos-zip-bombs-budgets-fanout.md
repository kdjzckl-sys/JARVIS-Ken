---
agent: vision
query: Denial of service in hand-rolled file parsers - overlapping-entry zip bombs, archive-wide versus per-part budgets, and quadratic lazy-regex scanning on unclosed elements
date: 2026-10-19
mode: concept
domain: secure-coding
top_finding: A decompression budget bounds the bytes a parser PRODUCES, not the work done on references to them - WSO's fixed xlsx reader (844c45e) still lets a 1.4 KB upload with one 1 MB shared string referenced from the hqState column block the event loop 2.4 s at 250 rows and OOM-crash Node (4 GB heap, 431 s) at 5,000 rows, measured through the real exported readTable + mapImport.
applies_to: [jarvis, auctus, general]
connects_to: [jarvis, 2026-08-04-unicode-security-human-review-controls, 2026-06-09-rate-limiting-per-user-per-ip-ai-cost-abuse, 2026-10-15-wall-street-os-accounts-connectors]
---

# Denial of service in hand-rolled file parsers

VERIFY: (1) the new fan-out finding below (re-run the harness on the pg backend through POST /api/import, not just the library); (2) that V8 SlicedString retention, not the toLowerCase CPU, is the dominant memory term (heap snapshot would settle it).

## Mode
concept - the topic is a technique class Kenneth already hit (Ultron P1-3, 2026-10-15). The useful output is a mental model that generalizes past the one fix, tested against the code that shipped.

## Answer
Every parser DoS in this class is the same bug: work per request is bounded by something other than the input you actually accepted. Three shapes. (1) **Overlapping-entry zip bombs**: many central-directory entries point at one compressed stream, so output grows quadratically with input. Fifield's construction reaches 10 MB -> 281 TB [1]. A per-part cap does nothing, because every part is under the cap. Only a budget across the whole archive, counted on bytes actually produced, holds. (2) **Super-linear scanning**: a lazy `[\s\S]*?` regex on an element that never closes rescans to end-of-input from every start position, which is O(n^2). The fix is a forward-only `indexOf` scanner [4][6]. (3) **Reference fan-out**, which the 2026-10-15 fix did not cover: a format with indirection (XLSX shared strings, XML entities [7], YAML anchors) lets one small blob be dereferenced N times. A byte budget on the decompressed archive cannot see it, because the blob is only counted once. **WSO's shipped reader is still exposed to (3)**, and I measured it: authenticated user, ~1.4 KB upload, process OOM.

## How it works

**Zip container mechanics.** A ZIP has local file headers with data, then a central directory that lists each entry's local-header offset, compressed size and uncompressed size. A reader trusts the central directory. Nothing in the format stops two directory entries from naming the same byte range. Fifield (USENIX WOOT '19, Best Paper) builds a "non-recursive" bomb from overlapping files using plain DEFLATE. Output grows quadratically with input, and the ratio passes 28 million (10 MB -> 281 TB) inside the base format, more with Zip64 [1]. CPython's `zipfile` was exposed to the "quoted-overlap" variant until 3.12.2 / 3.11.8 / 3.10.14 / 3.9.19 / 3.8.19. The fix (CVE-2024-0450, CWE-405, CVSS 6.2, availability-only) makes zipfile **reject archives whose entries overlap** [2][3]. The CWE for the general class is CWE-409, "Improper Handling of Highly Compressed Data (Data Amplification)", a child of CWE-405 [3].

**Why per-part caps fail.** The declared `usize` in the directory is attacker-written. A cap on declared size is advisory. A cap on actual inflated size per part is real but multiplies: 65,535 entries x 50 MB. The invariant that holds is a single running total of bytes produced, across the archive, checked during inflation. In Node that means passing `maxOutputLength` to the convenience method. It "limits output size when using convenience methods" and defaults to `buffer.kMaxLength`, which is effectively no limit [5]. (unverified from the docs page itself: the exact error class thrown on overflow. In practice it throws a RangeError, which fails closed.) Rejecting overlapping ranges, as CPython now does, is a second, structural defense. It refuses the construction outright instead of metering it.

**Super-linear regex on unclosed elements.** `/<row>([\s\S]*?)<\/row>/g` over input with no `</row>` tries every `<row>` start, and each try scans to EOF. That gives O(k * n). With k proportional to n, that is quadratic: 4x the time per doubling, which matches Ultron's measurement of 494 bytes -> 4.8 s [10]. This is not the exponential "evil regex" case (nested quantifiers, overlapping alternation, backreferences). Node's own guide lists those, and tells you to use `indexOf` for simple matching because it "will never take more than O(n)" [6]. CWE-1333's mitigations are the same toolkit: non-backtracking patterns, input length limits, execution time limits [4]. The quadratic case slips past every "safe-regex" linter, because the pattern has no nested quantifier.

**Reference fan-out (the class the budget misses).** The amplifier in billion-laughs (CWE-776) is not compression. It is indirection: an entity defined once and referenced many times [7]. XLSX has the same shape. `xl/sharedStrings.xml` stores each string once, and every cell with `t="s"` holds only an index. Compression budgets see the string once. Every downstream function that *transforms* the cell value pays for it once per reference. In V8, there is a second-order effect (inference, consistent with the measurement): `s.slice(0, 40)` on a string of 13 or more characters can return a SlicedString. That is a pointer to the parent plus offset and length [8]. So a short slice of a fresh 1 MB `toUpperCase()` copy can keep that 1 MB copy alive, which turns a CPU cost into a heap leak per row.

**The general invariant (Node guide, verbatim):** "If your callback takes a different number of steps depending on its arguments, then you should think about how long the arguments might be... consider bounding the input and rejecting inputs that are too long" [6]. For parsers, "the input" means the *logical, dereferenced* input, not the uploaded bytes and not the decompressed bytes.

## How this applies to Kenneth's stack

**Wall Street OS (this topic's source, P1-3).** The 844c45e fix is correct for what it targets. I read the code that shipped (`lib/files/xlsx.ts`, HEAD 7c0e0b6). It has an archive-wide `MAX_TOTAL_BYTES = 80 MB` enforced through `inflateRawSync(raw, { maxOutputLength: room })` plus a post-check (`xlsx.ts:85-125`). It caps entries at `MAX_ENTRIES = 4096`, skips duplicate names, and inflates only `.xml`/`.rels` parts. The `elements()`/`attr()` scanners are forward-only `indexOf` loops, so they are linear even on unclosed tags. Malformed offsets throw a RangeError from `readUInt32LE`, so they fail closed. Map-keyed part lookup means a hostile `Target` in the rels cannot reach the filesystem. One structural gap remains on the zip side: the reader meters overlapping entries but never *rejects* them. CPython's posture [2] is stricter and cheaper. That is P3 hardening, because the budget already holds.

**New, measured: shared-string fan-out reaches an unbounded transform before the slice.** `readXlsx` caps rows (20,000) and columns (200) but not cell *length*. Excel's own ceiling is 32,767 characters per cell [9]. `mapImport` (`lib/files/importMap.ts:110-147`) slices every field to 40-1000 characters, but some transforms run on the **full** value first: `normalizeState` does `STATES[t.toLowerCase()] ?? t.toUpperCase().slice(0, 40)` (`importMap.ts:100`), and `num()` does `v.replace(...).toLowerCase()` (`:72`) on the employee, revenue and EBITDA fields. A sheet whose hqState column references one huge shared string makes every row allocate two full-length copies. I measured this with an own-system harness that calls the **real exported** `readTable` + `mapImport`, not a mirror (per les-00023). The harness is at `%LOCALAPPDATA%\Temp\vision-fanout\run.ts`, run on Node 24.13.1 with the default heap:

| shared string | rows | upload | readTable | mapImport | peak RSS |
|---|---|---|---|---|---|
| 1 MB, Notes column (control) | 5,000 | 2.2 KB | 28 ms | 8 ms | 123 MB |
| 1 MB, hqState | 250 | 1.4 KB | 10 ms | 2,400 ms | 381 MB |
| 1 MB, hqState | 500 | 1.5 KB | 22 ms | 7,439 ms | 636 MB |
| 1 MB, hqState | 1,000 | 1.6 KB | 16 ms | 13,560 ms | 1,015 MB |
| 2 MB, hqState | 500 | 2.5 KB | 22 ms | 13,865 ms | 860 MB |
| 1 MB, hqState | 5,000 | 2.2 KB | - | OOM at 431 s | 4,095 MB heap, FATAL |

The control isolates the cause. The same 1 MB string in Notes, which is sliced before anything else touches it, costs 8 ms. RSS grows about 1 MB per row, which is consistent with each row retaining its 1 MB uppercased parent through the `.slice(0, 40)` SlicedString [8] (inference; a heap snapshot would confirm it). `/api/import` runs `mapImport` **before** the commit check, so preview mode (`commit=0`) triggers it too. The 20/min rate limit does not help, because one request is enough. Ranking is the same as P1-3: **P1**, an authenticated whole-instance DoS from a 2 KB file, live after the 844c45e fix. Fix (XS, both halves): (a) in `readXlsx`, refuse or truncate any resolved cell longer than 32,767 characters, Excel's own limit [9], and keep a running total of dereferenced output characters against the same 80 MB budget; (b) in `importMap.ts`, **slice before transform** everywhere: `normalizeState(t.slice(0, 64))`, `num(v.slice(0, 64))`. As defense in depth, run `.slice()` results through a copy-forcing step only where they are retained long-term. That is not needed once (a) lands.

**Second, unverified: the body is buffered before the size check.** `app/api/import/route.ts` checks `content-length` and then calls `req.formData()`, which buffers the whole body before `file.size` is checked. A chunked request with no content-length passes the first guard. Whether Next 15.5's middleware body clone caps this (the `middlewareClientMaxBodySize` default) I did not verify. Measure it with a chunked 200 MB POST against the dev server before ranking it.

**JARVIS calendar MCP: same class, still open.** The ledger's 2026-08-04 P2 is the RRULE expander amplification: a 6.2 KB feed producing 26,000 events and 39.9 s of blocking CPU, because `MAX_OCCURRENCES` guards only the outer loop (`ics.mjs:159/176`). That is the per-part-cap mistake in a different format. The fix pattern is the same: one document-wide budget on produced output, threaded through every inner loop. The 2026-10-18 P3 (postcss-selector-parser quadratic CPU, braces stack exhaustion) is the same family, but dev-only.

**Auctus Python deliverables.** Any Streamlit tool that accepts a `.zip`, `.xlsx` or `.docx` upload on Python older than 3.12.2 / 3.11.8 is exposed to quoted-overlap bombs through `zipfile` [2]. openpyxl uses zipfile underneath (inference: not read from openpyxl source this run). Pin the interpreter floor, and still pass an output budget, because rejecting overlap does not bound a single legitimately huge entry.

**The rule to carry:** for every parser, write down the three budgets: bytes accepted, bytes produced, and work per produced unit including dereferences. Then grep for the first transform that runs before the truncation.

## How this connects to the wiki
- Strengthens: `[[jarvis]]` - the calendar MCP RRULE amplification (ledger 2026-08-04 P2, open) is this exact class; this brief supplies the fix pattern.
- Strengthens: `[[2026-10-15-wall-street-os-accounts-connectors]]` - confirms the P1-3 fix holds for its two named shapes, and adds a third it did not cover.
- Strengthens: `[[2026-06-09-rate-limiting-per-user-per-ip-ai-cost-abuse]]` - a per-identity rate limit is not a DoS control when one request is sufficient.
- Strengthens: `[[2026-08-04-unicode-security-human-review-controls]]` - same lesson shape ("normalize/limit at the parser boundary, once, shared"); the cell-length cap belongs in one `clean()` per runtime.
- New page worth writing: `[[parser-resource-budgets]]` - the three-budget model (accepted / produced / dereferenced work) as a reusable audit checklist.
- New page worth writing: `[[zip-bomb-overlapping-entries]]` - Fifield construction, CVE-2024-0450, reject-overlap vs meter-output.
- New page worth writing: `[[v8-sliced-string-retention]]` - why `.slice()` of a huge string can pin it.

## Where we're uncertain
- The fan-out measurement is library-level (readTable + mapImport). End-to-end through `POST /api/import` on the pg backend has not been run. Next's request handling could add or remove cost.
- SlicedString retention as the memory driver is inference from source [8] plus RSS growth of ~1 MB/row. It was not confirmed by heap snapshot. The CPU half (toLowerCase/toUpperCase per row) is certain either way.
- Fifield's primary page (bamsoftware.com) returned 403. The figures come from the USENIX abstract [1].
- The exact error thrown when `maxOutputLength` is exceeded was not confirmed from the docs text read [5].
- formData buffering before the size check (route.ts) is unmeasured. It could be capped by Next's middleware body handling.

## If Kenneth wants to push further
- Have Ultron apply the slice-before-transform fix plus the 32,767-character cell cap, and add the harness as a regression assertion: 1 MB shared string x 5,000 hqState rows finishes in under 200 ms.
- Run the same three-budget audit on the calendar MCP RRULE expander and on any Auctus upload surface. One shared `boundedParse` helper per runtime would close the class instead of fixing it per file.

## Sources

Accessed 2026-10-19. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade**, **scraped**.

1. **Fifield, "A better zip bomb", USENIX WOOT '19 (Best Paper).** https://www.usenix.org/conference/woot19/presentation/fifield - overlapping-file construction, quadratic growth, 10 MB -> 281 TB. Tier: primary.
2. **CVE-2024-0450 (CPython zipfile quoted-overlap), Debian / GCVE trackers.** https://security-tracker.debian.org/tracker/CVE-2024-0450 , https://db.gcve.eu/vuln/cve-2024-0450 - fixed versions; the fix rejects overlapping entries. Tier: primary.
3. **MITRE CWE-409, Improper Handling of Highly Compressed Data.** https://cwe.mitre.org/data/definitions/409.html - class definition, child of CWE-405. Tier: primary.
4. **MITRE CWE-1333, Inefficient Regular Expression Complexity.** https://cwe.mitre.org/data/definitions/1333.html - mitigations: non-backtracking, input length limits, time limits. Tier: primary.
5. **Node.js zlib API docs.** https://nodejs.org/api/zlib.html - `maxOutputLength` semantics and default (`buffer.kMaxLength`); sync methods bypass the threadpool. Tier: primary.
6. **Node.js, "Don't Block the Event Loop".** https://nodejs.org/en/learn/asynchronous-work/dont-block-the-event-loop - bound work by input size; use indexOf over regex; ReDoS rules. Tier: primary.
7. **MITRE CWE-776, XML Entity Expansion.** https://cwe.mitre.org/data/definitions/776.html - reference-fan-out amplification; limit expansion. Tier: primary.
8. **V8 source, src/objects/string.h (SlicedString, kMinLength = 13).** https://raw.githubusercontent.com/v8/v8/main/src/objects/string.h - slices hold a pointer to the parent. Tier: primary.
9. **Microsoft, Excel specifications and limits.** https://support.microsoft.com/en-us/office/excel-specifications-and-limits-1672b34d-7043-467e-8e27-269d656771c3 - 32,767 characters per cell; 1,048,576 x 16,384 sheet. Tier: primary.
10. **Ultron audit, wall-street-os accounts-connectors, 2026-10-15 (P1-3).** JARVIS/wiki/raw/agents/ultron/2026-10-15-wall-street-os-accounts-connectors.md - original measurements (3.46 MB -> ~3.3 TB; 494 B -> 4.8 s). Tier: primary (own-system measurement).
11. **wall-street-os source at 7c0e0b6.** lib/files/xlsx.ts, lib/files/tabular.ts, lib/files/importMap.ts, app/api/import/route.ts - read in full for this brief; harness at %LOCALAPPDATA%\Temp\vision-fanout\run.ts. Tier: primary.

Save to: JARVIS/wiki/raw/agents/vision/2026-10-19-parser-dos-zip-bombs-budgets-fanout.md - ready to /ingest after save.
