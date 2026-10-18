# Linear (studied product) — dense, dark-first, keyboard-driven issue tracker whose themes are generated from three inputs

> Studied 2026-10-16 · evidence: Linear's own writing (the UI-redesign post on linear.app/now), the public marketing site's shipped CSS (48 stylesheets pulled with curl from the linear.app homepage), public docs (/docs/select-issues, /docs/start-guide) · **No public design system.** Token values below are extracted from `static.linear.app/web/_next/static/css/layout.TfwOB7lY.css` (576 custom properties, the token root) plus `CWOpLCCY.css`, `CNiZpoOa.css`, `BNdf6sgA.css`, `B6ktxgTN.css`, `Cidbg-cz.css`. Hashed filenames rotate on every deploy. **Caveat that governs everything:** this is the *marketing site's* CSS, not the logged-in app's. Where a value is assumed to also hold in the app, it is marked INFERRED.

## What makes it feel the way it does

**Density by subtraction, not by shrinking.** Linear's redesign post says the team "adjusted the sidebar, tabs, headers, and panels to reduce visual noise, maintain visual alignment, and increase the hierarchy and density of navigation elements" (redesign post). The density comes from removing chrome rather than from cutting font size. Body text is still 15px (`--text-regular-size: .9375rem`), and the smallest working sizes are 13px (`--text-mini`) and 12px (`--text-micro`).

**The "inverted L".** The post names "this inverted L-shape. It's the global chrome of the application that controls the content in the main view". That means the sidebar plus the top header, with content filling the rest. Most of the polish budget went into aligning labels, icons and buttons on "this tiny surface". The post calls this something "you'll feel after a few minutes of using the app."

**Restraint in color.** The team reached a "more neutral and timeless appearance" by "limiting how much chrome (blue in our case) was used in the calculations applied to our color system", and it raised contrast by making "text and neutral icons darker in light mode and lighter in dark mode" (redesign post). Karri "mostly worked with opacities of black and white" during exploration (redesign post). The shipped CSS shows the same thing: `--color-bg-translucent: #ffffff0d`, `--color-border-translucent: #ffffff0d`, and `--color-border-translucent-strong: #ffffff14`.

**Elevation from lightness first, shadow second.** In `:root`, `--shadow-tiny/low/medium/high` all resolve to `--shadow-none`, and each theme opts in. The `[data-theme=dark]` and `glass` scopes set low `0 2px 4px #0000001a`, medium `0 4px 24px #0003` and high `0 7px 32px #00000059`; tiny is not overridden there, so it stays none. The `[data-theme=light]` scope sets tiny `0 1px 1px #00000017`, low `0 1px 4px -1px #00000017`, medium `0 3px 12px #00000017` and high `0 7px 24px #0000000f`. Dark shadows are about 4× heavier in alpha because they have to read against near-black. The resting depth is carried by four background levels about 1–2 L-points apart. `--shadow-stack-low` is a 5-layer hairline stack with alphas from `#00000003` to `#00000014`, plus an `inset 0 -1px 1px #0000001c` variant.

**Speed you can see in the CSS.** Hover highlights come in instantly and fade out: `--speed-highlightFadeIn: 0s` and `--speed-highlightFadeOut: .15s`. The general speeds are `--speed-quickTransition: .1s` and `--speed-regularTransition: .25s`. The most common shipped transition is `background .16s var(--ease-out-quad), color .16s var(--ease-out-quad)`. Nothing that appears in response to input waits on an ease-in.

## Theme model

**How Linear describes it** (redesign post, quoted): custom themes were rebuilt "using the LCH color space instead of HSL. LCH has the benefit that it's perpetually [sic: perceptually] uniform, meaning a red and a yellow color with lightness 50 will appear roughly equally light". With the refresh, "instead of having to define 98 specific variables for each theme, we defined three: base color, accent color, and contrast." Contrast "defines how contrasty a theme should be. This allows us to automatically include super high-contrast themes" (the post compares contrast 30 against 100). LCH also "allowed us to deal with different elevations for our surfaces (e.g. background, foreground, panels, dialogs, and modals)." The post does not publish the generator itself. Its internals are not public, and the recipe below is clean-room.

