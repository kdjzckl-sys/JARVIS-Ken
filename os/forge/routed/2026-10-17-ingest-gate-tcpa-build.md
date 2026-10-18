# Build order: tiered ingest gate + per-lead TCPA calling window (stark), then ultron gate

- **Source briefs:** `inbox/routed/2026-10-17-anvil-ingest-gate-and-command-bar.md` (item 1 only) and `os/auctus/routed/2026-10-16-ingest-gate-tiered.md`
- **Decision:** `decisions/2026-10-16-auctus-market-pivot.md`: whole US, Tri-State (NJ, NY, CT) primary, every other state secondary
- **Owner:** forge (`jarvis-ui` is in `os/forge/os.json` `code_roots`, assigned by Kenneth 2026-10-16)
- **Code root:** `C:\Users\lionelke\Downloads\JARVIS\jarvis-ui\apps\web`. Tests: `node --test lib/*.test.mjs`

## Sequencing rule (non-negotiable)
The per-lead calling window (part B) lands **in the same commit set as, or before**, the widened gate (part A). There must be no commit in which an out-of-state lead can enter the queue while the window is still ET-only.

## A. Tiered gate (`lib/bmwIngest.ts`)
1. Replace `FOOTPRINT`/`inFootprint()` with `marketTier(l)`: `primary` when the resolved state is NJ, NY or CT; `secondary` for any other US state; `unknown` when blank. **Keep every lead whose state is US or blank.** Drop only a lead positively resolved to a non-US token. Keep `resolveState()`'s existing caution (no free-text notes scan).
2. `leadToDeal` / `addSourcedDeals` persist `hq_state` (2-letter or "") and `market_tier` on new deals. Go through the existing write path (see the deals.json gotchas memory: no PowerShell writes, LOGGED != APPLIED). Don't backfill existing deals in this change.
3. Ranking: wherever the cold-call queue or `/pipeline` orders deals (`lib/leadOrder.mjs` `sortLeads`, `lib/dialer.ts` buildQueue, `diagnosticRank`), `market_tier` becomes a tiebreak input, primary > secondary > unknown, all else equal. A deal with no `market_tier` (every legacy deal) ranks as primary **only** when its phone's area code maps to NJ/NY/CT, and otherwise as unknown. Legacy deals came through the old NJ/NY gate, but blank-state ones are exactly the 2026-07-31 leak shape.
4. Update the log line (`geo gate dropped ...`) to report the counts per tier.

