"""Showcase lab, step 2: download -> measure -> contact sheet -> delete. Class C (ffmpeg only, no model).

For every sampled video in raw/*.json not yet in extract.jsonl:
  1. yt-dlp downloads the public video at <=720p into media/ (internal analysis only, never republished),
     plus the platform's own ASR caption track when one exists (TikTok subtitles / YouTube "-orig" auto-captions).
  2. ffprobe + one ffmpeg pass (reusing reel-lab/measure.py's frame_meta + loudness) on a 240px-wide proxy:
     scdet (cuts), siti (motion TI / detail SI), signalstats (brightness, saturation); ebur128 loudness.
  3. Keyframes at 0.1/1/2/3 s and just after each later cut -> keyframes/<id>.jpg (one small contact sheet).
  4. The video is deleted. media/ is capped at 2 GB and is gitignored.
A failure is logged with its reason and the row is written with status != ok; no field is ever guessed.

Usage: python extract.py [--force] [id ...]
"""
import json, os, sys, re, glob, time, shutil, statistics, subprocess, tempfile
S = os.path.dirname(os.path.abspath(__file__))
FF = r"C:/Users/lionelke/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-8.1.1-full_build/bin"
if os.path.isdir(FF): os.environ["PATH"] = FF + os.pathsep + os.environ["PATH"]
sys.path.insert(0, os.path.join(S, "..", "reels", "reel-lab")); sys.path.insert(0, S)
import measure  # frame_meta(path, vf, tmp) + loudness(path, start, dur); both shell out to ffmpeg on PATH
from collect import ytdlp, log, RAW

MEDIA = os.path.join(S, "media"); os.makedirs(MEDIA, exist_ok=True)
KF = os.path.join(S, "keyframes"); os.makedirs(KF, exist_ok=True)
OUT = os.path.join(S, "extract.jsonl")
CAP_BYTES = 2 * 1024 ** 3
CUT_T, MIN_GAP, DIFF_FLOOR, SOFT_FLOOR = 10.0, 0.25, 12.0, 14.0          # scdet score threshold (same as measure.py) and flash-merge gap (s)
FONT = "C\\:/Windows/Fonts/arialbd.ttf"

def sh(a, t=600):
    r = subprocess.run(a, capture_output=True, text=True, timeout=t, stdin=subprocess.DEVNULL, encoding="utf-8", errors="replace")
    if r.returncode: raise RuntimeError(f"{a[0]} rc={r.returncode}: {r.stderr[-400:]}")
    return r

def dir_bytes(d): return sum(os.path.getsize(p) for p in glob.glob(os.path.join(d, "*")) if os.path.isfile(p))

def vtt_words(path):
    """Unique caption words from a VTT (YouTube rolling captions repeat lines; dedupe consecutive)."""
    lines, last = [], None
    for l in open(path, encoding="utf-8", errors="replace"):
        l = l.strip()
        if not l or "-->" in l or l.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")) or l.isdigit(): continue
        l = re.sub(r"<[^>]+>", "", l); l = re.sub(r"\[[^\]]*\]", "", l).strip()   # drop tags and [Music]/[Applause]
        if l and l != last: lines.append(l); last = l
    text = " ".join(lines)
    # rolling captions: collapse repeated prefix overlaps by keeping unique consecutive words windows
    words = text.split()
    dedup = []
    for w in words:
        if len(dedup) >= 1 and dedup[-1] == w: continue
        dedup.append(w)
    return dedup, text[:400]

def aspect(w, h):
    if not w or not h: return None
    r = w / h
    return "9:16" if r < 0.62 else ("4:5" if r < 0.9 else ("1:1" if r < 1.1 else ("4:3" if r < 1.5 else "16:9")))

def cuts_from(frames, fps):
    t = sorted(f / fps for f, m in frames.items() if m.get("scd.score", 0) >= CUT_T and f > 0)
    out = []
    for x in t:
        if not out or x - out[-1] >= MIN_GAP: out.append(round(x, 3))
    return out

