---
agent: vision
query: Algorithmic-complexity DoS in parsers — expansion bombs, quadratic paths, and why an input-size cap is not a complexity bound
date: 2026-09-15
mode: concept
domain: secure-coding
top_finding: An input-size cap bounds input, not work — it only bounds work when the parser's complexity in input size is known and linear; the only defenses that bound work directly are a counted work budget and an enforced wall-clock deadline, and Kenneth's stack already has one shipped example of each and three surfaces with neither.
applies_to: [jarvis, propsignal, auctus, general]
connects_to: [jarvis, propsignal-ai, auctus-systems-and-ops, alt-ego, 2026-07-30-shape-validation-at-trust-boundaries, 2026-08-25-regression-tests-that-can-fail, 2026-08-31-layered-limits-against-a-hard-external-quota, 2026-06-09-rate-limiting-per-user-per-ip-ai-cost-abuse, 2026-06-22-ssrf-confused-deputy-llm-browser-agents, 2026-08-07-atomic-writes-lost-update-toctou-file-state, 2026-08-04-unicode-security-human-review-controls]
---

# Algorithmic-complexity denial of service in parsers

`VERIFY:` three load-bearing claims, all of which I measured on this box today and all of which contradict something written down:
1. **The 2026-08-04 calendar-MCP RRULE finding is FIXED, not OPEN.** `jarvis-mcp-calendar/lib/ics.mjs` carries a document-wide candidate budget, deduped BYDAY/BYMONTHDAY caps, and four regression tests with `<2000ms` wall-clock assertions, committed `3208da5d` on **2026-08-04 21:01:50 -0400** — the same day the finding was filed. I re-ran the 6,143-byte bomb: **71.5 ms, 749 events** (was 39,900 ms / 26,000 events). Full suite: **102 passed, 0 failed.** The security ledger's `OPEN` status is stale.
2. **`bin/lib/pdf_extract.py` has an unpatched quadratic parse.** Measured: 912 KB of crafted input → **233,897 ms (3.9 minutes)** of CPU returning **zero matches**.
3. **`worker.terminate()` and `vm` `timeout` both interrupt a runaway V8 regex in Node v24.13.1** — contradicting the widespread claim that a catastrophic backtrack in Node is uninterruptible.

## Mode

**concept** — this is a technique class Kenneth needs to hold in his head permanently, not a one-off lookup. It gets the taxonomy, the canonical worked example dissected line by line, the measurements, and the "what to reach for" table. It is a concept brief with a dossier's evidence standard on the ICS case.

## Answer

An input-size cap bounds the size of the *input*. It bounds the *work* only if you already know the parser's complexity in input size **and** that complexity is linear — which is exactly the thing you didn't know, or you wouldn't have needed the cap. For any parser whose output is a *generated* structure rather than a *transcribed* one (recurrence rules, entity references, decompression, regex backtracking, nested loops over parsed collections), input size and work are decoupled by an amplification factor the attacker controls. A 6 KB iCalendar feed is a spec-conforming way to request infinite output; RFC 5545 says so explicitly [1].

The defenses that actually bound work are a **counted work budget** (increment a counter at the unit of cost, refuse past N) and an **enforced wall-clock deadline** (a real preemption mechanism, not a hope). Everything else — size caps, memory caps, per-item caps, network timeouts — bounds a *proxy* for work, and each proxy has a documented way to fail. The strongest available pattern is: cap the input for sanity, meter the work for correctness, enforce a deadline for survival, and **assert the deadline in a regression test** so the bound can actually fail when someone regresses it.

Kenneth's stack contains one textbook implementation of this (the calendar MCP, post-fix) and at least three surfaces with none of it.

## How it works

### The central claim, stated precisely

For a parser `P` over input of size `n`, the work `W = f(n) × A` where `A` is an amplification factor. A size cap sets `n ≤ N`, giving `W ≤ f(N) × A`. That is a bound **only when `A` is bounded and `f` is known**. In every class below, `A` is attacker-controlled and unbounded, or `f` is superlinear:

| Class | `f(n)` | Amplification `A` | Size cap bounds work? |
|---|---|---|---|
| ReDoS / catastrophic backtracking | exponential in `n` | — | No — `f` itself is the bomb |
| Quadratic scan (lazy regex, `Array.includes` dedupe, string concat) | `O(n²)` | — | Only quadratically — a 10× cap buys 100× work |
| Entity/reference expansion (billion laughs, YAML anchors) | linear | exponential in nesting depth | No |
| Decompression bomb (gzip/zip/PDF Flate) | linear | ~1032:1 per DEFLATE pass, compounding on nesting | No |
| Recurrence expansion (RRULE) | linear | **unbounded by specification** | No |
| Hash-collision flooding | `O(n)` inserts | each insert degrades `O(1)→O(n)` | No — work is `O(n²)` in cap `N` |

### ReDoS and catastrophic backtracking — and which engines actually have it

CWE-1333 "Inefficient Regular Expression Complexity" (child of CWE-407, "Inefficient Algorithmic Complexity", itself under CWE-405 Asymmetric Resource Consumption), likelihood of exploit **High** [2][3]. OWASP's canonical shape is "grouping with repetition" containing "repetition or alternation with overlapping": `(a+)+$`, `([a-zA-Z]+)*$`, `(a|aa)+$`, `(a|a?)+$` [4]. Path count doubles per input character — OWASP gives 16 paths for `aaaaX`, 65,536 for `aaaaaaaaaaaaaaaaX` [4].

**Measured on this box, 2026-09-15**, pattern `^(a+)+$` against `'a'*n + 'X'`:

