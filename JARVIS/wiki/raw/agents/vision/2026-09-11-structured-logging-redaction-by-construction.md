---
agent: vision
query: Structured logging with PII and secret redaction by construction — field allowlists vs regex scrubbing, error-response hygiene, and keeping credentials out of disk logs and stack traces
date: 2026-09-11
mode: concept
domain: secure-coding
top_finding: Every redaction surface in Kenneth's stack is a filter over output (denylist, fails open on an unanticipated field) and not one is a constructor of output (allowlist, absent by default) — and the measured consequences are already in the ledger. Newly measured this pass - (1) the revolver egress guard lets "Draft a follow-up for Maria Santos about the front-desk backlog" through with ZERO findings and ZERO warnings, and lets the ledger's own Bergen Dental Group payload through as two `warn`s, i.e. it still egresses; (2) `JSON.stringify(err)` emits an attached credential and drops `message`/`stack` — exactly the inverse of what you wanted; (3) a Python `logging.Filter` attached to a LOGGER does not see records from descendant loggers, so the reflexive "add a redaction filter to the root logger" fix redacts nothing your app actually logs. The ledger's `--allow identity.term` one-flag defeat is FIXED in the working tree; the underlying identity blindness is not.
applies_to: [jarvis, auctus, alt-ego, general]
connects_to: [2026-09-08-fail-closed-configuration-design, 2026-07-30-shape-validation-at-trust-boundaries, 2026-07-06-code-tool-data-egress-boundaries, 2026-08-04-unicode-security-human-review-controls, 2026-07-10-supabase-authorization-layering-grant-rls-composition, jarvis, auctus-systems-and-ops, alt-ego, propsignal-ai, supabase, supabase-rls, spec-code-drift, multi-agent-llm-privacy]
---

VERIFY: three load-bearing claims worth an adversarial pass before Kenneth writes code against them. **(1)** `bin/revolver/lib/guard.mjs` is NOT in the state the security ledger's 2026-08-17 P1 describes — `identity.term` is now non-allowlistable (`isAllowlistable()` at the `isAllowlistable(ruleId)` definition returns `false` for it), and `pii.address`, `pii.card`, `secret.bearer`, `secret.entropy` plus NFKC/confusable/base64 view-scanning all now exist. The ledger entry is stale on the mitigation and still correct on the gap. **(2)** The gap is worse than "under-scoped": I ran the guard against `"Draft a follow-up for Maria Santos about the front-desk backlog."` and got `ok: true`, zero findings, **zero warnings** — a named client contact with no role prefix and no org suffix is completely invisible, not merely warned. The ledger's own example payload (`Bergen Dental Group` / `owner Maria Santos`) returns `ok: true` with two `warn` findings, and `warn` means the socket opens. **(3)** `areas/career/profile.yml` is git-**tracked**, contains `phone: "917-703-1115"` and `gpa: "3.9"`, and has 6 commits touching it; `.claude/hooks/auto-commit.ps1` runs `git add -A` on every Stop. That is the write-once mechanism, verified end to end, not inferred.

---

# Structured logging with PII and secret redaction by construction

## Mode

**concept** — this is a technique Kenneth is adopting across four surfaces at once, so the useful output is the mental model plus the per-surface fix, not a survey. Every mechanical claim below was verified against library source, spec text, or a measurement I ran on this box.

## Answer

There are only two ways to build a redactor, and they differ in what they force you to enumerate.

A **filter over output** serializes the whole object and then tries to remove the bad parts. Its correctness requires you to have enumerated everything sensitive — every key name, every value shape, every nesting depth, every encoding. That set is unbounded and grows every time someone adds a column. An unanticipated field is *emitted*. It **fails open**.

A **constructor of output** never serializes the whole object at all. It builds the log line from a fixed list of fields that are permitted to be emitted, and the source object is read from, never spread. Its correctness requires you to enumerate everything the log line actually *needs* — which is small, fixed, and already written down in the code that reads the logs. An unanticipated field is *absent*. It **fails closed**.

The whole argument is that asymmetry. Regex scrubbing, pino's `redact` paths, `sanitize_if_isinstance(v, str)`, and the revolver's rule table are all the first kind. Every single redaction surface in Kenneth's stack today is the first kind. Not one is the second kind. And the ledger already contains the measured consequences of that on four separate surfaces (PropSignal `base.py`, PropSignal `SignalLedger.tsx`, jarvis `guard.mjs`, wow-brand `wow_worklog`), which is the tell that this is a class, not four bugs.

The second half: the fail direction has to be *closed* on egress specifically, because egress reversibility is tiered and the tiers are not comparable. A log line on a disk you own is deletable. A git commit is deletable only by a coordinated history rewrite, and only if nobody cloned. A prompt that entered a vendor's training weights is deletable by no mechanism you control. A credential that reached *any* of those is burned whether or not you deleted the artifact — which is why the GROQ key scrub without a rotation was not a remediation.

