"""REAL-athlete cut v7 = v6 with HD/4K source files swapped in per segment (2026-10-07).

Kenneth sources the files himself (PRISM never downloads broadcast footage) into ../source/hd/:
    bb.mp4  MJ 1998 G6 last shot        (PSV4K "Cinematic View ... Final minute", 3840x2160 HDR upscale)
    tn.mp4  Djokovic Paris 2024 MP       (Olympics I-BRgX4oceo 1080p50, or IVDOSe7Hocw 1080p60)
    sp.mp4  Bolt Beijing 2008 100m final (Olympics Q11AxHv5PK8 1080p25 full replay)
Any file missing -> that sport keeps the screen recording (v6 behaviour), so a partial swap still builds.

Times + crops for the HD files live in ../source/hd/hd_map.json (filled from contact sheets: `python sheets.py`):
    {"bb": [[t, cx, cy, h], ...one per SEG row of that sport, in order...], "tn": [...], "sp": [...],
     "freeze": [t, cx, cy, h]}
cx, cy, h are FRACTIONS of the source frame (0..1), so 1080p and 4K files share one format.
HDR (bt2020/PQ or HLG) sources are tonemapped to bt709 SDR (zscale + hable) before anything else.

Run:  python real_v7.py            -> v4/picture_raw + v5_hard picture, built from HD where present
then: CUTS=hard python real_v5.py is NOT needed (this calls it); continue with the v6 card/assemble steps
      printed at the end.
"""
import os, sys, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("CUTS", "hard")
import real_v3 as v3, real_v4 as v4, treat

HD = os.path.join(treat.ROOT, "source", "hd")
MAP = os.path.join(HD, "hd_map.json")
hdmap = json.load(open(MAP)) if os.path.exists(MAP) else {}
SOURCES = {s: os.path.join(HD, f"{s}.mp4") for s in ("bb", "tn", "sp")}

def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height,color_transfer", "-of", "json", path], capture_output=True, text=True)
    s = json.loads(r.stdout)["streams"][0]
    return s["width"], s["height"], s.get("color_transfer", "")

TONEMAP = ("zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,"
           "zscale=t=bt709:m=bt709:r=tv,format=yuv420p,")

def hd_geom(path, cx, cy, h):
    W, H, trc = probe(path)
    hh = min(round(h * H / 2) * 2, H); ww = round(hh * 9 / 16 / 2) * 2
    x = int(min(max(cx * W - ww / 2, 0), W - ww)); y = int(min(max(cy * H - hh / 2, 0), H - hh))
    pre = TONEMAP if trc in ("smpte2084", "arib-std-b67") else ""
    return (f"{pre}crop={ww}:{hh}:{x}:{y},scale=1080:1920:flags=lanczos,{v3.UNSHARP},setsar=1,"
            f"{v3.NORM},format=yuv420p")

def usable(sport):
    return os.path.exists(SOURCES[sport]) and len(hdmap.get(sport, [])) == sum(1 for s in v3.SEG if s[0] == sport)

_orig_segment = v3.segment
_count = {}

def segment(i, sport, f0, n, t, speed, box, rect):
    if not usable(sport):
        return _orig_segment(i, sport, f0, n, t, speed, box, rect)
    k = _count.get(sport, 0); _count[sport] = k + 1
    if hdmap[sport][k] is None:      # null entry = this segment keeps the screen recording (e.g. a shot the HD file lacks)
        return _orig_segment(i, sport, f0, n, t, speed, box, rect)
    ht, cx, cy, h = hdmap[sport][k]
    src, out = SOURCES[sport], os.path.join(v3.OUT, f"seg_{i:02d}.mp4")
    g = hd_geom(src, cx, cy, h)
    if speed == 0.0:
        v3.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ht:.3f}", "-i", src, "-an", "-frames:v", "1",
                "-vf", f"{g},loop=loop={n-1}:size=1:start=0,setpts=N/30/TB", *v3.ENC, "-frames:v", str(n), out])
    else:
        v3.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ht:.3f}", "-i", src, "-an",
                "-vf", f"setpts=(PTS-STARTPTS)/{speed},fps=30,{g}", *v3.ENC, "-frames:v", str(n), out])
    return out

v3.segment = segment

def freeze_still(dst):
    if usable("sp") and "freeze" in hdmap:
        t, cx, cy, h = hdmap["freeze"]
        v3.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", SOURCES["sp"], "-an", "-frames:v", "1",
                "-vf", hd_geom(SOURCES["sp"], cx, cy, h), dst])
        return True
    return False

if __name__ == "__main__":
    used = [s for s in ("bb", "tn", "sp") if usable(s)]
    print("HD sources in use:", used or "none (all from the screen recording)")
    v4.main()                                   # builds v4/picture_raw_F000-209.mp4 with the patched segment()
    if freeze_still(os.path.join(v4.OUT, "freeze_still.png")):
        print("freeze still re-taken from the HD Bolt file -> rerun v4.main's freeze step")
        frz = os.path.join(v4.OUT, "seg_99_freeze.mp4")
        v3.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i",
                os.path.join(v4.OUT, "freeze_still.png"), "-vf", "format=yuv420p,setsar=1", "-frames:v", "30",
                *v3.ENC, frz])
        v3.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(v4.OUT, "concat.txt"),
                "-c", "copy", os.path.join(v4.OUT, "picture_raw_F000-209.mp4")])
    import real_v5
    os.makedirs(real_v5.OUT, exist_ok=True)
    real_v5.fx(os.path.join(v4.OUT, "picture_raw_F000-209.mp4"), os.path.join(real_v5.OUT, "picture_F000-209.mp4"))
    print("next: extract v5_hard F180-209 frames -> V6=1 node cards_v6.mjs -> V6=1 CUTS=hard bash assemble_real_v5.sh")
