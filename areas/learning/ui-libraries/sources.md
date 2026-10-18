# UI Libraries — sources

> Per-library sources live at the bottom of each reference file
> (`.claude/skills/ui-libraries/references/<slug>.md`, `## Sources`), and only
> URLs that were actually fetched are listed there. This file records the
> source *policy* and the cross-cutting findings about where good evidence is.

## Where the evidence is (ranked)

1. **The npm registry and published package files.** This is the ground truth for
   version, license field, peer ranges and token values. Fluent 2's tokens were
   resolved from `@fluentui/tokens` with Node. Material 3's hexes were generated
   by running `@material/material-color-utilities`. Both are better than any doc
   page. Check: `curl -s https://registry.npmjs.org/<pkg>/latest`.
2. **The repo's LICENSE file and source**, over the npm `license` field. HeroUI's
   npm metadata still says MIT, but its repo LICENSE is Apache-2.0 (since 3.0.3).
   coss ui is MIT in two folders and AGPL-3.0 everywhere else.
3. **The author's own writing** for craft numbers (emilkowal.ski for Sonner/Vaul).
   Where the article and current source disagree, source wins. Vaul's article
   predates its switch to keyframes for open/close.
4. **Official docs sites.** Good for structure and names. Weak for values: Geist
   publishes no color values at all, Fluent publishes no acrylic numbers, and
   m3.material.io is JS-rendered and returns little to a fetch.

## Deliberately not used

"Best UI libraries 2026" listicles and component-gallery aggregators. They lag
ownership changes (Origin UI → coss ui, Tremor → Vercel, Vaul unmaintained) by
months, and those changes are exactly the facts this lane exists to get right.