| n | Node v24.13.1 (V8) | Python 3.11.15 `re` | `re` atomic `(?>...)` | `re` possessive `a++` |
|---|---|---|---|---|
| 20 | 81.6 ms | 77.7 ms | 0.012 ms | 0.003 ms |
| 24 | 148.1 ms | 1,243.6 ms | 0.010 ms | 0.003 ms |
| 26 | 761.3 ms | 6,470.1 ms | 0.011 ms | 0.003 ms |
| 28 | 3,567.7 ms | 25,950.7 ms | 0.016 ms | 0.003 ms |

Read the Python columns again: **25,950 ms → 0.003 ms from a three-character source edit.** Python 3.11 added atomic grouping `(?>...)` and possessive quantifiers `*+ ++ ?+ {m,n}+` (bpo-433030) [5]. Kenneth is on 3.11.15, so this is available today. A possessive quantifier is a *local* work bound: it says "having consumed, never give back," which is the regex-level equivalent of the work-budget idea.

**The engine split is the load-bearing fact.** Backtracking engines (PCRE, V8/JS, Python `re`, Java, .NET, Ruby) can backtrack exponentially. Automata engines cannot:

- **RE2**: "*Safety is RE2's primary goal.*" It was "designed and implemented with an explicit goal of being able to handle regular expressions from untrusted users without risk. One of its primary guarantees is that the match time is linear in the length of the input string." It runs within "a configurable [memory] budget — failing gracefully when exhausted" and avoids stack overflow "by eschewing recursion." It refuses backreferences and lookaround **as a matter of principle**: "RE2 does not support constructs for which only backtracking solutions are known to exist" [6].
- **Rust `regex`**: "all regex searches in this crate have worst case `O(m * n)` time complexity"; it "doesn't use unbounded backtracking"; it lacks lookaround and backreferences for the same reason; untrusted *patterns* are handled by `RegexBuilder::size_limit`. **Important caveat most people miss**: "the worst case time complexity for iterators is `O(m * n²)`" [7]. Even a linear-time engine goes quadratic when you wrap it in an iterator over the whole haystack.

That caveat generalizes: *a linear primitive called `n` times inside a loop over the same data is quadratic*, and that is the single most common complexity bug in ordinary application code — see the next section.

**Node's interruptibility is better than its reputation.** I tested whether a runaway V8 regex can be preempted in Node v24.13.1:

```
worker.terminate() on /^(a+)+$/ vs 40 a's  → TERMINATED after 1,017 ms
vm.runInNewContext(..., {timeout: 1000})   → "Script execution timed out after 1000ms", threw at 1,034 ms
```

Both work. V8 checks for interrupts inside the regex engine. This means **a real wall-clock deadline is implementable in Node** — the usual "you can't preempt a regex in JS, only rewrite the pattern" advice is folklore as of Node 24. (Caveat: `vm` is not a security sandbox; use it for the deadline, not for isolation. `worker_threads` gives you both the deadline and a separate heap.)

### Expansion bombs — and what the mitigation actually is

**Billion laughs / XML entity expansion (CWE-776).** Python's own XML security page lists exponential entity expansion, quadratic blowup, decompression bombs, and "large tokens" (expat re-parsing unfinished tokens, CVE-2023-52425) as the four classes, and states that expat **below 2.7.2** may be vulnerable to billion laughs, quadratic blowup, and large tokens — directing you to check `pyexpat.EXPAT_VERSION` [8].

Kenneth's box: `pyexpat.EXPAT_VERSION = expat_2.7.4`. I fired a 760-byte billion-laughs payload at `xml.etree.ElementTree.fromstring`:

```
REFUSED: ParseError  limit on input amplification factor (from DTD and entities) breached
ms 324.2
```

Note what expat's own fix *is*. It is not a size cap on the document. It is an **amplification-factor budget** — a ratio of bytes-produced to bytes-consumed. The reference implementation of the defense for this class chose a work budget, because a size cap was structurally incapable of bounding it. And note the 324 ms: rejecting a 760-byte bomb still cost a third of a second. **A work budget bounds the damage; it does not make it free.** Budget your budget.

CVE-2023-52425 (libexpat ≤ 2.5.0, CVSS 7.5): "many full reparsings are required in the case of a large token for which multiple buffer fills are needed" [9]. That is a quadratic path *inside* the reference C parser — nobody is immune to this class.

**YAML anchors/aliases** are the same shape with better ergonomics for the attacker: `<<: *anchor` repeated with nesting is exponential. Kenneth's exposure here is low and deliberately so — `bin/career/queue_query.py:30` and `bin/modellab/probe.mjs:47` both hand-roll minimal `key: value` frontmatter readers and explicitly document *not* using a YAML library. That decision, taken for a different reason (unquoted colons), also removes the entire alias-expansion class. Worth naming as a pattern: **a parser that cannot express references cannot have a reference bomb.**

**Decompression bombs (CWE-409).** DEFLATE's theoretical maximum expansion is ~1032:1 per pass; nesting compounds it. The relevant API distinction in Python: `zlib.decompress(data, wbits, bufsize)` — **`bufsize` is an initial buffer hint, not a cap**. The only capping API is `zlib.decompressobj().decompress(data, max_length)`.

### Quadratic paths in ordinary code — the underrated half

Nobody ships `(a+)+$`. Everybody ships this:

- **Lazy regex spanning to a terminator that may be absent.** `re.finditer(rb'(\d+)\s+(\d+)\s+obj(.*?)endobj', data, re.S)` — for every position matching the header, the engine scans forward to EOF hunting for `endobj`. With `N` headers and no terminator, work is `N × len(data)`.
- **`Array.includes` inside a loop** — `for (const id of ids) if (re.test(id) && !out.includes(id)) out.push(id)` is `O(n²)` where a `Set` is `O(n)`.
- **String concatenation in a loop** in languages without rope/mutable-buffer optimization.
- **Nested loops over two parsed collections** where both dimensions come from the same document.
- **A linear engine driven by an iterator** — the Rust `regex` `O(m·n²)` caveat above.

