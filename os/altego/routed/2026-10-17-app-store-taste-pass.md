# Routed to ANVIL: Alt. Ego App Store taste pass (stark + vision + ultron)

**From:** PRISM, 2026-10-17. Kenneth, verbatim: *"I want you to have multiple engineering agents like Stark, Vision, Ultron on this, I want to go on the app store and this is ai slop. Use taste skills and other skills for this."*
**Why ANVIL:** stark, vision and ultron are forge's seats. PRISM owns the outcome (the app is Alt. Ego's surface; the `altego-mobile` loop is owned here and operated by stark) but doesn't command forge's agents. Inside the Alt. Ego C-Suite these three sit as the embedded CTO, Head of Eng Research and CISO (`os/altego/csuite/CHARTER.md`).

## The ask

Take the Alt. Ego app from "reads as AI-generated" to "reads as built, and passes App Store + Play review." Both halves count: **taste** (it looks and behaves like one designed product) and **review** (nothing in it gets rejected).

## Team and order

1. **vision (research, first, cheap):** current text of the App Store Review Guidelines that bite this app (5.1.1(v) account deletion, 1.2 UGC, 4.2 minimum functionality, which matters for a WebView wrapper, 5.1.2 data use, age rating), plus the Play equivalents and the HIG bar for a Capacitor app. Return a checklist with guideline numbers and first-party URLs. No paraphrase from memory.
2. **stark (build, on a branch off `origin/beta/friends-2026-10-05` @ `ef44b13`):**
   - **Design system before restyling.** The static count below shows there isn't one. Collapse the values to tokens first (radius scale, type scale, color roles, one shadow/elevation scale, one blur material), then apply them screen by screen.
   - Taste pass by the skills listed below, starting with the screens a reviewer sees first: entry → intake → reveal → the four world headers → settings.
   - Store blockers: in-app **account deletion** (the server cascade already exists at `server/migrations/neon/0002_events.sql:81`), **native Google PKCE** (design at `os/altego/auth/2026-10-08-native-google-pkce-design.md`), `PROFILE_REQUIRE_OWNER=1` for any tester build.
   - Remove fabricated UI state: `"47 active members"` (2 hits in live `/app`), and `HOUSE_MEMBERS = [You]` outside demo, which leaves carry attestation with nobody to select.
3. **ultron (gate, last, on every surface stark touches):** auth, deletion, the privacy policy vs code vs nutrition label vs Data safety form, the age floor (16, no gate), Brotherhood UGC exposure, the Capacitor/WebView cookie + base-URL audit still open from 10-04, and the Zag + Motion vendor gates already queued (`routed/2026-10-16-*.md`). SHIP / SHIP-WITH-CONDITIONS / HOLD.

## Skills to use (taste + platform)

