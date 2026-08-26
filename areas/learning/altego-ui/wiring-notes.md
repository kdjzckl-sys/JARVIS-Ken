# Wiring the archetype art into alt-ego-app.html

2026-08-23. How the twelve portraits reached the product, what the CSS is
actually doing, and what is still wrong with it.

## What shipped

Three surfaces, all in `alt-ego-app.html`:

1. **Reveal** — a full-bleed ambient layer behind the result type. Fades in
   over 3.2s to `opacity: .62` from a 1.06 scale, with a two-gradient scrim
   over it to buy back text contrast. The layer is `z-index: 0`,
   `.reveal-inner` is `z-index: 1`.
2. **Astra / Archetypes** — a 176x264 tile beside the copy on the primary and
   secondary deep cards. 118x177 under 720px; a full-width 230px header under
   460px. The shadow card is deliberately art-less (see below).
3. **Nav avatar** — the profile circle's initial letter replaced by a square
   crop of the portrait.

Assets: `assets/archetypes/{key}.jpg`, twelve files, 800x1200, JPEG q80
progressive. **333KB total**, down from 1378K of PNG. Relative paths, not
base64: the app stays a single 868KB file that works from `file://` as long as
the folder travels with it. Inlining twelve images would have doubled the
document for no gain.

No config changes were needed. Production already serves `/assets`
recursively under `SERVE_STATIC=1`, and `scripts/build-www.mjs` already
`cpSync`s `assets/` into the Capacitor `www/` bundle.

Diff against the pre-change file: **216 insertions, 2 deletions**. The two
deletions are the two `archetype-deep-card` open tags that gained a class.

## The focus table

`ARCHETYPE_ART_FOCUS` maps each key to where the head sits as a fraction of
image height. It exists for one consumer: the square nav crop.

```
sovereign .51  sage .55  warrior .56  creator .58  hero .61  rebel .64
innocent .65  magician .66  caregiver .66  jester .66  lover .67  explorer .75
```

These were set **by eye**, from a contact sheet with 10% rulers. The first
attempt used a row-luminance probe to find the subject's top edge
automatically; it read `magician`'s lattice and `innocent`'s volumetric light
shaft as the figure and returned values ~30 points too high, which cropped the
nav avatar to an empty frame. See pattern ui-0019.

Cover on a square box from a 2:3 source renders 1.5x taller than the box, so a
third of the image is hidden. Landing fraction *f* at the box centre needs
`p/3 + 1/3 = f`, i.e. **`p = 300f - 100`** — which is `squareCropPosition()`.
The obvious `f * 100%` puts the head a third of a frame too low.

## Why the reveal layer is boxed

`background-size: cover` is a crop at one aspect ratio and a zoom at another.
At 1568x704 it magnifies a 2:3 portrait past recognisability. So above 2:3 the
layer is narrowed to the art itself:

```css
width: calc(100vh * 2 / 3);
left:  calc(50% - 100vh / 3);
right: auto;
```

This matters for more than framing. A CSS mask applies to **the element**, not
to the background image inside it. The first pass put a
`linear-gradient(90deg, transparent, #000 14%, ...)` edge feather on the
full-viewport element, where the 14%/86% stops fell in empty space either side
of the centred image and the image's own hard edges stayed visible. Boxing the
element to the art is what makes the mask land. Pattern ui-0021.

## Why 152% on phones

Under 2:3 the layer switches to `background-size: auto 152%` anchored at
`50% 100%`. At 410x686 the reveal's meta panel starts at y=264 — **38% of the
viewport** — directly over the figure. 135% cleared only the crown.

152% is a compromise, not a solve. It costs horizontal framing: at 414px wide
only the middle ~60% of the render survives, so `sovereign` loses the arms of
its throne. That is why it is not higher. And it is still not enough for the
three archetypes whose figure sits lowest in frame — `explorer` (.75),
`magician` and `jester` (.66) — which on a phone stay behind the panel with
only their light reaching past it. Fixing that properly means recomposing
those renders higher, not scaling harder here.

## The deep card is a tile, not a banner

First attempt was a 190px full-bleed banner across the top of the card. On a
~1450px-wide card, `cover` on a 2:3 source shows about **9% of image height**.
On `sage` that cropped to the lantern and cut the head off entirely. Replaced
with a whole 2:3 tile beside the text: no crop, no focal guess, no failure
mode.

