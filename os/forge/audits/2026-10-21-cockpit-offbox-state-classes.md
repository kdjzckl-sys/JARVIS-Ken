---
agent: ultron
mode: audit
surface: jarvis
date: 2026-10-21
scope: Blocking gate for command-channel item 6 / PLAN B4. Which JARVIS state classes the box may push to a Vercel-hosted, read-only 24/7 cockpit (Vercel + its store), plus page auth, actioning, push direction, and the last-known-state / staleness design. Nothing is built yet; this is a design ruling, not a code review.
verdict: UNBLOCKED-WITH-CONDITIONS. Build against the allowlist below. Deploy only after a short ultron re-gate of the exporter, the schema and the auth code, plus Kenneth's deploy approval. No Class A leaves the box in v1, so this does not need /board. Anything beyond the allowlist does.
p0_count: 0
p1_count: 0
p2_count: 0
p3_count: 0
vision_topics: 1
top_finding: The cockpit can be useful 24/7 with zero Class A off-box, provided every off-box value is produced by Class C code from structured sources and checked against a closed, allowlist schema. Free text that an LLM wrote or that came in on an inbound channel never leaves the box: morning brief prose, drafts, calendar titles, actions-ledger text. Counts, states and timestamps do.
---

# 24/7 Vercel cockpit: off-box state-class ruling, 2026-10-21

## The premise this ruling rests on

ANVIL's 10-16 finding holds. The remote slowness was the box running out of memory (96.5% commit charge, the server paged out). Hosting was not the cause. **So Vercel buys exactly one thing: you can see last-known state while the box is asleep, dead on battery, or thrashing.**

That sets the scope. The cockpit only has to answer three questions:
1. Is the box alive?
2. Are the lanes safe?
3. What's waiting on me?

None of those needs a single name, address, draft or calendar title. Anything that does need Class A detail stays on the surfaces built for it: Teams (AAD-gated, already audited today) and the tailnet cockpit.

## The one rule

**An off-box value must be produced by deterministic code (Class C) from a structured source, and it must fit a closed schema.** Free text written by an LLM, or received on an inbound channel (email, Teams, the web), never leaves the box, whatever a scrubber says about it.

The reason for doing it this way: prospect names, company names and people in calendar titles cannot be detected by regex. A denylist scrubber over free text can't be shown to be complete. An allowlist schema can be shown to be complete, because you can read it.

## Ruling per state class

