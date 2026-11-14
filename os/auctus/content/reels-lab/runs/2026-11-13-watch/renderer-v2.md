# Renderer v2: highlight hop, punch-in, spotlight read

Aston, 2026-11-14. This is the Design step of watch run 2026-11-13, written for TORQUE to build in `bin/auctus/reels/reel.py`. This file changes no code. reel.py, the specs and assets.md are untouched. It's draft-only: nothing was rendered for posting, and nothing was posted, scheduled or sent.

**Inputs:**
- `playbook.md` (this folder);
- `techniques.json` (the three techniques that survived adversarial verification);
- `reel.py` (665 lines, 11-13 21:38) and `bin/auctus/reels/README.md`;
- the calculator at `os/auctus/site/calculator/section.html`. That's the 11-13 build of "add a revenue leak & time saving calculator for the website", and the reel these features serve points at it.

**Refuted, not built:** `motion-every-2s`, `pain-artifact-on-screen`, `cursor-live-typing`, `whip-into-the-after`, `before-after-line-one`, `numbered-beats`, `comment-keyword-cta`, `number-in-first-3s`, `two-tier-cover-kicker`. That has three knock-on effects:
- `validate` gets no motion-budget warning.
- There's no `transition` field.
- The playbook's calculator plan loses its typing beat (step 2) and its whip (the hinge). Box hops on the input rows replace both.

## Ranking: impact per hour of build

Impact is the `priority` in techniques.json. That's a judgment score from the watch run, not a measured lift. Hours are TORQUE build time, including the verification below (estimated).

