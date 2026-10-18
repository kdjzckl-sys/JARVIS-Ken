---
title: Recipe verification harness
type: concept
created: 2026-10-18
last_updated: 2026-10-18
sources: [2026-10-18-vision-ui-libraries-knowledge-base]
tags: [ui-libraries, testing, accessibility, wcag, verification]
status: stub
---

# Recipe verification harness

What the tooling in `.claude/skills/ui-libraries/` does, from (2026-10-18-vision-ui-libraries-knowledge-base).

**`run.mjs`** runs each of the 18 vanilla recipes in [[playwright]] 1.62.1 on Chromium 151 and WebKit 26.5, with and without reduced motion, and under a `--floor` iOS 15.0 simulation. It checks the APG keyboard contract, 48px targets, focus rings (WCAG 2.4.7) and field contrast (1.4.11). [[axe-core]] 4.14 alone would miss these: it has no rules for 1.4.10, 1.4.11, 1.4.13, 2.4.7, 2.4.11 or 2.5.7. First run: 12 real defects in 10 recipes the agents wrote blind, including field borders at 1.27–2.22:1 against the 3:1 minimum, slider thumbs with no focus ring, and a segmented-control ring missing only in WebKit. The two-engine run also showed WebKit does not focus a `<button>` on click, so `<dialog>` focus restore lands on `<body>`.

**`mutate.mjs`** breaks each recipe on purpose to prove its own test plan catches it: 26 of 27 mutants caught; the one gap was closed.

**`tools/bcd.py`** looks up engine versions against [[mdn-browser-compat-data]] 8.1.6; JARVIS re-checked 23 by hand, all matched.

**What it does not prove.** No recipe ran on a physical iPhone or Android phone. The floor simulation removes APIs and drops 15.4+ selectors; it does not reproduce old-engine bugs ([[ios-deployment-floor]]). About 430 inline UNVERIFIED marks remain, mostly device-only (VoiceOver/TalkBack wording, WKWebView scroll lock, Capacitor keyboard modes).

## Connections

- [[jarvis]] — hosts the tools and the skill (entity)
- [[alt-ego]] — the app the recipes are built for (entity)
- [[playwright]] · [[axe-core]] · [[mdn-browser-compat-data]] · [[ui-library-layers]] · [[2026-10-18-vision-ui-libraries-knowledge-base]]
