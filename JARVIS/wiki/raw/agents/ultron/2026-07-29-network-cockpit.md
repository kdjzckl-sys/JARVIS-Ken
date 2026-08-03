---
agent: ultron
mode: audit
surface: jarvis
date: 2026-07-29
scope: The /network cockpit in jarvis-ui/apps/web — the decision write path, lib/network.ts, the <slug>:<draft_index> key, the agent-markdown → draft-queue trust boundary, and scripts/dev-guard.mjs
p0_count: 0
p1_count: 2
p2_count: 4
p3_count: 3
vision_topics: 4
top_finding: The hard-block gate fails open on type and ignores the "## HARD RULE" prose it already parses — blocked_by:true, a bare blocked_by:, or a block stated only in prose all yield canApprove=true
---

# /network cockpit: security audit — 2026-07-29

## Scope

**In scope, read line by line:**

- `jarvis-ui/apps/web/app/api/network/decision/route.ts` — the only write path
- `jarvis-ui/apps/web/app/api/network/route.ts` — the read poll
- `jarvis-ui/apps/web/lib/network.ts` — reader/writer, `recordDecision`, `readDecisions`, `writeDecisions`, `appendDraftQueue`
- `jarvis-ui/apps/web/lib/network-parse.mjs` — `parseContact`, `canApprove`, `isSafeSlug`, `parseDecisionKey`, `parseDrafts`
- `jarvis-ui/apps/web/lib/cockpitGuard.ts`, `lib/cockpitFetch.ts`, `lib/vault.ts`
- `jarvis-ui/apps/web/components/network/*.tsx`, `app/network/page.tsx`
- `jarvis-ui/apps/web/scripts/dev-guard.mjs`
- `areas/network/CRM-SPEC.md` and the 10 live `contacts/*.md`

**Access used:** local filesystem; live HTTP against the running cockpit on `127.0.0.1:3001`; `gh` against `kdjzckl-sys/JARVIS-Ken`; `node --test` on the parse suite (29/29 pass).

**Live probes performed.** 14 requests against `/api/network/decision`, all of which return before any write (the guard runs first, then validation, then the `canApprove` refusal — every rejection path short-circuits ahead of `writeDecisions`). One deliberate 200-path probe (`decision:"hold"` with injected `body`/`subject`/`channel` fields) to prove the extra fields are ignored; `hold` queues nothing. I reverted it in-band with `decision:null`. Net state change: `areas/network/decisions.json` did not exist before this audit and now exists as `{"updated":"…","decisions":{}}` — an empty store, no records. `areas/network/draft-queue.jsonl` was never created. **Nothing was queued and nothing was sent.**

**Not in scope:** the rest of the cockpit's ~30 other routes, the extro/pirate agents themselves, the Gmail CDP scripts in `C:\Users\lionelke\browser-use-agent`.

## Threat model

Three adversaries that actually apply to this surface at this stage:

1. **A crafted source page.** extro and pirate build contact files from `WebSearch`/`WebFetch` over target bios, press releases and firm sites. Anything a target (or anyone who can rank in those results) publishes becomes agent-written markdown, becomes a `## Draft` body, becomes a queued outbound message in Kenneth's name. This is the primary adversary and it does not need to know JARVIS exists to poison it — it only needs to control a page extro reads.
2. **A hostile page in Kenneth's own browser.** The cockpit holds ambient authority (loopback daemons, server-held keys, local filesystem writes) with no user credential. Any tab he opens can `fetch()` a same-origin route. This is what `cockpitGuard` exists for.
3. **Anyone who can reach port 3001.** Tailnet peers, LAN. The guard is a CSRF control, not authentication — a direct caller with three headers is indistinguishable from Kenneth. Not APTs; the realistic version is a device on the network or a future second machine on the tailnet.

Not modelled: nation-state, insider (there is no second user), physical.

## Findings

### P0 — fix before next deploy

None. **Constraint 1 holds: nothing on this surface can send.** See "Checked and clean."

### P1 — fix this week

#### [P1-1] The hard-block gate fails open on type, and the `## HARD RULE` prose it already parses is discarded

