#!/usr/bin/env python3
"""
Motion / production-craft audit — deterministic, Class C.

`audit.py` measures the COPY. This measures the CRAFT: how much of a reel is
actually moving, how often it cuts, whether anything but text is on screen, and
how the rendered output compares to real generated footage.

Two sources, because a spec and a rendered file disagree in useful ways:
  * spec.json     -> scene count, cut rate, background coverage, audio setting
  * the mp4       -> real duration, bitrate, and scene-change count via ffmpeg

SCENE-CHANGE DETECTION is the load-bearing measurement. ffmpeg's scene filter
scores frame-to-frame difference; a hard cut scores high, a slow zoom scores
near zero. Run at a low threshold it answers "does this thing ever actually
cut" without anyone having to watch it.

A bits-per-pixel-per-second proxy was tried first and DOES NOT WORK - recorded
here so nobody re-derives it. Measured 2026-08-25: a rendered reel is 0.894
bpps while real generated LTX motion is 0.671 and 1.393 bpps, so the slideshow
sits *between* two real-motion clips. h264 spends bits on fine detail, and a
1080p photographic still under crisp display type is extremely detailed whether
or not anything moves. Bitrate measures detail, not motion.

  python bin/reels/motion-audit.py             # spec-level only (fast)
  python bin/reels/motion-audit.py --probe 12  # also probe N rendered mp4s
"""
import json, os, sys, subprocess, argparse, statistics, collections

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
QUEUE = os.path.join(ROOT, "areas", "reels", "queue")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit import (INTRO_SECONDS, OUTRO_SECONDS, STAT_SECONDS, QUOTE_SECONDS,  # noqa: E402
                   DEFAULT_SPC, readable_seconds, words)

# The renderer's entire motion vocabulary, read from src/shared.tsx.
KEN_BURNS = (1.08, 1.18)     # ImageLayer scale over a scene
BG_DRIFT = (1.04, 1.12)      # Background scale over 300 frames
FPS = 30


def have(cmd):
    try:
        subprocess.run([cmd, "-version"], capture_output=True, timeout=10)
        return True
    except Exception:
        return False


def scenes_for(spec):
    """(label, seconds) for every scene the renderer will lay down."""
    out = [("intro", INTRO_SECONDS)]
    tmpl = spec.get("template", "points")
    spc = spec.get("secondsPerCard") or DEFAULT_SPC
    st = spec.get("stat")
    if tmpl == "stat" and isinstance(st, dict):
        out.append(("stat", readable_seconds(st.get("label"), STAT_SECONDS)))
    elif tmpl == "quote":
        out.append(("quote", QUOTE_SECONDS))
    for c in (spec.get("cards") or []):
        if isinstance(c, dict) and c.get("text"):
            t = c["text"] + ((" " + c["sub"]) if c.get("sub") else "")
            out.append(("card", readable_seconds(t, spc)))
    out.append(("outro", OUTRO_SECONDS))
    return out


def probe(path):
    """Real duration, bitrate and scene-change count for a rendered mp4."""
    try:
        r = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries",
             "format=duration,bit_rate,size", "-show_entries",
             "stream=width,height,nb_frames", "-of", "json", path],
            capture_output=True, text=True, timeout=60)
        d = json.loads(r.stdout or "{}")
        fmt = d.get("format", {})
        vs = next((s for s in d.get("streams", []) if s.get("width")), {})
        dur = float(fmt.get("duration") or 0)
        size = int(fmt.get("size") or 0)
        w, h = int(vs.get("width") or 0), int(vs.get("height") or 0)
        kbps = (size * 8 / dur / 1000.0) if dur else 0.0
        # bits per pixel per second — resolution-independent motion proxy
        bpps = (size * 8 / dur / float(w * h)) if dur and w and h else 0.0
        return {"duration": dur, "kbps": kbps, "w": w, "h": h, "bpps": bpps}
    except Exception as e:
        return {"error": str(e)}