## How it works

### The two shapes, concretely

```js
// FILTER over output — the shape everything in Kenneth's stack has today.
log.info({ ...lead, event: "enriched" });          // emit everything
// ... with redact: ['lead.email', 'lead.phone']   // then remove what you thought of
// New column `lead.owner_ssn` lands in the schema on Tuesday. It ships to the log on Tuesday.

// CONSTRUCTOR of output — the shape none of it has.
log.info({
  event: "enriched",
  lead_id: lead.id,                                 // named
  source: lead.source,                              // named
  signal_count: lead.signals.length,                // derived, not copied
});
// New column lands Tuesday. It is absent Tuesday. Nobody had to think about it.
```

The difference is not stylistic. In the first form, the set you must maintain is *the set of things that must not be logged* — which is defined by the data, changes without your involvement, and has no upper bound. In the second, the set you maintain is *the set of things the log line is for* — which is defined by the code that consumes the log, changes only when you change it, and is typically under ten fields.

OWASP ASVS 5.0 encodes exactly this at **16.2.3**: "Verify that the application only stores or broadcasts logs to the files and services that are documented in the log inventory" [1]. That is an allowlist over *destinations*. **16.2.5** applies the same logic to content: "Verify that when logging sensitive data, the application enforces logging based on the data's protection level" — enforce, from the classification, not scrub after the fact [1]. Note the version: logging is **V16** in ASVS 5.0, not V7 — V7 is Session Management now. Any checklist citing "ASVS V7 logging" is on 4.0 numbering and is two years stale.

### Why the filter form keeps failing in the same four ways

**1. It is shape-blind.** A predicate on the value's *type* is not a predicate on the value's *content*, and it does not recurse. PropSignal's `connectors/base.py` is the clean specimen (verified in source, current working tree):

```python
cleaned[key] = {
    k: (_sanitize_text(v, max_len=300) if isinstance(v, str) else v)
    for k, v in prov.items()
}
```

A top-level string is sanitized. A `dict`, a `list`, or a string nested one level inside either passes through byte-for-byte. The comment above it says "Every STRING value is sanitized" — true, and the gap is that "every value" is a larger set than "every string value." No connector produces a nested value today, but `web/lib/types.ts` types the object `[key: string]: unknown`, so the *contract* permits what the sanitizer does not handle. That is the definition of a redactor that is correct by coincidence. Same class as [[spec-code-drift]]: the type says one thing, the guard assumes another, and the guard is the one that's load-bearing.

The identical hazard exists in the Node ecosystem's most-recommended redactor. pino's `redact` delegates to `fast-redact`, whose own README says: *"It's strongly recommended against allowing user input to directly supply any paths to redact. It can't be guaranteed that allowing user input for `paths` couldn't feasibly expose an attack vector"* [2]. And pino's redaction doc warns that *"wildcard redaction does carry a non-trivial cost relative to explicitly declaring the keys (50% in a case where four keys are redacted across two objects)"* [3] — so the performance incentive points you toward *narrower* paths, which is also the direction of more misses. A path list is a denylist of field addresses. It cannot cover an address nobody wrote down.

pino does have the constructor hook, and almost nobody uses it: `formatters.log(object)` — *"Changes the shape of the log object. This function will be called every time one of the log methods (such as `.info`) is called. All arguments passed to the log method, except the message, will be passed to this function"* [4]. The returned object replaces the default log shape. That is the seam where you build an allowlist. `serializers` is the same idea scoped to one key. `redact` is the denylist. Most teams configure `redact`, feel done, and ship the denylist.

**2. It scans the wrong string.** A guard is a pure function of the bytes it is handed. If the sensitive content is reachable but not *in those bytes*, no rule fires. `bin/revolver/lib/guard.mjs` has an unusually good version of this form — 26 rules, fail-closed on internal error, unskippable, `secret.*` and `identity.term` non-allowlistable, and it scans four decoded *views* (literal, deconfused, URL-decoded, base64) after NFKC + zero-width stripping + dash folding, which closes the Unicode class from the 2026-08-02 finding. I ran it:

```
"Summarize the ops gaps at Bergen Dental Group for owner Maria Santos"
  -> ok: true    warn identity.role, warn identity.orgshape     [EGRESSES]

"Draft a follow-up for Maria Santos about the front-desk backlog."
  -> ok: true    (no findings, no warnings)                     [EGRESSES SILENTLY]
```