- **Where:** `jarvis-ui/apps/web/lib/network-parse.mjs:377`, `:410`, `:421`
- **What:** `canApprove` derives its block signal from exactly one loosely-typed frontmatter key:

  ```js
  const blockedBy = typeof data.blocked_by === "string" ? data.blocked_by : "";   // :377
  canApprove: gateMissing.length === 0 && !blockedBy,                             // :410
  hardRule: sectionText(sections, /hard rule/i),                                  // :421 — parsed, then never read
  ```

  Measured against the parser directly:

  | contact file says | `blockedBy` | `canApprove` |
  |---|---|---|
  | `blocked_by: emily-wood.md` (what extro writes today) | `"emily-wood.md"` | **false** — correct |
  | `blocked_by: true` | `""` | **true** — fails open |
  | `blocked_by:` (bare key) | `""` | **true** — fails open |
  | `## HARD RULE — do not contact yet`, no frontmatter key | `""` | **true** — fails open, and `prose.hardRule` is populated |

  `parseFrontmatter` coerces `true`/`false` to booleans (`:186`) and a bare `key:` to `[]` (`:179-181`), so both slip past the `typeof === "string"` test.
- **Why it matters:** this is the control that stops Joseph Brecher's draft from being queued while the Emily Wood thread is open — one door per house, into the same firm. Brecher's file states the rule twice today (`blocked_by: emily-wood.md` **and** a `## ⚠ HARD RULE` section), so the live case is safe. The next contact extro blocks may only get one of the two, and "an LLM writes `blocked_by: true` to mean blocked" is a completely ordinary thing for an LLM to do. The result is a cold message sent to the wrong person at the wrong moment in a live Auctus account — the exact damage the file exists to prevent, with no error anywhere.
- **Fix** (`lib/network-parse.mjs`, replace :377 and :410):

  ```js
  // Any truthy blocked_by blocks, whatever type the writer used. And an explicit
  // "do not contact" section blocks on its own — the file states the rule in
  // prose at least as often as in frontmatter, and one control that depends on a
  // single optional key an LLM has to remember is not a control.
  const rawBlocked = data.blocked_by;
  const fmBlocked =
    typeof rawBlocked === "string" ? rawBlocked
    : rawBlocked === true ? "blocked_by: true"
    : Array.isArray(rawBlocked) && rawBlocked.length === 0 && "blocked_by" in data ? "blocked_by: (empty)"
    : "";
  const proseRule = sections.find((s) => /hard rule|do not (contact|send|touch)/i.test(s.title));
  const blockedBy = fmBlocked || (proseRule ? `hard rule: ${proseRule.title}` : "");
  ```

  `canApprove` then needs no change — it already reads `!blockedBy`. Add a unit case per row of the table above to `lib/network-parse.test.mjs`.
- **Effort:** XS

#### [P1-2] "Never a silent reset to `{}`" only catches JSON *syntax* errors — a valid-JSON file of the wrong shape reads as empty with zero errors, and the next click persists the erasure

