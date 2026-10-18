# Trading Floor: UI/UX redo (build brief for stark)

- **Asked by:** Kenneth, 2026-10-17: "redo the ui/ux"
- **Repo:** `C:\Users\lionelke\Downloads\trading-floor`, branch off `derivatives-desks` @ 7ce4ad7, dev server already on http://127.0.0.1:3043 (HMR)
- **Stack, kept as is:** Next 15.5.19, React 19, Tailwind 3.4.17. Add no new runtime dependencies. If you want a UI font, load it with `next/font/google` (Inter or IBM Plex Sans, plus the mono for numerals). That's a build-time fetch and adds nothing at runtime.
- **Evidence (current state, captured 2026-10-17 at 1440x900 and 414x896):** `C:\Users\lionelke\AppData\Local\Temp\claude\C--Users-lionelke-Downloads-JARVIS\90a06701-4ddf-4908-a8fe-28b839f3ec16\scratchpad\shots\` 01-landing, 02-session, 03-campaign, 04-drills, 05-landing-414

## What is wrong (from the captures)

1. **The lobby is a settings form plus essays.** The rank card has the top-left, and the four config sliders plus the seed have the right column. Drills and the campaign, the two things worth doing, sit below the fold at y=1000. Nothing on the page says what to do next.
2. **Every piece of text is the same grey monospace.** Labels are about 9-10px uppercase in #6b7280-ish on #0d0f13, which is likely below WCAG AA 4.5:1. The essay paragraphs use the same treatment, so hierarchy comes only from position.
3. **The desk before the open is a void.** The chart area (about 900x370) says only "waiting for the open". Time & Sales and Headlines are empty, and the one action that matters, **Open**, is a small green chip top-right. The hotkey legend at the bottom is bare letters (B S J K Q F C ␣ ?) with no meaning attached.
4. **The campaign is a narrow centred column on a wide screen.** Locked scenarios are dimmed until they're unreadable, yet a locked card's job is to say what it takes to unlock it.
5. **Phone width is a wall of prose.** The desk itself can't work at 414px, and nothing says so.

## The redo

### A. Type and colour system (applies everywhere)
- Proportional UI face for labels, headings and prose. Mono only for prices, sizes, P&L and tickers, always `tabular-nums`.
- Minimum rendered size 12px for anything a person must read. Section labels go from 9px all-caps-tracked to 11-12px semibold small caps or sentence case.
- Raise muted text so it meets 4.5:1 on its panel (check with the contrast formula, not by eye). Keep the existing semantic palette exactly: bid green, ask red, MM sky, execution violet, amber only for "is this real". Put the tokens in `tailwind.config.ts` and `globals.css`; don't scatter hex values.
- Keep the Terminal.tsx rules (flush ruled panels, desk rails, no cards on the desk). The lobby and campaign are not the desk and may use more air.

### B. Lobby = "what do I do now"
- Above the fold at 1440x900: a compact header (wordmark, data-honesty badge, rank chip with XP progress), then **one primary card: the next uncleared campaign scenario** (name, one-line objective, symbol, minutes, limit) with a single Start button, plus two secondary mode cards (Drills, Free play).
- Free play opens the current SessionSetup (source, instrument, length, limits, seed) in its own panel or drawer. All of today's controls and their behaviour stay; only their placement changes.
- The rank detail, record/ledger, progress and "names still locked" sit below as a compact grid. The essays become one line each with a "why" disclosure (`<details>`), keeping the text verbatim. The honesty copy is load-bearing and is never deleted, only folded.

### C. Desk
- **Pre-open state:** the chart area shows a briefing card: instrument, source (replay/sim with date), length, limits, the seat you're in, and a large **Open** button labelled with the hotkey (Space). Time & Sales and Headlines empty states say what will appear there.
- The top-bar Open stays and gets visual primacy (size, weight) until the session is live.
- **Hotkey legend:** each key with a short label (B buy, S sell, ...), read from the existing hotkey map rather than retyped. The `?` help stays.
- Don't touch engine timing, scoring or order logic. This is presentation only.

### D. Campaign
- Use the width: tiers as rows, scenarios as a 3-column grid at >=1280px, 2 at >=768px, 1 below.
- Locked cards stay readable (full-contrast title, a lock icon, the unlock requirement in plain text). Cleared shows the tick plus the clear count only. Keep the no-score, no-stars rule from Campaign.tsx.

### E. Drills and Debrief
- Apply the same type and contrast system. The debrief opens on the verdict sentence at a large size. P&L stays de-emphasised as it is now; that rule is deliberate (player.ts, Rank.tsx).

### F. Small screens
- The lobby and campaign reflow cleanly at 414px: 16px side gutter, no horizontal scroll, 44px tap targets.
- Below 1024px the desk shows a clear "the desk needs a wider screen (>=1024px)" panel with a way back, not a broken layout.

## Hard constraints
- **Presentation only.** No changes under `lib/engine/**` beyond types the UI needs. `npm test` must stay 345/345.
- `npx tsc --noEmit --incremental false` must be clean. Don't trust the cached tsbuildinfo.
- Keyboard-first stays: visible focus ring, every action reachable by key, `prefers-reduced-motion` honoured. Motion is status only (no decorative animation).
- **RAM on this box is 0.3-1.5 GB free.** Don't run `next build`. Use the running dev server on :3043. Don't run a second Next server.
- Ship complete. No TODOs, no placeholder copy, and no invented numbers: every figure on screen comes from the engine or `data/instruments.json`.

## Verify (required before reporting done)
1. `npx tsc --noEmit --incremental false` reports 0 errors, and `npx vitest run` passes 345/345.
2. Recapture with the headless scripts in the scratchpad dir above (`shot.cjs <outdir> 1440 900`, `shot.cjs <outdir> 414 896`, `shot2.cjs <outdir>`), writing to `...\scratchpad\shots-after\`. Check free RAM first (more than 700 MB, else wait). The scripts use playwright-core from `JARVIS/mcp-servers` and the headless shell at `ms-playwright/chromium_headless_shell-1234`.
3. Open each after-shot and check B-F against it. Report anything not met.
4. Commit on a new branch `ui-redo` in logical commits (tokens/type, lobby, desk, campaign, drills/debrief, responsive). **Don't push and don't merge.** ANVIL reviews first.

## Report back
The branch, the commit list, test and tsc output lines, the after-shot paths, and anything you couldn't meet with the reason.