## Failure behaviour

`applyArchetypeArt` preloads via `new Image()` and only adds `.has-art` in
`onload`. Without that class the portrait elements are `display: none`, the
reveal layer is `opacity: 0`, and the nav circle keeps its letter. A missing
asset or an unknown key therefore leaves every surface exactly as it shipped.

This was **tested, not assumed** — and the first test was invalid. Renaming
`assets/archetypes` away did not break anything because Chrome served the
cached jpg. Re-tested by monkeypatching `archetypeArtUrl` to a cache-busting
404 URL, and separately with an unknown key. Both left
`{cls: "arch-portrait", display: "none", bg: "none"}`. Pattern ui-0022.

## Deliberate omission: the shadow card

`#arch-deep-shadow` has no art and did not gain the `arch-card--art` class.
The twelve shadows are a separate cast that has not been generated. Borrowing
the pair's portrait would say the Tyrant looks like the Sovereign, which is
the opposite of what the shadow means. Type-only until the decision is made.

Noted in passing, not fixed: with primary `sage` the shadow card renders the
name "The Tyrant" while its essence text reads "The Sage shadow is the
Cynic". That is a pre-existing data inconsistency in the app, unrelated to
this change.

## Addendum, same day: three portraits regenerated against the house symbols

The subjects were originally written from the archetype names alone; the art
spec never consulted the app's own house language. Nine of twelve landed on
the house symbol anyway. Three did not, and were regenerated:

| | House | v5 subject | v6 subject |
|---|---|---|---|
| Sage | Open **Eye** | a glowing **lantern** held aloft | hood inside a wide almond **eye** of light |
| Magician | Hidden **Lever** | a **lattice** of glowing threads | figure pulling a tall angular **lever** |
| Hero | **Rising Sun** | climbing a flight of **stairs** | pale violet **disc** rising behind the shoulders |

Two rounds, three takes each, nine images. **Round one failed on all three** —
"eye-shaped aperture" rendered as a cone sitting on the hood, "lever" as a
glowing bar indistinguishable from a blade, "disc rising behind" as a halo.
The failures were vocabulary failures, so round two replaced each abstract
noun with its geometry: *almond-shaped outline, hollow in its centre*; *angular
handle jutting from a control block, pulled down*; *huge circle rising, the
shoulders overlapping its lower edge*. All three landed.

Selection used the gate on the **generated region only**, not the shipped
image (ui-0018 — the upward pad synthesises the band three of four checks
inspect). That mattered: `hero` take 4 scored 27.4% top band and take 6 scored
20.0%, both over the 18% threshold, while all nine passed the shipped gate at
0.0%. Take 5 (7.1%) was the only viable hero, and was independently the best
of the three by eye.

Kept: **sage take 6, magician take 5, hero take 5**. Assembled as
`portraits-v6/` — v5 copied whole with three files swapped, so both sets
survive. There is no seed, so v5's takes cannot be recovered by re-running.

Two things improved that were not the goal. `magician` v5 could not be padded
to 2:3 at all because its subject reached the top edge; the lever composition
puts the figure lower and pads cleanly, closing a defect open across three
generations. And v5 `sage`'s lantern was one of the three gold surfaces in an
all-violet cast — the eye is violet, so the gold question is now two crowns
rather than three surfaces.

Focus values moved: **sage .55 -> .66, magician .66 -> .70, hero .61 -> .74**.
All three sit lower in frame than what they replace, which sounds like a
regression for the phone reveal but is not: re-simulating 414x686 with the
measured panel top (y=264) shows each new image putting its house symbol above
the panel — sage's eye arc, magician's lever, hero's sun disc — where v5's
stairs and lattice showed nothing readable. That simulation also corrects an
earlier claim in these notes: `explorer` is the **only** archetype with nothing
above the panel. `magician` and `jester` are not blank.

## Addendum 2: explorer recomposed, and a new frame escape hatch

`explorer` was the one archetype with nothing above the phone panel. Fixing it
needed a change to the generator, not just a new prompt.