- **Where:** `jarvis-ui/apps/web/lib/network.ts:161-176` (read), `:505` + `:520` (the read→write round trip)
- **What:** `readDecisions` throws only when `JSON.parse` throws. Everything downstream degrades silently:

  ```ts
  const parsed = JSON.parse(cleanText) as Partial<DecisionsFile>;   // :161
  const out = emptyDecisions();
  for (const [key, rec] of Object.entries(parsed.decisions || {})) {  // :164 ← `|| {}` swallows the wrong shape
    const parsedKey = parseDecisionKey(key);
    const norm = normalizeDecision(rec);
    if (norm && parsedKey) out.decisions[key] = norm;                // :170 ← anything unrecognised is dropped, silently
  }
  ```

  and `recordDecision` writes that *filtered* object straight back:

  ```ts
  const file = await readDecisions();   // :505 — already stripped
  …
  await writeDecisions(file);           // :520 — the strip becomes permanent
  ```

  **Reproduced live** against the running cockpit, checking `snapshot.errors` on `/api/network`:

  | `decisions.json` content | `errors` | outcome |
  |---|---|---|
  | `{"updated":"…","decisions":{`  (truncated) | populated | correct — 409, refuses to write |
  | `{"michael-gormally:0":{…}}` (no `decisions` wrapper) | `[]` | **read as empty** |
  | `{"updated":"…","decisions":[{…}]}` (array) | `[]` | **read as empty** |
  | `{"updated":"…","decisions":"…"}` (string) | `[]` | **read as empty** |

  Then, with the wrapper-less file on disk holding a real verdict, **one legitimate click**:

  ```
  before: {"michael-gormally:0":{"decision":"yes","decided_at":"2026-07-20","note":"KENNETH REAL VERDICT",…}}
  POST /api/network/decision {"slug":"emily-wood","draftIndex":0,"decision":"hold"} -> 200
  after : {"updated":"2026-07-29T13:34:06-04:00","decisions":{"emily-wood:0":{…}}}
  ```

  The verdict is gone. Same for the legacy contact-keyed shape the spec explicitly anticipates (`CRM-SPEC.md:136`): keys `["michael-gormally", "emily-wood:1"]` → one click → `["emily-wood:1", "emily-wood:0"]`. The legacy record is not "dropped on read," it is deleted from disk.
- **Why it matters:** `lib/network.ts:33-37` and `CRM-SPEC.md:146-147` both name this exact failure — "*never a silent reset to `{}` — that is how `deals.json` lost its verified phone numbers*." The implemented guard is narrower than the constraint it claims to enforce, and the round-trip converts a recoverable bad read into an irreversible write. It is the third instance of this class in this repo (deals.json BOM wipe, writeDeals rename drop, this).
- **Fix** (`lib/network.ts`, inside the `try` at :161):

  ```ts
  const parsed = JSON.parse(cleanText) as unknown;
  const isPlain = (v: unknown) => !!v && typeof v === "object" && !Array.isArray(v);
  if (!isPlain(parsed)) throw new Error("decisions.json root is not an object");
  const rawDecisions = (parsed as Record<string, unknown>).decisions;
  if (rawDecisions !== undefined && !isPlain(rawDecisions)) {
    throw new Error("decisions.json .decisions is present but is not an object");
  }
  if (rawDecisions === undefined && Object.keys(parsed as object).length > 0) {
    throw new Error("decisions.json has no .decisions key — wrong shape, refusing to treat as empty");
  }
  const out = emptyDecisions();
  let dropped = 0;
  for (const [key, rec] of Object.entries((rawDecisions ?? {}) as Record<string, unknown>)) {
    const parsedKey = parseDecisionKey(key);
    const norm = normalizeDecision(rec);
    if (norm && parsedKey) out.decisions[key] = norm;
    else dropped++;
  }
  // Dropping on READ is fine. Silently persisting the drop is not — that is the
  // deals.json failure. Surface it and let the write path refuse (it already
  // refuses on snapshot.errors.length).
  if (dropped > 0) {
    throw new Error(
      `decisions.json: ${dropped} record(s) did not parse as "<safe-slug>:<0-99>" — refusing to write over them. Fix or archive the file by hand.`,
    );
  }
  return out;
  ```

  `readNetwork` already routes the throw into `snapshot.errors` (`:356-362`) and `recordDecision` already refuses to write when that array is non-empty (`:484-486`), so the whole fix is upstream of both.
- **Effort:** S

### P2 — fix this month

#### [P2-1] `draft-queue.jsonl` has no consumer, and the queue line carries no recipient and no provenance — the trust contract is undefined at exactly the point it matters

- **Where:** `jarvis-ui/apps/web/lib/network.ts:226-233`; consumer grep across the repo and `C:\Users\lionelke\browser-use-agent` returns **zero** hits for `draft-queue` / `draft_queue`
- **What:** the queued line is

  ```ts
  export interface QueueEntry { ts; slug; channel; subject; body; source: "ui" }
  ```

  There is no `to`. So the CDP Gmail flow, when it is written, must resolve the recipient itself — and the only place a recipient exists is the same agent-written markdown, whose `channelNote` literally carries free-text instructions ("the address must come from the campus directory rather than be guessed", from the Droussiotis file). `channel` is likewise markdown-derived (`network-parse.mjs:254-261` classifies from the `**Channel:**` line), so a poisoned contact file chooses the lane.
