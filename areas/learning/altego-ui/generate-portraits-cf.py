"""
Alt. Ego archetype portraits via Cloudflare Workers AI.

Model : @cf/black-forest-labs/flux-1-schnell  (Apache-2.0 -- commercial-safe)
Why   : the HuggingFace lane (Inference credits AND ZeroGPU) is a single account,
        and exhausting it has stalled this three times. Cloudflare is a separate
        identity on a free tier (10k neurons/day). See image-routes.md.

Prompt recipe is identical to generate-portraits.py v4 -- same model family, so it
transfers. Kept as a separate file so the nscale route stays intact.

CREDENTIALS -- never stored in the repo:
  account id -> CF_ACCOUNT_ID env, or ~/.cf_account
  api token  -> CF_API_TOKEN  env, or ~/.cf_token

VERIFIED 2026-08-23 against the live API. Cloudflare's binding is narrower than
nscale's -- it accepts ONLY `prompt`:
  * `seed`          -> 400, "Additional or unevaluated properties '/seed'"
  * `width`/`height`-> 400, same error. Output is always 1024x1024 square.
  * `steps`         -> accepted, but see below.
Two consequences:
  1. NO REPRODUCIBILITY. Without a seed, a given archetype cannot be regenerated
     identically. Whatever comes back is the take; there is no re-roll to the
     same image. Keep every output.
  2. Square output is squared up to 2:3 by `pad_to_23` below, extending UPWARD
     with the image's own top-edge colour. This is lossless in practice because
     the v4 composition already mandates an empty black upper half -- the pad
     adds exactly the void the prompt asks for. Verified: a padded CF warrior
     passes the platability gate at bgL 0 / topBand 0.0% / detail 0.0.
Also: the prompt filter false-positived once on a benign prompt ("Input prompt
contains NSFW content") and then passed the same text 5/5. Treat an NSFW 400 as a
flake and retry rather than rewriting the prompt.

Usage: python generate-portraits-cf.py [--out DIR] [--only name,name] [--probe]
"""
import io, os, sys, json, time, base64, argparse, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
MODEL = "@cf/black-forest-labs/flux-1-schnell"

STYLE = ("low poly 3D render, flat shaded polygons, PS1 PlayStation 1 graphics, "
         "untextured faceted mesh, angular geometry, blank featureless head, "
         "no face, no eyes")
FRAME = ("the figure fills the lower half of the frame, close and large, upper half "
         "of the image completely empty black, pure black background, no scenery, "
         "no horizon, no walls, no distant background figures")
ACCENT = ("lit only by violet light, colour palette strictly violet white and black, "
          "monochrome violet, no green, no gold, no orange, dark cinematic, "
          "volumetric fog")