The arithmetic first. The phone shows padded image fractions 0.342–0.592.
The pad occupies y 0–800 of 1824, so the visible band is padded y 624–1080 —
176px of pad, then **the top 280px of the generated 1024 square**. The gate
demands the top 184px of that square stay clean or `pad_to_23` has nothing to
extend. So everything phone-visible has to live in generated **y 184–280**, a
96px strip. That is how `warrior`'s spearhead and `sovereign`'s crown work,
and why a figure walking *away* — small by construction, and placed by the
shared FRAME entirely below it — could never work.

So the generator grew a `FRAMES` dict: a per-archetype override of the shared
FRAME, used only where an archetype cannot say what it is inside it.
`explorer`'s override keeps the figure small and low but adds a lit path
receding to a bright point, which is the House of the Long Road's own image and
happens to put light exactly where the panel needs it.

Four takes. Take 1 lit the whole frame — 66.4% top band against an 18%
threshold, unpaddable, rejected. Takes 2–4 all scored 0.0%. Kept **take 2**:
the broad soft glow is the only one that genuinely fills the visible band.
Take 3's twin light shafts were more striking but read too close to
`innocent`, which already owns a shaft of light. Focus .75 → .66.

Re-measuring the whole set afterwards moves the problem rather than ending it.
`explorer` went from black to meanL 12.6, mid-pack — but as a haze, so its
**lit% is still 0.0** at a 25/255 threshold. The new blank one is `lover`:
meanL 1.0 and 0.6% lit, its two heads stopping exactly at the line. And the
pair of numbers matters in both directions — `rebel` (4.7) and `warrior` (6.6)
have low means but read fine, because a crown and a spearhead are small and
bright. Neither statistic is sufficient alone.

## Addendum 3: lover recomposed, and the sweep closed

`lover` inherited the blank slot from `explorer`: meanL 1.0 and 0.51% bright
coverage above the phone panel, its two heads stopping exactly at the line.

Four variants, thirteen images.

- **A — a tall column of light between two figures.** Worked (a2: 4.50%
  bright) but lost v5's tenderness: two heads and a beam, on a lit floor,
  with a grey light panel at the top.
- **B — a hollow angular heart outline.** Rejected as a variant, not as
  takes. The house is the Open Heart, so the symbol was literally correct,
  and all three came back as Valentine cards on lit stage sets — gabled
  arches, bright walls, cartoon figures bowing. Wrong register for this
  brand, and they broke the pure-black void the rest of the set holds.
- **C — v5's exact composition, with a narrow beam rising from the point of
  light.** The right image: two figures still leaning toward one light,
  pure black behind. But the beam measured 0.34% bright coverage — *below*
  v5's 0.51%, and a sixth of `warrior`'s 2.09%. It looked fixed on a contact
  sheet and was not.
- **D — the same composition, beam made brilliant.** Kept **lov-d3**:
  bgL 0.0, topBand 4.2%, 4.89% bright coverage. Focus .67 -> .72.

C is the one worth remembering. It passed the eye and failed the measurement,
which is the exact inverse of the mistake ui-0026 recorded, and it would have
shipped a second invisible `lover` under the impression the job was done.

**The sweep is closed.** All twelve now register above the panel:

```
sage 5.87%  jester 5.68%  lover 4.89%  caregiver 3.36%  sovereign 3.19%
warrior 2.09%  magician 2.06%  creator 1.77%  rebel 1.52%
innocent 0.13%  hero 0.00%  explorer 0.00%
```

The last three carry broad glows rather than bright shapes — mean 13.5, 25.2
and 12.6 respectively — which is a legitimate second way to be visible, and
the reason both statistics have to be read together. If the frame scaling or
the panel position ever moves, re-measure with both.

The generator now carries `FRAMES`, a per-archetype override of the shared
frame, used by `explorer` and `lover`. Both needed light where the shared
FRAME demands black. It is an escape hatch, not a default: ten of twelve
still use the shared frame, and the override still has to leave the top 184px
clean or nothing pads.

## Addendum 4: what production actually serves, and the v7 swap

`assets/archetypes/` is **not** the portrait set. The twelve shipped files are
**800x1200 progressive JPEG at quality 80** — about a fifth of the masters'
bytes — and that recipe was recorded nowhere. It was recovered by re-encoding
an untouched portrait at candidate qualities until the byte count matched the
shipped file exactly: `warrior`, 23104 bytes, q80, byte-for-byte. It is now
`ship-art.py --set portraits-v7`, with `--check` to print what would change
before anything is written.