- **Why it matters:** every byte in that queue line originates in a web page a third party controls. The consumer will run inside Kenneth's **logged-in** Chrome over raw CDP. Untrusted content + live credentials + a browser with network access, in one process — the lethal trifecta, same shape as the reel-factory P0 already on the ledger (2026-06-27). A crafted bio that steers extro into writing a draft addressed elsewhere becomes a message from Kenneth's real Gmail to an address he never chose.
- **Fix — write the contract now, before the consumer:**
  1. Add `to: null` to `QueueEntry` and have the consumer **refuse to resolve a recipient from any agent text**. Either Kenneth types the address in Gmail, or a recipient comes from a separate human-maintained file the agents cannot write.
  2. Consumer re-validates `channel` against the literal allowlist `["email","linkedin","x","dm","unspecified"]` and hard-refuses anything but `email` (LinkedIn is manual-only, always).
  3. Consumer treats `subject`/`body` as opaque bytes to paste — never as instructions, never through an LLM.
  4. Add `source_url` and `parsed_from` to the entry so a queued line is auditable back to the page it came from.
- **Effort:** S now, L if it is retrofitted after the consumer ships. **Treat this as the gate on writing the consumer, not as a backlog item.**

#### [P2-2] No authentication on any /network route — `cockpitGuard` is CSRF-only, and the dev bind is not pinned to loopback

- **Where:** `app/api/network/route.ts:13` (GET, deliberately unguarded), `lib/cockpitGuard.ts:46-71`, no `middleware.ts`, zero session/auth references anywhere in `app/` or `lib/`; `package.json` → `"dev": "next dev -p 3001"`, `"start": "next start -p 3001"` — no `-H`
- **What:** I drove the entire write path from `curl` with three headers and no credential of any kind:

  ```
  -H content-type:application/json -H x-jarvis-cockpit:1 -H Origin:http://127.0.0.1:3001
  ```

  `requireCockpitRequest` is correct at what it does — it forces a CORS preflight that a hostile *page* cannot get past, and it fails closed on absent Origin (verified: 403). But a *direct* caller simply sets both headers. The GET is unguarded by design and returns the whole CRM: every contact, role, firm, why-them, source URL, every draft body verbatim.
- **Why it matters:** anyone who can reach the port can read the entire relationship graph and queue outbound drafts in Kenneth's name. `next dev` with no `-H` takes Next's default all-interfaces bind; the sibling WOW cockpit correctly pins `127.0.0.1:3037` (confirmed via netstat) and is the in-repo precedent.
- **Live exposure unresolved.** Probes to `10.0.2.215:3001` (LAN) and `100.74.164.111:3001` (Tailscale) both timed out — most plausibly Windows Firewall inbound blocking, which is a control that lives in a firewall prompt, not in the code. The dev server went down before I could re-verify (see "Could not check").
- **Fix XS** (`package.json`):

  ```json
  "dev":   "next dev -p 3001 -H 127.0.0.1",
  "start": "next start -p 3001 -H 127.0.0.1",
  ```

  If it ever needs to be reachable from the tailnet, that is a passphrase gate on the POST path, not a firewall rule.
- **Effort:** XS. P2 while loopback-only; **P1 the moment the port answers from the tailnet.**

#### [P2-3] Bidi and zero-width control characters pass the parser into the queued body — and Kenneth's eyes are the only approval control

