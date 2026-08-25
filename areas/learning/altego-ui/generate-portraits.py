"""
Alt. Ego archetype portrait generator — regenerates the 12 archetypes to art-spec.md.

Model : black-forest-labs/FLUX.1-schnell  (Apache-2.0 — commercial-safe)
Route : HuggingFace Inference Providers -> nscale
Why not Pollinations: as of 2026-08-22 it serves ONLY `sana`; FLUX is gone and
SANA's licence is not clean for commercial product art. See art-spec.md.

Every prompt encodes the four gate conditions from art-spec.md:
  1. dark ground          -> "pure black void", "unlit", "no scenery"
  2. subject clear of top -> "small figure in the lower two thirds", "vast empty
                             space above", extreme wide shot
  3. low-detail bg        -> "empty", "no horizon/sky/walls/floor detail"
  4. on-palette           -> single violet source; amber/gold/green named as absent

PALETTE DECISION (2026-08-22): hue encodes the WORLD, not the archetype. All 12
archetypes are Astra's cast, so all 12 are aurora violet #9d8cff. Derived from
lock 2 (three distinct worlds, each with its own accent) — if archetypes carried
their own hues, Astra would have no colour identity and Brotherhood's gold would
appear inside it, which is what the old set did. To flip this, change ACCENT.

Usage:  python generate-portraits.py [--out DIR] [--only name,name] [--retry N]
"""
import io, os, sys, json, time, base64, argparse, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))

ENDPOINT = "https://router.huggingface.co/nscale/v1/images/generations"
MODEL = "black-forest-labs/FLUX.1-schnell"
WIDTH, HEIGHT = 1216, 1824          # 2:3, ~2x the old 627x940
# nscale honours `size` as a "WxH" string; width/height ints are silently ignored.

# FLUX.1-schnell is a 4-step distilled model: it weights EARLY tokens hardest and
# long prompts dilute badly. The 2026-08-22 run put the subject first and the
# style third — result: every image passed the platability gate but lost the PS1
# low-poly spine entirely, and `sovereign` came back with a literal human face.
# Gate-green, brand-wrong. So STYLE now leads, and facelessness is stated twice.
STYLE = ("low poly 3D render, flat shaded polygons, PS1 PlayStation 1 graphics, "
         "untextured faceted mesh, angular geometry, blank featureless head, "
         "no face, no eyes")

# 2026-08-22 run 2: "tiny distant figure" was an over-correction. It satisfied the
# gate by emptying the frame, but a subject rendered 40px tall cannot carry a
# low-poly silhouette -- the identity needs pixels. The 4 images that read as
# Alt. Ego (innocent, jester, lover, sovereign) are exactly the 4 where the figure
# is LARGE. It also spawned a second, tiny, photoreal figure in several frames.
# The gate only cares that the TOP band is empty, so a big subject sitting low in
# frame passes just as cleanly -- and actually has something to plate.
FRAME = ("the figure fills the lower half of the frame, close and large, upper half "
         "of the image completely empty black, pure black background, no scenery, "
         "no horizon, no walls, no distant background figures")

# `rebel` came back mint-green with a gold crown and still passed the hue check.
# Naming the forbidden hues is weak in a 4-step model with no CFG, but stating the
# allowed set positively and narrowly is not.
ACCENT = ("lit only by violet light, colour palette strictly violet white and black, "
          "monochrome violet, no green, no gold, no orange, dark cinematic, "
          "volumetric fog")

# Subjects rewritten from the original manifest with every palette word removed
# (the old prompts each specified their own colour — that is the root cause of
# the incoherent set) and each pushed to a full-body wide composition.
ARCHETYPES = [
    ("sovereign", 11, "a crowned faceless figure seated upright on a tall polygonal throne"),
    ("sage",      23, "a hooded faceless figure holding a single small glowing lantern aloft"),
    ("warrior",   31, "an armoured faceless figure standing with a spear planted in the ground"),
    ("creator",   37, "a faceless figure drawing a glowing unfinished polygonal form out of empty air"),
    ("magician",  41, "a faceless figure standing before a floating lattice of thin glowing threads"),
    ("lover",     47, "two faceless polygonal figures leaning toward a single small point of light between them"),
    ("explorer",  53, "a lone faceless figure walking away along a narrow path into darkness"),
    ("rebel",     59, "a faceless figure wearing a shattered crown standing before a cracked wall"),
    ("caregiver", 61, "a kneeling faceless figure sheltering a small flame in cupped hands"),
    ("hero",      67, "a faceless figure climbing a narrow flight of polygonal stairs"),
    ("innocent",  71, "a faceless figure standing open-armed in a single narrow shaft of light"),
    ("jester",    73, "a faceless figure holding up a cracked mirror mask at arm's length"),
]

