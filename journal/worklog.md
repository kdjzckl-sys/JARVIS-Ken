# Work log

Append-only, JARVIS-authored session summaries. The morning brief
(`bin/agents/daily-brief.ps1`) surfaces entries dated within the last few days
under **## Recent work**, so the first brief of the day tells Kenneth what's been
built / fixed / debugged. Newest entries at the top of their date. One `##` header
per date (YYYY-MM-DD); bullets underneath.

---

## 2026-07-30

- **WOW pitch deck reconciled against the sales lane** (`areas/internships/wow-brand/sales/`).
  Extracted all 7 slides to a new `deck.md` — the only place first-party WOW
  claims live. The lane was written 07-29 from Kenneth's verbal brief, before
  the deck existed, so this was the first check against the source.
  **One P0 contradiction found: the deck says "$50 STATEMENT FEE"; the lane says
  "$50 per POS/terminal."** A statement fee is conventionally per merchant
  account — up to a **20× difference** on a Tier B quote, and it inverts whether
  the rep should chase footprint or volume. Not resolved by fiat; flagged as
  manager question #1 with the exact wording to ask.
  Second find: the deck says the fee is **waived above $30,000 processing**. If
  that's monthly, every merchant in this ICP (floor $125k/mo) clears it and the
  recurring cost is **zero** — a materially stronger hook than "$50 flat," and
  nobody in the lane knew it existed.
  Swept the per-terminal claim out of every customer-facing script (sequences,
  email agent, voice agent, playbook, README, compliance) → "fifty dollars a
  month," which is true under either reading. Fixed a flat contradiction where
  `offer.md` listed "no statement fee" under *no hidden fees*.
  Added **playbook §8 "After the yes"** — the 6-document boarding checklist and
  3–5 day underwriting were undocumented, meaning a booked appointment had no
  defined path to a signed account. Three rules out of it: send the doc list
  when you *book*, name the SSN credit-pull before the merchant discovers it,
  and take the required storefront photos yourself (a real argument for the
  in-person motion, and an answer to "can't you just email me").
  Also new: 40,000 clients / $18B social proof, free install + free support.
- **Extro re-scoped from LinkedIn agent → Kenneth's personal relationship CRM.**
  The old scope covered four career networks and silently excluded everyone he
  sees daily. **The blocker was structural, not wording:** the five-field gate
  requires a retrieved public source URL, which exists for a cold PM at PGIM and
  not for his roommate — so it blocked every warm relationship from entering.
  Now **two gates** — `entry: sourced` keeps all five; `entry: known` needs three
  (name · how he knows them · why they matter) with `source: kenneth`, plus a
  hard rule against enriching a known contact from the web.
  Three lanes added (`faculty` / `work` / `personal`), professors moved out of
  `college`. **`work` and `personal` get no cadence engine** — enforced in code
  (`STANDING_LANES`, `maxDays: null`) and tested, not just documented, because a
  board that says "reach out to your teammate, it's been 12 days" turns his
  friendships into a queue. `faculty` keeps a semester ceiling.
  Wired end to end: `lane.ts` (new lanes + text/phone/in-person channels),
  `network-parse.mjs`, `CRM-SPEC.md`, `contacts/README.md`, `Primitives.tsx`.
  **41/41 parser tests green** (4 new, incl. one asserting every CRM lane has UI
  identity — a missing lane renders as "Unassigned," a silent lie). Typecheck
  clean, forced non-incremental to dodge the stale-`.tsbuildinfo` false green.
  **Open:** the three new lanes are empty and extro can't source them — no public
  surface lists Kenneth's professors or his WOW manager, and inventing them
  breaks the no-fabrication rule. Needs 3 fields × a handful of people from him.

## 2026-07-29