| Class | Ruling | What crosses (the allowlist) | What never crosses | Why |
|---|---|---|---|---|
| **Fleet status** (agent ran/failed/cost) | **ALLOW-REDACTED** | `agent` (enum = roster from `os/registry.py`), `status` (enum ok/fail/timeout/skipped/budget), `ts`, `cost_usd`, `duration_ms`, `turns`, `os` (enum) | brief paths and slugs, task or prompt text, error messages, stack traces | `agent-usage.log` lines carry `brief=<path>`, and brief slugs embed person and prospect names (`runtime/` already holds a surname in a filename). Error strings carry paths, addresses, sometimes tokens. |
| **Loop health** | **ALLOW-REDACTED** | `loop_id` (enum from registry), `last_run`, `last_status` (enum), `consecutive_failures`, `breaker` (enum), `next_run`, `gate_ok` (bool) | gate output, JOURNAL lines, PLAN text, failing test names | Test and gate output quotes data (deals, contacts) and source, and proprietary source is Class A. |
| **North star per OS** | **ALLOW-REDACTED** | `os` (enum), `metric_id` (enum), `value` (number), `target` (number), `as_of`, `source_ts` | free-text notes, any data-supplied labels (labels are hardcoded in the Vercel app), every dollar figure (see below), BALLAST health metrics (weight, body fat, sleep), names of firms or contacts behind "live recruiting conversations" | Counts are not PII. Health data is the most sensitive Kenneth-identifying class, and the cockpit gains nothing from it, so BALLAST crosses only `non_negotiables_held / total`. **Dollar totals are DENY in v1**: with one or two paying Auctus clients, an aggregate MRR *is* a client's contract value. |
| **KPI counts** (IG / LinkedIn / pipeline) | **ALLOW-REDACTED** | integers per fixed metric enum: IG reach / followers / posts; LinkedIn accepts / pending; pipeline count per stage enum; per-lane sent / denied / replies today; cap used / cap | handles, names, companies, deal titles, per-deal values, the replied leads themselves | Counts answer "is it moving." Identities answer "who," and that is Class A. |
| **Morning brief text** | **DENY (text) / ALLOW-REDACTED (skeleton)** | `generated_at`, per-section item counts (`needs_kenneth: 4`, `approvals_pending: 3`, `sent_as_you: 7`, `calendar_conflicts_24h: 1`), and per-section `source_ts` | the prose, every line of it | The brief is assembled from chairman, rolls/maybach, calendar and the actions ledger, so it is Class A by construction. The text goes out on Teams. The cockpit only says the brief exists and how much is in it. |
| **Approval-queue contents** (exact drafts + recipients) | **DENY** | `pending` count per lane, `oldest_pending_age_min` per lane | drafts, recipients, targets, hashes, approval ids | This is prospect PII plus Kenneth's outbound words, so Class A twice over. A copy off-box also invites someone to "just add an approve button" (see Actioning). |
| **Calendar items** | **ALLOW-REDACTED** | next 48 h only: `start`, `end`, `category` (enum assigned box-side: class / work / call / personal / other), `conflict` (bool) | title, attendees, location, description, meeting links | Attendees are third-party PII. Meeting links are join credentials, and some embed a passcode. Location plus title plus time is a physical-safety map of a college student. Busy blocks over 48 h are enough to answer "am I free." |
| **Markets block** | **ALLOW** (structured) / **DENY** (personal) | quotes (`symbol`, `last`, `chg_pct`, `ts`), FOMC-engine probabilities, public headlines (`title`, `source`, `url` with host on an allowlist) | Kenneth's own positions or the berkshire portfolio ledger, pitch targets, kenny's free-text narrative until ANVIL greps that kenny's inputs exclude portfolio and personal files | Public market data is Class C. Personal holdings are Kenneth-identifying financial data. The narrative is LLM text built from web content, so it is out until its inputs are shown clean. |
| **Actions ledger** | **DENY (entries) / ALLOW-REDACTED (lane state)** | per lane: `executed_today`, `cap`, `denied_today`, `kill_switch` (enum up/down/permanent), `last_action_ts`, `kill_condition_tripped` (bool) | who, recipient, target, text, trigger, approval id | The entries are the exact outbound text plus recipients. The lane state is precisely the 24/7 monitoring the 10-21 decision requires ("report these lanes' true state same-day"). That is the most valuable thing on this page. |

**Everything not in this table is DENY by default.** That includes the CRM and contacts, `deals.json`, inbox and Teams triage, `compass.md`, `memory.md`, daily notes, the wiki, goals text, bus escalation headlines (severity counts only), any credential, and box identifiers: hostname, the tailnet name, ports, file paths. Box identifiers are reconnaissance for the Funnel surface audited today.

## Enforcement: in code, not in the brief

1. **One exporter, Class C, on the box.** The exporter (say `os/forge/cockpit/export_snapshot.py`) builds each object field by field from named sources. It never spreads, copies or `dict(**src)`s a source record.
2. **A closed schema, enforced on both ends.**
   - JSON Schema with `additionalProperties: false` at every level.
   - Every string is an enum, an ISO-8601 timestamp, or (for markets headlines only) a URL whose host is on an allowlist plus a title of at most 140 characters.
   - Numbers are typed and bounded.
   - The exporter validates before pushing, and the Vercel app validates again after reading. On failure it renders "no valid state", never a partial view or a zero-filled default. A page full of zeros reads as "nothing happened," and that is the false-green class.