Two things follow. First, the ledger's compounding factor is **fixed** — `--allow identity.term` is now refused (`refusedAllows: ['identity.term']`, measured). Second, the fix did not change the outcome for the payload that mattered, because `identity.role` and `identity.orgshape` are `severity: 'warn'`, and `warn` is by design a pass. The guard's own header explains why — *"Blocking every `<Title Case> Group` would stop legitimate Class B market commentary, and a guard that blocks honest work gets switched off"* — which is a correct judgement about denylists and simultaneously the proof that a denylist cannot do this job. You cannot regex the difference between "Bergen Dental Group" and "Berkshire Hathaway Group". A denylist tuned tight enough to catch client identity blocks market commentary; tuned loose enough to permit market commentary, it passes client identity. There is no setting that does both, because the distinguishing information is *provenance*, and provenance is not in the string.

The constructor answer for an LLM lane is not a better regex. It is: the payload is not assembled from free text. A Class B call is built from a template with named slots, the slots are filled only from values tagged non-sensitive at their source, and the guard's job demotes to a backstop that asserts the constructed string contains nothing outside the template. That is the same move as parameterized queries versus escaping — and it is the only version that has ever worked for injection.

**3. It redacts the message and forgets the envelope.** Kenneth's Node surfaces log `(err as Error).message` — disciplined, and one careless refactor from catastrophe. Measured on this box, Node v24.13.1:

```js
const e = new Error('db failed');
e.config = { headers: { authorization: 'Bearer sk-live-ABCDEFG' } };

console.error(e);
// Error: db failed
//     at ... (9 stack frames) ... {
//   config: { headers: { authorization: 'Bearer sk-live-ABCDEFG' } }   <-- printed
// }

JSON.stringify(e);
// {"config":{"headers":{"authorization":"Bearer sk-live-ABCDEFG"}}}
```

`JSON.stringify` on an `Error` emits **exactly the inverse of what you want**: `message` and `stack` are non-enumerable own properties so they vanish, and every attached own property — the axios/fetch-wrapper `config`, the PG driver's `query`, the Stripe SDK's `raw` — survives. A "log the error as JSON" reflex produces a line containing none of the diagnostic value and all of the credential. And `new Error('outer', { cause })` chains print the cause at **full depth** inside the stack-trace block; my test printed `postgres://u:p@h/db` from a nested cause.

`util.inspect` defaults to `depth: 2` (confirmed: `util.inspect.defaultOptions.depth === 2`), so a deeply-buried secret sometimes renders as `[Object]`. That is not a control. It is a formatting default that can be raised by any library, by `NODE_OPTIONS`, or by a log shipper that calls `JSON.stringify` instead. Sentry has the same property: `normalizeDepth` defaults to `3` [5] — depth-limiting is a coincidence of presentation, never a redaction boundary.

**4. It is attached to the wrong object.** The Python case is the sharpest, and it is documented but almost universally missed. CPython's logging docs: *"events which have been generated by descendant loggers will not be filtered by a logger's filter setting, unless the filter has also been applied to those descendant loggers"* [6]. Measured:

```
root | root direct: pw=[REDACTED]              # filter on the LOGGER — works
app.db | child: pw=hunter2                     # filter on the LOGGER — MISSES
app.db | child w/ handler filter: pw=[REDACTED]  # filter on the HANDLER — works
```

The reflexive fix — `logging.getLogger().addFilter(Redact())` — redacts only records logged directly on root, which in a real application is approximately none of them. Records from `logging.getLogger(__name__)` propagate to root's **handlers**, bypassing root's **filters** entirely. Redaction filters belong on handlers, always. Since 3.12 a handler-attached filter may also *return a new `LogRecord`* rather than mutating in place, "without having side effects on other handlers" [6] — which is the hook for building a handler that constructs its output instead of editing it.

The matching Python footgun on the constructor side: `extra=` merges its keys straight into `LogRecord.__dict__` [6], so an `extra={"lead": lead_dict}` puts an entire ORM row one `%(lead)s` away from the formatter. `extra` is a spread. Treat it as one.

### Error responses are the same problem pointed at the browser

CWE-209 (Generation of Error Message Containing Sensitive Information): *"Ensure that error messages only contain minimal details that are useful to the intended audience and no one else"* and *"Record detailed errors in logs with restricted access"* [7]. ASVS 16.5.1: *"Verify that a generic message is returned to the consumer when an unexpected or security-sensitive error occurs, ensuring no exposure of sensitive internal system data such as stack traces, queries, secret keys, and tokens"* [1]. The split is: detail to the log, digest to the client.

Next.js implements exactly that split for you — for *thrown* errors. From the `error.js` reference (v16.3.5, doc last updated 2026-07-10):

> "During development, the `Error` object forwarded to the client will be serialized and include the `message` of the original error for easier debugging. However, **this behavior is different in production** to avoid leaking potentially sensitive details included in the error to the client."
> "Errors forwarded from Server Components show a generic message with an identifier. This is to prevent leaking sensitive details. You can use the identifier, under `errors.digest`, to match the corresponding server-side logs." [8]

`error.digest` is "an automatically generated hash of the error thrown" [8]. That is the correct pattern, free, in the framework.