**LCH in shipped CSS (confirmed):** `--color-selection-bg: color-mix(in lch, var(--color-brand-bg), black 10%)` and `--color-selection-dim: color-mix(in lch, var(--color-brand-bg), transparent 80%)`.

**Theme scopes (confirmed selectors):** `[data-theme=dark]`, `[data-theme=light]`, `[data-theme=glass]` in layout CSS, plus `prefers-reduced-motion: reduce` / `no-preference` branches in at least 4 files. `--color-bg-primary` takes 3 values: `#08090a`, `#fff`, `#000212`. Mapping `#000212` to the glass scope is INFERRED.

| Role (marketing token) | Dark | Light |
|---|---|---|
| bg level 0 / 1 / 2 / 3 | `#08090a` / `#0f1011` / `#141516` / `#191a1b` | `#fff` / `#f8f8f8` / `#f4f4f4` / `#f0f0f0` |
| bg secondary / tertiary / quaternary | `#1c1c1f` / `#232326` / `#28282c` | not checked |
| bg panel | `#0f1011` (`[data-theme=dark]`); `#161718` component-scoped in `CWOpLCCY.css` | — |
| line primary / secondary / tertiary / quaternary | `#37393a` / `#202122` / `#18191a` / `#141515` | — |
| border primary / secondary / tertiary | `#23252a` / `#34343a` / `#3e3e44` | `#e9e8ea` (primary) |
| text primary / secondary / tertiary / quaternary | `#f7f8f8` / `#d0d6e0` / `#8a8f98` / `#62666d` | `#282a30` / — / `#6f6e77` / — |
| accent / hover / tint | `#7170ff` / `#828fff` / `#18182f` | — |
| brand bg / indigo · focus ring | `#5e6ad2` · `2px solid indigo, offset 2px` | — |
| status hues | blue `#4ea7fc` red `#eb5757` green `#27a644` orange `#fc7840` yellow `#f0bf00` teal `#00b8cc` | — |

What the table shows: the text ramp is four steps, each one a clear L drop. Surfaces step about 2% in lightness. The accent is the only saturated thing on screen, and its tint is the accent hue at very low L and chroma.

## Type, spacing, radius, elevation, motion

- **Families** (layout CSS): `--font-regular: "Inter Variable", "SF Pro Display", -apple-system, …`, `--font-monospace: "Berkeley Mono", ui-monospace, "SF Mono", Menlo`, `--font-serif-display: "Tiempos Headline", …`. The post says they adopted "Inter Display … [for] headings … and kept using regular Inter for the rest." Berkeley Mono and Tiempos are commercial fonts; do not ship them. Use Inter (OFL) and Geist Mono or JetBrains Mono (OFL).
- **Off-grid variable weights:** `--font-weight-normal: 400`, `medium: 510`, `semibold: 590`, `bold: 680`, `light: 300`. These only work with a variable font. `--font-settings: "cv01","ss03"` sets Inter's alternate glyphs, and `--font-variations: "opsz" auto`.
- **Text scale** (size / line-height / tracking): tiny 10px/1.5/-.015em · micro 12px/1.4/0 · mini 13px/1.5/-.01em · small 14px/(21/14)/-.013em · regular 15px/1.6/-.011em · large 17px/1.6/0. Titles 1–9: 17, 20, 24, 32, 40, 48, 56, 64, 72px, all at weight 590. Tracking is -.012em up to 24px and -.022em from 32px. Line-height tightens from 1.4 down to 1.0.
- **Radius:** `4, 6, 8, 12, 16, 24, 32px`, `--radius-rounded: 9999px`, `--radius-circle: 50%`. Which radius goes on which control in the app is UNVERIFIED.
- **Layout:** `--header-height: 57px`, `--header-blur: 20px`, `--page-max-width: 1024px`, `--page-padding-inline: 24px`, `--page-padding-block: 64px`, safe-area aware: `--page-padding-left: max(env(safe-area-inset-left), var(--page-padding-inline))`.
- **Z-index ladder** (worth stealing whole): layer-1/2/3 = 1/2/3, footer 50, scrollbar 75, header 100, overlay 500, popover 600, **command-menu 650**, dialog-overlay 699, dialog 700, toasts 800, tooltip 1100, context-menu 1200, skip-nav 5000, max 10000.
- **Easings:** the full Penner set is declared as cubic-beziers, for example `--ease-out-quad: cubic-bezier(.25,.46,.45,.94)`, `--ease-out-quint: (.23,1,.32,1)`, `--ease-out-expo: (.19,1,.22,1)`, `--ease-in-out-cubic: (.645,.045,.355,1)`. Shipped usage is overwhelmingly `ease-out-quad` at .1–.16s. A sheet/drawer uses `transform .5s cubic-bezier(.32,.72,0,1)`, the same curve Vaul uses (see `emil-kowalski-libs.md`).
- **Scrollbars:** `--scrollbar-color: #ffffff1a`, hover `#fff3`, active `#fff6`, size 12px growing to an active 10px thumb with a 5px gap (`Cidbg-cz.css`).