- **Where:** `lib/network-parse.mjs:82-92` (`stripInlineMd` collapses whitespace, strips no Unicode controls), `:230-251` (`unwrapQuote`); rendered verbatim at `components/network/AwaitingPanel.tsx:92-97`
- **What:** feeding a draft body containing `U+202E` (RIGHT-TO-LEFT OVERRIDE), `U+202C` and `U+200B` through `parseContact`, all three survive intact into `draft.body` — the exact string that gets written to the queue.
- **Why it matters:** the entire security model of this panel is stated in its own comment — "*the card shows the draft VERBATIM, because Kenneth is approving the exact text that gets queued*." A bidi override breaks that equivalence: the card can render `linkedin.com/in/target` while the queued bytes say something else. The text comes from pages the target controls. Likelihood is genuinely low — this needs an attacker who knows the pipeline exists — but a review control that the untrusted input under review can silently defeat is not a review control, and the fix is one line.
- **Fix** (`lib/network-parse.mjs`, new helper applied in `unwrapQuote` and `stripInlineMd`):

  ```js
  /** Strip Unicode direction overrides and zero-width chars. The card is the only
   *  approval control on this surface, so what it renders must equal what is
   *  queued. Trojan-Source class (CVE-2021-42574). */
  const stripUnicodeControls = (s) =>
    String(s).replace(/[\u200B-\u200F\u202A-\u202E\u2066-\u2069\uFEFF]/g, "");
  ```

  Apply it once at `clean()` (`:72-75`) so every parser entry point inherits it.
- **Effort:** XS

#### [P2-4] The approve gate checks that a gate field is *present*, not that it is *resolved*

- **Where:** `lib/network-parse.mjs:376` — `const gateMissing = GATE_FIELDS.filter(([key]) => !gate[key]).map(…)`
- **What:** measured — `Current firm` set to `"TBD"`, `"unknown"`, `"???"`, `"UNCONFIRMED - needs verification"` or `"-"` all yield `canApprove = true`. Only a blank or absent cell blocks.
- **Why it matters:** `CRM-SPEC.md:172-174` says "anything … carrying an **unresolved** gate field gets a CONFIRM-IDENTITY badge and **no approve action** at all." The code enforces "field present." A contact extro could not verify, and honestly annotated as such, is fully approvable — which is precisely the population the gate exists for. All 10 live contacts carry real values so nothing is mis-gated today; the control is simply narrower than the constraint.
- **Fix** (`lib/network-parse.mjs:376`):

  ```js
  // "Present" is not "resolved". A cell the agent filled with a placeholder is an
  // unconfirmed identity, which is what the gate is for.
  const UNRESOLVED = /^(tbd|unknown|unconfirmed|n\/?a|none|pending|\?+|-+|—+)\b/i;
  const gateMissing = GATE_FIELDS
    .filter(([key]) => !gate[key] || UNRESOLVED.test(gate[key].trim()))
    .map(([key]) => key);
  ```
- **Effort:** XS

### P3 — backlog

#### [P3-1] `dev-guard`'s "don't wipe under a live server" check probes a port that can diverge from the one `next dev` binds

- **Where:** `scripts/dev-guard.mjs:33` (`Number(process.env.PORT || 3001)`), `:224-226` (the skip), `:242` (`rm(nextDir, {recursive:true, force:true})`); `package.json` `"dev": "next dev -p 3001"`
- **What:** the guard derives its probe port from `PORT`, while Next is pinned with `-p 3001` (which takes precedence over `PORT`). If `PORT` is ever set in the environment the guard probes the wrong port, sees it free, and wipes `.next` out from under a live server. `.env.local` sets no `PORT` today, so the two agree — but they are two independent sources for one number.
- **Relevance:** this is a plausible code-level mechanism for the symptom flagged in the audit request (a concurrent process rebuilding `.next` under the running cockpit). I am not asserting it was the cause — a stale second `npm run dev` or a concurrent `next build` produce the same effect.
- **Fix:** `const DEV_PORT = 3001;` sourced from the same place as the dev script, or parse `-p` out of `package.json`. **Effort:** XS

#### [P3-2] `JARVIS_DEV_GUARD_FORCE=1` — assessed safe, one hygiene caveat