These produce *quadratic*, not exponential, blowup, which is why they survive code review: they look fine on a 5 KB fixture and die on a 5 MB one. Quadratic is enough. A 3.9-minute parse is a dead service just as surely as a 3.9-hour one.

### Hash-collision DoS — and the precise limit of hash randomization

Craft `n` keys that collide; dict/hashmap insertion degrades `O(1) → O(n)`; building the map is `O(n²)`. CWE-407 cites this class directly (CVE-2003-0244, CVE-2003-0364) [3]. PEP 456 replaced Python's FNV hash with SipHash24 specifically because the earlier `PYTHONHASHSEED` randomization was insufficient: "the randomization secrets can be calculated by a remote attacker" because "the nature of a non-cryptographic hash function makes it impossible to conceal the secrets" [10]. Kenneth's box: `sys.flags.hash_randomization = 1`.

**What randomization does:** makes it infeasible for a remote attacker to *precompute* a colliding key set, because they can't recover the per-process seed from a cryptographic PRF.
**What it does not do:** change the data structure's worst case. It's still `O(n)` per lookup on collision; you've made the collision hard to *find*, not impossible to *have*. It gives you nothing against an attacker who can observe timing and adaptively probe, nothing for non-string keys, nothing for your own hand-rolled hash functions, and nothing for a third-party library that hashes with a fixed seed. It is a work-factor defense, not a complexity bound.

### Deserialization / JSON amplification and your framework's own parsers

Two things are true at once: your hand-rolled parsers are attack surface, and so are the ones inside your framework.

- **`GHSA-h25m-26qc-wcjf`** (no CVE assigned, CVSS **7.5** `AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H`): "A specially crafted HTTP request targeting App Router Server Function endpoints can trigger excessive CPU usage, out-of-memory errors, or crashes through insecure deserialization of React Server Components data." Affected `>= 13.0.0, < 15.0.8` (plus canary/16.x ranges); patched at 15.0.8 / 15.1.12 / 15.2.9 / 15.3.9 / 15.4.11 / **15.5.10** / 16.0.11 / 16.1.5 [11]. Note the impact vector: `C:N/I:N/A:H`. Pure availability. This is the class.
- **`GHSA-ggv3-7p47-pfv8` / CVE-2026-29057** (CWE-444, CVSS v4 **6.3**): crafted `DELETE`/`OPTIONS` with `Transfer-Encoding: chunked` through Next.js rewrites creates a proxy/backend framing mismatch. Affected `>= 9.5.0, < 15.5.13` and `>= 16.0.0-beta.0, < 16.1.7`; patched **15.5.13** / 16.1.7 [12].

Both say the same structural thing: **the RSC wire format and the HTTP framing layer are parsers you did not write, fed by input you do not control, running before any of your validation.** Body-size limits at the edge don't help — RSC deserialization amplification is not size-proportional.

### The RRULE case specifically — why RFC 5545 makes this unavoidable

This is the cleanest proof of the thesis in any spec I know.

1. **The BYxxx lists have no upper bound in the grammar.** RFC 5545 §3.3.10 ABNF: `bywdaylist = ( weekdaynum *("," weekdaynum) )`. `*(...)` in ABNF is zero-or-more with no maximum [1]. Two thousand entries is grammatically conforming.
2. **Duplicates are not prohibited.** The spec says rule *parts* "MUST NOT occur more than once" — that constrains `BYDAY=` appearing twice, not `MO` appearing 2,000 times inside one `BYDAY=` [1]. `BYDAY=MO,MO,MO,…×2000` is a conforming RRULE.
3. **BYDAY is an *expand* rule under WEEKLY.** The expand/limit table in §3.3.10 marks `BYDAY` × `WEEKLY` as **Expand** [1]. Each entry multiplies the occurrence set.
4. **Absent COUNT and UNTIL, "the 'RRULE' is considered to repeat forever"** (§3.3.10) [1]. The spec *mandates* an unbounded generator.
5. **RFC 5545's Security Considerations (§7) never mentions resource exhaustion.** It covers eavesdropping, replay, insertion, deletion, modification, MITM — all confidentiality/integrity — and explicitly defers threat modeling to iTIP, iMIP, and CalDAV [1]. The spec that mandates the unbounded generator does not warn you about it.

So: 2,000 × infinity, from 6 KB, fully conforming. **There is no size cap that makes this safe, because the spec decoupled document size from output size by design.** The only bound possible is one the implementer imposes on generated work.

## How this applies to Kenneth's stack

### 1. Calendar MCP — the canonical worked example, and it's fixed (ledger is stale)

**Why the outer cap was the wrong place.** Pre-fix, `MAX_OCCURRENCES = 750` guarded the `for (let i = 0; guard++ < MAX_OCCURRENCES; ...)` loop — the *frequency* walk. But under `FREQ=WEEKLY;BYDAY=<k entries>`, each outer iteration runs an inner loop over `k` byDay entries, each costing two `Intl.DateTimeFormat` constructions. Work is `750 × k × 2`, and `k` was uncapped and un-deduped. The cap was placed on the loop whose bound the attacker *doesn't* control, while the multiplier the attacker *does* control ran free. **General rule: in a nested expander, cap the loop the attacker parameterizes, or cap the product — capping the outer loop alone is cosmetic.**

**Why a size cap on the feed would not have helped.** `icsfeed.mjs` already had `MAX_BYTES = 8 * 1024 * 1024` when the bomb landed. The bomb was **6,143 bytes** — 0.07% of the cap. And the cap is scale-free in the wrong direction: 8 MB is ~130,000 VEVENTs, and the pre-fix per-VEVENT budget of 750 was *per-VEVENT*, so the document-level bound was 130,000 × 750 ≈ 97.5 million candidates. The size cap made the problem worse by permitting more VEVENTs.