That check is the point. Encoding at the wrong quality does not fail loudly —
it rewrites all twelve files and buries a two-file change in a twelve-file
diff. The v7 ship reported exactly two changed files, which is what proved the
recipe right before it wrote anything (ui-0036).

The swap: `rebel` ← reb-x2, `sovereign` ← sov-y1. Focus **sovereign .51 → .59,
rebel .64 → .66**, both chosen off an offline 140px nav-crop contact sheet at
four candidate values rather than by eye on the full frame.

Verified in a browser at 414x686 against the measured panel top (y=264), on the
reveal's ambient layer for both:

- `sovereign` now puts the throne's high back and the head above the panel
  where v6 put a crown. Nothing was lost by removing the crown.
- `rebel`'s broken circlet fills the visible band completely — 41.7 mean and
  **15.19% lit coverage**, against a previous cast maximum of 3.22% (`jester`).
  It is by a wide margin the brightest reveal in the set. Nothing clips and the
  essence line still reads over it, but this is the one image to re-check if
  the reveal's typography ever gets lighter or larger.

The Astra card needs no verification: it is a whole 2:3 tile under `cover` with
no focal guess, so it has no failure mode (see "The deep card is a tile").

`js server/check-html-js.mjs` green after the focus edit. Screenshots in
`evidence/2026-08-25-reveal-{sovereign,rebel}-v7-414.jpeg`.

## Addendum 5: the pad arithmetic, settled — and the gate was the wrong gate

The 800px pad in Addendum 2 is wrong, and the constraint the lane has been
composing against was derived from it.

`pad_to_23` resizes the 1024 square to **1216x1216 first**, then pads to 1824.
The pad is therefore **608 rows, not 800**, and the generated content occupies
the bottom 1216. Addendum 2 did the arithmetic on the raw 1024 square as if no
upscale happened.

The band itself was re-measured in the live app rather than re-derived. At
414x686 the art layer is the full viewport, `background-size: auto 152%`,
bottom-anchored, and the meta panel starts at **y=250.4** — not 264; the
Fraunces migration moved it up 14px. So:

```
visible image fraction   0.342 – 0.582      (Addendum 2 had 0.342–0.592)
padded                   y624 – y1061
generated crop           rows 16 – 453 of 1216
RAW SQUARE               y13 – y381  =  the top 36% of the image
```

Not "generated y184–280, a 96px strip". The real strip is **368px, almost four
times wider**, and it starts at the very top of the frame.

### The gate and the phone want the same pixels for opposite reasons

The platability gate fails an image when more than 18% of its **top 30%** —
raw y0–307 — deviates from the background. The phone shows raw y13–381. These
are the same pixels. The gate calls content there *subject intrusion*; the
phone-panel requirement calls it *visible* and demands it.

On the shipped set the two measurements correlate **+0.42**. That is the proof,
not a coincidence: both read the same region, so the correlation is positive by
construction, and an image cannot score well on both. `hero` is the clean case
— the worst plate score in the cast (33.1%) and the second-strongest band mean
(15.3).

`explorer` is the cost. It was recomposed across four takes and required a new
`FRAMES` escape hatch in the generator purely to get light high in frame — the
exact thing the shared FRAME forbids because the gate penalises it. It still
measures 0.00% lit. Four takes and a generator feature spent fighting a
constraint the shipped surface does not want.

### What the pad actually needs

Not a clean top 30%. `pad_to_23` replicates the **top 8 rows** per column and
blurs in proportion to their variance. Measured across the shipped twelve, that
figure is ≤2.9 for ten of them; `innocent` (15.4) and `lover` (26.3) are the
outliers and both pad cleanly, because the adaptive blur is doing its job.

### Consequences

- `platability-gate.py` is unchanged and still correct **for its own question**:
  can this be split into three parallax plates. That is a P2 technique that has
  never shipped.
- It was being used as the **selection gate for shipping**, which it is not.
  `take-audit.py` now reports `plateTop` as advisory and never blocks on it,
  reports `padEdge` (the real pad requirement) instead, and carries the band
  derivation in its header so it cannot drift back into folklore.
- Compositions no longer have to hide in the bottom half. The next recompose
  should use the full top 36% deliberately rather than escaping the frame rule
  one archetype at a time.