- **Where:** `scripts/dev-guard.mjs:35`, `:219-220`
- **Assessment: the escape hatch is correctly scoped.** It does exactly one thing — converts the corrupt-git-ref `process.exit(1)` into a warning. It does **not** widen the delete, skip the live-server check, trigger a wipe, or repair the ref. Refusing to start dev over a corrupt ref while offering no way through would be the worse failure, so the hatch is right to exist, and "detect but never repair a git ref unattended" (`:18-21`) is the correct call.
- **Caveat:** it is read from the ambient environment, so if it is ever exported into a shell profile or `.env`, the detector becomes permanently non-blocking and the warning scrolls past in a wall of dev output — the corrupt ref then sits undetected, which is the state the whole check exists to catch.
- **Fix:** on the FORCE path, also write a marker (`.next/../.dev-guard-forced`) or re-print the banner at exit, so a *persistent* bypass is visible rather than silent. **Effort:** XS

#### [P3-3] `JARVIS_COCKPIT_ORIGIN` still unset — guard runs on the Host fallback

- **Where:** `lib/cockpitGuard.ts:59-69`; `.env.local` contains only `NVIDIA_API_KEY`
- Already tracked from the 2026-07-01 cockpit CSRF audit. Confirming it holds on this route too: the Origin layer runs on Origin-host-vs-Host comparison rather than strict equality. No new work item; folding into the existing entry.

## Not checked

- **Whether the dev server binds beyond loopback.** The cockpit on `:3001` went down mid-audit — the known environmental issue flagged in the request, not a finding of mine. My earlier probes to the LAN and Tailscale addresses timed out, but I could not re-verify after the process died, and `next dev` with no `-H` takes an all-interfaces default. **Verify with `netstat -ano | findstr :3001` while it is up** — if the local address is `0.0.0.0` rather than `127.0.0.1`, P2-2 is P1.
- **GitHub alert feeds.** Secret scanning (404 — disabled), Dependabot (403 — disabled), code scanning (403 — not enabled) on `kdjzckl-sys/JARVIS-Ken`. I saw zero alerts because there is no feed, not because there is nothing. Repo confirmed **private**, which bounds the contact-PII-in-git exposure (`areas/network/contacts/*.md` and the new `decisions.json` are tracked, not gitignored, and will be auto-committed by the Stop hook).
- **`npx tsc --noEmit`** — not run; the false-green `.tsbuildinfo` issue on this repo means a warm run proves nothing, and a cold run competes with the dev server for the same `.next`. The DoD item stands unverified by me.
- **The Gmail CDP scripts** in `C:\Users\lionelke\browser-use-agent` — out of scope, and none of them reference `draft-queue.jsonl` (grep-confirmed). They become in scope the day one of them does. See P2-1.
- **The other ~30 cockpit routes.** Only `/api/network` and `/api/network/decision` were audited.

## Checked and clean

Per check: what I opened, and what I confirmed.

**1. Client input cannot reach the queued line (the central control). HOLDS.**
`app/api/network/decision/route.ts:43-48` passes exactly four values to `recordDecision` — `slug`, `draftIndex`, `decision`, `note`. `lib/network.ts:524-531` builds the queue entry from `draft.channel`, `draft.subject`, `draft.body` — all three from `parseDrafts` over the markdown (`network-parse.mjs:270-335`). **`note` never reaches the queue**; it is capped at 2000 chars and stored only in `decisions.json` (`network.ts:513`). Verified live: a POST carrying `{"body":"INJECTED","subject":"INJ","channel":"email"}` returned 200 and wrote a record containing only `decision`/`decided_at`/`note`/`kpi` — the injected fields are absent from disk. The only client value that reaches the line is `slug`, which must both pass `isSafeSlug` and match a contact file that already exists.

**2. JSONL line-forging via the draft body. CLOSED.**
`network.ts:269` writes `JSON.stringify(entry) + "\n"`. A draft body containing `"}\n{"ts":"FORGED"…` parses to `"body":"line one\n\"}"` — the quote escaped, the newline escaped, one line. A poisoned contact file cannot forge a second queue entry.

