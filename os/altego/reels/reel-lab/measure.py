"""Reel lab: deterministic craft measurement for every cut of a reel. Class C (ffmpeg only, no model, no network).

What it measures, per reel and per section of the 12s grid:
  sharpness   blurdetect (0 = sharp, higher = blurrier), on the master AND on an IG-like re-encode
              (x264 ~3.5 Mbps). The re-encode is a PROXY for Instagram's transcode, not Instagram's encoder.
              The delta (proxy - master) is how much a cut loses to compression.
  detail      siti SI (spatial information: edges/texture)
  motion      siti TI (temporal information: frame-to-frame change)
  cuts        scdet scene changes (threshold 10)
  look        signalstats YAVG (brightness), SATAVG (saturation)
  sound       ebur128 integrated LUFS, LRA, true peak; first-second loudness (the hook)
Also writes a 6-frame contact sheet per reel.

Usage:  python os/altego/reels/reel-lab/measure.py [reel_dir]      (default: 2026-10-05-chasing-greatness)
Out:    reel-lab/runs/<reel>/<date>.json  + reel-lab/runs/<reel>/sheets/*.png
This is the MEASUREMENT half. Audience numbers (reach, 3s hold, watch-through, saves, shares) attach later
from /posted + Instagram insights; until a cut is posted, nothing here says what audiences prefer.
"""
import os, sys, re, json, glob, statistics, subprocess, datetime, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REELS = os.path.dirname(HERE)
FPS = 30
SECTIONS = {"basketball": (0, 59), "tennis": (60, 119), "sprint": (120, 179), "freeze": (180, 209),
            "cards": (210, 284), "endcard": (285, 359)}
FOOTAGE = ("basketball", "tennis", "sprint")
PROXY = ["-c:v", "libx264", "-preset", "medium", "-b:v", "3500k", "-maxrate", "3500k", "-bufsize", "7000k",
         "-pix_fmt", "yuv420p"]
SHEET_FRAMES = (20, 75, 160, 200, 250, 340)

def run(a, cwd=None):
    r = subprocess.run(a, capture_output=True, text=True, cwd=cwd, stdin=subprocess.DEVNULL)
    if r.returncode: sys.exit(f"{' '.join(a[:6])}...\n{r.stderr[-1500:]}")
    return r.stderr

def frame_meta(path, vf, tmp):
    """Run a filter chain ending in metadata=print; return {frame: {key: float}}."""
    out = "meta.txt"
    run(["ffmpeg", "-v", "error", "-y", "-i", path, "-an", "-vf", f"{vf},metadata=mode=print:file={out}",
         "-f", "null", "-"], cwd=tmp)
    frames, cur = {}, None
    with open(os.path.join(tmp, out), encoding="utf-8", errors="replace") as fh:
        for line in fh:
            m = re.match(r"frame:(\d+)", line)
            if m: cur = int(m.group(1)); frames[cur] = {}; continue
            m = re.match(r"lavfi\.([\w.]+)=(-?[\d.]+(?:e-?\d+)?)", line.strip())
            if m and cur is not None: frames[cur][m.group(1)] = float(m.group(2))
    return frames

def sect(frames, key, lo, hi):
    v = [frames[f][key] for f in range(lo, hi + 1) if f in frames and key in frames[f]]
    return round(statistics.mean(v), 3) if v else None

