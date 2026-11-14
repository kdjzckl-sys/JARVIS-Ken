"""Watch one public video so an agent can study it: transcript, hook filmstrip, one frame per shot, cut-rate numbers.

  py -3.14 bin/auctus/reels/watch.py <url> [--keep] [--max-min 25]

Writes os/auctus/content/reels-lab/watch/<id>/ (gitignored; third-party material stays local, never republished):
  watch.json      metadata as displayed (views, likes, followers, date), pacing numbers, file list, status
  hook.png        frames at 0.0 / 0.5 / 1.0 / 1.5 / 2.0 / 3.0 s: what the viewer sees before deciding to stay
  shots.png       one frame per detected shot (up to 30), labelled with its start time
  transcript.txt  [mm:ss.s] lines; word-level timing from on-box whisper for short videos
Exit codes: 0 ok, 3 skipped (login wall, 403/429, private, removed: logged-out public only, never retried with
cookies or a login), 4 box too busy (RAM), 2 bad usage. The source video and audio are deleted after (--keep keeps them).
Heavy work is serialized across concurrent callers with a lock, so parallel agents queue instead of stacking ffmpeg + whisper.
"""
import argparse
import ctypes
import json
import msvcrt
import os
import re
import shutil
import statistics
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
WATCH = ROOT / "os/auctus/content/reels-lab/watch"
YTDLP = Path(os.path.expandvars("%LOCALAPPDATA%/jarvis/tools/yt-dlp/2026.10.26/yt-dlp.exe"))
ASR_PY = ROOT / "jarvis-voice/.venv/Scripts/python.exe"
LOCK = Path(os.environ.get("TEMP", ".")) / "auctus-watch.lock"
MIN_FREE_MB = 600


def free_mb():
    class MS(ctypes.Structure):
        _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]
    m = MS()
    m.dwLength = ctypes.sizeof(MS)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    return int(m.ullAvailPhys // (1024 * 1024))


def sh(cmd, timeout=900):
    return subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding="utf-8",
                          errors="replace", timeout=timeout)


def vid_id(url):
    u = url.strip()
    m = (re.search(r"(?:shorts/|v=|youtu\.be/|embed/)([A-Za-z0-9_-]{6,})", u)
         or re.search(r"/video/(\d+)", u) or re.search(r"/(?:reel|p)/([A-Za-z0-9_-]+)", u))
    host = re.sub(r"^www\.|^m\.", "", re.sub(r"^https?://", "", u).split("/")[0]).split(".")[0]
    return f"{host}-{m.group(1)}" if m else re.sub(r"[^a-z0-9]+", "-", u.lower())[-60:].strip("-")


def done(out, status, **kw):
    out.mkdir(parents=True, exist_ok=True)
    data = {"status": status, **kw}
    (out / "watch.json").write_text(json.dumps(data, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in data.items() if k not in ("transcript_preview",)}, indent=1)[:2500])


class Lock:
    def __enter__(self):
        self.f = open(LOCK, "a+")
        t0 = time.time()
        while True:
            try:
                msvcrt.locking(self.f.fileno(), msvcrt.LK_NBLCK, 1)
                return self
            except OSError:
                if time.time() - t0 > 1500:
                    raise SystemExit("watch: waited 25 min for another watch job; giving up (rerun later)")
                time.sleep(3)

    def __exit__(self, *a):
        try:
            self.f.seek(0)
            msvcrt.locking(self.f.fileno(), msvcrt.LK_UNLCK, 1)
        finally:
            self.f.close()


def fmt(t):
    m, s = divmod(max(0.0, t), 60)
    return f"{int(m):02d}:{s:04.1f}"


def subs_transcript(url, tmp, info):
    """YouTube's own caption track (en-orig first). Skipped when YouTube's ASR language is wrong (fluent nonsense)."""
    lang = (info.get("language") or "en").lower()
    if not lang.startswith("en"):
        return None, f"caption language '{lang}' is not English; ASR on that track is nonsense, using whisper"
    r = sh([YTDLP, "--skip-download", "--no-playlist", "--write-auto-subs", "--write-subs", "--sub-langs", "en-orig,en",
            "--sub-format", "json3", "-o", str(tmp / "subs.%(ext)s"), url], timeout=180)
    files = sorted(tmp.glob("subs*.json3"), key=lambda p: ("en-orig" not in p.name, p.name))
    for f in files:
        try:
            ev = json.loads(f.read_text(encoding="utf-8")).get("events", [])
        except Exception:
            continue
        lines = []
        for e in ev:
            txt = "".join(s.get("utf8", "") for s in e.get("segs", []) or []).strip()
            if txt:
                lines.append(f"[{fmt(e.get('tStartMs', 0) / 1000)}] {txt}")
        last = max((e.get("tStartMs", 0) for e in ev), default=0) / 1000
        dur = float(info.get("duration") or 0)
        if lines and (not dur or last > 0.6 * dur):
            return "\n".join(lines), f"youtube captions ({f.name.split('.')[-2]}), coverage to {fmt(last)}"
    return None, ("no usable caption track" if r.returncode == 0 else "caption fetch failed: " + r.stderr[-200:])