## Interaction model

**Confirmed from docs (/docs/select-issues):** "Highlighting or selecting one issue both allow you to take actions on the issue using keyboard shortcuts, the command menu, or right-click". The grammar is **target, then verb**. Use `J`/`K` to move through the list and `X` to select. Hold `Shift` with `↑`/`↓` to extend the range. `Cmd/Ctrl A` selects all, and docs advise filtering first. `Esc` clears. `Cmd/Ctrl K` opens "the command bar" on the selection. The docs give a worked example of bulk priority change: "filter to `no priority` issues and then used `Cmd/Ctrl` `A` then `P`." One action is reachable three ways: single key, command menu, or context menu. "Common bulk actions will show up at the bottom" (a bulk toolbar).

**Even the marketing site wires shortcuts accessibly:** the video player controls carry `aria-keyshortcuts="k"`, `"m"`, `"f"` and `"Shift+. Shift+,"`, with matching `aria-label="Play (keyboard shortcut k)"`. They are rendered by Base UI (`data-base-ui-tooltip-trigger` attributes; see `base-ui.md`).

**UNVERIFIED this session** (not fetched; /docs/keyboard-shortcuts, /docs/command-menu and /docs/offline all returned 404): the `G`-then-letter navigation sequences (for example G then I for Inbox), `?` for the shortcut sheet, `C` for create. The local-first sync engine is also unverified: Linear's CTO has described publicly how the client keeps a local object store in IndexedDB, applies mutations optimistically, and reconciles over a socket. Treat this as INFERRED architecture, not quoted fact. The UX consequence (no spinners on edits) is visible to any user.

## Replicate without the dependency

Clean-room code. The values are original and not Linear's hex, and the structure follows the public description. Pair this with `cmdk` for the menu (see `emil-kowalski-libs.md`) and do not rebuild the menu itself.

**1. A three-input theme generator (OKLCH, the modern successor to LCH).** It emits the whole token set from `base`, `accent` and `contrast`, in either direction.