def diff_cuts(path, portrait):
    """Primary cut detector (scdet missed cuts inside letterboxed / small active regions in testing on 2026-10-07:
    a costar post with a visible cut every ~0.5s scored 0 scdet peaks). Decode at 30 fps to a 32x56 (or 56x32) gray
    thumbnail, keep only pixels that actually change over the video (mask out letterbox bars, static caption bands),
    and call a hard cut where the masked mean |frame - prev| is a local spike: >= DIFF_FLOOR and >= 3x the median of
    the surrounding +-8 frames. Also counts dips to black (masked mean luma < 14 between brighter frames)."""
    W, H = (32, 56) if portrait else (56, 32)
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-an", "-vf", f"fps=30,scale={W}:{H},format=gray",
                        "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, stdin=subprocess.DEVNULL)
    raw, n = r.stdout, W * H
    fr = [raw[i:i + n] for i in range(0, len(raw) - n + 1, n)]
    if len(fr) < 3: return [], 0, []
    T = len(fr)
    mean = [sum(f[j] for f in fr) / T for j in range(n)]
    var = [sum((f[j] - mean[j]) ** 2 for f in fr) / T for j in range(n)]
    mask = [j for j in range(n) if var[j] > 16]
    if len(mask) < 0.1 * n: mask = list(range(n))
    m = len(mask)
    d = [0.0] + [sum(abs(fr[i][j] - fr[i - 1][j]) for j in mask) / m for i in range(1, T)]
    lum = [sum(fr[i][j] for j in mask) / m for i in range(T)]
    cuts = []
    for i in range(6, T):
        win = sorted(d[max(1, i - 8):i] + d[i + 1:i + 9])
        loc = win[len(win) // 2] if win else 0
        if d[i] >= DIFF_FLOOR and d[i] >= 3 * max(loc, 1.0):
            t = i / 30.0
            if not cuts or t - cuts[-1] >= MIN_GAP: cuts.append(round(t, 3))
    # soft transitions (dissolve / whip / zoom / morph): content changes over a 6-frame lag without a 1-frame spike
    K = 6
    dk = [0.0] * T
    for i in range(K, T):
        dk[i] = sum(abs(fr[i][j] - fr[i - K][j]) for j in mask) / m
    soft = []
    for i in range(K + 3, T):
        lo, hi = max(K, i - 20), min(T, i + 21)
        win = sorted(dk[lo:hi]); loc = win[len(win) // 2]
        if dk[i] < SOFT_FLOOR or dk[i] < 2.5 * max(loc, 1.0): continue
        if dk[i] < max(dk[max(K, i - 6):min(T, i + 7)]): continue
        t = round((i - K / 2) / 30.0, 3)
        if any(abs(t - c) <= 0.3 for c in cuts) or any(abs(t - x) < 0.45 for x in soft): continue
        soft.append(t)
    dips, dark = 0, False
    for i in range(T):
        if lum[i] < 14 and not dark:
            dark = True
            if 0 < i and max(lum[:i]) > 30: dips += 1
        elif lum[i] >= 14: dark = False
    return cuts, dips, soft

def sheet(path, vid, dur, cuts, portrait, tmp):
    times = [0.1, 1.0, 2.0, 3.0]
    later = [c + 0.2 for c in cuts if c > 3.05 and c + 0.2 < dur]
    if len(later) > 12: later = [later[round(i * (len(later) - 1) / 11)] for i in range(12)]
    times += later
    if len(times) < 12 and dur > 4:   # few cuts (one long take): fill evenly so the sheet still shows the arc
        step = (dur - 3.2) / (13 - len(times))
        times += [3.2 + step * i for i in range(1, 13 - len(times))]
    times = sorted({round(t, 2) for t in times if t < dur - 0.05})
    tw, th = (200, 356) if portrait else (320, 180)
    cutset = {round(c + 0.2, 2) for c in cuts}
    for i, t in enumerate(times):
        tag = f"{t:.1f}s" + (" CUT" if round(t, 2) in cutset else "")
        vf = (f"scale={tw}:{th}:force_original_aspect_ratio=decrease,pad={tw}:{th}:(ow-iw)/2:(oh-ih)/2,"
              f"drawtext=fontfile='{FONT}':text='{tag}':x=4:y=4:fontsize=16:fontcolor=yellow:box=1:boxcolor=black@0.7")
        sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", path, "-frames:v", "1", "-vf", vf, os.path.join(tmp, f"k{i:02d}.jpg")])
    cols = 8 if portrait else 4
    rows = -(-len(times) // cols)
    out = os.path.join(KF, f"{vid}.jpg")
    sh(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(tmp, "k%02d.jpg"), "-vf", f"tile={cols}x{rows}:padding=2",
        "-frames:v", "1", "-q:v", "6", out])
    return os.path.relpath(out, S).replace(os.sep, "/"), times

def measure_file(path, vid, tmp, acct_handle, platform):
    """Measure a local file (no download, never deleted). Used for our own cuts, e.g. the launch film."""
    return _measure(path, vid, tmp, {"id": vid, "account": acct_handle, "platform": platform,
                                     "extracted": time.strftime("%Y-%m-%d")}, delete=False)

def extract(acct, v, tmp):
    vid = v["id"]
    if acct["platform"] == "tiktok" and v.get("width") is None:
        raise RuntimeError("photo carousel (TikTok exposes audio-only formats): not a video, excluded")
    if dir_bytes(MEDIA) > CAP_BYTES: raise RuntimeError("media/ over 2 GB cap")
    langs = ",".join(k for k in (v.get("sub_tracks") or {}))
    args = ["-f", "b[height<=720]/bv*[height<=720]+ba/b", "-S", "res:720", "--ffmpeg-location", FF,
            "--merge-output-format", "mp4", "-o", os.path.join(MEDIA, f"{vid}.%(ext)s"), "--no-playlist"]
    if langs: args += ["--write-subs", "--write-auto-subs", "--sub-langs", langs, "--sub-format", "vtt"]
    out, err = ytdlp(args + [v["url"]], 400)
    vids = [p for p in glob.glob(os.path.join(MEDIA, f"{vid}.*")) if p.endswith((".mp4", ".webm", ".mkv"))]
    if not vids: raise RuntimeError("download failed: " + err[-200:])
    return _measure(vids[0], vid, tmp, {"id": vid, "account": acct["handle"], "platform": acct["platform"],
                                        "extracted": time.strftime("%Y-%m-%d")}, delete=True)

def _measure(path, vid, tmp, row, delete=True):
    try:
        pr = json.loads(sh(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", path]).stdout)
        vs = next(s for s in pr["streams"] if s["codec_type"] == "video")
        num, den = (vs.get("avg_frame_rate") or "30/1").split("/")
        fps = float(num) / float(den) if float(den) else 30.0
        w, h = int(vs["width"]), int(vs["height"])
        dur = float(pr["format"]["duration"])
        has_audio = any(s["codec_type"] == "audio" for s in pr["streams"])
        frames = measure.frame_meta(path, "scale=240:-2,scdet=threshold=5,siti,signalstats", tmp)
        scd_cuts = cuts_from(frames, fps)
        hard, dips, soft = diff_cuts(path, h > w)
        cuts = sorted(hard + soft)   # every shot change; hard vs soft kept separately below
        bounds = [0.0] + cuts + [dur]
        shots = [round(b - a, 3) for a, b in zip(bounds, bounds[1:]) if b - a > 0.04]
        cutf = {round(c * fps) for c in cuts}
        def mean(key, lo=0, hi=None, skipcuts=False):
            xs = [m[key] for f, m in frames.items() if key in m and f / fps >= lo and (hi is None or f / fps < hi)
                  and not (skipcuts and any(abs(f - c) <= 1 for c in cutf))]
            return round(statistics.mean(xs), 2) if xs else None
        row.update({"status": "ok", "duration_s": round(dur, 2), "fps": round(fps, 2), "width": w, "height": h,
                    "aspect": aspect(w, h), "n_cuts": len(cuts), "cuts": cuts, "cuts_per_10s": round(10 * len(cuts) / dur, 2) if dur else None,
                    "shot_median_s": round(statistics.median(shots), 2) if shots else None,
                    "shot_mean_s": round(statistics.mean(shots), 2) if shots else None,
                    "shot_max_s": max(shots) if shots else None,
                    "first_cut_s": cuts[0] if cuts else None, "cuts_first_3s": sum(1 for c in cuts if c < 3),
                    "ti_mean": mean("siti.ti"), "ti_in_shot": mean("siti.ti", skipcuts=True), "ti_first_3s": mean("siti.ti", 0, 3),
                    "si_mean": mean("siti.si"), "yavg": mean("signalstats.YAVG"), "sat": mean("signalstats.SATAVG"),
                    "has_audio": has_audio, "scd_threshold": CUT_T, "cut_detector": f"pixel-diff spike (floor {DIFF_FLOOR}, 3x local median, 32px mask)",
                    "scd_cuts": scd_cuts, "dips_to_black": dips, "hard_cuts": hard, "soft_transitions": soft,
                    "soft_share": round(len(soft) / len(cuts), 2) if cuts else None,
                    "scd_peaks": [[round(f / fps, 2), round(m["scd.score"], 1)] for f, m in sorted(frames.items()) if m.get("scd.score", 0) >= 5][:400]})
        if has_audio:
            try:
                L = measure.loudness(path); row.update({"lufs": L["lufs"], "lra": L["lra"], "true_peak": L["true_peak"],
                                                       "lufs_first_s": measure.loudness(path, 0, 1)["lufs"]})
            except SystemExit as e: row["loudness_err"] = str(e)[-200:]
        subs = glob.glob(os.path.join(MEDIA, f"{vid}.*.vtt")) if delete else []
        if subs:
            words, text = vtt_words(subs[0])
            row.update({"asr_track": os.path.basename(subs[0]).split(".")[-2], "speech_words": len(words),
                        "speech_wps": round(len(words) / dur, 2) if dur else None, "asr_text": text})
        else:
            row.update({"asr_track": None, "speech_words": None, "speech_wps": None})
        row["sheet"], row["sheet_times"] = sheet(path, vid, dur, cuts, h > w, tmp)
    finally:
        for p in (glob.glob(os.path.join(MEDIA, f"{vid}.*")) if delete else []):
            try: os.remove(p)
            except OSError: pass
    return row

def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if "--local" in sys.argv:   # python extract.py --local <file.mp4> <id>  -> ours/<id>.json (file kept)
        i = sys.argv.index("--local"); path, vid = sys.argv[i + 1], sys.argv[i + 2]
        os.makedirs(os.path.join(S, "ours"), exist_ok=True)
        with tempfile.TemporaryDirectory(dir=os.path.join(S, "mei")) as tmp:
            row = measure_file(os.path.abspath(path), vid, tmp, "altego", "local")
        json.dump(row, open(os.path.join(S, "ours", f"{vid}.json"), "w", encoding="utf-8"), indent=1)
        print(json.dumps({k: row.get(k) for k in ["duration_s", "n_cuts", "shot_median_s", "cuts_first_3s", "ti_mean", "lufs", "sheet"]}))
        return
    force = "--force" in sys.argv
    ids = {a for a in sys.argv[1:] if not a.startswith("--")}
    done = {}
    if os.path.exists(OUT):
        for l in open(OUT, encoding="utf-8"):
            if l.strip(): r = json.loads(l); done[r["id"]] = r
    for fn in sorted(glob.glob(os.path.join(RAW, "*.json"))):
        acct = json.load(open(fn, encoding="utf-8"))
        for v in acct["videos"]:
            if ids and v["id"] not in ids: continue
            if v["id"] in done and done[v["id"]].get("status") == "ok" and not force: continue
            if v["id"] in done and done[v["id"]].get("attempts", 0) >= 2 and not force: continue
            t0 = time.time()
            with tempfile.TemporaryDirectory(dir=os.path.join(S, "mei")) as tmp:
                try:
                    row = extract(acct, v, tmp)
                except (Exception, SystemExit) as e:
                    row = {"id": v["id"], "account": acct["handle"], "platform": acct["platform"], "status": "fail",
                           "err": repr(e)[:300], "attempts": done.get(v["id"], {}).get("attempts", 0) + 1, "extracted": time.strftime("%Y-%m-%d")}
                    log(handle=acct["handle"], id=v["id"], step="extract", status="fail", err=repr(e)[:300])
            done[v["id"]] = row
            with open(OUT, "w", encoding="utf-8") as f:
                for r in done.values(): f.write(json.dumps(r, ensure_ascii=False) + "\n")
            print(acct["handle"], v["id"], row["status"], row.get("duration_s"), "cuts", row.get("n_cuts"),
                  f"{time.time() - t0:.0f}s", row.get("err", "")[:100], flush=True)
            time.sleep(2)

if __name__ == "__main__":
    main()