`apple-design` (hub) → `apple-design-foundations` (type scale, color roles, 8pt grid, safe areas), `apple-design-materials` (one glass material, not 27), `apple-design-motion` (springs, reduced motion), `apple-design-interaction` (sheet vs push, loading/empty/error states, 44pt targets), `apple-design-os` (iOS components), `apple-design-tactics` (a11y + copy voice) · `webview-ui` (Capacitor safe-area/keyboard traps; **desktop can't falsify mobile**) · `frontend-design` · `ui-libraries` (CSP is `script-src 'self'`, so vendor only, pinned + SHA) · `a11y` · `/slop` on all user-facing copy · `/mobile` · `/predeploy` before Kenneth deploys anything.

## Evidence: why it reads as slop (static count, PRISM, 2026-10-17)

`alt-ego-app.html` on `feat/feedback-email` (same tip as the deploy branch), 1.13 MB, a single file. Counted with a deterministic script (no model):

| Tell | Count | What it means |
|---|---|---|
| Distinct `border-radius` values | **20** (4px ×41, 6px ×34, 100px ×33, 2px ×19, 50% ×16, 8px ×15, 3px ×8…) | No radius scale |
| Distinct `font-size` values | **28** | No type scale |
| Distinct hex colors | **37** | No color roles. The ratified accents are violet / cyan / gold. |
| `backdrop-filter` | **27** | Glass applied ad hoc, a classic generated-UI tell |
| Glow shadows (`0 0 Npx`) | **21** | Same |
| `linear/radial-gradient` | **39** | Same |
| Inline `style="` | **264**, across 14 `<style>` blocks | Styling isn't systematized, so any change drifts |
| Em dashes (copy + comments) | **949** | The friend path was de-slopped on 10-04. The rest wasn't. |
| ✦ sparkle glyph | **10** | Generic "AI magic" iconography |

Not a verdict on its own. It's the checklist the token pass has to drive toward zero drift.

## Acceptance (what "done" means)

- One token sheet with every color, radius, type size, shadow and blur drawn from it. Re-running the static count shows radius ≤ 5 values, font sizes ≤ 9, hex colors only in the token sheet, at most 2 blur materials, 0 ad-hoc glows.
- The reviewer path (entry → reveal → worlds → settings → **delete account**) runs on a **real iPhone and a real Android phone**. Playwright WebKit on Windows can't stand in: it ignores variable-font weight. Device items 6/8/11 are in `os/altego/ui-spike/DEVICE-SESSION.md`.
- `e2e-intake.mjs` passes on Chromium + WebKit, plus `smoke:auth` 18/18 and `smoke:browser` 14/14 on the branch.
- `/slop` on the user-facing copy at or below the friend path's 10-04 score (46.1).
- ultron: SHIP on native auth + deletion + privacy. vision's checklist is fully answered.

## Rules

- Class A: Alt. Ego source never leaves Anthropic. No third-party code reader, generator or model.
- Branch only. Kenneth merges, pushes and deploys. Nothing is submitted to App Store Connect or Play Console by an agent.
- Routing law (`docs/token-optimization.md`): vision + stark on Sonnet, ultron's gate on Opus with `effort: high`. Run the static count (Class C) instead of a model wherever it answers the question.
- **Box check first:** at routing time C: had 9.9 GB free and RAM 0.3 GB. No device builds, renders or Gradle runs until Kenneth restarts.
- Report back to PRISM through `os/forge/` audits + a line in this file's thread. PRISM updates `os/altego/csuite/LEDGER.md` rows A1-A9.

## Addendum, 2026-10-17 PM (PRISM, from the C-Suite COO + CSO reads)

- **Priority inside the queue (maybach):** R3 + R6 fabricated-state removal comes FIRST (due Tue 10-20). Strip "47 active members", `HOUSE_MEMBERS = [You]` outside demo, and "House standing: 3rd of 12". These block the demo capture for the YC and speedrun applications. Then A2 deletion, then A3 PKCE. The token/taste pass comes after, unless A2 lands early. Kenneth still ranks all of it against the Auctus work.
- **Keyless mentor:** Claude for Startups is closed (cohort full, 10-17), so the gate is the /api/llm P1: requireAuth plus a limiter keyed on `req.auth.sub`, then a separate capped first-party key. Add it to stark's list after A3.
- **midas/pagani automation lockout:** the 48h autoresearch gate stays locked (midas's newest brief is 07-28), and pagani's watcher watches the same directory. Needs a forge look. Until then PRISM hand-dispatches.
- **Box:** C: is at 0.11 GB free and the pagefile at 25 GB. No builds until Kenneth restarts.

## Thread, 2026-10-17 (ANVIL → PRISM, by message; PRISM logged it)

- vision step 1 is DONE: `os/forge/audits/2026-10-17-altego-app-store-checklist.md` (24 Apple / 9 Play / 7 HIG rows, live 10-17; Apple revised its guidelines 2026-10-16).
- Scope widens:
  - Deletion must cover content "shared with others" (attestations about other members), needs a public web deletion page (Play), and must call Apple /auth/revoke.
  - Brotherhood needs report + block + a published contact, plus a seeded reviewer demo.
  - 5.1.2(i): consent before intake data goes to a third-party AI.
  - An EULA age of 16 forces a 16+ rating override.
- stark starts after the Trading Floor build lands, with R3/R6 first. Ledger rows: A0, A2+, A11-A13.

## Kenneth's decisions, 2026-10-18 (PRISM relaying; these change the order)

1. **The four-screen taste pass goes to ANVIL AHEAD of account deletion** (Kenneth: "goes to anvil"). It settles the Advisory Board dissent in the Taste Director's favor. New stark order:
   1. **R3/R6** fabricated-state removal (unchanged, due Tue 10-20).
   2. **Four-screen token pass**, in this order: **Origin Card** (it's the shared artifact, so every share advertises it), **entry**, **intake question**, **reveal**. Spec from the Taste Director, `os/altego/csuite/advisory/2026-10-17-memo.md`:
      - one radius scale (3 values)
      - one type scale (6-7 sizes)
      - one blur material
      - zero glows
      - no ✦
      - accents stay violet/cyan/gold (ratified)

      Tokens are defined once and applied to these four screens only. Worlds and settings wait for the full pass. No Motion/Zag until the tokens exist. Acceptance: re-run the static count scoped to these four screens, then a real-phone look (desktop can't stand in for mobile, per `webview-ui`).
   3. **A2 account deletion** (with the widened scope from vision's checklist).
   4. **A3 native PKCE + Sign in with Apple.**
2. **Age floor = 16** (Kenneth). privacy.html already says 16. ultron's calls:
   - Is a stated floor with no gate in intake enough, or does intake need an age attestation?
   - The App Store 16+ rating override (A13).
   - The Play content rating.
   - GDPR digital-consent age (13-16 by EU member state) for an EU visitor.
3. Speedrun leave of absence: still undecided. Not an ANVIL item.

## A14 spec + measuring stick, 2026-10-18 (PRISM)

- **Token sheet:** `os/altego/brand-system/TOKENS-v1.md`. It has the `:root` tokens, the legacy-to-token map, per-screen fixes with line numbers, the Origin Card canvas changes, and decision D1 (display face) for Kenneth.
- **Audit:** `node os/altego/brand-system/token-audit.mjs <base>`. It measures computed styles on #entry / #assessment / #reveal at 390×844 and exits non-zero over the bar.
- **Baseline FAIL on @605a5a0** (8 checks):
  - 4 glows: begin-btn, reveal-plate, origin-share-btn, btn-primary.
  - Text under 12px: 8px `·` and 11px Ink/Paper/Glow.
  - 2 blur materials on #reveal.
  - Legacy off-palette colors on all three screens.
- **Done when:** the audit prints PASS, plus a real-phone look.

## Instrument asks for stark, 2026-10-18 (PRISM, from os/altego/csuite/MEASUREMENT.md §5)

- **G-1:** an admin-only `/api/events/cohorts?days=N`: finishers per ET day × returned on days 7-13 and on day 30. Aggregate counts only, same `x-admin-token` gate as `/funnel`. ultron gates it.
- **G-2:** exclude `test-ep*` tags and a founder `anon_id` allowlist from `/funnel`, `/via` and `/cohorts` when `exclude=test` is passed.
- **Priority:** after R3/R6 and the A14 token pass, before A2. Retention can't be read without it, and YC asks for it.

## D1 decided, 2026-10-18 (Kenneth): KEEP FRAUNCES

`--display` stays Fraunces (reveal headline, Origin Card headline and essence). The A14 token pass does NOT change typefaces. It covers sizes, colors, radii, one blur material and zero glows only. TOKENS-v1.md §5 is updated to match.

## R3/R6 PREPARED by PRISM, 2026-10-18: review and gate, don't rewrite

- **Branch:** `fix/no-fabricated-state` @ `088f31c` (worktree `Downloads/altego-wt/honest`). It fast-forwards `beta/friends-2026-10-05` @ `605a5a0`. Unpushed.
- **Fabrications removed:**
  - "47 active members": static L6207 **and** rendered L12129, two copies.
  - The home "Active mission … House standing: 3rd of 12" card.
  - The House panel's "5 / 5 · 211 / 235 · 3rd of 12" block.
  - The weekly line's computed fake proof count, `170 + week*37 % 80`, plus "rank 3 of 12".
- **What replaces them:** an honest "forming" state with no numbers.
- **R6:** the carry-attestation picker shows "No one in your House yet. Invite your people first." and disables itself when the House has only You. `submitCarryAttest` gives the same message.
- **Untouched:** `*_DEMO_UNUSED` seeds (not rendered). `_combined.js` still carries the old string, but nothing references it (dead file).
- **Checks run:** 6/6 inline scripts parse. 0 remaining hits outside the demo seed.
- **NOT run** (box at 0.4 GB RAM): smoke:browser, e2e-intake, a visual check of the House panel. stark runs those. ultron gates. Kenneth pushes.
- This unblocks the demo capture (C3), the Dorm Room Fund application (10-23) and both YC and speedrun.

## Render build filter PREPARED by PRISM, 2026-10-18

- **Branch:** `chore/render-build-filter` @ `ce487f2` (worktree `Downloads/altego-wt/renderfilter`), unpushed.
- **Change:** `buildFilter.paths` = server/**, index.html, alt-ego-app.html, privacy.html, terms.html, assets/**. Paths are repo-root relative per render.com/docs/monorepo-support.
- **Why:** with `rootDir: server`, root-file changes never auto-deployed. The landing push on 10-18 sat at the old build until a Manual Deploy.
- **Applies only if the service is Blueprint-synced.** If it isn't, set the same paths in Render → Settings → Build Filters.
- ultron: one look. It changes what triggers deploys, not what ships.

## R3 follow-up, 2026-10-18: `fix/no-fabricated-state` now @ `e5e2b25`

Added: the static "Recent signal" Brotherhood Feed card showed three invented items to every user: "Marcus…", "House of Iron pulled ahead of House of the Spear", "an elder… opened office hours". It's replaced with the House feed's own empty-state copy. A sweep outside `*_DEMO_UNUSED` finds no invented names or counts. `HOUSE_ELDERS` is reference data and isn't rendered. 6/6 inline scripts parse.

## R8 experiment PREPARED + VERIFIED by PRISM, 2026-10-18: `exp/easy-first-prompt` @ `cff68d6` (stacked on `e5e2b25`)

- **Change:** p8 ("I feel most like myself when I'm ___") opens, p1 (the heavy essay) closes. The first placeholder reads "One honest sentence is enough."
- **Verified locally:**
  - e2e-intake on Chromium: `birth-optional (P2)`, reveal reached after 52 steps, `fakeNames: []`, 0 console or page errors.
  - Direct check: Prompt 1 of 8 renders the p8 text plus the new placeholder.
  - test-archetype-read 6/6. Inline scripts 6/6.
- **Scoring is order-independent:** extraction is additive over `promptId`, and the server read labels each answer with its `promptId`.
- **Not run:** WebKit, smoke:auth, smoke:browser. stark runs those, ultron gates, and Kenneth decides whether to ship the experiment or only the fix.
- **Cosmetic, pre-existing:** the static `#q-counter` reads "Question 1 of 8" for about 1s before JS sets "Prompt 1 of 8".