3. **Backstop scan of the literal bytes.** Before every push, run the serialized snapshot through the revolver egress guard (it already scans outbound bytes for PII and credentials). Then check it for exact-substring hits against markers built from the live Class A stores: every address in `deals.json`, the suppression list, contact names under `areas/network/`, today's calendar titles. Any hit refuses the push and escalates P1. This is the backstop, not the primary control, and a hit means the schema has a hole.
4. **Size ceiling.** Refuse a snapshot over 64 KB, or more than 3× the previous snapshot's size.
5. **A canary test that is known to fail.** A unit test seeds a fake prospect address, contact name and calendar title into fixture sources and asserts they are absent from the snapshot. Run it once with a deliberately leaky field to prove it goes red, the same discipline as the portal's 08-17 canary.
6. **Render as text only.** React text children, no `dangerouslySetInnerHTML`, no markdown renderer.

## Store and credentials

- **Use a store with split credentials.** The box holds a **write** credential. Vercel holds a **read-only** one. Either of these works:
  - **Neon:** a separate project, *never* the Alt. Ego database. Two roles: `cockpit_writer` with INSERT on `snapshots` and `heartbeats` only, and `cockpit_reader` with SELECT on a `latest` view only.
  - **Upstash Redis:** the box gets the read-write token, Vercel gets the read-only REST token.
- **Vercel Blob: not until verified.** Do not use it unless private access is confirmed on this account. A public blob behind an unguessable URL is not access control, because URLs leak through logs, history and referrers.
- **The write credential never goes in `setx`** (that would be the fourth instance of that gate class), and it never goes into git. It is readable only by the exporter's scheduled task. Its blast radius has to stay at "can write a fake snapshot," with no read access and no other project.
- **The exporter never uses `VERCEL_TOKEN`.** That token is a non-expiring team owner (ledger P1, 10-19). The exporter talks to the store API only.
- **Vercel placement:**
  - Own project.
  - Store env vars marked **Sensitive** and scoped **Production only**, so a preview deploy on a guessable URL can't render live state.
  - Previews behind Vercel Authentication.
  - Preferably not in the `alt-ego` team that holds `auctus-portal` (same ledger entry).
- **Retention:** keep the latest snapshot plus 7 days of heartbeats. History accumulates nowhere.

## Auth for the page

- **Kenneth only, one identity, checked on every request.** Use OIDC (Google or Microsoft) and pin the immutable `sub` claim of one account, not the email. That account must have a passkey or hardware-key 2FA and must **never** be signed into any automation Chrome profile. Better if he will enroll it: a single WebAuthn passkey, with registration closed after the first enroll.
- **Check in middleware *and* in every data-loading server component and route.** The 08-17 portal P0 was a layout used as the auth gate while the page rendered the data anyway. A test asserts that an anonymous `GET` *and* `RSC: 1` on every route return none of a seeded canary.
- **Session cookie:** `__Host-` prefix, `HttpOnly`, `Secure`, `SameSite=Lax`, 12 h. **Fail closed if the auth env is unset.** No "auth disabled when ALLOWED_SUB is missing" (the Alt. Ego `ADMIN_TOKEN` absent-means-off lesson).
- **Headers:** CSP `default-src 'self'; frame-ancestors 'none'`, no third-party scripts, `X-Robots-Tag: noindex`.
- **Rejected:** a key in the URL query string, HTTP basic auth with a static password, "unguessable URL," and Vercel's shared-password add-on. All of them are shared secrets that leak through history and screenshots.

## Actioning approvals from Vercel: never, and v1 enforces it structurally

1. **Hash-bound approval cannot be done honestly here.** The decision requires the tap to authorize a hash of the exact bytes the card renders. Those bytes are DENY off-box. You cannot approve, honestly, bytes you are not shown.
2. **A write-back path from a public origin to the box is a new inbound command channel.** It doesn't matter whether Vercel pushes into the box or the box polls decisions out of the store. Teams is already the ratified approval surface, with AAD identity; a second one splits the audit trail.
3. **Enforced in code:**
   - The app has no forms, no non-GET route handlers and no `"use server"`; a CI grep fails the build if any appear.
   - The Vercel credential is read-only, so even a compromised function cannot write a decision.
   - The box never reads anything from the store.