**Why capping `max` would not have helped.** `listEvents` does `events.slice(0, max)` — but `parseIcs` runs to completion *first*. Output truncation after the work is done bounds nothing. This is a general anti-pattern: **a cap applied downstream of the expensive step is not a cap.**

**What the doc-wide budget looks like in code** (this is what shipped, `lib/ics.mjs`, commit `3208da5d`, 2026-08-04):

```js
export const MAX_TOTAL_CANDIDATES = 5000;

// parseIcs(), before the VEVENT loop — ONE counter for the whole document,
// so a feed cannot amplify by splitting a bomb across many VEVENTs.
const budget = { remaining: MAX_TOTAL_CANDIDATES };
for (const ev of raw) { ... expandRecurrence(ev, winStart, winEnd, budget); ... }

// inside expandRecurrence() — charge at the unit of cost, not the unit of output
const spend = () => {
  if (budget.remaining <= 0) { truncated = true; return false; }
  budget.remaining--;
  return true;
};
```

Four design choices in there are the transferable lesson:

- **The budget is a mutable object threaded by reference**, not a number passed by value. That is what makes it document-wide rather than per-item. Passing `5000` by value to each VEVENT reproduces the original bug at a different scale.
- **It counts *candidates*, not emitted events.** From the source comment: "the cost is in generating dates, and a date outside the window costs the same as one inside it." Metering output would have left the bomb intact, because the bomb generates dates it then discards. **Meter where the CPU goes, not where the results come out.**
- **Overflow is loud.** Affected events carry `recurrence_truncated: true` plus a reason string that opens with "This series is INCOMPLETE." A silently-truncated calendar is a correctness bug wearing a security fix's clothes — the LLM downstream would read a partial calendar as full availability and confidently book over a class. This is the same posture as [[2026-07-30-shape-validation-at-trust-boundaries]]: reject or flag loudly, never quietly degrade.
- **Dedupe *before* capping.** `boundedList()` runs `new Set(...)` then `.slice(0, cap)`, so the 2,000×`MO` bomb collapses to one entry rather than being truncated to 31 duplicates.

**The regression tests are the part most people skip.** Four tests in `selftest.mjs`, all with explicit wall-clock assertions and each targeting a *different* evasion:

| Test | Evasion it closes |
|---|---|
| `the 6 KB repeated-BYDAY bomb parses fast and small` | the original, `ms < 2000` (comment: "was 39,900ms before de-duplication + caps") |
| `a distinct 70-token BYDAY list is capped and flagged` | 70 *distinct* tokens so dedupe can't collapse them — hits the cap instead |
| `the document-wide budget stops a bomb split across 40 VEVENTs, and flags it` | 40 VEVENTs × `COUNT=100000` — the per-event cap alone would not stop this |
| `an ordinary feed is NOT flagged as truncated` | the false-positive direction |

That third fixture is the one that proves the author understood the class rather than the bug. And the fourth is what makes the suite a test rather than a ratchet. Per [[2026-08-25-regression-tests-that-can-fail]], a `ms < 2000` assertion is one of the few security tests that genuinely *can* fail — it will go red on a real regression, and it also has a false-failure mode on a loaded box, which is the honest cost of a wall-clock assertion.

**Re-verified today:** suite `102 passed, 0 failed`; bomb re-measured at **6,143 bytes → 71.5 ms → 749 events**. **558× faster than the reported pre-fix figure.**

**What's still open on that surface:**

- `icsfeed.mjs:52-53` — `const text = await res.text(); if (text.length > MAX_BYTES) return {...}`. **The 8 MB cap is checked after the entire body is buffered into memory.** A hostile or compromised feed host streams 500 MB and `res.text()` allocates all of it before the check runs. The cap bounds what you *parse*, not what you *allocate*. Fix: check `Content-Length` first, then read the stream incrementally and abort past `MAX_BYTES`.
- The 20-second `AbortController` bounds the **fetch**, not the **parse**. There is no `Promise.race`, no worker, no deadline anywhere in `index.mjs` or `watch.mjs`. The only wall-clock bound on the production path is `install-watch-cron.ps1:53` — `-ExecutionTimeLimit (New-TimeSpan -Minutes 10)`, a **Windows Task Scheduler setting**. That is a 10-minute silent kill with no log line saying "the parse wedged." Pre-fix, `39.9 s × N accounts` was quietly eating that budget and nobody would have seen it. **Per-parse deadline belongs in the code; the Task Scheduler limit is a backstop, not a control.**
- `redirect: "follow"` on the feed fetch — same surface as the open SSRF finding in [[2026-06-22-ssrf-confused-deputy-llm-browser-agents]]. The `https`-or-loopback check in `feedUrl()` validates the *configured* URL; it does not re-validate after a redirect. Separate finding, same code path, worth fixing in the same pass.
- The `parseIcs` call is **synchronous on the MCP server's single thread.** Any blocking parse hangs the server *and* the Claude Code tool call waiting on it. This is the surface where a worker-thread deadline is worth the complexity, because `worker.terminate()` demonstrably works (measured above).

### 2. `bin/lib/pdf_extract.py` — unpatched quadratic, measured

`bin/lib/pdf_extract.py:4` and the same shape at `bin/loops/adv-extract.py`:

```python
for m in re.finditer(rb'(\d+)\s+(\d+)\s+obj(.*?)endobj', data, re.S):
```

`.*?` with `re.S` scans to EOF for every header when `endobj` is missing. **Measured on this box, 2026-09-15**, with `N` `1 0 obj` headers and no `endobj`:

| headers | bytes | matches | ms |
|---|---|---|---|
| 250 | 14,250 | 0 | 44.5 |
| 2,000 | 114,000 | 0 | 1,755 |
| 4,000 | 228,000 | 0 | 13,550 |
| 8,000 | 456,000 | 0 | 65,092 |
| 16,000 | 912,000 | 0 | **233,897** |

8× the input → 133× the time. Empirically ~`n^2.3`. **912 KB of input, 3.9 minutes of CPU, zero results.** Note the shape: a 1 MB size cap on PDFs — a limit that sounds generous and safe — permits this exactly.

Second issue on the same file, line 18: `zlib.decompress(raw)` on untrusted FlateDecode stream data with **no `max_length`**. Adjacent: `bin/sop/prior_merge.py:76` does `zipfile.ZipFile(path)` + `z.read(member)` on `.xlsx` members with no member-size check, then `ET.fromstring` on the result. The XML side is currently safe by luck of the runtime (expat 2.7.4 ≥ 2.7.2 [8], verified above), not by anything in the code — a box with an older expat, or a wheel bundling its own, re-opens it.

Three fixes, in order of effort:

```python
# 1. anchor the terminator — bound the scan
re.finditer(rb'(\d+)\s+(\d+)\s+obj((?:(?!endobj).)*)endobj', data, re.S)
# or, better: split on b'endobj' and parse segments — no backtracking at all

# 2. cap decompression at the API that actually caps
MAX_OUT = 16 * 1024 * 1024
out = zlib.decompressobj().decompress(raw, MAX_OUT)   # bufsize on decompress() is NOT a cap

# 3. deadline the whole extraction
import signal  # POSIX; on Windows use a worker process with a join(timeout)
```

### 3. `bin/career/boards.py` — no byte cap, and a timeout that isn't one

`bin/career/boards.py:118-121`:

```python
def fetch_json(url, timeout=20):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "replace"))
```

Two distinct problems against third-party job-board JSON (Greenhouse / Lever / Ashby templates, `boards.json`):

- **No byte cap on `r.read()`.** A board returning a large or hostile body is fully buffered and fully parsed.
- **`timeout=20` is not a 20-second deadline.** Python's docs: "The optional *timeout* parameter specifies a timeout in seconds for **blocking operations like the connection attempt**" [13]. It is a per-socket-operation timeout. A server dripping one byte every 19 seconds resets it forever. This is the slow-loris shape, on the *client* side, inside a scheduled sweep — the parse never wedges, the *read* does, and it looks identical from outside.

This matters more than it sounds because of [[project_hunter_career_pipeline]]'s recorded failure mode: `sweep.py` once reported a **transport** failure as market truth — 25/25 boards "dead" while 5,803 postings were live. **An unbounded read in a scheduled task doesn't error; it produces a zero, and a zero reads as a fact.** Fix: `r.read(MAX_BYTES + 1)` with a length check, plus a monotonic total-deadline wrapper around the whole sweep.

### 4. The recurring shape, named

Kenneth's stack has a specific, nameable pattern: **untrusted documents parsed by hand-rolled parsers on surfaces with no request timeout, several of them inside scheduled tasks where a wedged parse is silent rather than a visible 500.** ICS feeds (publisher-controlled), third-party job-board JSON, scraped web text fed to LLM extraction in Rev Engine, PDF/xlsx extraction, and markdown/JSON state files read by loop code.

The scheduled-task part is what makes it worse than it would be in a web app. A web request that hangs produces a 504, a spike in a dashboard, an angry user. A cron job that hangs produces **nothing**, gets killed by `-ExecutionTimeLimit`, and leaves a gap that looks like "there was no work today." This is structurally the same silent-failure class as the `[GT] seam never fired` (ground-truth store at 0 bytes for months) and the `false-green gate` entries in memory: **the absence of an alarm is not evidence of health.** Per [[2026-08-07-atomic-writes-lost-update-toctou-file-state]], the fix pattern is the same — make the failure produce a durable artifact, not a silence.

One useful mitigating note: `bin/career/queue_query.py` and `bin/modellab/probe.mjs` both *deliberately* hand-roll minimal frontmatter readers instead of pulling in a YAML library. That choice, made for parsing convenience, eliminated the anchor/alias expansion class outright. **A parser that cannot express references cannot have a reference bomb** — worth keeping as a design heuristic, not just an accident.

Also flagged, minor: `bin/modellab/probe.mjs:115` — `for (const id of ids) if (re.test(id) && !out.includes(id)) out.push(id)` is `O(n²)` over the provider's `/models` listing. Low severity (`ids` is small and the response is semi-trusted), but it's the exact shape, in his code, and a one-line `Set` fix.

### 5. PropSignal — verify which repo is actually on 14.2.35

The 2026-06-29 finding cites `next@14.2.35`. I checked every `package.json` inside the JARVIS tree and found **none on 14.x**: `web/package.json` pins `15.5.20`, `jarvis-ui/apps/web` and `jarvis-ui-legacy` declare `^15.5.0` and **resolve to `15.5.22`** per `jarvis-ui/package-lock.json` and the installed `node_modules/next/package.json`. Against the advisories: 15.5.22 > 15.5.10 (RSC DoS patched [11]) and > 15.5.13 (smuggling patched [12]) — **both closed in the JARVIS tree.** PropSignal lives outside this repo and I could not reach it from here, so **the 14.2.35 exposure is unverified as of today, not closed.** If it is still on 14.2.35 it falls in `>= 13.0.0, < 15.0.8` and is affected by the CVSS 7.5 RSC DoS, and in `>= 9.5.0, < 15.5.13` for CVE-2026-29057. Run `npm ls next` in that repo.