**And it does not apply to PropSignal's bug.** `SignalLedger.tsx:65` does this:

```tsx
if (error) {
  return (
    ...
    <div className="ledger-empty">
      Ledger unavailable: {error.message}
    </div>
  );
}
```

Nothing throws. The Supabase client **returns** `{ data, error }`, and the Server Component renders `error.message` as ordinary text. Next's production redaction never engages, because Next redacts *thrown errors crossing the RSC boundary*, not strings a Server Component chose to render. The framework protection you are relying on is keyed on a control-flow shape the code does not have. That is the whole finding, and it generalizes: **any `if (error) return <div>{error.message}</div>` in an App Router Server Component is outside every framework redaction Next.js performs.**

What leaks is specific. PostgREST's error object is `{ code, message, details, hint }`, where `code` is a PostgreSQL SQLSTATE or a `PGRST*` code, `message` carries the PostgreSQL error text, and **`details` carries "Failing row contains" data** [9]. So the exposure is not only a schema/policy oracle (table names, column names, constraint names, which RLS policy denied) — on a constraint violation, `details` can echo the offending row's values back to the browser. For PropSignal that row is a named human in active foreclosure. The oracle is the P3; the row echo is the reason it should not stay a P3 once writes are in that path.

### Logs inherit the classification of what they hold

The single most useful line in ASVS 5.0 V16 is in the prose, not a numbered requirement:

> "Naturally, security events often involve sensitive data. If such data is logged without consideration, the logs themselves become classified and therefore subject to encryption requirements, stricter retention policies, and potential disclosure during audits." [1]

The OWASP Logging Cheat Sheet makes the operational version explicit — among data that "should usually not be recorded directly in the logs": *"Sensitive personal data and some forms of personally identifiable information (PII)"*, *"Access tokens"*, *"Database connection strings"*, *"Encryption keys and other primary secrets"*, and the one that names the whole failure mode: *"Data of a higher security classification than the logging system is allowed to store"* [10].

This is the correct frame for the wow-brand finding. `wow_worklog` is an activity log. It held Kenneth's call notes about real prospects. Anon `SELECT` was granted on it because "it's just a worklog." An audit log over PII **is** a PII store, gets the PII store's RLS, and inherits the PII store's classification. The ledger records this as closed by the standalone Next.js rebuild — RLS deny-all on `wow_leads` + `wow_worklog`, all access server-side behind `requireUser()` — but memory also records that prod still serves the old Supabase build on `main`, so the fix exists and its deployment is unconfirmed. Verify before treating it as closed.

Two more legal facts worth holding, because they bound what "redacted" buys you:

- **Hashing PII in a log does not remove the log from scope.** GDPR Recital 26: *"Personal data which have undergone pseudonymisation, which could be attributed to a natural person by the use of additional information should be considered to be information on an identifiable natural person."* Only data "rendered anonymous in such a manner that the data subject is not or no longer identifiable" falls outside the Regulation [11]. A salted hash of an email that you can still join against your users table is pseudonymised, not anonymised. Useful for correlation; not a get-out-of-classification card.
- **Un-collected beats redacted.** NIST SP 800-122 (April 2010, still current, not superseded) [12] is the standing US federal guidance here, and its core move is minimization — the only PII with a zero breach cost is the PII you never put in the record.

### The egress reversibility ladder

The reason "fail open" is tolerable for a formatter and intolerable for an egress guard is that the artifacts are not equally deletable. Four tiers, in descending reversibility:

| Tier | Artifact | Deletable? |
|---|---|---|
| 0 | stdout, not captured | yes, it is already gone |
| 1 | log file on a disk you own | yes, if you know it exists and where |
| 2 | a git commit; a log shipped to a hosted collector | only by coordinated history rewrite / vendor deletion request, and only if nobody cloned or indexed it |
| 3 | a prompt absorbed into a vendor's training weights | **by no mechanism you control** |

Two of Kenneth's mechanisms move data to tier 2 automatically and one points at tier 3.

- `.claude/hooks/auto-commit.ps1` runs `git add -A` on every Stop. Anything written into the tree that is not gitignored becomes a commit, without a decision. I verified `areas/career/profile.yml` is tracked, carries `phone: "917-703-1115"` and `gpa: "3.9"`, and has **6 commits** touching it. `runtime/revolver/usage.jsonl` is also tracked (only `runtime/*.log` and `runtime/**/*.log` are ignored — `.jsonl` is not) with **4 commits**. Neither is a leak today; both are tier 2 the moment their content changes, with no human in the loop. A log file, a dumped config, or a debug artifact in that tree is write-once by construction.
- The revolver ledger notes a hosted lane whose `trains_on_input` is literally "unknown." A guard that fails open on that lane is not deferring a decision; it is making a tier-3 one.

