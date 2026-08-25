# Brand tokens — documented vs what actually ships

> Measured 2026-08-22 from a running `alt-ego-app.html` (`?demo=1`), reading
> `getComputedStyle(document.documentElement)` and grepping the source.
> **The values this lane has been reasoning with are not the values in the app.**

## The drift

| token | this lane said | app ships | Δhue | note |
|---|---|---|---|---|
| aurora / violet | `#9d8cff` | **`#9D7FFF`** | 5° | close; more saturated |
| aether / cyan | `#67d3ea` | **`#6FE2FF`** | 2° | close; brighter |
| solar / gold | `#dcb26f` | **`#E8B84B`** | 5° | noticeably more saturated (+18) |
| void | `#06070b` | **`#050510`** | 12° | ships **violet-tinted**, not neutral |
| obsidian | `#0a0c14` | **`#0E0F2A`** | 10° | distinctly blue-violet |
| graphite | `#12141d` | **`#14162E`** | — | blue-violet |
| astral | `#262a36` | **`#2A2D45`** | — | blue-violet |
| **pearl** | `#f3f0e9` | **`#EDEAF7`** | **148°** | **warm cream vs cool lavender-white** |
| fog | `#8b8d98` | **`#8E8FAB`** | 7° | |

Also: the app does **not** name its accents `--aurora / --aether / --solar`.
The real names are `--violet`, `--violet-deep`, `--cyan`, `--gold`, plus
`--brand-violet` and `--brand-violet-glow`. There is no `--aurora` in the app.

## Why it matters

1. **`pearl` is inverted.** The lane assumed a warm cream text colour; the app
   ships a cool lavender white. Any decision made on "warm serif on warm cream"
   was made against a surface that does not exist. The type measurements in
   `type-decision.md` were run on `#f3f0e9` on `#06070b` — the *contrast* ratio
   is close enough that the Fraunces conclusion survives, but the warmth
   rationale does not.
2. **The ground is violet, not black.** Every neutral ships blue-violet-tinted.
   The archetype portraits are being generated on *pure neutral black*, so they
   will sit slightly cooler and deader than the surface they land on. Worth a
   grade pass before they ship.
3. **The platability gate checks hue against hexes the app does not use.** The
   deltas are small (2–5°) against a 40° tolerance, so no past verdict flips —
   but the constant should be corrected so it stays true.

## Action

- [ ] Point `platability-gate.py` ACCENTS at `#9D7FFF / #6FE2FF / #E8B84B`.
- [ ] Correct the palette row in `principles.md` and gate 4 in `art-spec.md`.
- [ ] Decide which `pearl` is canonical — the app's cool white, or the warm
      cream the lane assumed. This is a brand call, not a bug to silently patch.