**3. Path traversal via `slug` and via the `<slug>:<draft_index>` key. CLOSED.**
`isSafeSlug` (`network-parse.mjs:654`) is `^[a-z0-9][a-z0-9-]{0,79}$` — no dot, no slash, no backslash, no colon, no uppercase, no leading hyphen. Measured rejects: `../../etc/passwd`, `..`, `a/b`, `A-B`, `-lead`, 81 chars, `a:b`, `""`. `parseDecisionKey` (`:676`) splits on the **last** colon and rejects `a:100`, `a:007`, `a:b:0`, `../x:0`, `:0`, `a:`, `a:-1`, `a:1e1`. Confirmed live: 400 `invalid slug` on all three traversal shapes. **And the slug is never used to build a path at all** — `recordDecision:488` looks it up with `snapshot.contacts.find()` against a `readdir` of the contacts directory (`network.ts:310-334`), so there is no `path.join` for traversal to reach. Belt and braces.

**4. Prototype pollution through the decisions map. CLOSED.**
`network.ts:170` assigns `out.decisions[key]` on a plain object literal. `__proto__` (no colon) → `parseDecisionKey` returns null. `__proto__:0` → slug fails `isSafeSlug` (underscore not in the class) → null. `constructor:0` parses, but the *stored* key is the full string `"constructor:0"`, not `"constructor"` — harmless.

**5. The UI cannot write `contacts/*.md` or `alumni/*.md` (constraint 3). STRUCTURALLY CLOSED.**
Every write in `lib/network.ts` — `:195`, `:215`, `:219`, `:269` — targets `REL.decisions` or `REL.draftQueue`, both fixed string literals (`:57-58`) never composed from a slug or any request value. A repo-wide grep of `app/`, `lib/`, `components/` for `writeFile|appendFile|fs.rm|unlink|rename` returns no other call touching `areas/network`.

**6. Nothing sends (constraint 1). VERIFIED.**
`lib/network.ts`, `app/api/network/decision/route.ts` and `app/api/network/route.ts` contain **zero** `fetch(`, `exec`, `spawn`, `child_process` or `http` references (grep-confirmed). The only outbound effect the module can produce is `fs.appendFile` to a local file that nothing currently reads. `NetworkClient.tsx` calls exactly two endpoints (`:41`, `:68`). There is no LinkedIn code path anywhere on this surface.

**7. CSRF. VERIFIED LIVE.**
`requireCockpitRequest` is the first statement of the POST handler, before `req.json()` (`decision/route.ts:33-34`). Measured: missing `x-jarvis-cockpit` → 403; header present, Origin absent → 403; header present, `Origin: https://evil.example` → 403. The Origin layer fails closed on absent, exactly as documented (`cockpitGuard.ts:53-57`), which is the hardened variant of the `/api/handle` posture.

**8. `canApprove` fails closed on a missing gate. VERIFIED.**
A contact file with no `## Gate fields` section leaves all five values `""` → `gateMissing` = all five → `canApprove` false. Verified live against the one live blocked contact: `POST {"slug":"joseph-brecher","draftIndex":0,"decision":"no"}` → **403** `hard-blocked by emily-wood.md`, and the check sits at `network.ts:492` **before** the draft lookup and before any write, so it refuses for every verdict including `no` and `hold`. The UI renders no buttons at all for `!canApprove` (`AwaitingPanel.tsx:121-132`) rather than a disabled button — and the server refuses independently, so the UI is not the gate. (Two narrower gaps in what counts as blocked: P1-1 and P2-4.)

**9. Unverified alumni cannot reach the approve action. STRUCTURALLY CLOSED.**
`unverified.md` rows parse into `UnverifiedRow` (`network-parse.mjs:490-501`) — name/known/missing/source only. They are never `Contact`s, carry no drafts, and `recordDecision` resolves `slug` exclusively against `snapshot.contacts`. There is no code path from an unverified row to a queue append. `AlumniPanel` renders them read-only.

**10. Rejection ladder, re-derived live rather than taken from the build report.**
`no header` 403 · `no Origin` 403 · `foreign Origin` 403 · `../../../etc/passwd` 400 · `..%2f..%2fREADME` 400 · `emily-wood:0` as a slug 400 · unknown contact 404 · blocked contact 403 · `decision:"send"` 400 · `draftIndex:1.5` 400 · `draftIndex:100` 400 · `draftIndex:7` (no such draft) 404. Every one matches the reported behaviour.