Per [[2026-08-09-version-range-lockfile-node-modules-drift]] and lesson `les-00004`: `^15.5.0` is a *range*, not a version. The advisory check has to run against the lockfile, and the lockfile has to be the one that's deployed.

### 6. LeadSignal PostgREST `.or()` — injection that converts into a complexity attack

The 2026-06-30 finding flagged `.or()` filter injection partly as a "50k-table DoS lever." That framing is right and worth generalizing: **an injection into a query-planning surface is a complexity attack even when it leaks nothing.** PostgREST's `or=` accepts a nested boolean filter tree; attacker-controlled disjunctions across columns defeat index selection and force sequential scans, and nested `or`/`and` trees inflate planning time itself. The data-confidentiality impact may be zero and the availability impact still total. Postgres has a native work-budget primitive for exactly this: `statement_timeout`, settable per-role. **Set it on the anon and authenticated roles.** That is the database-layer instance of the same pattern as `MAX_TOTAL_CANDIDATES` — a bound on work, enforced by the thing doing the work, independent of how the request was shaped.

This is the one that most directly reaches [[alt-ego]]. Alt. Ego is Next.js + Supabase, so it inherits the *same* PostgREST filter surface. [[supabase-rls]] bounds **who can read which rows**; it does not bound **how much work proving that costs**. An RLS policy with a subquery per row is itself an amplifier — the policy runs once per candidate row, so a filter that widens the candidate set multiplies policy evaluation. Before Alt. Ego's beta: `statement_timeout` on every client-reachable role, and never interpolate user input into a `.or()` string. Pairs with [[2026-06-09-rate-limiting-per-user-per-ip-ai-cost-abuse]] — a rate limit caps *requests per second*, which is meaningless if one request costs 40 seconds of CPU. **Rate limiting and complexity bounding are orthogonal; you need both, and the second is the one nobody ships.**

### The defense taxonomy — what each actually bounds, and where each fails

| Defense | What it actually bounds | Where it fails | Reach for it when |
|---|---|---|---|
| **Input-size cap** | bytes accepted | **Nothing about work unless `f` is known-linear.** 6,143-byte bomb vs 8 MB cap. Also frequently checked *after* buffering (`icsfeed.mjs:52`). | Always — as hygiene and a memory floor. Never as the complexity bound. |
| **Work budget (counted)** | the operation you meter | Only what you meter — metering output instead of candidates leaves the bomb intact. Needs threading by reference to be global. Must surface overflow loudly. | The primary defense for any generative parser. This is the one that works. |
| **Wall-clock deadline (enforced)** | total elapsed time — the thing you actually care about | Needs a *preemption* mechanism, not a check in a loop the attacker skips. Non-deterministic → flaky tests on loaded boxes. Doesn't prevent the memory blow-up that precedes the timeout. | Outermost layer, always. `worker.terminate()` / `vm timeout` in Node (both verified working), `signal.alarm`/subprocess in Python, `statement_timeout` in Postgres. |
| **Memory cap** | RSS / allocation | Doesn't stop pure-CPU burn (`^(a+)+$` uses ~no memory and 26 s). Post-hoc checks are useless — `text.length > MAX_BYTES` after `await res.text()`. | Alongside a deadline, for decompression/allocation-shaped bombs specifically. |
| **Complexity-safe engine** | worst case, structurally | Feature loss (RE2/Rust: no backreferences, no lookaround). Rust `regex` iterators are still `O(m·n²)`. Not available for every parser class. | Any regex over untrusted input. Prefer the structural fix to the tuned one. |
| **Process/worker isolation** | blast radius + gives you real preemption | Cost per invocation; IPC serialization. `vm` is not a security boundary. | When the parser is on a shared event loop (the calendar MCP is the case). |
| **Network/socket timeout** | one blocking socket op | **Not a total deadline.** Python `urllib`'s `timeout=` is explicitly per-blocking-operation [13]; a slow drip resets it forever. | Never alone. Always pair with a monotonic total deadline. |
| **Rate limit** | requests per unit time | Orthogonal to per-request cost. One 40-second request defeats it. | Alongside, never instead of. See [[2026-08-31-layered-limits-against-a-hard-external-quota]]. |
| **Derived-quantity cap** | a known-superlinear intermediate | Only works because someone already characterized the complexity. Python's `int_max_str_digits = 4300` (CVE-2020-10735): `str(10**100000)` **REFUSED in 0.07 ms**; with the cap disabled, **322.5 ms**. | When you've actually done the complexity analysis. That's the precondition, and it's why "just cap the input" usually isn't this. |

**The composition rule:** cap the input for sanity → meter the work for correctness → enforce a deadline for survival → **assert the deadline in a regression test** so the bound can fail. The calendar MCP now does all four. Nothing else in the stack does more than the first.

## How this connects to the wiki