ARCHETYPES = [
    # 2026-08-24 revision. The v6 take was clean on palette (0.00% warm) but the
    # model topped its crown with a CHRISTIAN CROSS finial -- a specific religious
    # claim inside a secular identity product, and nothing the prompt asked for.
    # "crown" carries that finial as a prior, so the fix is to stop saying crown:
    # House of the Iron Throne is carried by the THRONE, and the head only needs a
    # plain band. Negatives do not hold on schnell (ui-0013), so the absence of an
    # ornament is stated positively, as a smooth unbroken band.
    #
    # 2026-08-25. That revision lost the head ornament ENTIRELY -- both takes came
    # back bare-headed, and one of them dropped the flat-shaded spine for a smooth
    # render. "band ... around the head" is not a noun the model has an object for,
    # so it rendered nothing; and with the subject under-specified it also spent its
    # freedom on the throne, which collapsed to a slab. `rebel` had already proved
    # the noun that works: CIRCLET renders a clean violet-stone ring with no finial
    # and no metal prior. Same lesson as ui-0023 -- name the object, then constrain
    # its geometry; do not describe an object you have not named.
    ("sovereign", 11, "a faceless figure seated upright and large on a tall angular polygonal throne with a high back and broad armrests, wearing a plain unbroken circlet of violet stone low around the head, the circlet smooth and bare, its top edge a single flat line"),
    # 2026-08-23 house-symbol revision. Was: "a hooded faceless figure holding a
    # single small glowing lantern aloft" -- generic sage iconography that missed
    # the app's own House of the Open Eye. STYLE says "no eyes" to keep the head
    # blank, so the eye is an aperture in the dark, not an organ.
    ("sage",      23, "a hooded faceless figure standing below a wide horizontal almond-shaped outline of glowing violet light, the outline hollow and empty in its centre"),
    ("warrior",   31, "an armoured faceless figure standing with a spear planted in the ground"),
    ("creator",   37, "a faceless figure drawing a glowing unfinished polygonal form out of empty air"),
    # 2026-08-23 house-symbol revision. Was: "a faceless figure standing before a
    # floating lattice of thin glowing threads" -- matched the essence line but not
    # House of the Hidden Lever. A lever also sits at hand height, which should pull
    # the composition DOWN and give pad_to_23 the empty top v5 never had.
    ("magician",  41, "a faceless figure gripping a tall angular handle jutting up from a dark control block and pulling it down, thin threads of violet light spilling from the block"),
    # 2026-08-23 recompose. Was: "two faceless polygonal figures leaning toward a
    # single small point of light between them" -- correct for House of the Open Heart
    # but the heads stopped exactly at the phone panel line (meanL 1.0, 0.6% lit).
    # The light has to rise. "Separate, never merging" is not decoration: it is
    # "devote without dissolving", and a merged pair would say the opposite.
    ("lover",     47, "two faceless polygonal figures leaning toward a single small point of light between them, a wide brilliant beam of violet light blazing straight up from that point high into the dark"),
    # 2026-08-23 recompose. Was: "a lone faceless figure walking away along a narrow
    # path into darkness" -- the only archetype with NOTHING above the phone panel.
    # Keeps the walking-away read (House of the Long Road) but gives the road a
    # destination that sits high enough to clear the panel. See FRAMES above.
    ("explorer",  53, "a lone faceless figure seen from behind walking away down a long narrow road of violet light toward a distant bright point"),
    # 2026-08-24 revision. The v6 take failed three ways at once. (1) It was the
    # only portrait carrying off-palette warm colour -- a large COPPER crown, 2.92%
    # of lit pixels, which is Brotherhood's accent sitting inside Astra's cast.
    # ACCENT already said "no gold" and schnell ignored it, because "crown" carries
    # a metal prior stronger than a negative (ui-0013 again). So the material is now
    # named positively as violet stone. (2) The crown came back INTACT and ornate,
    # so rebel read as a second sovereign -- two crowned figures in a twelve-cast.
    # (3) "standing before a cracked wall" contradicted FRAME, which forbids walls
    # and scenery outright; the subject was fighting its own frame, so the wall was
    # dropped rather than fought for. The break IS the subject here: House of the
    # Broken Crown, and breakage also separates it from the Iron Throne silhouette.
    ("rebel",     59, "a faceless figure standing tall and squared-shouldered, a circlet of pale violet stone splitting apart above the head, its broken angular fragments hanging suspended in the air around it, thin violet light spilling out of the break"),
    ("caregiver", 61, "a kneeling faceless figure sheltering a small flame in cupped hands"),
    # 2026-08-23 house-symbol revision. Was: "a faceless figure climbing a narrow
    # flight of polygonal stairs" -- ascent, but not the House of the Rising Sun.
    # A literal sunrise needs a horizon, which FRAME forbids and the upward pad
    # depends on, so the sun is a low disc rising BEHIND the shoulders instead.
    ("hero",      67, "a faceless figure standing close and large, a huge pale violet circle of light rising directly behind them, their shoulders overlapping its lower edge"),
    ("innocent",  71, "a faceless figure standing open-armed in a single narrow shaft of light"),
    ("jester",    73, "a faceless figure holding up a cracked mirror mask at arm's length"),
]


