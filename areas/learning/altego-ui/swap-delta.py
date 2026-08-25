"""Measure what changes when one font family is substituted for another at the
same CSS font-size. Two numbers decide whether a swap is safe:

  xh_ratio  - apparent size. >1 means text LOOKS bigger at the same font-size.
  adv_ratio - line length. >1 means the same string occupies more width, which
              is what actually breaks a layout (wraps, clipped buttons, clamps).

Fonts are fetched into fonts/ from the Google Fonts repo (raw variable TTFs).
"""
import os
from PIL import ImageFont, ImageDraw, Image

D = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(D, "fonts")
SS = 4                      # supersample; metrics are read back in CSS px
SIZE = 17                   # the body size the type decision was measured at

SAMPLES = {
    "body":    "Your dominant pattern under pressure",
    "display": "The Sovereign",
    "essence": "You lead by holding the line when no one is watching.",
}

def load(fn, wght=None, opsz=None, px=SIZE * SS):
    f = ImageFont.truetype(os.path.join(F, fn), px)
    try:
        axes = f.get_variation_axes()
    except Exception:
        axes = None
    if axes:
        vals = []
        for ax in axes:
            tag = ax.get("name")
            tag = tag.decode() if isinstance(tag, bytes) else str(tag)
            t = tag.lower()
            lo, hi, dflt = ax["minimum"], ax["maximum"], ax["default"]
            if "weight" in t or t == "wght":
                v = wght or dflt
            elif "optical" in t or t == "opsz":
                v = opsz or dflt
            else:
                v = dflt
            vals.append(max(lo, min(hi, v)))
        try:
            f.set_variation_by_axes(vals)
        except Exception:
            pass
    return f

def metrics(f, text):
    d = ImageDraw.Draw(Image.new("L", (10, 10)))
    xb = d.textbbox((0, 0), "x", font=f)
    cb = d.textbbox((0, 0), "H", font=f)
    return {
        "xh":  (xb[3] - xb[1]) / SS,
        "cap": (cb[3] - cb[1]) / SS,
        "adv": d.textlength(text, font=f) / SS,
    }

def compare(label, old, new, samples):
    print("\n" + label)
    print("-" * 74)
    om, nm = metrics(old, "x"), metrics(new, "x")
    xr = nm["xh"] / om["xh"]
    cr = nm["cap"] / om["cap"]
    print(f"  x-height   {om['xh']:5.2f}px -> {nm['xh']:5.2f}px   ratio {xr:5.3f}")
    print(f"  cap-height {om['cap']:5.2f}px -> {nm['cap']:5.2f}px   ratio {cr:5.3f}")
    worst = 1.0
    for name, s in samples.items():
        a = metrics(old, s)["adv"]
        b = metrics(new, s)["adv"]
        r = b / a
        worst = max(worst, r)
        print(f"  advance/{name:<8} {a:6.1f}px -> {b:6.1f}px   ratio {r:5.3f}")
    print(f"  -> hold apparent size by scaling font-size x{1/xr:5.3f}")
    print(f"  -> worst line growth {(worst-1)*100:+5.1f}%  "
          f"({'layout-safe' if worst <= 1.02 else 'RE-CHECK clamps / fixed widths'})")

print(f"Measured at {SIZE}px nominal, {SS}x supersampled, PIL/FreeType rasteriser.")

compare("SERIF  Cormorant Garamond 400 -> Fraunces 400 (opsz 16)",
        load("CormorantGaramond.ttf", wght=400),
        load("Fraunces.ttf", wght=400, opsz=16), SAMPLES)

compare("SERIF  Cormorant Garamond 300 -> Fraunces 400 (opsz 16)  [.reveal-essence]",
        load("CormorantGaramond.ttf", wght=300),
        load("Fraunces.ttf", wght=400, opsz=16),
        {"essence": SAMPLES["essence"]})

compare("SANS   Space Grotesk 400 -> Inter Tight 400  [index.html only]",
        load("SpaceGrotesk.ttf", wght=400),
        load("InterTight.ttf", wght=400), SAMPLES)

compare("WEIGHT Inter Tight 300 -> Inter Tight 400  [app body]",
        load("InterTight.ttf", wght=300),
        load("InterTight.ttf", wght=400), SAMPLES)
