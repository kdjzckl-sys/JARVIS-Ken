"""Opening words of each post's spoken track, for hook labelling. Public auto-captions only.

TikTok: re-runs the public profile listing (one yt-dlp call per account) and reads each post's `subtitles` URL
(TikTok's own auto-captions). YouTube: one batched `yt-dlp -j` call per account, `en-orig` captions first
(plain `en` can be a machine translation), then `en`.
Writes raw/<platform>_<handle>.captions.json = {id: {"head": first ~60 words, "words": n, "photo": bool (TikTok only)}}. A post with no caption
track gets no entry; that is a null, not "no speech". Run after collect.py, one process at a time.

usage: py -I captions.py tiktok h1 h2 ...   |   py -I captions.py youtube H1 ...
"""
import json, os, re, subprocess, sys, time, urllib.request
sys.stdout.reconfigure(encoding="utf-8")
S = os.path.dirname(os.path.abspath(__file__))
YT = os.environ.get("YTDLP") or next(p for p in (os.path.join(S, "bin", "yt-dlp.exe"),
     os.path.join(S, "..", "..", "altego", "startup-reels-lab", "bin", "yt-dlp.exe")) if os.path.exists(p))
MEI = os.path.join(S, "mei")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

def run(args, t):
    env = dict(os.environ, TEMP=MEI, TMP=MEI)
    try:
        return subprocess.run([YT, "--socket-timeout", "20", "--encoding", "utf-8", "--no-warnings"] + args, capture_output=True,
                              text=True, timeout=t, encoding="utf-8", errors="replace", env=env).stdout
    except subprocess.TimeoutExpired:
        return ""

def vtt_text(raw):
    out = []
    for line in raw.splitlines():
        line = line.strip()
        if not line or line.startswith(("WEBVTT", "NOTE", "Kind:", "Language:")) or "-->" in line or line.isdigit():
            continue
        line = re.sub(r"<[^>]+>", "", line)
        if not out or out[-1] != line: out.append(line)
    return " ".join(out)

def json3_text(raw):
    d = json.loads(raw)
    return " ".join("".join(s.get("utf8", "") for s in ev.get("segs") or []) for ev in d.get("events") or []).replace("\n", " ")

def pick(tracks, prefs):
    for lang in prefs:
        for k, lst in (tracks or {}).items():
            if k == lang or (lang.endswith("*") and k.startswith(lang[:-1])):
                for f in lst or []:
                    if f.get("url") and f.get("ext") in ("vtt", "json3"): return f
    return None

def text_of(f):
    raw = urllib.request.urlopen(urllib.request.Request(f["url"], headers={"User-Agent": UA}), timeout=30).read().decode("utf-8", "replace")
    return json3_text(raw) if f.get("ext") == "json3" else vtt_text(raw)

def main():
    plat = sys.argv[1]
    for h in sys.argv[2:]:
        rawp = os.path.join(S, "raw", f"{plat}_{h}.json"); outp = rawp[:-5] + ".captions.json"
        if not os.path.exists(rawp) or os.path.exists(outp): print(h, "skip"); continue
        ids = [v["id"] for v in json.load(open(rawp, encoding="utf-8"))["videos"]]
        tracks, photo = {}, {}
        if plat == "tiktok":
            js = run(["--flat-playlist", "-I", "1:100", "-J", f"https://www.tiktok.com/@{h}"], 300)
            try:
                for e in json.loads(js).get("entries") or []:
                    # The flat listing carries no subtitles or formats for TikTok (checked 2026-10-13), so no spoken
                    # openers from TikTok. Photo-mode (carousel) posts are detectable: TikTok serves an animated
                    # `dynamicCover` only for real videos.
                    tracks[e["id"]] = pick(e.get("subtitles"), ["eng-US", "en*", "eng*"])
                    ids_t = {t.get("id") for t in (e.get("thumbnails") or [])}
                    if ids_t: photo[e["id"]] = "dynamicCover" not in ids_t
            except Exception: pass
        else:
            out = run(["-j", "--skip-download", "--sleep-requests", "1", "--ignore-errors"] + [f"https://www.youtube.com/shorts/{i}" for i in ids], 1200)
            for line in out.splitlines():
                try: d = json.loads(line)
                except Exception: continue
                tracks[d["id"]] = pick(d.get("subtitles"), ["en*"]) or pick(d.get("automatic_captions"), ["en-orig", "en"])
        res = {}
        for i in ids:
            if i in photo: res.setdefault(i, {})["photo"] = photo[i]
            f = tracks.get(i)
            if not f: continue
            try:
                t = text_of(f); w = t.split()
                res.setdefault(i, {}).update({"head": " ".join(w[:60]), "words": len(w)})
            except Exception as e:
                print(h, i, "caption fail", repr(e)[:80])
            time.sleep(0.4)
        json.dump(res, open(outp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(h, "captions", sum("head" in r for r in res.values()), "of", len(ids),
              "photo", sum(r.get("photo", False) for r in res.values()), flush=True)
        time.sleep(15)

if __name__ == "__main__":
    main()