def _read(env, *paths):
    v = os.environ.get(env, "").strip()
    if v:
        return v
    for p in paths:
        try:
            t = io.open(os.path.expanduser(p)).read().strip()
            if t:
                return t
        except OSError:
            pass
    return ""


def creds():
    acct = _read("CF_ACCOUNT_ID", "~/.cf_account")
    tok = _read("CF_API_TOKEN", "~/.cf_token")
    if not acct or not tok:
        sys.exit("missing Cloudflare credentials.\n"
                 "  account id -> CF_ACCOUNT_ID env, or ~/.cf_account\n"
                 "  api token  -> CF_API_TOKEN  env, or ~/.cf_token\n"
                 "Token needs the 'Workers AI' template (Account > Workers AI > Read).")
    return acct, tok


def _box_h(edge, k):
    """Horizontal box blur over a per-column edge strip."""
    import numpy as np
    if k < 2:
        return edge
    pad = np.pad(edge, ((k, k), (0, 0)), mode="edge")
    c = np.cumsum(pad, axis=0)
    return (c[2 * k:] - c[:-2 * k]) / (2 * k)


def pad_to_23(im, W=1216, H=1824):
    """1024x1024 -> 1216x1824 by extending UPWARD into the void the prompt already
    asks for.

    A flat fill leaves a visible seam whenever the generated top edge is not
    uniform, so the pad replicates the top edge PER COLUMN and fades it toward the
    frame's 20th-percentile void. But per-column replication smears any structure
    at the top edge into vertical streaks, so the edge strip is first blurred
    horizontally in proportion to its own column variance: uniform edges (10 of 12
    in the v5 set, sigma < 0.4) are untouched, a soft light shaft (innocent,
    sigma 14.7) gets ~176px, a thin lattice (magician, sigma 50.4) gets the 300px
    cap. Measured step across the join afterwards: <2.3/255 on the worst image.

    LIMIT: this cannot rescue a composition whose subject reaches the top edge.
    `magician` still shows a visible horizontal boundary because there is no void
    at its top to extend. See regen-status.md -- that one needs recomposing or
    shipping square, not a better pad.
    """
    from PIL import Image, ImageFilter
    import numpy as np
    a = np.asarray(im.convert("RGB").resize((W, W), Image.LANCZOS)).astype(np.float32)
    pad = H - W
    edge = a[:8].mean(0)
    lum = 0.2126 * edge[:, 0] + 0.7152 * edge[:, 1] + 0.0722 * edge[:, 2]
    edge = _box_h(edge, int(min(300, lum.std() * 12)))
    void = np.percentile(a[:64].reshape(-1, 3), 20, axis=0)
    t = np.linspace(0.0, 1.0, pad)[:, None, None]      # 0 at top, 1 at the join
    col = void[None, None, :] * (1 - t) + edge[None, :, :] * t
    out = Image.fromarray(np.vstack([col, a]).clip(0, 255).astype(np.uint8))
    band = out.crop((0, pad - 48, W, pad + 48)).filter(ImageFilter.GaussianBlur(12))
    out.paste(band, (0, pad - 48))
    return out