And the credential corollary, which the ledger already paid for: **a secret that reached any tier ≥1 is burned regardless of whether you deleted the artifact.** The GROQ key was scrubbed from git history and not rotated. Scrubbing removes the artifact; it does not un-disclose the value, and it does not tell you whether the pre-scrub history was cloned, mirrored, or crawled. CWE-532's mitigations are about not writing it and protecting the file [13] — none of them are "delete it afterwards," because there is no such mitigation. Rotation is the only thing that changes the attacker's position.

## How this applies to Kenneth's stack

The load-bearing stack fact, and I checked: **there is no structured logger anywhere.** A grep for `pino` / `winston` / `structlog` / `@sentry/*` across JARVIS, Prop-Signal-AI, auctus-portal, and Alt.-Ego- returns zero first-party hits (the single match is `tenacity/_utils.py` inside PropSignal's `.venv`, a transitive dependency's internals, not app code). Every log line in production is `console.*` or a Python `print`/`logging` call. So there is no redaction layer to fix — there is a redaction layer to *introduce*, and the cheapest moment to make it a constructor rather than a filter is before there are 400 call sites.

Which side each surface is on today:

| Surface | Shape | Evidence | Cheapest structural fix |
|---|---|---|---|
| PropSignal `connectors/base.py` provenance | **filter** — type predicate, no recursion | `isinstance(v, str)` else passthrough; TS type is `[key: string]: unknown` | **XS.** Build provenance from a `TypedDict`/Pydantic model with a fixed field set and per-field sanitizers. Reject unknown keys instead of forwarding them. This also kills the `source_url` P1 in the same change, because the model's validator is the only way a URL gets in. |
| PropSignal `SignalLedger.tsx:65` error render | **filter** — none at all; raw `error.message` to the browser | verified in source; Next's production redaction does not engage because nothing throws | **XS.** `console.error('[ledger] query failed', error.code, error.message)` server-side, render a fixed string plus `error.code` at most. Better: `throw` it so `error.tsx` + `digest` do the split for you, which is the framework doing the right thing for free [8]. |
| jarvis `bin/revolver/lib/guard.mjs` | **filter** — 26 rules, best-in-repo, still a denylist | measured: bare client name → `ok: true`, zero findings, zero warnings | **M.** Do not add rule #27. Make Class B payloads *constructed* — template with named slots filled only from non-sensitive-tagged values — and demote the guard to a backstop asserting nothing outside the template appears. Interim **XS**: flip `identity.role`/`identity.orgshape` to `block` for lanes whose chamber has `trains_on_input: unknown`, and accept the false positives on that lane only. |
| jarvis `bin/revolver/lib/ledger.mjs` | **filter** at the sink, constructor at the call sites | `append(row)` does `{ts, ...row}`; every call site in `revolver.mjs` happens to pass named fields | **XS.** Move the allowlist into `append()`: pick the ~12 known keys, drop the rest. Today the safety lives in caller discipline, which is one new call site from gone. Note `error: String(r.error \|\| '').slice(0,200)` writes a **provider response body slice** into a git-tracked `.jsonl` — a length bound is not a content bound. |
| PropSignal `lib/integrations/email/resend.ts:81` | **filter** — a length bound | `detail = (await resp.text()).slice(0, 300)` → `console.error` | **XS.** Log `status` and a parsed error *code*, never the body. The comment above it says "never echo the body ... to the client" — the author reasoned about the client boundary and not the log boundary. That is the class in one comment. |
| jarvis `areas/career/profile.yml` + auto-commit | **tier-2 by default** | tracked, phone + GPA, 6 commits, `git add -A` on every Stop | **S.** Split the file: non-PII fields tracked, a gitignored `profile.secrets.yml` for phone/GPA/address, loader merges. Then add a pre-commit denylist as a backstop — but the *fix* is the split, not the scanner. |
| wow-brand `wow_worklog` / `wow_leads.note` | **classification inheritance miss** | anon SELECT on an activity log over real call notes | **Already fixed in the rebuild — verify deployment.** Prod may still serve the old Supabase build on `main`. Run the check before closing it. |
| Alt. Ego (all of it) | **greenfield** | no logger installed | **This is the one that's free.** Alt. Ego will log identity-intelligence output — Astra assessments, reveal lines, Field Map results. That is the most sensitive data Kenneth will ever hold, and none of it is logged yet. Install pino with `formatters.log` as an allowlist on day one and `redact` as belt-and-braces. Doing this after beta costs 50x. |

The concrete Alt. Ego / Auctus pattern to standardize on:

```ts
// lib/log.ts — one logger, one allowlist, everything imports this.
import pino from 'pino';

const ALLOWED = new Set([
  'event', 'level', 'time', 'req_id', 'user_id', 'org_id',
  'route', 'status', 'ms', 'err_code', 'err_digest', 'count',
]);

export const log = pino({
  formatters: {
    // Returned object REPLACES the default log shape [4].
    log(obj: Record<string, unknown>) {
      const out: Record<string, unknown> = {};
      for (const k of Object.keys(obj)) if (ALLOWED.has(k)) out[k] = obj[k];
      return out;
    },
  },
  serializers: {
    // Never let a raw Error through: attached props are the leak, not the message.
    err: (e: any) => ({ err_code: e?.code ?? 'unknown', err_digest: hash(e?.message ?? '') }),
  },
  redact: { paths: ['password', 'token', 'authorization', '*.password'], censor: '[redacted]' },
});
```

`ALLOWED` is the constructor. `redact` is the backstop. If someone logs `{ ...lead }` tomorrow, the allowlist drops all of it and the log line goes quiet — **which is the correct failure**, because a missing log line is a bug report and a leaked one is an incident. Pair it with a test that asserts a known-sensitive object logs to `{}`; that test is what keeps the allowlist honest through refactors, and per [[2026-08-25-regression-tests-that-can-fail]] it is only worth writing if it can actually fail.

The equivalent on the Python side (PropSignal connectors, Streamlit deliverables, JARVIS `bin/`): attach the redactor to the **handler**, not the logger [6], have it return a rebuilt `LogRecord` rather than mutate (3.12+), and never pass a model/row object through `extra=`.

For JARVIS agent loops specifically: `runtime/` is an auto-committed directory. Anything a loop writes there is tier 2 on the next Stop. Either gitignore the loop artifacts, or treat every line written there as published.

## How this connects to the wiki

- **Strengthens:** [[2026-09-08-fail-closed-configuration-design]] — same inversion, different surface. There it's `NODE_ENV === 'production'` gating a security control; here it's a denylist gating egress. Both fail in the permissive direction when the predicate doesn't fire, and both are fixed by making the safe state the default state rather than the checked state. This is now the fifth recurrence of the class in the ledger.
- **Strengthens:** [[2026-07-30-shape-validation-at-trust-boundaries]] — that brief's finding (`z.object()` silently strips unknown keys, which destroys data on a read→write round trip) is the *same mechanism with the sign flipped*. Stripping unknown keys is a data-loss bug on a round trip and a security **feature** on a log emit. Same primitive, opposite desired default, and the direction is chosen by which boundary you're standing on. Worth holding as a pair.
- **Strengthens:** [[2026-07-06-code-tool-data-egress-boundaries]] — "static analysis is a branding word, not an egress guarantee" is the same shape as "redaction is a branding word, not an absence guarantee." Both are resolved by looking at what the tool *constructs*, not what it *claims to remove*.
- **Strengthens:** [[2026-08-04-unicode-security-human-review-controls]] — the revolver guard's NFKC + confusable-folding + multi-view scanning is the fix from that brief, carried across and now verified live in source. Good news worth recording: that class is closed in `guard.mjs`.
- **Strengthens:** [[supabase-rls]] and [[2026-07-10-supabase-authorization-layering-grant-rls-composition]] — the wow_worklog case adds a rule those pages don't state: an activity/audit table inherits the classification of the rows it describes, so it gets RLS on the same schedule as the primary table, not later.
- **Contradicts:** the security ledger's 2026-08-17 `guard.mjs` P1 entry, on the mitigation only. `--allow identity.term` is refused today (`isAllowlistable()` excludes it explicitly, with a comment citing Ultron). The entry should be amended rather than closed — the gap it describes is real and measurably worse than stated, since a bare client name produces no warning at all.
- **New page worth writing:** `[[redaction-by-construction]]` — the filter-vs-constructor distinction, the egress reversibility ladder, and the classification-inheritance rule. It is a primitive that already has seven instances in Kenneth's ledger and currently lives in none of them.
- **New page worth writing:** `[[error-response-hygiene]]` — the thrown-vs-returned error asymmetry in the Next.js App Router, the PostgREST `{code, message, details, hint}` shape with `details` carrying "Failing row contains", and the digest/log split. This is an Alt. Ego pre-launch item, not a PropSignal backlog item.

## Where we're uncertain