## Push direction

**The box pushes. Vercel never pulls from the box.** That means no Funnel or tunnel endpoint for Vercel, no webhook into the box, no Vercel cron that calls the tailnet, and no exporter that fetches config from the store. The box's only egress to the store is the authenticated write of one snapshot and one heartbeat. Outbound-only also means nothing on the box has to be reachable for the cockpit to work, which is the entire availability argument.

## Last-known state and the staleness banner (minimum design)

- **Two records, written separately:**
  - **heartbeat** every 5 min: `{generated_at, seq, export_ok: bool, error_code: enum}`;
  - **snapshot**, only when the export validates: `{generated_at, seq, exporter_version, sections: {<name>: {source_ts, ...}}}`.

  Having both lets the page tell "box down" (no heartbeat) apart from "box up, exporter refusing" (a heartbeat with `export_ok: false`).
- **Freshness comes from the data's own timestamps, not from fetch time.**
  - The page computes `age = now - generated_at` on the server, and recomputes it on the client every 30 s, so caching can't hide staleness.
  - Use `force-dynamic` or a short revalidate.
  - Every section shows its own `source_ts`. That is the "48 h stale cruise gate" fix: the brief is fresh while one lane's data is two days old, and the page says so on that lane.
- **Thresholds:**
  - **Amber** when the heartbeat is older than 15 min (3× the cadence): "Box quiet since HH:MM."
  - **Red** when it is older than 60 min: "BOX DOWN: last-known state from <ts>. Nothing below is live."
  - Any section whose `source_ts` is past its own SLA is marked stale individually, even when the box is up.
- **Integrity:**
  - `generated_at` more than 5 min in the future means invalid, shown red.
  - `seq` must increase; a regression means a stale or replayed write, which is refused on read.
  - Writes are atomic: write the new key, then flip the pointer.
  - *Recommended, not required for v1:* sign snapshots with an Ed25519 key on the box and have Vercel verify against the public key. That stops someone with only the store token from painting a false all-green while a lane misbehaves. It does not protect against a box-side agent, which could alter the sources anyway.

## What this ruling deliberately leaves to /board

Putting any Class A off-box: drafts, brief prose, names, or a client-side end-to-end-encrypted variant where the box encrypts and only Kenneth's browser decrypts. That is the hard-to-reverse architecture call ANVIL flagged on 10-16. End-to-end encryption would make it defensible, because Vercel and the store would hold only ciphertext. It still adds key management on a phone, and JavaScript crypto served by the same origin that serves the ciphertext. It is a v2 conversation and only worth having if v1 proves insufficient.

## Gate to deploy

1. The exporter, schema, canary test and auth code have passed a short ultron re-gate.
2. Store credentials are split, Sensitive, Production-only, and not set with `setx`.
3. Anonymous `GET` and `RSC: 1` sweeps leak no canary.
4. The CI grep confirms there are no write paths.
5. Kenneth has approved the deploy.

## Not checked

- Vercel plan features: whether Deployment Protection covers production on this plan, and whether private Blob is available. The design does not depend on either.
- Whether kenny's markets narrative reads any portfolio or personal file.
- Whether `os/health.py` and `registry.py` expose the north-star values in structured form. If they only print prose, a small structured emitter is needed first.

## For Vision (knowledge-gap topics)

- Allowlist data contracts for telemetry egress: why a closed schema built from enums, timestamps and numbers is a provable boundary while scrubbing free text for PII is not, and how to back it with a canary that is known to fail.  [ultron jarvis 2026-10-21 ruling]

## Next pass

Re-gate the stark build before the first deploy: exporter, schema, canary, auth and the anonymous sweep.