def loudness(path, start=None, dur=None):
    a = ["ffmpeg", "-hide_banner", "-nostats"]
    if start is not None: a += ["-ss", str(start), "-t", str(dur)]
    err = run(a + ["-i", path, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"])
    tail = err[err.rfind("Summary:"):]
    g = lambda pat: (float(m.group(1)) if (m := re.search(pat, tail)) else None)
    return {"lufs": g(r"I:\s+(-?[\d.]+) LUFS"), "lra": g(r"LRA:\s+(-?[\d.]+) LU"),
            "true_peak": g(r"Peak:\s+(-?[\d.]+) dBFS")}

def measure(path, sheets, tmp):
    name = os.path.basename(path).replace("_1080x1920_30fps.mp4", "")
    probe = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", path],
                                      capture_output=True, text=True).stdout)
    v = next(s for s in probe["streams"] if s["codec_type"] == "video")
    has_audio = any(s["codec_type"] == "audio" for s in probe["streams"])
    master = frame_meta(path, "blurdetect=block_width=32:block_height=32,siti,signalstats,scdet=threshold=10", tmp)
    prox = os.path.join(tmp, "proxy.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-i", path, "-an", *PROXY, prox])
    proxy = frame_meta(prox, "blurdetect=block_width=32:block_height=32", tmp)
    rec = {"reel": name, "file": os.path.relpath(path, REELS).replace(os.sep, "/"),
           "frames": int(v.get("nb_frames", 0)), "duration": round(float(probe["format"]["duration"]), 3),
           "mbps": round(int(probe["format"]["bit_rate"]) / 1e6, 2),
           "cuts": sorted(f for f, m in master.items() if m.get("scd.score", 0) >= 10 and f > 0),
           "sections": {}}
    for s, (lo, hi) in SECTIONS.items():
        rec["sections"][s] = {"blur": sect(master, "blur", lo, hi), "blur_proxy": sect(proxy, "blur", lo, hi),
                              "si": sect(master, "siti.si", lo, hi), "ti": sect(master, "siti.ti", lo, hi),
                              "yavg": sect(master, "signalstats.YAVG", lo, hi),
                              "sat": sect(master, "signalstats.SATAVG", lo, hi)}
        b, p = rec["sections"][s]["blur"], rec["sections"][s]["blur_proxy"]
        rec["sections"][s]["blur_delta"] = round(p - b, 3) if b is not None and p is not None else None
    foot = [rec["sections"][s] for s in FOOTAGE]
    rec["footage"] = {k: round(statistics.mean(x[k] for x in foot), 3)
                      for k in ("blur", "blur_proxy", "blur_delta", "si", "ti", "yavg", "sat")}
    rec["hook"] = {"ti_0_1.5s": sect(master, "siti.ti", 0, 44), "si_0_1.5s": sect(master, "siti.si", 0, 44),
                   "cuts_0_3s": sum(1 for f in rec["cuts"] if f < 90)}
    rec["audio"] = (dict(loudness(path), first_second=loudness(path, 0, 1)["lufs"]) if has_audio else None)
    sel = "+".join(f"eq(n\\,{f})" for f in SHEET_FRAMES)
    sheet = os.path.join(sheets, f"{name}.png")
    run(["ffmpeg", "-v", "error", "-y", "-i", path, "-vf", f"select='{sel}',scale=270:-2,tile=6x1",
         "-frames:v", "1", "-fps_mode", "passthrough", sheet])
    rec["sheet"] = os.path.relpath(sheet, REELS).replace(os.sep, "/")
    return rec

def main():
    reel = sys.argv[1] if len(sys.argv) > 1 else "2026-10-05-chasing-greatness"
    files = sorted(f for f in glob.glob(os.path.join(REELS, reel, "pagani", "preview", "*.mp4"))
                   if not os.path.basename(f).startswith("COMPARE"))
    out_dir = os.path.join(HERE, "runs", reel); sheets = os.path.join(out_dir, "sheets")
    os.makedirs(sheets, exist_ok=True)
    recs = []
    with tempfile.TemporaryDirectory() as tmp:
        for f in files:
            print("measuring", os.path.basename(f), flush=True)
            recs.append(measure(f, sheets, tmp))
    out = os.path.join(out_dir, f"{datetime.date.today().isoformat()}.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump({"reel": reel, "measured": datetime.datetime.now().isoformat(timespec="seconds"),
                   "proxy": "x264 3.5 Mbps CBR-ish (stand-in for Instagram's transcode, not the real encoder)",
                   "cuts": recs}, fh, indent=1)
    print("wrote", out)
    hdr = f"{'cut':58} {'blur':>6} {'b@IG':>6} {'loss':>6} {'SI':>6} {'TI':>6} {'sat':>6} {'cuts':>4} {'LUFS':>6} {'hook':>6}"
    print(hdr)
    for r in recs:
        f, a = r["footage"], r["audio"] or {}
        print(f"{r['reel'][:58]:58} {f['blur']:6.3f} {f['blur_proxy']:6.3f} {f['blur_delta']:6.3f} {f['si']:6.1f} "
              f"{f['ti']:6.1f} {f['sat']:6.1f} {len(r['cuts']):4d} {a.get('lufs') or 0:6.1f} {a.get('first_second') or 0:6.1f}")

if __name__ == "__main__":
    main()