def whisper_transcript(media, tmp):
    wav = tmp / "audio.wav"
    r = sh(["ffmpeg", "-y", "-v", "error", "-i", media, "-vn", "-ac", "1", "-ar", "16000", wav])
    if r.returncode != 0 or not wav.exists():
        return None, None, "no audio track"
    r = sh([ASR_PY, "-I", HERE / "asr.py", "base.en", wav], timeout=1800)
    if r.returncode != 0:
        return None, None, "whisper failed: " + r.stderr[-300:]
    words = json.loads((tmp / "asr.json").read_text(encoding="utf-8")).get("audio", [])
    lines, cur, t0 = [], [], None
    for w in words:
        if t0 is None:
            t0 = w["s"]
        cur.append(w["w"])
        if re.search(r"[.?!]$", w["w"]) or len(cur) >= 14:
            lines.append(f"[{fmt(t0)}] {' '.join(cur)}")
            cur, t0 = [], None
    if cur:
        lines.append(f"[{fmt(t0 or 0)}] {' '.join(cur)}")
    return "\n".join(lines), words, "on-box whisper base.en (word timing)"


def frame_at(video, t, path, w=240):
    sh(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.2f}", "-i", video, "-frames:v", "1", "-vf", f"scale={w}:-2", path])
    return path.exists()