- **`normalizeDepth` and `maxValueLength` in Sentry.** `normalizeDepth` default `3` is documented [5]; `maxValueLength`'s default is not stated on the options page I read. Neither is a redaction boundary either way, so nothing above depends on it. Sentry is not installed in any of Kenneth's repos today — the section is preparatory.
- **pino's internal ordering of `serializers` → `formatters.log` → `redact` is not documented** [4]. The recommended config doesn't depend on the order — if `formatters.log` builds an allowlist, `redact` is redundant belt-and-braces regardless of when it runs — but if Kenneth ever inverts that and relies on `redact` as the primary control, the ordering becomes load-bearing and should be tested, not assumed.
- **NIST SP 800-122 was not read directly.** The PDF downloaded but neither `pdftoppm` nor a Python PDF reader is available on this box, so I have the CSRC landing-page metadata (April 2010, Final, not withdrawn or superseded) [12] and not the section text. Nothing above rests on a verbatim quote from it. It is also 16 years old and predates every modern re-identification result — treat it as the compliance anchor, not the technical state of the art.
- **GDPR Recital 26 was read from `gdpr-info.eu`, not EUR-Lex.** Two EUR-Lex fetches returned the OJ navigation shell rather than CELEX 32016R0679. gdpr-info.eu is a verbatim mirror and the text matches my prior knowledge of the recital, but it is `scraped` tier. If a real compliance decision hangs on it, pull the official EUR-Lex PDF.
- **PostgREST `details` "Failing row contains"** comes from the v13 errors page [9]. I did not verify against PostgREST source which SQLSTATE classes populate `details` with row values versus constraint metadata. The conservative read — assume `details` may contain row data — is the one to build against.
- **Whether the wow-brand RLS fix is deployed** is unverified. The ledger says the rebuild closes it; memory says prod may still serve the old Supabase build on `main`. One live check settles it.
- **The revolver guard measurements are on the working tree as of 2026-09-11** and could change under any edit. They are reproducible: `node -e "import('./bin/revolver/lib/guard.mjs').then(g => console.log(g.scan('<payload>')))"`.

## If Kenneth wants to push further

1. **Write the failing test first, then the logger.** One test per surface that asserts a known-sensitive object produces an empty or field-limited log line. Right now there is no way to know whether a redactor works except by reading it — and as `base.py` shows, reading it is how you convince yourself it works. A test that logs `{email, phone, ssn, note}` and asserts the output contains none of those substrings is 10 lines and is the only artifact that survives a refactor. Per [[2026-08-25-regression-tests-that-can-fail]], confirm it fails when you delete the allowlist before trusting it.
2. **Audit the JARVIS surface for tier-2 drift.** `git add -A` on every Stop plus ~15 loops writing artifacts is a standing mechanism for making things permanent without a decision. Worth one pass: enumerate every path written by a loop or agent, check it against `.gitignore`, and gitignore anything whose content is data rather than code. `runtime/revolver/usage.jsonl` being tracked is the specimen — it is a fine file today and a published one tomorrow. This is a small dossier and a good Ultron gate, not a Vision brief.

## Sources

Accessed 2026-09-11. Tiers: **primary** (spec / RFC / source / official docs / CVE advisory / paper), **trade** (established engineering journalism, conference talks, recognized practitioner writing), **scraped** (Stack Overflow / blog / vendor marketing / Wikipedia).

