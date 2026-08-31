# App UI — run log

> One entry per session, appended newest-last.

## 2026-08-30 — lane opened, and its first measurement indicts today's own work

Opened alongside `mobile-shipping/`. The split: that lane is *getting the app
into a store*, this lane is *what any phone app owes its user*. Neither is
`altego-ui`, which owns what Alt. Ego specifically should look like.

### The premise, verified rather than assumed

A WebView is not a browser tab, and the differences cluster exactly where a
designer touches last:

- **`env(safe-area-inset-*)` reports `0px` on Chromium WebView below 140.** Not
  an error — zero. **The `env()` fallback does not save you**, because the
  variable is *defined*, just wrong, so the fallback never fires. A defaulted
  `env()` reads as defensive and is not.
- **The keyboard's bottom inset is not reported correctly**, with a fix slated
  for Chromium 144. Every bottom-anchored text input is exposed.
- **Two viewports** — layout and visual. `100vh` is the layout one. Anything
  pinned to the bottom of what the user can *see* needs the visual viewport.

Alt. Ego uses `env(safe-area-inset-*)` in **6 places**, including the mobile tab
bar and the Brotherhood Roll's docked row built earlier today. On an affected
WebView both silently lose their safe-area term.

### The first audit, and it finds my own work

Wrote `touch-target-audit.js` and ran `auditAllScreens()` at **414 × 896** across
every world and sub-screen — 20+ surfaces, de-duplicated by selector.

**36 tappable elements are under 48px. All 36 are under 48px in HEIGHT.**

Worst offenders:

| where | size | what |
|---|---|---|
| `bro/house` | **15 × 15** | the commitment checkbox |
| `astra/field` | 26 × 26 | close `×` |
| `bro/house` | 66 × **17** | "Withdraw" |
| `bro/house` | 84 × **17** | "Submit proof" |
| `astra/reflect`, `higher/mentor` | 40 × 40 | mic buttons |
| `bro/roll` | 78 × **28** | **"Circle" / "House" scope tabs — built today** |
| `higher/library` | 172 × **13** | "Explore by archetype →" |

Two things worth saying plainly about that table.

**First: I shipped two of them this session.** The Roll's scope tabs are 28px
tall because I styled them as a square-cornered material detail and never
measured the box. The whole lane's stated rule — *measure the box, not the
render* — was violated by the person writing the rule, on the same day, which is
a fair indication of how easy it is.

**Second: the accountability board is the worst surface in the app**, and it is
the one where a mis-tap costs the most. A 17px-tall "Withdraw" sitting next to a
17px-tall "Submit proof" is not a cosmetic problem — those two actions mean
opposite things, and at 17px with a 10–14mm finger pad the user cannot reliably
choose between them. That is the finding, not the count.

### Why a single-screen audit would have missed it

Running the audit on the landing screen alone returns a handful. The app keeps
every sub-screen in the DOM and hides it, so `offsetParent` filtering is
mandatory and driving every screen is mandatory. **A single-screen audit
under-reports this app by roughly 5x.** Same shape as the accent-leak lesson
from earlier today: the tool's *unit* and the tool's *coverage* both have to be
checked before quoting its number.

### Not fixed, deliberately

Nothing was changed. 36 targets across four worlds is a design pass with real
regression surface, and it lands on surfaces (`astra/shadow`, `higher/library`)
that other work has settled. It goes in the queue, ranked, with the
accountability board first because that is where a mis-tap is destructive rather
than annoying.

Sources: [capacitor-community/safe-area](https://github.com/capacitor-community/safe-area) ·
[Android Developers — window insets in WebView](https://developer.android.com/develop/ui/views/layout/webapps/understand-window-insets) ·
[Material Design 3 — accessibility structure](https://m3.material.io/foundations/designing/structure) ·
[LogRocket — accessible touch target sizes](https://blog.logrocket.com/ux-design/all-accessible-touch-target-sizes/)