*(Reconstructed 07-30 from session transcripts + git — this log had not been
written since 07-13, which is why the morning brief couldn't answer "what were
we working on yesterday.")*

- **Apollo decoupled from the Auctus pipeline gate** (`9621cb18`). Kenneth's
  correction mid-thread: Apollo belongs on **Rev Engine, not the Auctus
  pipeline**. Also `9086b518` — `-RequireOwner` gate counter + Apollo lane in the
  rev-engine goal.
- **WOW D2D lane retargeted from micro to small→mid enterprise** and rebuilt as
  `wow-brand/sales/`: ICP with Tier A/B bands, offer (WHY→HOW→WHAT), playbook,
  compliance (NY GBL §518, cash-discount-not-surcharge), research, sequences,
  per-channel agents. Pool: **6,137 in-ICP NY multi-location operators, 4,898
  with phones, $0 cost.** Objective set to booking in-person appointments.
- **jarvis-ui dev-guard** — dev now builds to `.next-dev` instead of clobbering
  the prod build (was forcing a 6-min rebuild every boot); launcher gates on a
  source fingerprint, keyed off `PHASE_DEVELOPMENT_SERVER` rather than
  `NODE_ENV`.
- **Chairman flag relay fixed** — answered flags were tracked in React state
  (`RollupClient.tsx:52`), not on disk, so an answered escalation reappeared on
  every refresh for ~2 days until newer flags evicted it.
- **7 "failed" loops root-caused to one event, not seven** — the box hibernated
  02:34→09:31; `StartWhenAvailable` queued every missed trigger and Task
  Scheduler dumped seven into the same second on resume.
- **Security pass found 6 unguarded state-changing routes** — all five
  `/api/studio/*` plus `/api/handle` were added after the CSRF fix and never got
  `cockpitGuard`. Worst is `studio/specs/queue`, which writes into the directory
  Remotion later executes from.
- **`/network` CRM dashboard rebuilt** (destroyed by the 07-28 clone, not in git
  history on any branch). Markdown is the source of truth; the UI derives a read
  model and never writes back.
- LLM key inventory + Groq key recovery after the 12-day gap; Supabase project +
  JARVIS token registered.

## 2026-07-13

- **WOW cockpit sign-in — root-caused + fixed (code/config).** The real Next.js
  cockpit (`Downloads/wow-cockpit`) was never booted with credentials — no
  `.env.local`, so every Google/magic-link attempt died at `createClient()` and
  `requireUser()` returned misconfigured 500. Wrote `.env.local` with the real
  Supabase URL + anon key (pulled via connector). Verified live on :3038:
  `/`→307 /login, `/login`→200, `/api/leads`→401 (was 500). One blocker left:
  Kenneth pastes the `service_role` secret (connector can't hand out secrets).
- **Discovered two cockpits:** the thing running on :3037 is a stale legacy HTML
  server (`bin/wow-cockpit.js`) that now shows an empty queue post-RLS; the real
  multi-tenant app is separate and wasn't running.
- **Lead-gen loop validated end-to-end** against the live DB via connector:
  first-login provisioning (15) + "Get new leads" fulfill (10) = 25 leads, 0
  dupes, master pool intact at 61, **zero cross-tenant leakage**, RLS enforcement
  proven (impersonated a 2nd user → 0 rows). Test data cleaned; DB pristine.
- **Found gap:** the WOW lead fulfiller cron was never scheduled — "Get new
  leads" requests would queue with nothing draining them. Flagged to fix once the
  service-role key is in.
- **Morning brief now auto-fires on the first JARVIS invocation of the day**
  (orchestrator `_maybe_prime_auto_brief` + `_finalize` prepend; once/day marker;
  7 new tests green). Takes effect on next daemon restart.
- Dispatched **Extro** (internship monitor: Fall'26/Spring'27/Summer'27 S&T→IB +
  save named roles) and **Ferrari** (Auctus/Alt.Ego video status + non-AI-look
  plan) — running in background.
- (earlier, prior session) bolt `/train` readiness-variant cockpit tab; WOW
  allowlist set to 5 team emails + 5 auth users pre-created (fixed "signups not
  allowed for otp" on magic-link).

## 2026-07-12

- Four-loop launch groundwork + JARVIS iterations (see goals/*.md, nightly
  goal-runner). Harness + context-engineering hardening pass (verify-by-default,
  per-agent tool trim, eval-everywhere rubrics).