1. **OWASP ASVS 5.0, V16 Security Logging and Error Handling.** https://raw.githubusercontent.com/OWASP/ASVS/master/5.0/en/0x25-V16-Security-Logging-and-Error-Handling.md — 16.2.3 (destination allowlist), 16.2.5 (enforce by protection level), 16.4.1 (encode to prevent log injection), 16.5.1 (generic message to the consumer); the "logs themselves become classified" prose. Note the 5.0 renumber: logging is V16, data protection is V14 — "ASVS V7 logging" is 4.0 numbering. Tier: **primary**.
2. **fast-redact README (the engine under pino's `redact`).** https://raw.githubusercontent.com/davidmarkclements/fast-redact/master/readme.md — path-expression rules, the "paths must not come from user input" caveat, censor-function and `remove`/serializer constraints. Tier: **primary**.
3. **pino redaction documentation.** https://raw.githubusercontent.com/pinojs/pino/main/docs/redaction.md — path syntax, case sensitivity, the wildcard cost figure that pushes you toward narrower (leakier) paths. Tier: **primary**.
4. **pino API documentation — `formatters.log` and `serializers`.** https://raw.githubusercontent.com/pinojs/pino/main/docs/api.md — "Changes the shape of the log object"; the returned object replaces the default shape. This is the constructor hook the whole recommendation rests on. Tier: **primary**.
5. **Sentry JavaScript SDK configuration options.** https://docs.sentry.io/platforms/javascript/configuration/options/ — `sendDefaultPii` defaults to `false`; `beforeSend` may return a modified event or `null` to drop it; `normalizeDepth` defaults to `3`. Tier: **primary**.
6. **CPython `logging` module reference.** https://docs.python.org/3/library/logging.html — `extra` merges into `LogRecord.__dict__`; filters may modify records in place; "events which have been generated by descendant loggers will not be filtered by a logger's filter setting"; 3.12 filters may return a replacement `LogRecord`. Tier: **primary**.
7. **CWE-209: Generation of Error Message Containing Sensitive Information.** https://cwe.mitre.org/data/definitions/209.html — minimal detail to the intended audience; detailed errors to access-restricted logs. Tier: **primary**.
8. **Next.js `error.js` file-convention reference (v16.3.5, doc updated 2026-07-10).** https://nextjs.org/docs/app/api-reference/file-conventions/error — production behavior differs to "avoid leaking potentially sensitive details"; Server Component errors show a generic message plus `error.digest`, "an automatically generated hash of the error thrown." Tier: **primary**.
9. **PostgREST v13 error reference.** https://docs.postgrest.org/en/v13/references/errors.html — the `{code, message, details, hint}` shape; SQLSTATE vs `PGRST*` codes; `details` carrying "Failing row contains". Tier: **primary**.
10. **OWASP Logging Cheat Sheet.** https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html — the exclusion list (PII, access tokens, connection strings, keys, cardholder data) and "Data of a higher security classification than the logging system is allowed to store"; sanitize CR/LF/delimiters to prevent log injection. Tier: **primary**.
11. **GDPR Recital 26 (Regulation (EU) 2016/679).** https://gdpr-info.eu/recitals/no-26/ — pseudonymised data that can be re-attributed "should be considered to be information on an identifiable natural person." Verbatim mirror; EUR-Lex fetches returned the OJ navigation shell. Tier: **scraped** (mirror of a primary text — pull EUR-Lex if this becomes load-bearing).
12. **NIST SP 800-122, Guide to Protecting the Confidentiality of PII.** https://csrc.nist.gov/pubs/sp/800/122/final — April 2010, Final, not withdrawn or superseded as of this date. Landing-page metadata only; the PDF could not be text-extracted on this box. Tier: **primary** (metadata); section text **unread**.
13. **CWE-532: Insertion of Sensitive Information into Log File.** https://cwe.mitre.org/data/definitions/532.html — "Do not write secrets into the log files"; ChildOf CWE-538 / CWE-200; CVE-2017-9615 (admin credentials in a world-readable log), CVE-2018-1999036 (SSH key password in a build log). Note that no listed mitigation is "delete the log afterwards." Tier: **primary**.
14. **Kenneth's own source, read directly this pass (working trees, 2026-09-11).** `bin/revolver/lib/guard.mjs`, `bin/revolver/lib/ledger.mjs`, `bin/revolver/lib/revolver.mjs`, `.claude/hooks/auto-commit.ps1`, `areas/career/profile.yml`, `.gitignore`, `Prop-Signal-AI/connectors/base.py`, `Prop-Signal-AI/web/app/(app)/feed/SignalLedger.tsx`, `Prop-Signal-AI/web/lib/integrations/email/resend.ts`, `Prop-Signal-AI/web/app/api/stripe/webhook/route.ts`, plus `areas/learning/security-ledger.md`. Tier: **primary**.
15. **Measurements taken on this box, 2026-09-11.** Node v24.13.1 (`util.inspect.defaultOptions.depth === 2`; `console.error(err)` prints attached own-properties and full `[cause]` chains; `JSON.stringify(err)` emits attached properties and drops `message`/`stack`); CPython `logging` (logger-attached filter misses descendant-logger records, handler-attached filter catches them); `guard.scan()` on two client-identity payloads and on `--allow identity.term`. Reproducible; commands in the body. Tier: **primary**.

### Triangulation notes

- **"A generic error to the client, detail to a restricted log" is consensus, not preference**: ASVS 16.5.1 [1], CWE-209 mitigations [7], and Next.js's own shipped default for thrown Server Component errors [8] converge independently — a standards body, a weakness taxonomy, and a framework that implemented it. No disagreement found. The disagreement in practice is only about *what identifier* ties the two halves together; Next.js picks a content hash (`digest`), CWE-209 leaves it open.
- **"A redactor must construct, not filter" is not stated in those words by any source**, and I want to be precise about that. ASVS 16.2.3 and 16.2.5 [1] are allowlist-shaped but are written about destinations and classification, not object construction. pino ships both mechanisms and documents neither as preferred [3][4]. The inference from the four measured failure modes to the general principle is **mine** (inference), and it is falsifiable: if a filter-shaped redactor can be shown to fail closed on an unanticipated field, the argument is wrong. `base.py`'s `isinstance(v, str) else v` and pino's path list both fail open on exactly that test, which is the evidence I'm resting it on.
- **The guard.mjs state**: the security ledger [14] and the working-tree source disagree, and the source wins — `identity.term` is non-allowlistable and four new rules exist. But the ledger's *gap* claim reproduces and is understated: my measurement found a payload producing neither a block nor a warning, where the ledger described the failure as under-scoped blocking. Per lesson les-00004, I re-derived rather than inherited, and the inherited claim was partly wrong in both directions.
- **Log-classification inheritance**: ASVS 5.0 V16 prose ("the logs themselves become classified") [1] and the Logging Cheat Sheet's "data of a higher security classification than the logging system is allowed to store" [10] converge. GDPR Recital 26 [11] supplies the independent legal reason pseudonymisation doesn't exit the classification. Three sources, three different authorities, same conclusion.