```js
// theme.js. base/accent = [L 0..1, C, H°]; contrast 0..100
export function generateTheme({ base = [0.16, 0.006, 265], accent = [0.62, 0.19, 278], contrast = 50 } = {}) {
  const [bl, bc, bh] = base, [al, ac, ah] = accent;
  const dark = bl < 0.5, dir = dark ? 1 : -1, k = Math.min(100, Math.max(0, contrast)) / 100;
  const L = (l) => Math.min(0.99, Math.max(0.03, l)).toFixed(3);
  const ok = (l, c, h, a) => `oklch(${L(l)} ${c.toFixed(3)} ${h.toFixed(1)}${a == null ? '' : ' / ' + a})`;
  const v = {};
  const surf = 0.012 + 0.018 * k;                       // elevation step: more contrast, wider steps
  for (let i = 0; i < 4; i++) v[`--bg-${i}`] = ok(bl + dir * surf * i, bc * (1 - 0.15 * i), bh); // less chroma as it rises
  v['--line-subtle'] = ok(bl + dir * (0.05 + 0.05 * k), bc, bh);
  v['--line'] = ok(bl + dir * (0.09 + 0.08 * k), bc, bh);
  const far = dark ? 0.97 : 0.2, span = Math.abs(far - bl), squeeze = 1.15 - 0.4 * k;
  [0, 0.18, 0.42, 0.58].forEach((s, i) => (v[`--fg-${i + 1}`] = ok(far - dir * span * s * squeeze, Math.min(bc * 2, 0.02), bh)));
  v['--accent'] = ok(al, ac, ah);
  v['--accent-hover'] = ok(al + dir * 0.06, ac, ah);
  v['--accent-tint'] = ok(bl + dir * 0.035, ac * 0.3, ah);
  v['--accent-fg'] = al > 0.7 ? 'oklch(0.2 0 0)' : 'oklch(0.99 0 0)';
  v['--selection'] = `color-mix(in oklch, ${v['--accent']}, transparent 78%)`;
  v['--focus-ring'] = v['--accent'];
  return v;
}
export const applyTheme = (vars, el = document.documentElement) =>
  Object.entries(vars).forEach(([name, val]) => el.style.setProperty(name, val));
// applyTheme(generateTheme());                                  dark
// applyTheme(generateTheme({ base: [0.99, 0.002, 265] }));     light
// applyTheme(generateTheme({ contrast: 100 }));                high-contrast, free
```

**2. A static dark token block in the same spirit** (Tailwind v4 `@theme`, original values):

```css
@theme {
  --color-bg-0: oklch(0.155 0.005 265); --color-bg-1: oklch(0.178 0.005 265);
  --color-bg-2: oklch(0.2 0.004 265);   --color-bg-3: oklch(0.222 0.004 265);
  --color-line: oklch(1 0 0 / 0.08);    --color-line-subtle: oklch(1 0 0 / 0.05);
  --color-fg-1: oklch(0.97 0.004 265);  --color-fg-2: oklch(0.85 0.01 265);
  --color-fg-3: oklch(0.65 0.012 265);  --color-fg-4: oklch(0.5 0.01 265);
  --color-accent: oklch(0.64 0.17 250); /* NOT indigo; pick your own hue */
  --font-sans: "Inter Variable", system-ui, sans-serif;
  --text-sm: 0.8125rem; --text-sm--line-height: 1.5; --text-base: 0.9375rem; --text-base--line-height: 1.6;
  --radius-sm: 4px; --radius-md: 6px; --radius-lg: 8px; --radius-xl: 12px;
  --ease-out-quad: cubic-bezier(.25,.46,.45,.94);
}
.row { transition: background-color .15s var(--ease-out-quad); }
.row:hover { background: var(--color-bg-2); transition-duration: 0s; } /* instant in, fade out */
@media (prefers-reduced-motion: reduce) { * { transition-duration: 0s !important; } }
```

**3. A keyboard grammar layer in vanilla JS**, covering single keys, `g i`-style sequences, `mod+k`, input-safe handling, and `aria-keyshortcuts`:

```js
export function createKeymap({ timeout = 800 } = {}) {
  const map = new Map(); let pending = null, timer = 0;
  const typing = (t) => t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName));
  const norm = (e) => {
    let key = e.key.length === 1 ? e.key.toLowerCase() : e.key;
    if (e.shiftKey && (/^[a-z]$/.test(key) || key.startsWith('Arrow'))) key = 'shift+' + key;
    return (e.metaKey || e.ctrlKey ? 'mod+' : '') + (e.altKey ? 'alt+' : '') + key;
  };
  const run = (combo, e) => { e.preventDefault(); map.get(combo).fn(e); };
  function onKey(e) {
    if (e.defaultPrevented || e.isComposing) return;
    const key = norm(e);
    if (typing(e.target) && !key.startsWith('mod+') && key !== 'Escape') return;
    clearTimeout(timer);
    const combo = pending ? `${pending} ${key}` : key; pending = null;
    if (map.has(combo)) return run(combo, e);
    if ([...map.keys()].some((b) => b.startsWith(combo + ' '))) {
      pending = combo; e.preventDefault(); timer = setTimeout(() => (pending = null), timeout); return;
    }
    if (combo !== key && map.has(key)) run(key, e);            // broken sequence falls back to single key
  }
  window.addEventListener('keydown', onKey);
  return {
    bind(combo, fn, { label = combo, el } = {}) {
      map.set(combo, { fn, label });
      if (el && !combo.includes(' ')) el.setAttribute('aria-keyshortcuts',
        combo.replace('mod+', navigator.platform.startsWith('Mac') ? 'Meta+' : 'Control+').replace('shift+', 'Shift+'));
      return () => map.delete(combo);
    },
    list: () => [...map].map(([combo, { label }]) => ({ combo, label })), // feed a "?" cheat sheet
    destroy: () => window.removeEventListener('keydown', onKey),
  };
}
// const keys = createKeymap();
// keys.bind('j', next); keys.bind('k', prev); keys.bind('x', toggleSelect);
// keys.bind('shift+ArrowDown', extend); keys.bind('Escape', clearSel);
// keys.bind('mod+k', openCommandMenu, { label: 'Command menu', el: cmdBtn });
// keys.bind('g i', () => go('/inbox'), { label: 'Go to inbox' });
```

## What transfers to Kenneth's surfaces

- **Cockpits (/dash, /os, :3037–:3043, Next + Tailwind v4, dark).** Take the four-level surface ladder with hairline `oklch(1 0 0 / .05–.08)` borders, no shadow on in-page cards (root default none), and the heavy dark shadows (`0 4px 24px` / `0 7px 32px` at 20–35% black) reserved for popovers and dialogs. Set body text to 13px (`mini`) in dense tables and 15px for prose. Adopt the z-index ladder verbatim in naming so the command menu (650) always sits under dialogs (700). Use one `generateTheme()` per OS, varying only the accent hue: TORQUE, PRISM, OUTCRY, ANVIL and BALLAST each get an accent, with identical base and contrast, so they read as one family. Give all hovers 0s in and .15s out.
- **Wall Street OS (M&A SaaS).** This is the highest-value transfer. Apply the target-then-verb grammar to the deal book: `j/k` through deals, `x` to select, `shift+↓` to extend, `mod+a` after a filter, then one letter for the verb (stage, owner, priority) with the same action mirrored in ⌘K and the right-click menu. Add the bottom bulk-action bar for selections over 1. Use optimistic writes with rollback on error, so a stage change never shows a spinner. Ship the contrast knob as a real accessibility setting, since analysts run long sessions.
- **Alt. Ego (vanilla HTML, Capacitor).** The keyboard layer does not transfer to touch, so skip it. What transfers is the theme generator, which is plain JS that emits CSS variables. Use it to derive the ratified violet/cyan/gold accents per world over a single base, plus a free high-contrast mode. Also take the instant-in/fade-out press feedback and the safe-area `max(env(...), pad)` pattern (see `webview-ui`). Do not take the density: phone targets stay ≥44px.
- **Don't:** use indigo `#5e6ad2`/`#7170ff` as the accent, or pair near-black `#08090a` with Inter at 510/590 and a glass header. That combination is the recognizable Linear look. Learn the system, keep your own hue and wordmark.

## Sources (URLs actually fetched, 2026-10-16)

- https://linear.app (homepage HTML: 48 stylesheet links and the `aria-keyshortcuts` video controls)
- https://static.linear.app/web/_next/static/css/layout.TfwOB7lY.css (token root), plus `CWOpLCCY.css`, `CNiZpoOa.css`, `BNdf6sgA.css`, `B6ktxgTN.css`, `Cidbg-cz.css`, `DXpOFAO4.css`, `GlobalSidePanel.cAFbFP1F.css` and 40 others under the same path
- https://linear.app/now/how-we-redesigned-the-linear-ui (LCH, base/accent/contrast, 98 variables, inverted L, Inter Display)
- https://linear.app/docs · https://linear.app/docs/select-issues · https://linear.app/docs/start-guide
- Returned 404: /docs/keyboard-shortcuts, /docs/command-menu, /docs/offline
