# JARVIS Web UI — the interface

You are a senior full-stack engineer with a strong design sensibility. We're building the web interface for my JARVIS Life OS. This is a NEW repo, separate from the vault. Call it `jarvis-ui`.

Before you start: read `/mnt/skills/public/frontend-design/SKILL.md` and follow it. It defines the design constraints for this environment.

## What this is

A web UI that renders my JARVIS vault — compass, today's focus contract, areas, blocks, journal, drift signals — in a way that's genuinely useful to operate every day, and also looks like the JARVIS interface from the Iron Man films.

I'll be direct with you about the tension in that sentence, because you need to hold both sides of it:

I asked for the full movie holographic look. I was talked through why that aesthetic — translucent panels, animated wireframe globes, swirling HUD rings — is optimized for looking good in a camera frame, not for a tired person reading text and deciding what to work on every day. I heard the argument. I still want the movie look. So we're building it.

But we're building it as a **toggleable skin, not the only interface.** That's the deal. Two modes, one keypress apart:

- **Theater mode** — the full Iron Man fantasy. Holographic cyan, animated rings, the works. This is the mode I'll show people, the mode I'll use when I want to feel like I'm operating something from the future.
- **Operator mode** — the calm, readable, dense, still version. Dark, restrained, one accent color, real typographic hierarchy, motion only when data changes. This is the mode for actually getting work done at 7am.

Same data, same layout structure, same components — two visual treatments. The toggle is a single key (suggest backtick or a corner button). Default to operator mode on first load — theater mode is opt-in, so the system is usable-first and cinematic-on-demand.

## Context

- The JARVIS vault is a folder of markdown files: `compass.md`, `today.md`, `inbox.md`, `memory.md`, `areas/*/state.md`, `areas/*/parked.md`, `areas/cadence.md`, `journal/daily/*.md`, `journal/weekly/*.md`, `decisions/*.md`.
- The vault lives on my Mac Mini and is synced to my devices via Syncthing.
- This UI is **read-first**. It primarily *displays* the vault beautifully. It can do light writes (add to inbox, check off a block outcome) but it is NOT trying to replace Claude Code — the terminal is still where slash commands run. This UI is the *dashboard*, the at-a-glance, the cockpit. It does not run `/compass refresh` or `/morning`; it shows me their output.
- Stack: Next.js 14 app router, Tailwind, TypeScript. Runs on the Mac Mini, served via Cloudflare Tunnel, behind Cloudflare Access. Same infra pattern as my other services.
- It reads the vault by reading the markdown files directly from the filesystem (server-side — Next.js server components / API routes reading the synced folder). Parse frontmatter and markdown structure.

## Layout — works in both modes

A single-screen cockpit. No scrolling for the primary view. Desktop-first (this lives on a monitor).

```
┌────────────────────────────────────────────────────────────────────┐
│ HEADER: "JARVIS" · date/time · mode toggle · sync status           │
├──────────────────────┬─────────────────────────────────────────────┤
│ COMPASS              │ TODAY'S CONTRACT                            │
│ The bet (one line)   │ ON: 3 areas + outcomes                      │
│ Days until refresh   │ OFF: parked areas + return dates            │
│                      │                                             │
├──────────────────────┼─────────────────────────────────────────────┤
│ BLOCKS TODAY         │ AREAS                                       │
│ Timeline of today's  │ 11 area tiles. Each shows: name, one-line   │
│ blocks from cadence  │ state, "parked" indicator if parked.md has  │
│ + intent/outcome     │ content. Click → expand that area.          │
│ status per block     │                                             │
├──────────────────────┴─────────────────────────────────────────────┤
│ DRIFT WATCH: 3 signals — compass-less days, intent/output gaps,   │
│ non-negotiable violations. The honest mirror. Quiet, not alarming. │
└────────────────────────────────────────────────────────────────────┘
```

A side panel or modal for: expanding an area (state + parked + recent journal mentions), viewing the week (journal/weekly), and a quick-capture input that appends to inbox.md.

## Operator mode — the design

This is the default. Build it first and build it well — it's the one that has to *work*.