def tile(images, labels, cols, out_png):
    from PIL import Image, ImageDraw, ImageFont
    ims = [Image.open(p).convert("RGB") for p in images]
    if not ims:
        return False
    tw = max(i.width for i in ims)
    th = max(i.height for i in ims)
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (tw + 6) + 6, rows * (th + 30) + 6), (32, 32, 32))
    d = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 18)
    except Exception:
        font = ImageFont.load_default()
    for k, (im, lab) in enumerate(zip(ims, labels)):
        x = 6 + (k % cols) * (tw + 6)
        y = 6 + (k // cols) * (th + 30)
        sheet.paste(im, (x, y + 24))
        d.text((x + 2, y + 2), lab, fill=(255, 220, 90), font=font)
    sheet.save(out_png)
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--keep", action="store_true")
    ap.add_argument("--max-min", type=float, default=25.0)
    a = ap.parse_args()
    if not YTDLP.exists():
        raise SystemExit(f"watch: yt-dlp missing at {YTDLP}")
    vid = vid_id(a.url)
    out = WATCH / vid
    if (out / "watch.json").exists():
        prev = json.loads((out / "watch.json").read_text(encoding="utf-8"))
        if prev.get("status") == "ok":
            print(f"already watched: {out}")
            print(json.dumps({k: prev.get(k) for k in ("title", "uploader", "views", "duration_s", "pacing")}, indent=1))
            return
    if free_mb() < MIN_FREE_MB:
        done(out, "busy", url=a.url, reason=f"{free_mb()} MB free RAM")
        sys.exit(4)

    meta = sh([YTDLP, "-J", "--skip-download", "--no-playlist", a.url], timeout=120)
    if meta.returncode != 0:
        err = (meta.stderr or "").strip().splitlines()
        done(out, "skipped", url=a.url, reason=(err[-1] if err else "metadata fetch failed")[:300],
             rule="logged-out public only; a login wall, 403 or 429 is a no, never retried with cookies")
        sys.exit(3)
    info = json.loads(meta.stdout)
    dur = float(info.get("duration") or 0)
    base = {
        "url": a.url, "webpage_url": info.get("webpage_url"), "id": vid, "platform": info.get("extractor_key"),
        "title": info.get("title"), "uploader": info.get("uploader") or info.get("channel"),
        "followers": info.get("channel_follower_count"), "views": info.get("view_count"),
        "likes": info.get("like_count"), "comments": info.get("comment_count"),
        "upload_date": info.get("upload_date"), "duration_s": dur, "width": info.get("width"),
        "height": info.get("height"), "description": (info.get("description") or "")[:600],
        "numbers_note": "views/likes/followers exactly as the platform reported them to a logged-out reader",
    }
    if dur and dur > a.max_min * 60:
        done(out, "skipped", reason=f"{dur / 60:.0f} min is over the {a.max_min:.0f} min cap", **base)
        sys.exit(3)

    out.mkdir(parents=True, exist_ok=True)
    tmp = out / "_tmp"
    tmp.mkdir(exist_ok=True)
    with Lock():
        if free_mb() < MIN_FREE_MB:
            done(out, "busy", reason=f"{free_mb()} MB free RAM", **base)
            sys.exit(4)
        height = 480 if dur <= 180 else 360
        dl = sh([YTDLP, "--no-playlist", "-f", f"bv*[height<={height}]+ba/b[height<={height}]/worst",
                 "--merge-output-format", "mp4", "-o", str(tmp / "video.%(ext)s"), a.url], timeout=900)
        vids = [p for p in tmp.glob("video.*") if p.suffix in (".mp4", ".webm", ".mkv")]
        if dl.returncode != 0 or not vids:
            err = (dl.stderr or "").strip().splitlines()
            done(out, "skipped", reason=("download failed: " + (err[-1] if err else "?"))[:300], **base)
            shutil.rmtree(tmp, ignore_errors=True)
            sys.exit(3)
        video = vids[0]

        # transcript: whisper for short-form (word timing matters for the hook); captions first for long tutorials
        words, tsrc = None, None
        if dur > 240 and "youtube" in str(base["platform"]).lower():
            text, tsrc = subs_transcript(a.url, tmp, info)
            if not text:
                text, words, tsrc2 = whisper_transcript(video, tmp)
                tsrc = f"{tsrc}; {tsrc2}"
        else:
            text, words, tsrc = whisper_transcript(video, tmp)
        (out / "transcript.txt").write_text(text or "(no speech found)", encoding="utf-8")

        # cuts
        r = sh(["ffmpeg", "-v", "error", "-i", video, "-vf", "select='gt(scene,0.27)',metadata=print:file=-",
                "-an", "-f", "null", "-"], timeout=900)
        cuts = [float(x) for x in re.findall(r"pts_time:([\d.]+)", r.stdout + r.stderr)]
        cuts = [c for i, c in enumerate(cuts) if i == 0 or c - cuts[i - 1] > 0.12]
        bounds = [0.0] + cuts + [dur or (cuts[-1] + 1 if cuts else 1)]
        shots = [(bounds[i], bounds[i + 1]) for i in range(len(bounds) - 1) if bounds[i + 1] - bounds[i] > 0.05]
        lens = [b - s for s, b in shots]
        first3 = len([c for c in cuts if c <= 3.0])
        wps = None
        if words:
            sp = [w for w in words if w["e"] <= dur]
            if sp:
                span = max(1e-6, sp[-1]["e"] - sp[0]["s"])
                wps = round(len(sp) / span * 60)
        first_word = round(words[0]["s"], 2) if words else None
        pacing = {
            "shots": len(shots), "cuts_per_10s": round(len(cuts) / max(dur, 1) * 10, 2),
            "median_shot_s": round(statistics.median(lens), 2) if lens else None,
            "longest_shot_s": round(max(lens), 2) if lens else None,
            "cuts_in_first_3s": first3, "first_word_at_s": first_word, "speech_wpm": wps,
            "cut_detector": "ffmpeg scene>0.27; misses soft moves (zooms, text pops) and counts hard flashes",
        }

        # hook filmstrip + shot sheet
        hook_ts = [t for t in (0.0, 0.5, 1.0, 1.5, 2.0, 3.0) if not dur or t < dur]
        hf = [tmp / f"h{i}.png" for i in range(len(hook_ts))]
        okh = [(p, f"{t:.1f}s") for p, t in zip(hf, hook_ts) if frame_at(video, t, p, 240)]
        tile([p for p, _ in okh], [l for _, l in okh], len(okh), out / "hook.png")
        pick = shots if len(shots) <= 30 else [shots[round(i * (len(shots) - 1) / 29)] for i in range(30)]
        sf, labs = [], []
        for i, (s0, s1) in enumerate(pick):
            p = tmp / f"s{i}.png"
            if frame_at(video, s0 + min(0.4, (s1 - s0) / 2), p, 200):
                sf.append(p)
                labs.append(f"{fmt(s0)} ({s1 - s0:.1f}s)")
        tile(sf, labs, 6, out / "shots.png")
        loud = sh(["ffmpeg", "-hide_banner", "-nostats", "-i", video, "-af", "ebur128=framelog=quiet", "-f", "null", "-"])
        lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", loud.stderr)
        if a.keep:
            shutil.move(str(video), str(out / video.name))
        shutil.rmtree(tmp, ignore_errors=True)

    done(out, "ok", **base, pacing=pacing, lufs=float(lufs[-1]) if lufs else None, transcript_source=tsrc,
         files={"hook": str(out / "hook.png"), "shots": str(out / "shots.png"),
                "transcript": str(out / "transcript.txt")},
         shot_starts=[round(s, 2) for s, _ in shots][:200],
         transcript_preview=(text or "")[:400])


if __name__ == "__main__":
    main()