# Escalating composition pressure for retries of portraits that fail the gate.
RETRY_PUSH = [
    "",
    " The figure is very small and distant, occupying only the bottom third of the frame. The top half of the image is completely black and empty.",
    " Silhouette almost lost in darkness. Figure tiny, far away, bottom of frame. Upper two thirds pure black nothing. Almost no light.",
]


def token():
    """Never store the token in the repo — read it from env, home, or WSL."""
    env = os.environ.get("HF_TOKEN", "").strip()
    if env:
        return env
    for p in (os.path.expanduser("~/.hf_token"),
              "//wsl.localhost/Ubuntu/home/lionelke/.hf_token",
              "//wsl$/Ubuntu/home/lionelke/.hf_token"):
        try:
            t = io.open(p).read().strip()
            if t:
                return t
        except OSError:
            pass
    sys.exit("no HF token: set HF_TOKEN, or put it in ~/.hf_token, or WSL ~/.hf_token")


def build(subject, push=""):
    return f"{STYLE}, {subject}, {FRAME}, {ACCENT}.{push}"


def generate(tok, prompt, seed):
    payload = json.dumps({
        "model": MODEL, "prompt": prompt, "seed": seed,
        "size": f"{WIDTH}x{HEIGHT}",
        "response_format": "b64_json",
    }).encode()
    req = urllib.request.Request(ENDPOINT, data=payload, method="POST", headers={
        "Authorization": "Bearer " + tok, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        d = json.loads(r.read())
    return base64.b64decode(d["data"][0]["b64_json"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(REPO, "areas", "alt-ego",
                                                  "archetype-art", "portraits-v2"))
    ap.add_argument("--only", default="")
    ap.add_argument("--attempt", type=int, default=0,
                    help="retry pressure level 0-2 (see RETRY_PUSH)")
    a = ap.parse_args()

    os.makedirs(a.out, exist_ok=True)
    tok = token()
    only = {s.strip() for s in a.only.split(",") if s.strip()}
    work = [x for x in ARCHETYPES if not only or x[0] in only]
    push = RETRY_PUSH[min(a.attempt, len(RETRY_PUSH) - 1)]

    manifest_path = os.path.join(a.out, "manifest.json")
    manifest = {"aesthetic": "hybrid PS1-form / premium cinematic grade",
                "world": "astra", "accent": "#9d8cff",
                "model": MODEL, "provider": "nscale via HF router",
                "licence": "Apache-2.0 (commercial-safe)",
                "size": f"{WIDTH}x{HEIGHT}", "spec": "areas/learning/altego-ui/art-spec.md",
                "archetypes": {}}
    if os.path.exists(manifest_path):
        try:
            manifest = json.load(io.open(manifest_path, encoding="utf-8"))
        except Exception:
            pass

    print(f"model {MODEL} via nscale · {WIDTH}x{HEIGHT} · attempt level {a.attempt}")
    print(f"out   {a.out}\n")
    ok = 0
    for name, seed, subject in work:
        prompt = build(subject, push)
        dest = os.path.join(a.out, f"{name}.jpg")
        for tries in range(3):
            try:
                t0 = time.time()
                raw = generate(tok, prompt, seed + a.attempt * 1000)
                open(dest, "wb").write(raw)
                print(f"  {name:<10} {len(raw)//1024:>4}KB  {time.time()-t0:5.1f}s")
                manifest["archetypes"][name] = {
                    "file": f"portraits-v2/{name}.jpg",
                    "seed": seed + a.attempt * 1000,
                    "attempt": a.attempt, "prompt": prompt}
                ok += 1
                break
            except urllib.error.HTTPError as e:
                body = e.read()[:200].decode("utf-8", "replace")
                print(f"  {name:<10} HTTP {e.code} {body}")
                if e.code in (402, 429):
                    time.sleep(5)
                else:
                    break
            except Exception as e:
                print(f"  {name:<10} {type(e).__name__}: {e}")
                time.sleep(3)

    json.dump(manifest, io.open(manifest_path, "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)
    print(f"\n{ok}/{len(work)} generated -> {a.out}")
    print("next: python platability-gate.py --dir " + a.out)


if __name__ == "__main__":
    main()