- **Strengthens:** [[2026-07-30-shape-validation-at-trust-boundaries]] — shape validation answers "is this the right structure"; complexity bounding answers "what does answering that cost." Same boundary, second question, and the second one is almost always skipped. The `recurrence_truncated` flag is a shape-validation output, not just a security guard.
- **Strengthens:** [[2026-08-25-regression-tests-that-can-fail]] — the four P2-1 tests are an unusually good instance: a `ms < 2000` assertion genuinely can go red, and the fourth test ("an ordinary feed is NOT flagged") guards the false-positive direction, which is what separates a test from a ratchet.
- **Strengthens:** [[2026-08-31-layered-limits-against-a-hard-external-quota]] and [[2026-06-09-rate-limiting-per-user-per-ip-ai-cost-abuse]] — both are *request-count* limits. This brief supplies the missing axis: per-request cost. A quota and a complexity bound are independent controls; neither substitutes.
- **Strengthens:** [[2026-06-22-ssrf-confused-deputy-llm-browser-agents]] — same ICS feed surface, and `redirect: "follow"` at `icsfeed.mjs:50` means the URL that gets fetched is not necessarily the URL that got validated. Worth fixing in the same pass as the streaming size check.
- **Strengthens:** [[2026-08-07-atomic-writes-lost-update-toctou-file-state]] — shared thesis: file/parse-layer failures inside scheduled tasks are silent, and silence reads as success. Both argue for durable failure artifacts over exception handling.
- **Adjacent:** [[2026-08-04-unicode-security-human-review-controls]] — same file, same day, same feed. `selftest.mjs` already tests that zero-width and bidi characters are stripped from rendered titles. One untrusted document, two independent attack classes, one parser. That's the argument for treating "the ICS feed" as a named trust boundary rather than a config value.
- **New page worth writing:** [[algorithmic-complexity-dos]] — the concept page. Should carry the taxonomy table, the "input-size cap bounds input not work" thesis, the RRULE proof from RFC 5545, and the measured numbers. This is a foundational brick with no wiki page yet.
- **New page worth writing:** [[work-budget-pattern]] — the implementation pattern, narrower and more actionable: mutable counter threaded by reference, metered at the unit of CPU cost not the unit of output, overflow flagged loudly, regression-tested with a wall-clock assertion. Cite `ics.mjs` and expat's amplification-factor limit as the two reference implementations.
- **New page worth writing:** [[untrusted-document-parsing-surfaces]] — the inventory: ICS feeds, job-board JSON, scraped text → LLM extraction, PDF/xlsx, loop state files. One row per surface with size cap / work budget / deadline / test columns. Most rows currently read "no / no / no / no."

## Where we're uncertain

- **The security ledger's ICS entry says OPEN; the code and tests say FIXED as of `3208da5d` (2026-08-04 21:01:50 -0400).** I verified by reading the source, re-running the suite (102/0), and re-measuring the bomb (71.5 ms). I did not find the ledger file itself to check whether it was updated elsewhere — the discrepancy may be a ledger-update miss rather than an open vulnerability. **The remediation is verified; the ledger's status field is what's wrong.**
- **PropSignal's actual `next` version is unverified.** Not reachable from this tree. The 14.2.35 claim is inherited from a 2026-06-29 brief and is 2.5 months old. Per `les-00004`, re-derive it with `npm ls next` before acting on it either way.
- **Node's `undici` default body-size behavior on `res.text()`** — I read the code path in `icsfeed.mjs` and confirmed the check runs after the await. I did **not** independently verify that undici imposes no default response-size ceiling. *(inference)* — if one exists it would cap the exposure, but relying on an undocumented library default is not a control.
- **Measurements are single-run, on one loaded Windows box, Node v24.13.1 / Python 3.11.15.** The absolute milliseconds will vary; the *scaling exponents* (~n² for the PDF regex, ~2^n for the regex) are the durable part.
- **The PostgREST `.or()` → seq-scan mechanism** is reasoned from how PostgREST composes filters into SQL and how the Postgres planner handles cross-column disjunctions. I did not find a PostgREST advisory naming this as a DoS class, and I did not reproduce it. The `statement_timeout` recommendation stands regardless of whether that specific mechanism is the sharpest one. `(needs primary source)` for the mechanism; the mitigation is unconditional.
- **The expat mitigation is version-pinned and portable-fragile.** `expat_2.7.4` is what's on this box today. A different Python install, a wheel bundling its own expat, or a CI image on an older base flips `prior_merge.py` back into the billion-laughs class with no code change. Worth a startup assertion — see [[2026-08-27-schema-code-drift-startup-assertions]] for the pattern.
- **Timing-based regression assertions are inherently flaky.** `ms < 2000` against a 71.5 ms actual has ~28× headroom, which is the right amount. An assertion with 2× headroom would be a CI nuisance that gets deleted, which is worse than no assertion.

## If Kenneth wants to push further

1. **Write the inventory, then close the three worst rows.** Build [[untrusted-document-parsing-surfaces]] as a table — surface / parser / size cap / work budget / deadline / bomb test — then fix in this order: (a) `boards.py` byte cap + monotonic total deadline, because it's in a scheduled task whose failure mode is a *wrong number*, not an error; (b) `pdf_extract.py` anchored terminator + `decompressobj(max_length)`, because it's measured at 3.9 minutes; (c) `statement_timeout` on Supabase anon/authenticated roles, because it's a one-line config change that covers Alt. Ego's entire PostgREST surface before beta. Then close the `icsfeed.mjs` streaming size check and the redirect re-validation in one pass, since they're four lines apart.

2. **Turn the four P2-1 tests into a reusable harness.** The pattern — a hostile fixture, a wall-clock assertion, an explicit comment recording the pre-fix number, and a negative test proving ordinary input isn't flagged — generalizes to every parser in the inventory. A `bombtest(name, fixture, parser, maxMs)` helper plus a fixtures directory would make "add the bomb to selftest" a five-minute job instead of a project, which is the difference between it happening and not. The comment recording `39,900ms before de-duplication + caps` is the highest-value line in that file: it's the only thing that stops a future refactor from quietly removing the guard.

## Sources