- Near-black background, not pure black. One accent color — a restrained cyan or teal, used sparingly for emphasis and active states, not everywhere.
- Real typographic hierarchy. The compass bet is the largest text on the screen — it's the thing everything else serves. Section labels small and quiet. Data legible.
- Generous negative space. Dense where data lives, quiet everywhere else.
- Stillness by default. No ambient animation. Transitions only when data actually changes — a block outcome gets checked, sync completes, a new inbox item arrives. Motion means something happened.
- Think: the control interface a serious instrument would actually ship with. Bloomberg terminal calm, not startup-dashboard busy. Restrained, precise, confident.
- This mode should feel *clean* — that was the original ask under the movie ask, and it's the real requirement.

## Theater mode — the skin

This is the Iron Man fantasy. Same layout, same data, same components — reskinned. Opt-in via the toggle.

- Holographic cyan palette — the glowing translucent blue/cyan of the films.
- Panels rendered as translucent HUD surfaces with glowing edges, subtle scan-line texture, corner brackets.
- Animated elements: slow-rotating wireframe ring motifs around key panels, a subtle reactor-core pulse somewhere in the header, gentle parallax. Tasteful animated *flourish* — but the text inside panels stays readable. Decoration goes around the data, never on top of it.
- A boot sequence on first load into theater mode — a brief, skippable "JARVIS online" animation. Brief. Skippable. Not every page load.
- Sound: optional, off by default, a soft UI tick on interactions if I enable it. Never autoplay audio.
- The constraint that makes this not-garbage: **theater mode is a lighting and texture layer over the operator-mode layout.** You are not redesigning the interface for theater mode. You are putting the operator-mode cockpit inside an Iron Man-styled frame. If at any point readability of actual vault content drops to make a hologram look better, you've crossed the line — pull back.

## Implementation notes

- Mode is a theme toggle: a `data-mode` attribute on the root + two sets of CSS custom properties. Components read the variables; they don't branch on mode. Adding a third theme later should be just another variable set.
- Vault reading: server-side. Next.js API routes or server components read the synced folder, parse markdown (use `gray-matter` for frontmatter, `remark`/`unified` for content). Poll for changes or watch the folder — the vault updates when Claude Code writes to it or Syncthing pulls changes.
- Writes (inbox capture, block outcome checkoff): API route appends to the file. Append-only, never overwrite, retry on lock — it's a synced folder, same discipline as everything else touching the vault.
- Don't build auth — Cloudflare Access handles it. The app assumes the requester is me.
- No browser notifications, no autostart, no PWA push. Consistent with the rest of my system: I go to it, it doesn't come to me.

## Build order

1. Read the frontend-design skill. Scaffold the Next.js repo.
2. Build the vault reader — filesystem access, markdown parsing, a clean typed data layer. Test it against a real vault folder structure before touching UI.
3. Build the layout and all components in **operator mode only.** Get it genuinely good — readable, dense, calm, useful. This is the foundation; if it's not good, theater mode is lipstick on nothing.
4. Build the theming system — `data-mode` + CSS variables.
5. Build theater mode as the second variable set + the animated flourish layer. Hold the line: decoration around data, never on it.
6. Build the toggle, the quick-capture input, the area-expand panel.
7. Wire up PM2 + document the Cloudflare Tunnel route.
8. README — env vars (vault path), how to run, how the two modes work, how to add a third theme.

## Constraints

- **Operator mode is the product. Theater mode is the skin.** Build and perfect operator mode first. If you run out of road, I'd rather have a finished operator mode and a half-done theater mode than the reverse.
- **Default to operator mode.** Theater is opt-in.
- **Readability is never sacrificed for spectacle.** This is the one hard rule of theater mode. Glowing brackets around a panel: good. A glow that makes the text inside hard to read: cut it.
- **Read-first.** This displays the vault. It does not reimplement Claude Code's slash commands. Light writes only (inbox, checkoffs).
- **Append-only on all writes.** It's a synced folder. Overwrites destroy data on every device.
- **No over-engineering the backend.** It reads files and appends to files. No database.

When you're done, tell me:
- Whether operator mode is genuinely good on its own — would I be happy if theater mode didn't exist?
- The one place theater mode's animation came closest to hurting readability, and how you pulled it back.
- One thing from the movie UI you deliberately did NOT build because there was no way to do it without wrecking usability.
