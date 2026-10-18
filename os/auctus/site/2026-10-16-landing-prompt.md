# Landing page prompt, tailored to Auctus (2026-10-16, v2)

Kenneth's rough prompt, run through `jarvis-voice/prompt-optimizer/prompt-optimizer.md`. Use the **Optimized** version. The Ultra-Compressed version is kept for reference only, because compression strips the constraints this page depends on: no fake clients, the palette rules and the email address.

v2 (same day, Kenneth's correction): Auctus is a **growth operator**, not an "automations and websites" agency. The colors from the logo and from the previous landing page must be in the palette.

## v5 (2026-10-18, Kenneth, same day): v4 is REVERTED

Kenneth: "i feel the cream takes away from what i'm trying to say, switch it back to how it was previous". **The landing page is dark. The only cream section is the closing call-to-action** (v3 rule: at most one Paper section, the close). Site revert commit `1f62b28`. Do not reintroduce cream bands without Kenneth asking.

The Free bar must **always move on its own**, including under prefers-reduced-motion, where the swap is instant and the pause button stays (`337e4bd`).

The two v4 sections below are kept for the record only and are SUPERSEDED.

## v4 override (2026-10-18, SUPERSEDED by v5, Kenneth: "I like the cream page on the bottom, add more of it on the landing page so there is more life to the pages")

v3 capped Paper at one section. **Lift that cap.** The page alternates Ink and Paper bands to give it rhythm.
- Paper sections use **Ink type** and **Ledger Green `#0D6F3F`** as their accent (5.06:1 on Paper). **Signal Green never sits on Paper.**
- The hero stays Ink. The booking band stays Ink (the Calendly embed is dark-tuned).
- Every Ink↔Paper seam is designed (no muddy hairline). Contrast is re-measured.
- The free-resources rotating bar above the nav stays (added 10-18).

## v4 override (2026-10-18, Kenneth: "I like the cream page on the bottom, add more of it on the landing page so there is more life")

The page now runs in chapters: Ink hero → **Paper** "What I install" → Ink "How it works" → **Paper** "Where I work" → Ink (newsletter, booking, who you'll talk to) → **Paper** FAQ + close. The footer stays Ink.

This replaces v3's rule of at most one Paper section. On Paper, type is Ink, the accent is Ledger Green `#0D6F3F`, and CTAs are an Ink fill with Paper text. Signal Green never sits on Paper. The hero and the booking band stay Ink. Built in site commit `6a4e63b`; details in `os/auctus/site/masterpiece/CHANGELOG.md` v6.

## v3 override (2026-10-16, Kenneth: "I want the color schemes of the old website but make it pop more")

The grey/blue palette is **retired**. Return to the old site's dark scheme (from `article.css` at 18aa6d4) and turn up the energy. **Where this section conflicts with the v2 palette table and "Aesthetic" notes below, this section wins.** Everything else in v2 still binds: positioning, sections, hard constraints and acceptance.

| Role | Hex | Use |
|---|---|---|
| Ground | Ink `#0D0D0B` | Page background |
| Elevation | `#15140F` / `#1D1C16` | Cards and alternate bands |
| Rule | `#2A2823` | Hairlines |
| Type | Cream `#ECE7DA` | Headlines and body (15.8:1) |
| Secondary type | `#B4B09F` / `#8A8778` | Must measure ≥4.5:1 wherever used |
| Accent | Signal Green `#16B36A` | Key words in headlines, CTAs, numbers, rules, focus rings (7.1:1 on Ink) |
| Accent hover | `#1ABC6F` | Hover state of the accent |
| Light section, optional | Paper `#ECE7DA` ground with Ink type | At most one section. Its accent is Ledger Green `#0D6F3F`; Signal Green never sits on Paper |

**"Pop", made concrete:**
- Bigger, tighter display type (Fraunces) with green-italic emphasis on the outcome words.
- One restrained green radial glow behind the hero. This is the only decorative gradient on the page.
- A luminous primary CTA: solid Signal Green, Ink text, soft glow on hover.
- Large green mono numerals for the price and step numbers.
- Cards lift from Ink to the elevation tones and show green hairline borders on hover.
- A green scroll-progress line.
- Higher contrast between sections.

What stays out: images, more than one accent hue, and any motion that ignores `prefers-reduced-motion`.

## Optimized Prompt

Rebuild the homepage of auctussystemsops.com (Auctus Systems & Ops) as one self-contained `index.html`. Keep the repo conventions: no build step, Vercel static, and the existing `/book`, `/newsletter`, `/overview` and `/portal` routes.

**Positioning.** Kenneth is a **growth operator**. Auctus installs AI workflows, automations and proprietary software into owner-run businesses for two outcomes: **cut cost and time**, and **grow the top line**. Lead with those outcomes and the operator stance (embedded, accountable for the number), not with deliverables.
- Never use the words "website" or "web design" anywhere on the page.
- Never position Auctus as "an automation agency". "Automations" may appear only as one item in the capability list, next to AI workflows and proprietary software. It must never appear in the headline, the subhead or the meta title.

**Market.** Any industry, anywhere in the US. The Tri-State (NY, NJ, CT) is the primary market: say so plainly, and offer in-person work there. Everyone else is served remotely.

**Offer path.** A free 20-minute call (Friday or Saturday), then the $2,499 Diagnostic, credited toward the build. State the price once.

**Palette.** The palette is the brand colors plus Kenneth's grey and blue. Every role below is fixed, and each contrast figure was measured.

| Role | Hex | Source | Use |
|---|---|---|---|
| Canvas | `#E9EBEE` cool grey | Kenneth's call | Page background |
| Type | `#0B2A5B` deep blue | Kenneth's call | Headlines and body (11.8:1 on grey) |
| Link / secondary accent | `#1F5FD6` blue | Kenneth's call | Links and secondary CTAs (4.8:1 on grey, AA) |
| Brand green, light ground | `#0D6F3F` Ledger Green | Logo green darkened for AA | Kickers, the primary CTA fill (white text), rules (5.2:1 on grey) |
| Ink band | `#0D0D0B` Ink | Previous landing page | One or two full-bleed dark sections (the calendar and the newsletter) |
| Paper | `#ECE7DA` | Logo and previous landing page | Type on Ink (15.8:1) |
| Signal Green | `#16B36A` | Logo | **Only on Ink** (7.1:1). Never on grey or paper, where it scores 2.3:1 and fails |

The logo (`/logo.svg`, Signal Green on Paper) sits in the nav and on an Ink tile. The look is typographic and editorial: Fraunces for the headline (already live), Instrument Sans for body, JetBrains Mono for small labels. Use generous whitespace and thin rules. No stock photos, no illustrations, no decorative gradients. Calm motion only, and respect `prefers-reduced-motion`. Match the restraint and spacing of graceful-launch-smart-drop.base44.app without copying its copy or layout.

**Sections, in order.**
1. Nav: logo, Newsletter, Book a call.
2. Hero: an outcome headline (time and money back, top line up), one sentence naming the growth-operator stance, a primary CTA (book the free call) and a secondary CTA (read The Bottleneck).
3. What we install: AI workflows, automations, proprietary software, each tied to the outcome it moves (cost, time, revenue).
4. How it works: free call, then Diagnostic, then build, then run.
5. Where we work: Tri-State in person, nationwide remote.
6. **The Bottleneck** newsletter, on Ink: the latest *published* issues from `/newsletter/` plus a subscribe action.
7. Booking calendar, on Ink: keep the existing embed and the UTM / `?via=` passthrough.
8. Footer: kenneth@auctussystemsops.com, the domain and the year.

**Hard constraints.**
- The contact email everywhere, including the JSON-LD, is `kenneth@auctussystemsops.com`.
- No implied clients, results, testimonials or case studies. Every number must be checkable. Auctus has zero paying clients today.
- Text contrast meets WCAG AA. The page works at 375px with no horizontal scroll.
- The canonical, OG tags and JSON-LD `@id`s (`/#org`, `/#kenneth`, `/#site`) stay unchanged.

**Acceptance.**
- The page renders through `serve.py` and every link resolves.
- $2,499 is the price everywhere.
- No gmail address remains, and the word "website" appears nowhere in the visible copy or meta.
- The work is on a branch and is not pushed until Kenneth says so.

## Ultra-Compressed Prompt

Auctus homepage, static index.html. Growth operator: AI workflows, automations, proprietary software that cut cost/time and grow top line. Never say "website"; "automations" only in the capability list. Any industry, US-wide, Tri-State primary/in person. Grey #E9EBEE canvas, blue #0B2A5B type, Ledger Green #0D6F3F accent; Ink #0D0D0B bands with Paper type + Signal Green #16B36A (Ink only). Hero, install, how, where, Bottleneck + subscribe, calendar, footer kenneth@auctussystemsops.com. No fake proof. AA, 375px. Branch only.

## What I Interpreted

- "I don't want to see automations or website" was read as: the page is never framed as an automations or website shop. "Website" is gone completely. "Automations" stays only as one item in the list, because Kenneth named it among the things he provides.
- "Colors from the logo and the landing page before" was read as: keep the brand greens, Ink and Paper alongside the new grey and blue rather than replacing them.
- "Top line" means revenue growth. That is the second outcome next to cost and time saved.

## Missing Context

None blocking. Signal Green is restricted to Ink sections because it fails contrast on both light grounds.

## Token-Saving Strategy

I replaced vibe words with fixed hex roles and measured ratios, and named each constraint once. I also pointed the builder at existing routes, fonts and assets, so it edits rather than re-scaffolds.