## B. Per-lead calling window (`lib/dialer.ts`, `lib/deals.ts`, `app/api/dial/*`)
1. New pure module `lib/calledPartyZone.mjs` (with a `.test.mjs`):
   - `zonesForState(st)` returns IANA zones. Multi-zone states return ALL their zones: TX [Chicago, Denver], FL [New_York, Chicago], IN [Indiana/Indianapolis, Chicago], KY [New_York, Chicago], TN [Chicago, New_York], MI [Detroit, Menominee], ND/SD/NE/KS [Chicago, Denver], ID [Boise, Los_Angeles], OR [Los_Angeles, Boise], AZ [Phoenix, no DST], HI [Honolulu], AK [Anchorage, Adak], plus every single-zone state and DC.
   - `zonesForPhone(phone)`: area code -> state via `bin/enrich/us_area_codes.json` (read the file; don't copy its 377 rows into code), then -> zones. Toll-free and unknown codes return [].
   - `candidateZones(deal)`: the union of the zones for `hq_state` and the zones for the phone's area code (both are evidence of where the called party may be). Empty means unknown.
   - `callingWindowFor(deal, now)`: the hard window 08:00-21:00 and the soft window 09:00-18:00 must hold in **every** candidate zone (the intersection). When the candidate set is empty, use the most restrictive US span (America/New_York through Pacific/Honolulu) and set `reason` to say the location is unknown.
   - The return shape stays `WindowState`, plus `zones: string[]` and `localTime` (the called party's HH:MM in its first zone), so the UI can show "it is 06:12 in Los Angeles".
2. `callingWindow()` stays exported for the console header (box/ET clock), but **every dial-eligibility decision uses `callingWindowFor(deal)`**: buildQueue's callable filter, `/api/dial/queue`, `/api/dial/stages`, and any client-side guard that greys out the call button. Grep `callable` / `window` in `app/dial` and `components` and convert every consumer. A lead outside its own window is not dialable, whatever the ET clock says.
3. `deals.ts` `etHour` / `etHourMinute` (log stamp, `hour:` on the call record) are records of *when Kenneth called*. Keep them in ET, but fix the misleading doc comments (they say "called party's clock"). Add `called_party_local` to the call record when the zone is known.
4. Fix the doc comment at `dialer.ts:44-50`, which states the NJ/NY assumption.

## C. Email evidence in the outbound engine (`lib/outbound-engine.mjs`), from TORQUE's brief `os/auctus/routed/2026-10-17-outbound-engine-email-evidence.md`
1. `evidenceFromDeal` line 107 (`email: ch.email ? "pass" : "fail"`) passes ANY non-empty string. On 10-15 "Run Dyno" routed 357 cruise leads against dyno's verified 78. Email passes only when ALL of these hold: the shape matches; it's not a pattern template (`first.last@`, `firstname.lastname@`, anything with `{`/`}`), a status word (`verified`, `bounced`, `unknown`, `pattern`, ...) or a role inbox where dyno rejects one (mirror dyno's list in `areas/auctus/dyno/route_2026-10-17.py`, read only); and it carries proof: a bosch sidecar entry in `areas/auctus/enrich/channels.json` marked `verified` for this deal (read only), or a provenance marker dyno already accepts. Read dyno's script and match its standard; don't invent a looser one. A live MX lookup is NOT done in this pure function. If dyno requires MX, carry its recorded result, and if there isn't one, the email fails.
2. Line 108 (`phone: ch.phone ? "pass"`) has the same shape. Require a dialable US number via the existing dialer normaliser.
3. Tests: `firstname.lastname@x.com` fails, `"bounced"` fails, `info@` follows dyno's rule, a bosch-`verified` address passes, and the 10-15 shape (status word in `channels.email`) fails.

## Tests (required)
- Ingest: a TX lead is kept as `secondary`, a CT lead is kept as `primary`, a blank-state lead is kept as `unknown` (not primary), and a non-US token is dropped.
- Window: a 09:30 ET Tuesday call to a CA lead is blocked (06:30 local); 13:00 ET to a CA lead is allowed; 20:30 ET to an NJ lead is allowed and 21:05 ET is blocked; a TX lead at 08:30 ET is blocked (07:30 Central, and the intersection includes Mountain); a 212 phone with blank state is ET; a toll-free number with blank state gets the restrictive span; a CT lead whose phone is a 415 number is governed by both zones (the intersection).
- Use fixed `Date` inputs in tests. Never use the wall clock.
- `node --test lib/*.test.mjs` stays green. A clean `npx tsc --noEmit --incremental false` for apps/web. **Don't** run `next build`: the live cockpit on :3001 runs `next start` from the current `.next`, and RAM is 0.3-1.5 GB.

## Out of scope / flag only
- `lib/valueModel.ts:31` (NJ/NY $/mo figure) is TORQUE's pricing assumption. List it in the report and don't change it.
- `.claude/agents/bmw.md` RE-first line is Kenneth's.

## Box rules
- Never `cd` persistently inside the JARVIS repo. Use absolute paths or `git -C`. A moved cwd breaks the PreToolUse hook for every shell.
- Don't write any file under `areas/auctus/**` by hand. deals.json changes only through the code path, and this change backfills nothing.
- **Never switch branches in the JARVIS working tree.** Other seats and the auto-commit Stop hook share it, so a branch switch moves all of them. Work on `main`, and when you commit, `git add` exactly the files you touched (never `-A`; the tree carries hundreds of unrelated changes). Note the auto-commit hook may commit your edits on its own; that's expected.
- **The live gate is the cockpit rebuild, not git.** :3001 serves the built `.next` via `next start`, so nothing goes live until someone rebuilds. Do NOT rebuild or restart the cockpit. ultron audits the diff first, and the rebuild after a SHIP is Kenneth's go.

## Report
Files changed, test and tsc output lines, the list of every `callable`/window consumer converted (file:line), and anything not met.