def generate(acct, tok, prompt):
    url = f"https://api.cloudflare.com/client/v4/accounts/{acct}/ai/run/{MODEL}"
    body = json.dumps({"prompt": prompt}).encode()   # prompt ONLY -- see header
    req = urllib.request.Request(url, data=body, method="POST", headers={
        "Authorization": "Bearer " + tok, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        d = json.loads(r.read())
    if not d.get("success", True):
        raise RuntimeError(json.dumps(d.get("errors"))[:200])
    img = d["result"]["image"]          # base64 png
    return base64.b64decode(img)


# Some archetypes cannot say what they are inside the shared FRAME. `explorer` is
# the case that forced this: the phone reveal only shows generated y 184-280 (see
# wiring-notes.md), FRAME puts the figure entirely below that, and a figure walking
# AWAY is small by construction. It needs a light high in frame, which FRAME forbids
# outright. The override still has to leave the top ~184px clean or pad_to_23 fails.
FRAMES = {
    "lover": ("the two figures are low in the frame and clearly separate, never touching "
             "and never merging, the light rises between them, the topmost part of the "
             "image pure black, no scenery, no walls, no horizon line"),
    "explorer": ("the figure is small and low in the frame, a narrow lit path leading away "
                 "from it into deep perspective, one small bright point of light far up the "
                 "path, everything else pure black, no scenery, no walls, no horizon line"),
}


def build(subject, name=None):
    return f"{STYLE}, {subject}, {FRAMES.get(name, FRAME)}, {ACCENT}."


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(REPO, "areas", "alt-ego",
                                                  "archetype-art", "portraits-v5"))
    ap.add_argument("--only", default="")
    ap.add_argument("--probe", action="store_true",
                    help="generate one image, report its real dimensions, stop")
    a = ap.parse_args()

    acct, tok = creds()
    print(f"cloudflare workers ai · {MODEL}")
    print(f"account {acct[:6]}…{acct[-4:]}\n")

    if a.probe:
        raw = generate(acct, tok, build(ARCHETYPES[0][2], ARCHETYPES[0][0]))
        from PIL import Image
        im = Image.open(io.BytesIO(raw))
        print(f"OK  raw {im.size}  {len(raw)//1024}KB  -> padded {pad_to_23(im).size}")
        return

    os.makedirs(a.out, exist_ok=True)
    only = {s.strip() for s in a.only.split(",") if s.strip()}
    work = [x for x in ARCHETYPES if not only or x[0] in only]

    manifest_path = os.path.join(a.out, "manifest.json")
    manifest = {"aesthetic": "hybrid PS1-form / premium cinematic grade",
                "world": "astra", "accent": "#9D7FFF",
                "model": MODEL, "provider": "cloudflare workers ai",
                "licence": "Apache-2.0 (commercial-safe)",
                "size": "1024x1024 generated, padded upward to 1216x1824",
                "reproducible": False,
                "note": ("Cloudflare accepts prompt only -- no seed, no width/height. "
                         "These outputs cannot be regenerated identically. Keep them."),
                "spec": "areas/learning/altego-ui/art-spec.md",
                "archetypes": {}}
    if os.path.exists(manifest_path):
        try:
            manifest = json.load(io.open(manifest_path, encoding="utf-8"))
        except Exception:
            pass

    from PIL import Image
    print(f"{MODEL}")
    print("1024x1024 generated, padded upward to 1216x1824, no seed")
    print()
    ok = 0
    for name, _seed, subject in work:
        prompt = build(subject, name)
        dest = os.path.join(a.out, f"{name}.jpg")
        for attempt in range(4):
            try:
                t0 = time.time()
                raw = generate(acct, tok, prompt)
                pad_to_23(Image.open(io.BytesIO(raw))).save(dest, quality=94)
                print(f"  {name:<10} {len(raw)//1024:>4}KB  {time.time()-t0:5.1f}s")
                manifest["archetypes"][name] = {
                    "file": os.path.basename(a.out) + "/" + name + ".jpg",
                    "prompt": prompt, "seed": None}
                ok += 1
                break
            except urllib.error.HTTPError as e:
                b = e.read()[:200].decode("utf-8", "replace")
                if "NSFW" in b:
                    print(f"  {name:<10} NSFW-flake, retrying")
                else:
                    print(f"  {name:<10} HTTP {e.code} {b}")
                time.sleep(4)
            except Exception as e:
                print(f"  {name:<10} {type(e).__name__}: {str(e)[:110]}")
                time.sleep(3)

    json.dump(manifest, io.open(manifest_path, "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)
    print()
    print(f"{ok}/{len(work)} generated -> {a.out}")
    print("next: py -3 areas/learning/altego-ui/platability-gate.py --dir " + a.out)


if __name__ == "__main__":
    main()