| Build order | Feature (new spec fields) | Technique it serves | Priority | Effort | Hours (est.) | Priority per hour | Works on today's screens? |
|---|---|---|---|---|---|---|---|
| 1 | `box` + `cut: "hard"` | highlight-hop | 84 | M | 3 | **28.0** | Yes, all three source types. A 6 px outline needs no extra resolution. |
| 2 | `zoom` | punch-in-on-element | 88 | M | 6 | **14.7** | HTML reports, yes. Keel PNGs, no (they're 1x; see below). Lead-gen PNGs only up to about 1.3x. |
| 3 | `spot` (+ `captions`) | spotlight-read | 64 | M | 3 after `zoom`, 6 alone | **21.3** after zoom, **10.7** alone | HTML reports, yes. The calculator once captured. |

Spot is third even though it scores 21.3 per hour. That figure only holds because it reuses zoom's window-layer path. Built first, it costs the full 6 hours and drops to 10.7.

## Six corrections to the technique notes

These come from reading reel.py and running the prototype. TORQUE builds against the corrected versions.

1. **ffmpeg `crop` can't animate size.** Its `w` and `h` are evaluated once, at filter setup. Only `x` and `y` are evaluated per frame.
   - So "eased x/y/w/h on a crop" becomes `zoompan` with `z = iw / box_w(on)`. That's a crop plus a scale whose size changes every frame, and it's the same filter reel.py already uses for the 2% push.
   - Proved on this box, below.
2. **The window image isn't at y 560.** `.win` is content-box with a 2 px border.
   - In `renders/b0-keel-cant-send/frames/00.png`, the border sits at x 90-91 and 992-993, and at y 560-561. The screen image starts at **(92, top + 2)**.
   - `top = 560 + round((690 - win_h) * 0.35)`, so a shorter window sits lower.
   - Every overlay and box below is placed relative to (92, top + 2).
3. **DPR 2.5 is not a 2-3x layer.** A 430 CSS px window at DPR 2.5 is 1,075 device px across a 900 px window. That's only 1.19 layer px per output px.
   - A 3x layer needs `device_scale_factor = 900 × 3 / w_css`: 6.28 for w 430, and 5.63 for w 480.
   - Capture only the window region, with `clip`.
4. **The PNG sources are low-res.**
   - The Keel screens are 390 × 844, which is 1x. The base view already magnifies them 2.31x, so any punch-in past about 1.1x crosses 2.5 output px per source px and the text goes soft.
   - So zoom and spot on Keel need a DPR-3 re-capture (1170 × 2532) from ANVIL's keel-e2e harness. That's NEEDS CAPTURE, TORQUE's job.
   - The lead-gen PNGs are 2160 × 1350. On b0's 470 px crop they run 1.91x at rest, so about 1.3x is the ceiling.
5. **Box sources need care.**
   - Playwright's Python `locator.bounding_box()` is viewport-relative, so add `scrollX` and `scrollY` (both 0 today, because capture never scrolls).
   - `#c-math` sits inside a closed `<details>`, so it isn't on screen until the details element is opened.
   - `#c-math` is also a block of several wrapped lines at phone width. A spotlight needs one rendered line, not the element's box (see `row`).
6. **The site hides `.reveal` content until it's scrolled into view.** `index.proposed.html` line 436 sets `.js .reveal` to opacity 0 until an IntersectionObserver fires. A full-page capture of the live page comes out blank in those sections. Calculator source, below, covers the fix.

## What the prototype proved (2026-11-14, this box)

- **Setup:** ffmpeg 8.1.1 (gyan full build), Pillow 12.2.0, Playwright 1.62.0, synthetic test images only.
- **Not run:** Chromium. Free RAM was 839-947 MB, under reel.py's own 1,000 MB floor.
- **The script** is in the session scratchpad and isn't repo material. Every graph it proved is written out in full below.

| Check | Result |
|---|---|
| Eased punch-in from the full 2700 × 2070 layer (3x) to a 900 × 690 box | Works. The end frame shows native-sharp text from the 3x layer. |
| Headline band static while the window zooms (y 300-540, first vs last frame) | 10 of 259,200 px differ by more than 8 levels. That's encoder noise, not motion. |
| Rounded corners kept by `alphamerge` with a radius-24 mask (26 border radius minus the 2 px border) | Corner pixel (12,12,9) vs plate (13,13,11) |
| `xfade` and `concat` mixed in one chain (fade, hard, fade) | Works once each input is `fps=30,settb=AVTB`. The other order fails: "timebase 1/1000000 do not match ... 1/30". Duration 4.000 s, as expected. |
| Hard cut | The last frame before the hard boundary is pure shot A (0,199,0) and the first after is pure shot B (0,0,200). A fade boundary still blends (90,105,0 at mid-fade). |
| Spotlight: blurred, dimmed layer + feathered sharp row + constant zoom + linear x pan | Works. One sharp row, panned left to right. |
| Cost | A 4 s zoom shot encodes in 2.1 s at `-threads 2` |
| Frame-grab gotcha | `-ss 1.967` returned the frame at 2.000 s, because frame 59 sits at 1.9667 s. To grab the last frame before a boundary B, seek to B − 1.5/30. |
| Playwright `screenshot(full_page=True, clip=...)` | The clip is in document coordinates. The 1.62 screenshotter source runs `trimClipToSize(options.clip, documentRect)` on the full-page path. Read from source, not run. |

---

## Shared groundwork (built once)

### Units and box forms

A box is in **source units**, the same units the shot's own geometry already uses:
- **PNG source:** image px, like `crop`.
- **HTML source:** CSS px in page coordinates, like `x`, `y`, `w` and `h`. Never device px.

| Form | Meaning | Sources |
|---|---|---|
| `[x, y, w, h]` | A literal rect | All |
| `{"sel": "<css>"}` | The union of every element the selector matches | HTML |
| `{"text": "<anchor text>"}` | The smallest element containing the text (the same rule as `anchor`) | HTML |
| `"row": n` (with `sel` or `text`) | The n-th rendered line of that element | HTML |
| `"pad": p` | Outset in output px | All |

`frames` resolves `sel` and `text` in the base page (`hpg` from `capture_html`; CSS coordinates don't depend on DPR) with one function. It covers what `locator.bounding_box()` gives for a plain selector, and adds page coordinates, unions, text lookup and line rects:

```python
BOX_JS = """([sel, text, row]) => {
  let els = [];
  if (sel) els = [...document.querySelectorAll(sel)];
  else {
    let best = null;
    for (const e of document.querySelectorAll('h1,h2,h3,h4,h5,p,li,th,td,blockquote,div,span,strong,b,em,label,output,summary'))
      if ((e.textContent || '').includes(text) && (!best || e.textContent.length < best.textContent.length)) best = e;
    if (best) els = [best];
  }
  els = els.filter(e => e.getClientRects().length);       // drops display:none and closed <details> content
  if (!els.length) return null;
  let rs = els.map(e => e.getBoundingClientRect());
  if (row) {
    const rg = document.createRange(); rg.selectNodeContents(els[0]);
    const rows = [];
    for (const q of rg.getClientRects()) {
      if (q.width < 1) continue;
      const o = rows.find(o => Math.abs(o.top - q.top) < 3);
      if (o) { o.left = Math.min(o.left, q.left); o.right = Math.max(o.right, q.right); o.bottom = Math.max(o.bottom, q.bottom); }
      else rows.push({top: q.top, left: q.left, right: q.right, bottom: q.bottom});
    }
    rows.sort((a, b) => a.top - b.top);
    const o = rows[row - 1]; if (!o) return null;
    rs = [o];
  }
  const L = Math.min(...rs.map(r => r.left)), T = Math.min(...rs.map(r => r.top));
  const R = Math.max(...rs.map(r => r.right)), B = Math.max(...rs.map(r => r.bottom));
  return [L + scrollX, T + scrollY, R - L, B - T];
}"""
# None -> SystemExit(f"frames: box not found or not visible in {src.name}: {spec!r} (closed <details>?)")
```

### Source rect to window px

Inside `stage_frames` the variables already exist. `box` is the crop in captured px (`x, y, cw, ch`), `scale = WIN_W / crop.width`, and `dpr` is set for HTML. The window origin is the image's top-left at (92, top + 2).

```python
u = dpr if html else 1.0                       # source unit -> captured px
def to_win(r):
    return [(r[0] * u - x) * scale, (r[1] * u - y) * scale, r[2] * u * scale, r[3] * u * scale]
```

Two geometry checks run in `frames`, where the window size is known:
- **Error** if under half the box's area is inside `[0, 0, 900, win_h]`.
- **Warn** if any part falls outside; it'll be clipped by `.win`'s `overflow: hidden`.

### Validate (spec-level, before anything renders)

- **One effect per shot:** at most one of `box`, `zoom` and `spot` (error). None of them on a card (error). Combinations can come later.
- **Form checks:** each box value must be one of the forms above, and `sel`/`text` only on HTML sources (error).
- **`cut`:** must be `"fade"` (the default) or `"hard"`. On the reel's first shot it's ignored (warn).
- **`captions`:** a boolean.
- **`zoom`:** needs `to`. `from` and `to` must each be `"full"` or a box. `ease` is one of `inout`, `out`, `in` or `linear`. `dur` is a positive number or `"shot"`, and `delay` is ≥ 0.
- **`spot`:** `read`, if given, must pass the same `find_phrase` test as `at`. `zoom`, if given, must be 1.25-3.

### Backward compatibility contract

Every new field is optional, and a spec without them takes today's code path byte for byte:
- **frames:** no `-plate`, `-win`, `-mask` or `-layer` files are written, and no CSS is injected.
- **Page HTML:** each `NN.html` stays identical. New CSS goes in through `page_doc(body, extra_css)` only on shots that use it. It's never added to `BASE_CSS`.
- **Clip lengths:** the clip-length formula reduces to today's when every boundary is a fade.
- **Shot gaps:** the 0.6 s gap floor is unchanged unless the next shot is a hard cut.
- **No-cut graph:** with no hard cut in the spec, no `settb` normalisation runs, so the pass-2 graph string is identical.
- **Captions:** the caption filter changes nothing unless some shot has captions off.

**The gate, run once before the first change and again after each feature:**
1. With today's reel.py, run `frames build` on `b0-diagnostic-cycle`, `b0-keel-cant-send` and `b0-lead-engine-blank`. VO and check are cached, so no TTS is spent. It needs at least 1,000 MB free.
2. Record the sha256 of `frames/NN.png` and `captions.ass`.
3. Record a decoded-frame fingerprint: `ffmpeg -v error -i reel.mp4 -map 0 -f framemd5 before.framemd5`.
4. After the change, all three specs must match: frames and captions byte for byte, and `framemd5` frame for frame.

Any difference means a v2 code path leaked into an old spec.

---

## 1. Highlight hop: `box` + `cut: "hard"` (build first)

**Serves:** highlight-hop (priority 84).

A hop is several shots on the same screen, each with its own `box` and `at` phrase, joined by hard cuts. `at` timing already exists.

### Spec

```json
{ "src": "...", "crop": [0, 534, 390, 299], "box": [200, 722, 158, 48], "cut": "hard", "at": "hold" }
```

- **`box`:** the element to outline, in source units. `{"sel": ...}` or `{"text": ...}` work on HTML. `pad` is in output px, default 6.
- **`cut`:** how the reel enters *this* shot. `"fade"` is today's 0.25 s xfade. `"hard"` is an instant cut.

### Frames (Playwright composition)

The box is drawn into the shot's still as a child of `.win`. An absolute child of `.win` is positioned from its padding box, which is exactly the image origin. So it inherits the window clip, the rounded corners and the 2% push. An ASS-drawn box was considered and rejected: captions burn in after the push, so it would drift up to about 9 px off its element.

```python
HOP_CSS = (".hop{position:absolute;box-sizing:border-box;border:6px solid var(--green);border-radius:14px;"
           "box-shadow:0 0 0 2px rgba(13,13,11,.55)}")
l, t, w, h = to_win(resolved_box)
e = pad + 6                                    # the 6 px line sits outside the element, pad px clear of it
hop = f"<div class=hop style='left:{l - e:.1f}px;top:{t - e:.1f}px;width:{w + 2 * e:.1f}px;height:{h + 2 * e:.1f}px'></div>"
body = top_html(kicker, chip, headline) + \
    f"<div class=win style='top:{top}px;height:{win_h}px'><img src='{srcpng.as_uri()}'>{hop}</div>"
doc = page_doc(body, HOP_CSS)                  # extra_css only on box shots
```

### Build (ffmpeg)

Three changes to `stage_build`, all inert when no shot has `cut: "hard"`:

1. **Gap floor and clip length.**
   - The minimum gap before a hard-cut shot drops from 0.6 s to 0.25 s; a hop can't land on its word if it waits 0.6 s.
   - Print a WARN whenever the floor delays a shot past its `at` word.
   - A clip is only extended for the crossfade when the next boundary is a fade.

```python
cuts = [sh.get("cut", "fade") for _, _, sh in shots]
# in the shot-start loop:
floor = 0.25 if sh.get("cut") == "hard" else 0.6
sstart.append(round(max(s0, sstart[-1] + floor if sstart else 0.0), 3))
if sstart[-1] > s0 + 0.05:
    print(f"WARN shot {n:02d} starts {sstart[-1] - s0:.2f} s after its 'at' word (min gap)")
# pass 1:
L = bounds[n + 1] - bounds[n] + (XF if n < len(shots) - 1 and cuts[n + 1] == "fade" else 0)
```

2. **One continuous push per hop group.**
   - A group is consecutive shots joined by hard cuts on the same screen: equal `src`, `crop`, `anchor`, `x`, `y`, `w`, `h`, `vw`, `dpr` and `pad`.
   - Without this, every hop snaps the push back from 1.02 to 1.0. That's about 9 px at the window's side edges and 8 px at its top.
   - For shot n in a group spanning `[G0, G1)`:

```python
a, b = (bounds[n] - G0) / (G1 - G0), (bounds[n + 1] - G0) / (G1 - G0)
z = "1" if still else (f"1+{PUSH}*({a:.5f}+{b - a:.5f}*on/{nf})" if grouped else f"1+{PUSH}*on/{nf}")
```

3. **Pass-2 chain.** This is the shape proved above. Normalisation is added only when the spec has a hard cut:

```python
hard = any(c == "hard" for c in cuts[1:])
fg = [f"[{i}:v]fps={FPS},settb=AVTB[n{i}]" for i in range(nv)] if hard else []
prev = "[n0]" if hard else "[0:v]"
for i in range(1, nv):
    cur = f"[n{i}]" if hard else f"[{i}:v]"
    if cuts[i] == "hard":
        fg.append(f"{prev}{cur}concat=n=2:v=1:a=0[v{i}]")
    else:
        fg.append(f"{prev}{cur}xfade=transition=fade:duration={XF}:offset={bounds[i]:.3f}[v{i}]")
    prev = f"[v{i}]"
fg.append(f"{prev}subtitles=captions.ass,format=yuv420p[vout]")   # unchanged from here on
```

**ASS:** no change. Captions sit at y 1330, below the window (≤ y 1252), so a box never meets a caption.

### Example you can render today

This is scene 4 of `b0-keel-cant-send`: "You approve, hold, or kill each one." The boxes were measured on `03-queue-first-card.png` (390 × 844):
- **Hold:** the outline runs x 200-357, y 722-769.
- **Approve:** the dashed box runs x 32-357, y 780-827.
- **Kill:** it has no border, so its box mirrors Hold on the left. It's inferred, so check the outline on the frame grab.

```json
{ "src": "os/auctus/content/reels-lab/screens/keel/03-queue-first-card.png", "crop": [0, 534, 390, 299],
  "headline": "You approve, hold, or kill.", "box": [32, 780, 326, 48] },
{ "src": "os/auctus/content/reels-lab/screens/keel/03-queue-first-card.png", "crop": [0, 534, 390, 299],
  "headline": "You approve, hold, or kill.", "box": [200, 722, 158, 48], "cut": "hard", "at": "hold" },
{ "src": "os/auctus/content/reels-lab/screens/keel/03-queue-first-card.png", "crop": [0, 534, 390, 299],
  "headline": "You approve, hold, or kill.", "box": [32, 722, 158, 48], "cut": "hard", "at": "or kill" }
```

The calculator version comes after capture (see Calculator source). It boxes the input rows as they're named, using `{"sel": ".f:has(#c-inq)"}`, `{"sel": ".f:has(#c-cold)"}` and `{"sel": ".f:has(#c-close)"}`. `:has` works in Playwright's Chromium.

### Verify (frame grabs from `reel.mp4`, times from `report.json` `timeline.shot_starts`)

1. **The box lands.** At `shot_starts[n] + 0.10`, one green outline surrounds the named element and nothing else is outlined. The centre of its top edge samples within ±12 per channel of (22,179,106).
2. **The cut is hard.** Grab at `shot_starts[n] − 1.5/30` and `+ 0.5/30`.
   - The first grab shows only the old box; the second shows only the new one.
   - At the new box's line position in the first grab there's no green tint. A fade would put roughly half-green there across 7-8 frames.
3. **No snap-back.** Diff those two grabs outside both boxes (and the headline, if it changed). It should be encoder noise only: the prototype's standard is 10 in 259,200 px over 8 levels. A snap shows as a 1-9 px offset along every text edge.
4. **On the word.** Each box appears within 0.15 s of its word start in `vo/asr.json`. Any WARN line from the gap floor names a late hop.
5. **Timeline intact.** `report.json` reads `duration_ok: true`.

---

## 2. Punch-in: `zoom` (build second)

**Serves:** punch-in-on-element (priority 88).

The top band (kicker, chip, headline) becomes a static plate. The window content becomes its own layer at 3x, animated by an eased box path and laid over the plate.

### Spec

```json
"zoom": { "to": {"text": "agreement_signed", "pad": 8}, "from": "full", "ease": "out", "dur": 0.45, "delay": 0 }
```

- **`to`:** required. A box, or `"full"`.
- **`from`:** a box, or `"full"`. Defaults to `"full"`, the shot's whole window.
- **`ease`:** `inout` (default), `out`, `in` or `linear`.
- **`dur`:** seconds of movement, default 0.5. `"shot"` spreads the move over the whole shot as a slow push.
- **`delay`:** seconds after the shot starts.

After the move, the frame holds on `to`. To pull back, follow with a shot on the same screen with `"zoom": {"from": <same box>, "to": "full"}` and `"cut": "hard"`. Both plates are static and the boxes meet, so the cut is invisible.

Enter a zoom shot with the default fade when the shot before it is an ordinary pushed still. A hard cut there shows the 2% snap (about 9 px).

### Frames

These are written per zoom shot, next to the usual files. The existing `[0-9][0-9]*.png` sweep already removes stale PNGs. Add `[0-9][0-9]-layer.json` to the sweep.

| File | What | How |
|---|---|---|
| `NN-plate.png` | The full 1080 × 1920 frame with an **empty** `.win` (border, #111 background, shadow, no `<img>`) | The same `top_html` + `page_doc` page as today, minus the img. This is what's written to `NN.html`. |
| `NN-win.png` | The window layer at K = 3: (900·3) × (win_h·3) px, exactly the shot's visible window region | **HTML:** a new context at `device_scale_factor = 900*3/w_css` with the same `vw`, then `pg.screenshot(path, full_page=True, clip={"x": x_css, "y": top_css, "width": w_css, "height": win_h*w_css/900})`. Lanczos-resize to the exact size to absorb rounding, then close the context. **PNG:** `im.crop((x, y, x+cw, y+win_h/scale))` Lanczos-resized to the same size. That adds no detail, only room for sub-pixel motion. |
| `NN-mask.png` | L-mode, 900 × win_h, a white rounded rect with radius 24 | `ImageDraw.rounded_rectangle((0, 0, 899, win_h - 1), radius=24, fill=255)` |
| `NN-layer.json` | `{"kind": "zoom", "k": 3, "top", "win_h", "from": [x,y,w,h], "to": [x,y,w,h], "ease", "dur", "delay"}`, boxes in layer px | The fitting code below |
| `NN.png` | The first frame, for the contact sheet, `cover.png` and build's existence check | `plate.paste(layer.resize((900, win_h), Image.LANCZOS, box=from_box), (92, top + 2), mask)` |

**Box path fitting.** `zoompan` keeps the output aspect, so each box is grown to the window's aspect around its centre, capped at 3x, and clamped inside the layer:

```python
K = 3
def fit(bw, win_h):                                # bw: window-px box -> layer-px box
    cx, cy = (bw[0] + bw[2] / 2) * K, (bw[1] + bw[3] / 2) * K
    w, h = bw[2] * K, bw[3] * K
    A = WIN_W / win_h
    w, h = (h * A, h) if w / h < A else (w, w / A)
    w = max(w, WIN_W * K / 3); h = w / A           # never tighter than 3x
    LW, LH = WIN_W * K, win_h * K
    w, h = min(w, LW), min(h, LH)
    return [min(max(cx - w / 2, 0), LW - w), min(max(cy - h / 2, 0), LH - h), w, h]
# "full" -> [0, 0, WIN_W*K, win_h*K]
```

Three geometry checks, after fitting:
- **Small target:** warn when fitting more than doubles the box's area; the named element is then only a small part of the frame.
- **PNG magnification:** warn when output px per source px at the `to` box (`scale × 900K / w`) exceeds 2.5. Text will be soft, as on Keel.
- **Layout drift:** warn when the 3x layer, scaled back to 900 wide, differs from the base window image (`NN-src.png`) by more than 6 levels on average. Fonts or line wraps changed at the higher DPR.

### Build (ffmpeg filter graph)

A zoom shot's pass-1 clip replaces today's single-input `zoompan` with this graph. It's the one the prototype ran, with the corrected origin. Pass 2 doesn't change: the clip is an ordinary 1080 × 1920 MP4.

```python
EASE = {"linear": "{p}", "inout": "(1-cos(PI*{p}))/2", "out": "(1-pow(1-{p},3))", "in": "pow({p},3)"}

def path(a, b, f0, fn, ease):
    e = EASE[ease].format(p=f"clip((on-{f0})/{max(1, fn)},0,1)")
    return [f"({a[i]:.2f}+({b[i] - a[i]:.2f})*{e})" for i in range(3)]   # x, y, w; h follows from the aspect

f0 = round(z.get("delay", 0) * FPS)
fn = nf - f0 if z.get("dur") == "shot" else round(z.get("dur", 0.5) * FPS)
BX, BY, BW = path(lay["from"], lay["to"], f0, fn, lay["ease"])
fg = (f"[1:v]format=rgb24,zoompan=z='iw/{BW}':x='{BX}':y='{BY}':d=1:s={WIN_W}x{win_h}:fps={FPS}[w];"
      f"[2:v]format=gray[m];[w][m]alphamerge[wa];"
      f"[0:v][wa]overlay=x={WIN_X + 2}:y={top + 2}:shortest=1,format=yuv420p[v]")
run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-threads", "2",
     "-loop", "1", "-framerate", FPS, "-t", f"{L:.3f}", "-i", fr / f"{n:02d}-plate.png",
     "-loop", "1", "-framerate", FPS, "-t", f"{L:.3f}", "-i", fr / f"{n:02d}-win.png",
     "-loop", "1", "-framerate", FPS, "-t", f"{L:.3f}", "-i", fr / f"{n:02d}-mask.png",
     "-filter_complex", fg, "-map", "[v]", "-frames:v", nf, "-c:v", "libx264", "-preset", "veryfast",
     "-crf", "14", "-pix_fmt", "yuv420p", clip])
```

How the graph behaves:
- **Commas** inside `clip(...)` are safe within the single quotes. reel.py passes argv as a list, so no shell escaping applies.
- **`format=rgb24` before `zoompan`** is there because zoompan samples at whole-pixel offsets, and on 4:2:0 input it rounds them to even pixels. In rgb24 the step is one layer pixel: a third of an output px at rest and 1 px at 3x. That's from the filter source; I didn't measure jitter here.
- **Fallback if verify step 6 shows jitter:** replace input 1 with per-frame `layer.resize((900, win_h), Image.LANCZOS, box=(x, y, x + w, y + h))`. Pillow takes a float box, so that's true sub-pixel. Pipe it as `-f rawvideo -pix_fmt rgb24 -s 900x{win_h} -r 30 -i -` and drop `zoompan` from the graph. That's about 120 resizes per 4 s shot. Not prototyped.
- **Which shots take this path** is decided by the spec (the shot has `zoom`), not by whether a layer file exists. A missing layer means "run frames first".

**ASS:** no change. Captions stay on during a punch-in.

### Example you can render today

The tempo report, scene 2 of `b0-diagnostic-cycle`. The scene's first shot shows the context. The second shot, on the same screen, starts on "how long" and punches in. It enters with the default fade, because the shot before it is a pushed still.

```json
{ "src": "os/auctus/content/reels-lab/screens/reports/tempo.html", "anchor": "1. What your cycle actually is",
  "headline": "How long a deal really takes." },
{ "src": "os/auctus/content/reels-lab/screens/reports/tempo.html", "anchor": "1. What your cycle actually is",
  "headline": "How long a deal really takes.", "at": "how long",
  "zoom": { "to": { "text": "agreement_signed", "pad": 8 }, "ease": "out", "dur": 0.45 } }
```

On the calculator (after capture): anchor `"Upside a year"`, with `"zoom": {"to": {"sel": ".calc-row:has(#c-leak)", "pad": 10}}` landing on the word that names the leak.

### Verify

1. **Three grabs:** at shot start + 0.05, at `delay + dur/2`, and at `delay + dur + 0.2`.
2. **Static band:** y 290-540 is identical across all three, down to encoder noise.
3. **End frame:** the `to` element fills the window on its constraining axis. The strokes are crisp with no halo.
   - A/B check: render the same shot once with K = 1. The K = 3 end frame must be visibly sharper, and on HTML sources it should look like native text.
4. **Corners:** the pixel at (93, top + 3) matches the plate (the prototype measured (12,12,9) vs (13,13,11)). There are no square layer corners.
5. **Border untouched:** the 2 px border stays at x 90-91 and 992-993, and at y top and top+1, in every grab.
6. **Smooth motion:** pull 15 frames across the move (`ffmpeg -ss <start> -i reel.mp4 -frames:v 15 z%02d.png`) and step through them. The text drifts one way. A 1 px back-and-forth is zoompan rounding: switch to the Pillow fallback.

---

## 3. Spotlight read: `spot` + `captions` (build third)

**Serves:** spotlight-read (priority 64).

The window is enlarged on one rendered line. Everything except that line is blurred and dimmed, and the frame pans along the line while the voice reads it. Captions are off for the shot. The pan is the same layer animator as zoom: a constant box size with x moving, which is exactly the per-frame `x` that `crop` and `zoompan` can do.

### Spec

```json
"spot": { "sel": "#c-math", "row": 1, "read": "how this is calculated", "zoom": 2.5, "blur": 10 },
"captions": false
```

- **`spot`:** a box, normally with `row`. The array shorthand `"spot": [x, y, w, h]` is also accepted.
- **`zoom`:** optional. By default it's chosen so the row is 110 px tall in output, clamped to 1.25-3.
- **`read`:** optional. A phrase from the scene's VO: the pan runs from its first word to its last. Without it, the pan runs from 0.2 s into the shot to 0.3 s before its end.
- **`blur`:** in output px, default 10. That's the brief's `blur(10px)`.
- **`captions`:** a per-shot boolean for any shot. It defaults to `true`, and to `false` on spot shots. An explicit `true` keeps them.

### Frames

The composite is done in Pillow on the K = 3 layer from the zoom path. It's the same effect as CSS `filter: blur(10px)`, and it keeps another Chromium raster off a box that's short on RAM.

```python
bw = to_win(resolved_row)                                  # window px
z = sp.get("zoom") or min(3.0, max(1.25, 110 / bw[3]))
q = K / z                                                  # layer px per output px at this zoom
band = (bw[0] * K, bw[1] * K - 6 * q, (bw[0] + bw[2]) * K, (bw[1] + bw[3]) * K + 6 * q)
soft = layer.filter(ImageFilter.GaussianBlur(sp.get("blur", 10) * q)).point(lambda v: int(v * 0.55))
m = Image.new("L", layer.size, 0); ImageDraw.Draw(m).rectangle(band, fill=255)
comp = Image.composite(layer, soft, m.filter(ImageFilter.GaussianBlur(3 * q)))    # saved as NN-win.png
vw_l, vh_l = WIN_W * K / z, win_h * K / z
y0 = min(max((band[1] + band[3]) / 2 - 0.45 * vh_l, 0), win_h * K - vh_l)
x0 = min(max(band[0] - 24 * q, 0), WIN_W * K - vw_l)
x1 = min(max(band[2] + 24 * q - vw_l, 0), WIN_W * K - vw_l)
if x1 < x0:                                                # the row fits: centre it, no pan
    x0 = x1 = min(max((band[0] + band[2]) / 2 - vw_l / 2, 0), WIN_W * K - vw_l)
# NN-layer.json: {"kind": "spot", ..., "from": [x0, y0, vw_l, vh_l], "to": [x1, y0, vw_l, vh_l], "ease": "linear"}
```

Two geometry checks:
- **Row outside the window:** error. Move the `anchor` so the row sits inside it.
- **Row wider than the window's source width:** warn; the pan clamps at the layer edge. Widen `w`.

### Build

The graph is identical to zoom's, fed `NN-win.png` (the composite) and the spot path with `ease: linear`. The difference is timing:

```python
if sp.get("read"):
    words, tt = timed[si]
    k = find_phrase([norm(w) for w in words], sp["read"]); m = len([w for w in sp["read"].split() if norm(w)])
    t0, t1 = starts[si] + tt[k][0] - bounds[n], starts[si] + tt[k + m - 1][1] - bounds[n]
else:
    t0, t1 = 0.2, (bounds[n + 1] - bounds[n]) - 0.3
f0, fn = round(max(0.0, t0) * FPS), round(max(0.3, t1 - t0) * FPS)
```

### ASS captions

No new override tags. The style and `{\an5\pos(540,1330)}` are unchanged. The change is which Dialogue events exist. This filter runs **after** today's overlap and 0.45 s-minimum fix-up loop, so the fix-up can't stretch a trimmed caption back into the shot:

```python
mute = [(bounds[n], bounds[n + 1]) for n, (_, _, sh) in enumerate(shots) if not sh.get("captions", "spot" not in sh)]
kept = []
for a, b2, text in caps:
    for m0, m1 in mute:
        if a < m1 and b2 > m0:
            if a < m0: b2 = m0                 # ends where the spotlight starts
            elif b2 > m1 + 0.45: a = m1        # resumes after it
            else: a = None; break              # its words are on screen: drop it
    if a is not None and b2 - a >= 0.3:
        kept.append([a, b2, text])
caps = kept                                    # mute == [] -> caps unchanged -> identical .ass
```

### Example you can render today

The tempo report's Removable definition. Add the row's own words to the VO as the `read` phrase, or drop `read`.

```json
{ "src": "os/auctus/content/reels-lab/screens/reports/tempo.html", "anchor": "Removable is the gap",
  "headline": "The days you can cut.", "at": "which days",
  "spot": { "text": "Removable is the gap", "row": 1 } }
```

On the calculator (after capture): anchor `"How this is calculated"`, with `"spot": {"sel": "#c-math", "row": 1}`. Row 1 is the start of the Leak formula. At 430 px it wraps, so the VO reads row 1 only, or the shot is repeated with `row: 2` behind a hard cut.

### Verify

1. **Three grabs:** at pan start, middle and end.
2. **One sharp row** in each grab, with everything else in the window blurred and dimmed. The row is at least 80 px tall.
3. **The pan moves the right amount.** The row's text shifts left across the grabs by `(x1 − x0) × z / K` output px in total, from `NN-layer.json`. Its first word shows in the start grab and its last word in the end grab.
4. **Captions off.** No caption box at y ≈ 1330 in any grab inside the shot, and captions are back in the first grab after it. In `captions.ass`, no Dialogue interval overlaps the shot.
5. **Sync:** with `read`, the pan starts and ends within 0.1 s of the phrase's first and last word times in `vo/asr.json`.

---

## Calculator source (TORQUE captures this before any calculator shot)

The calculator isn't in `assets.md`, so every calculator shot above is **NEEDS CAPTURE**. TORQUE makes a static `os/auctus/content/reels-lab/screens/site/calculator.html` and lists it in assets.md. The page needs:

- **Only the calculator section,** with the site's `:root` tokens and base styles copied from `index.proposed.html`. The landing page carries pricing, and pricing never goes on screen, so leave the rest of the page out.
- **`.reveal` visible.** Either leave out the script that adds the `js` class, or capture with `new_context(reduced_motion="reduce")`, since line 485 makes `.reveal` visible under reduced motion.
- **`<details class="calc-math" open>`,** or `#c-math` resolves as not visible.
- **The section's own default example inputs:** 40 inquiries, $5,000, 25% cold, 20% close, 50% win-back, 3 people, 10 h, $40, 40%.
  - On those inputs, the page's own formulas give `#c-leak` $120,000, `#c-back` $60,000, `#c-hours` 576 and `#c-total` $83,040.
  - Use those as a frame-grab check that the capture ran the script, never as a claim. Per the playbook, the VO calls them example inputs and never states one as a fact about the viewer.
- **Phone width.** At 430 px the layout is one column (the breakpoint is 1,000 px). The input rows (hop targets) come first, then the output panel (`#c-leak` zoom, `#c-math` spotlight). So a reel uses two or three anchors on this one page.

## Open items

- **Keel DPR-3 re-capture.** Needed before any `zoom` or `spot` on Keel (TORQUE and ANVIL's keel-e2e harness). Hops on Keel work now.
- **Kill box.** It's inferred from symmetry, so confirm it on the first frame grab.
- **Untested here.** The DPR-6 clip capture and the layout-drift check weren't run (Chromium was held back by the RAM floor). Run them on the first `zoom` render.
- **Order of work.** Run the backward-compat gate before the first line of v2 code, so there's a "before" to compare against.