def scene_changes(path, thresh=0.04):
    """Count real visual cuts ffmpeg detects.

    The threshold is deliberately low. At 0.30 the reels scored 0, which could
    have been the threshold's fault; re-run at 0.30 / 0.15 / 0.08 / 0.04 / 0.02
    it is still 0, so the result is the footage and not the setting."""
    try:
        r = subprocess.run(
            ["ffmpeg", "-v", "error", "-i", path, "-filter:v",
             "select='gt(scene,%s)',showinfo" % thresh, "-f", "null", "-"],
            capture_output=True, text=True, timeout=180)
        return r.stderr.count("pts_time")
    except Exception:
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--probe", type=int, default=0, help="probe N rendered mp4s")
    a = ap.parse_args()

    specs = []
    for d in sorted(os.listdir(QUEUE)):
        p = os.path.join(QUEUE, d, "spec.json")
        if not os.path.exists(p):
            continue
        try:
            s = json.load(open(p, encoding="utf-8-sig"))
        except Exception:
            continue
        sc = scenes_for(s)
        total = sum(x[1] for x in sc)
        scene_list = list(s.get("cards") or [])
        if isinstance(s.get("stat"), dict):
            scene_list.append(s["stat"])
        with_bg = sum(1 for c in scene_list
                      if isinstance(c, dict) and c.get("imagePrompt"))
        specs.append({
            "id": d, "brand": (s.get("brand") or "?"), "mp4": os.path.join(QUEUE, d, "reel.mp4"),
            "n_scenes": len(sc), "seconds": total,
            "cuts_per_sec": (len(sc) - 1) / total if total else 0,
            "bg_scenes": with_bg, "body_scenes": len(scene_list),
            "music": s.get("music", "brand"),
        })

    print("=" * 74)
    print("MOTION / PRODUCTION-CRAFT AUDIT".center(74))
    print("=" * 74)

    for brand in sorted(set(s["brand"] for s in specs)):
        b = [s for s in specs if s["brand"] == brand]
        n = len(b)
        cps = [s["cuts_per_sec"] for s in b]
        bg_total = sum(s["bg_scenes"] for s in b)
        body_total = sum(s["body_scenes"] for s in b)
        print("\n%s   n=%d" % (brand.upper(), n))
        print("  scenes per reel     : median %.0f" % statistics.median([s["n_scenes"] for s in b]))
        print("  CUT RATE            : median %.2f cuts/sec  (short-form norm 0.5-1.5)"
              % statistics.median(cps))
        print("  body scenes with art: %d/%d  (%.0f%% render on a bare gradient)"
              % (bg_total, body_total,
                 100.0 * (body_total - bg_total) / body_total if body_total else 0))
        mus = collections.Counter(s["music"] for s in b)
        print("  audio               : %s" % dict(mus))

    print("\n" + "-" * 74)
    print("MOTION VOCABULARY (the whole of it, from src/shared.tsx)")
    print("-" * 74)
    print("  ImageLayer  : scale %.2f -> %.2f over the scene   (a %.0f%% slow zoom)"
          % (KEN_BURNS[0], KEN_BURNS[1],
             100.0 * (KEN_BURNS[1] - KEN_BURNS[0]) / KEN_BURNS[0]))
    print("  Background  : scale %.2f -> %.2f over 300 frames  (a %.0f%% drift)"
          % (BG_DRIFT[0], BG_DRIFT[1],
             100.0 * (BG_DRIFT[1] - BG_DRIFT[0]) / BG_DRIFT[0]))
    print("  Text        : per-word rise + fade, capped at 0.40s")
    print("  Scene edges : 8-frame cross-blend")
    print("  Camera moves: none.  Cuts within a scene: none.  Live footage: NOT SUPPORTED")
    print("                (schema.ts card accepts `image` only - there is no video field)")

    if a.probe:
        if not (have("ffprobe") and have("ffmpeg")):
            print("\nffmpeg/ffprobe not available - skipping the rendered-file probe")
            return
        pool = [s for s in specs if os.path.exists(s["mp4"])][: a.probe]
        print("\n" + "-" * 74)
        print("RENDERED OUTPUT - probing %d of %d files on disk"
              % (len(pool), sum(1 for s in specs if os.path.exists(s["mp4"]))))
        print("-" * 74)
        rows = []
        for s in pool:
            m = probe(s["mp4"])
            if "error" in m:
                continue
            m["cuts"] = scene_changes(s["mp4"])
            m["id"] = s["id"]
            rows.append(m)
            print("  %-46s %5.1fs %6.0fkbps  %dx%d  cuts=%s"
                  % (s["id"][:46], m["duration"], m["kbps"], m["w"], m["h"],
                     m["cuts"] if m["cuts"] is not None else "?"))
        if rows:
            print("\n  median bitrate      : %.0f kbps" % statistics.median([r["kbps"] for r in rows]))
            print("  median bits/px/sec  : %.4f   <- NOT a motion signal, see header"
                  % statistics.median([r["bpps"] for r in rows]))
            det = [r["cuts"] for r in rows if r["cuts"] is not None]
            if det:
                print("  median cuts DETECTED: %.0f  (vs %.0f scene boundaries authored)"
                      % (statistics.median(det),
                         statistics.median([s["n_scenes"] - 1 for s in pool])))
                print("  -> a cross-blend between two text cards over the same still")
                print("     does not register as a visual cut, because visually it isn't one.")


if __name__ == "__main__":
    main()
