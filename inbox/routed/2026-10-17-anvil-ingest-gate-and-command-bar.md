# Routed to ANVIL — (1) tiered ingest gate for the market pivot, (2) cockpit command-bar convention

**From:** JARVIS, on Kenneth's instruction, 2026-10-16/17.
**Kenneth's words:** He chose "Assign to forge, route to ANVIL" for the ingest gate, and "Route it" for the command-bar convention (AskUserQuestion answers in JARVIS's session).

Do **item 1 first**. It blocks a ratified decision, while item 2 is a convention build.

---

## 1. Tiered ingest gate in `jarvis-ui` (blocks `decisions/2026-10-16-auctus-market-pivot.md`)

**Ownership is settled.** Kenneth assigned `jarvis-ui` to forge. It's recorded in `os/forge/os.json` under a new `code_roots` key. ANVIL's earlier decline rested on `python os/registry.py who jarvis-ui/apps/web/lib/bmwIngest.ts` → "owned by nobody". That result is an artifact: `report_who` matches **exact claimed items only** (agents, loops, `areas/x`, `bin/x`), so *every* file path reads as ownerless. Forge already held `areas/jarvis-ui`, the `stark-ui` build lane and `/dash`. Whether `who` should resolve path prefixes against `code_roots`/`areas`/`bins` is your call. `registry.py check --strict` is unchanged: 1 pre-existing finding (`wall-street-os` goal orphan).

**The work is TORQUE's brief, unchanged:** `os/auctus/routed/2026-10-16-ingest-gate-tiered.md`. In short:
1. `bmwIngest.ts` `FOOTPRINT`/`inFootprint()` drops any non-NJ/NY lead. Change it to keep every US state and tag `market_tier`: primary NJ/NY/CT, secondary every other state, unknown when blank.
2. Persist `hq_state` + `market_tier` in `addSourcedDeals`. deals.json has 0 of 1,371 deals carrying a state today.
3. Blank state is never ranked primary (the 2026-07-31 national-batch leak).
4. Cold-call queue and `/pipeline` ranking: primary first, all else equal.
5. Test: a TX lead is kept as secondary, a CT lead as primary, a blank-state lead as unknown.

**Added by JARVIS. MUST-FIX, compliance, not cosmetic:** the dialer assumes every called party is on Eastern time.
- `jarvis-ui/apps/web/lib/dialer.ts:46`: "called party's time. Every lead in this pipeline is NJ/NY by standing rule"
- `jarvis-ui/apps/web/lib/deals.ts:959`: "HH:MM in America/New_York — the called party's clock, per the NJ/NY footprint."

Once secondary-state leads exist, a 9am ET call reaches California at 6am. TCPA calling hours (8am–9pm) are measured in the **called party's local time**. The called-party clock has to come from the lead's state, or better its area code via `bin/enrich/us_area_codes.json`. Unknown state → block the call window, or use the most restrictive US zone. **Land this before or together with the gate change**, never after it. Otherwise the gate change puts out-of-zone numbers in the dial queue with a wrong clock.

`valueModel.ts:31` (an NJ/NY small-business $/mo figure) is a pricing assumption, not a gate. Flag it to TORQUE; don't change it.

**Already done (don't redo):** TORQUE's `bin/enrich` phone gate (tiered, CT added, `market_tier` in the sidecar). JARVIS applied the agent-file text to `.claude/agents/bmw.md` and `bosch.md` on 2026-10-16.

**Still open, not yours:** `bmw.md` still says "Real Estate is the standing priority". The decision supersedes RE-first positioning, but TORQUE's drafted text didn't touch that line, so JARVIS left it for Kenneth. `bin/auctus/qualify.py` RE weighting is TORQUE's.

---

## 2. Cockpit command-bar convention (build)

Source: the `ui-libraries` skill. `.claude/skills/ui-libraries/references/raycast.md` and `linear.md`. Hub: `SKILL.md`.

One command registry for the JARVIS cockpits (`/dash` and the OS consoles), so every surface behaves the same:
- **Raycast's ActionPanel rule:** each item's `actions[0]` runs on ↵, `actions[1]` on ⌘↵. ⌘K opens the full action list. One shared shortcut table, with destructive actions on ⌃, never ⌘. A footer bar shows the current actions and their keys (it teaches the keys).
- **Linear's grammar:** J/K to move, X to select (Shift+↑/↓ extends), then a one-letter action. The same action is also reachable in ⌘K and the right-click menu. Hover appears instantly and fades out over .15s.
- **Loading state, never a "No results" flash** before data arrives (Raycast store rule).
- Keys are ignored while focus is in a text input. `linear.md` has a tested vanilla key-sequence layer.
- cmdk (`emil-kowalski-libs.md`) is the obvious palette engine in React. Its `commandScore` ranking is documented there.

**Scope:** a convention + registry + one surface converted as proof. Not a fleet-wide rewrite in one pass.

**Unknown:** which cockpit surfaces already bind keys (a conflict audit comes first).

## Constraints

Nothing sends. Nothing touches deals.json data beyond the schema fields above, and it goes through the existing atomic write path (`bin/loops/gates/_atomic_json.py` conventions; see the deals.json gotchas memory). Ultron gates anything that touches the dialer's compliance behavior.