Accessed 2026-09-15. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **RFC 5545, "Internet Calendaring and Scheduling Core Object Specification (iCalendar)", §3.3.10 (RECUR) and §7 (Security Considerations).** https://www.rfc-editor.org/rfc/rfc5545.txt — the ABNF (`bywdaylist = ( weekdaynum *("," weekdaynum) )`, unbounded), the expand/limit table (BYDAY × WEEKLY = Expand), "the 'RRULE' is considered to repeat forever," and a Security Considerations section that covers only confidentiality/integrity and defers to iTIP/iMIP/CalDAV. The proof that size ≠ work. Tier: **primary**.
2. **CWE-1333: Inefficient Regular Expression Complexity.** https://cwe.mitre.org/data/definitions/1333.html — definition, Likelihood of Exploit **High**, mitigations ranked (removing nested quantifiers = High effectiveness; restricting input length = **Moderate**). ChildOf CWE-407. Tier: **primary**.
3. **CWE-407: Inefficient Algorithmic Complexity.** https://cwe.mitre.org/data/definitions/407.html — the parent class; ChildOf CWE-405 Asymmetric Resource Consumption; cites hash-collision (CVE-2003-0244, CVE-2003-0364) and quadratic parsing (CVE-2020-10735) as instances. Tier: **primary**.
4. **OWASP, "Regular expression Denial of Service — ReDoS".** https://community.owasp.org/attacks/Regular_expression_Denial_of_Service_-_ReDoS — evil-regex shapes, the 16→65,536 path-count example, canonical patterns. Tier: **primary**.
5. **Python 3.11 "What's New" — `re` module.** https://docs.python.org/3/whatsnew/3.11.html — atomic grouping `(?>...)` and possessive quantifiers `*+ ++ ?+ {m,n}+` added (bpo-433030); engine refactor via computed gotos. Tier: **primary**.
6. **RE2 README (google/re2, `main`).** https://raw.githubusercontent.com/google/re2/main/README.md — "Safety is RE2's primary goal"; linear match-time guarantee; configurable memory budget failing gracefully; no recursion; principled refusal of backreferences and lookaround. Tier: **primary**.
7. **Rust `regex` crate documentation.** https://docs.rs/regex/latest/regex/ — `O(m*n)` worst case; "doesn't use unbounded backtracking"; `RegexBuilder::size_limit` for untrusted patterns; **`O(m*n²)` for iterators**. Tier: **primary**.
8. **Python docs, "XML vulnerabilities" (`xml` package).** https://docs.python.org/3/library/xml.html#xml-vulnerabilities — the four classes (billion laughs, quadratic blowup, decompression bomb, large tokens / CVE-2023-52425); expat below **2.7.2** vulnerable; check `pyexpat.EXPAT_VERSION`. Tier: **primary**.
9. **CVE-2023-52425 (OSV).** https://api.osv.dev/v1/vulns/CVE-2023-52425 — libexpat ≤ 2.5.0, CVSS 7.5, "many full reparsings are required in the case of a large token for which multiple buffer fills are needed." Quadratic path in the reference C parser. Tier: **primary**.
10. **PEP 456 — Secure and Interchangeable Hash Algorithm.** https://peps.python.org/pep-0456/ — FNV→SipHash24; "the randomization secrets can be calculated by a remote attacker" under a non-cryptographic hash; why randomization alone was insufficient. Tier: **primary**.
11. **GHSA-h25m-26qc-wcjf — Next.js RSC deserialization DoS.** https://github.com/advisories/GHSA-h25m-26qc-wcjf — CVSS 7.5 `AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H`; affected `>= 13.0.0, < 15.0.8` (+ canary/16.x ranges); patched 15.0.8 / 15.1.12 / 15.2.9 / 15.3.9 / 15.4.11 / 15.5.10 / 16.0.11 / 16.1.5; no CVE assigned. Tier: **primary**.
12. **GHSA-ggv3-7p47-pfv8 / CVE-2026-29057 — Next.js request smuggling in rewrites.** https://github.com/advisories/GHSA-ggv3-7p47-pfv8 — CWE-444, CVSS v4 6.3; `DELETE`/`OPTIONS` + `Transfer-Encoding: chunked` framing mismatch; affected `>= 9.5.0, < 15.5.13` and `>= 16.0.0-beta.0, < 16.1.7`; patched 15.5.13 / 16.1.7. Tier: **primary**.
13. **Python docs, `urllib.request.urlopen`.** https://docs.python.org/3/library/urllib.request.html — "specifies a timeout in seconds for **blocking operations** like the connection attempt"; per-operation socket timeout, not a total deadline. Tier: **primary**.
14. **`jarvis-mcp-calendar/lib/ics.mjs`, `lib/icsfeed.mjs`, `selftest.mjs`, `install-watch-cron.ps1`** (local source, commit `3208da5d`, 2026-08-04 21:01:50 -0400). `MAX_TOTAL_CANDIDATES = 5000`, `boundedList()`, `spend()`, the four P2-1 regression tests, the post-buffering `MAX_BYTES` check at `icsfeed.mjs:52`, and `-ExecutionTimeLimit (New-TimeSpan -Minutes 10)` at `install-watch-cron.ps1:53`. Tier: **primary**.
15. **`bin/lib/pdf_extract.py`, `bin/loops/adv-extract.py`, `bin/career/boards.py`, `bin/sop/prior_merge.py`, `bin/modellab/probe.mjs`** (local source). The quadratic regex, the uncapped `zlib.decompress`, the uncapped `r.read()`, the `zipfile`/`ET.fromstring` chain, the `Array.includes` dedupe. Tier: **primary**.
16. **Direct measurements, this box, 2026-09-15.** Node v24.13.1, Python 3.11.15, `pyexpat.EXPAT_VERSION = expat_2.7.4`, `sys.flags.hash_randomization = 1`, `sys.get_int_max_str_digits() = 4300`. All timing tables above; `worker.terminate()` → 1,017 ms, `vm` timeout → threw at 1,034 ms; ElementTree billion-laughs → `ParseError: limit on input amplification factor (from DTD and entities) breached` in 324.2 ms; calendar selftest 102 passed / 0 failed. Tier: **primary**.

Save to: JARVIS/wiki/raw/agents/vision/2026-09-15-algorithmic-complexity-dos-parsers-work-budgets.md — ready to /ingest after save.