**11. XSS. CLOSED.**
Zero `dangerouslySetInnerHTML` in `components/network/` or `app/network/`. `stripInlineMd` (`network-parse.mjs:82`) returns text, not HTML, deliberately. Agent-written markdown reaches the DOM only as React children.

**12. Atomic write + Windows sharing-violation retry. VERIFIED.**
`writeDecisions` (`network.ts:210-222`) writes to a same-directory temp keyed by pid + sequence, renames over the target via `renameWithRetry` (`:191-205`, 10 attempts, linear backoff, retrying only `EPERM/EACCES/EBUSY/EEXIST/ENOTEMPTY`), and unlinks the temp on failure so no orphan is left. `appendDraftQueue` (`:259-270`) only ever appends and never reads-modifies-writes, so a torn read cannot lose queued drafts. Faithful port of the writeDeals fix.

**13. `dev-guard` delete scope. CONFINED.**
The single `rm` (`dev-guard.mjs:242`) targets `nextDir` = `join(resolve(dirname(fileURLToPath(import.meta.url)), ".."), ".next")` (`:30-32`) — derived entirely from the module's own location, with **no** env var, argv, or config input. There is no way to point it at another directory short of moving the script. `JARVIS_DEV_GUARD_FORCE` does not touch this path. The git-refs walk (`:91-131`) is `stat`/`readdir` only — read-only, no write, no repair, exactly as documented. Residual: `.next` as a symlink or Windows junction would be unlinked rather than recursed by `fs.rm` (Node uses lstat semantics), so it does not escape — and creating it requires local write access to the repo, which is already game over.

**14. Parse suite.** `node --test lib/network-parse.test.mjs` → **29/29 pass**, including the real-file cases.

## For Vision (knowledge-gap topics)

- Shape validation vs. syntactic validation at a trust boundary — why `JSON.parse` succeeding is not evidence the data is what you expect, and how a schema check (zod/valibot) at the read boundary makes the silent-empty-read → overwrite failure structurally unrepresentable  [ultron jarvis 2026-07-29 P1]
- Designing fail-closed authorization gates over LLM-written data — why a control keyed on one optional, loosely-typed field written by a non-deterministic producer is not a control, and what redundant / positive-assertion gating looks like instead  [ultron jarvis 2026-07-29 P1]
- The trust contract for a human-in-the-loop approval queue — what a queue entry must and must not carry when its content originates in untrusted web text and its consumer holds live session credentials (lethal-trifecta avoidance by data design, not by prompt)  [ultron jarvis 2026-07-29 P2]
- Unicode security in human-review controls — bidi overrides, zero-width and homoglyph attacks (Trojan Source, CVE-2021-42574), where to normalize, and why "the human reads it before approving" stops being a control without it  [ultron jarvis 2026-07-29 P2]

## Next pass

1. **Re-audit at the moment the CDP consumer is written.** That is where P2-1 turns from a design gate into a live P0-class surface, and it is the only remaining piece of this pipeline that touches real credentials.
2. **Determine the bind scope** with the server up (`netstat -ano | findstr :3001`). One command, and it decides whether P2-2 is P2 or P1.
3. **Enable the GitHub alert feeds** on `JARVIS-Ken` — Dependabot at minimum. Three of my standard checks returned nothing because no feed exists.

---

**Verdict: GO to start approving real outreach, once P1-1 and P1-2 are in.** Both are XS/S and neither needs a redesign. The central control — the queued body being derived server-side from the markdown and never from the client — genuinely holds; I attacked it through the note field, the channel, extra body fields and JSONL line-forging and could not get client text into the queue. Constraints 1, 3 and 4 hold structurally. What does not hold is the *edge* of the approve gate (P1-1, P2-4) and the corruption guard's breadth (P1-2). Do not write the queue consumer until P2-1 is settled.
