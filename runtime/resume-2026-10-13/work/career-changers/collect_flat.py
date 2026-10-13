"""Lighter collector: ONE yt-dlp call per account (flat listing of the last 35 posts with metrics + caption), then
cover thumbnails over plain HTTP (TikTok oEmbed / i.ytimg.com), no extra yt-dlp processes. Writes only this work dir.
Every post in the window is kept (no top/bottom selection), so the base rate is not inflated by the sampler.
usage: python -I collect_flat.py tiktok h1 h2 ... | python -I collect_flat.py youtube H1 H2 ..."""
import json, subprocess, sys, os, time, statistics, urllib.request, urllib.parse
sys.stdout.reconfigure(encoding="utf-8")
W = os.path.dirname(os.path.abspath(__file__))
YT = os.path.abspath(os.path.join(W, "..", "..", "..", "..", "os", "altego", "startup-reels-lab", "bin", "yt-dlp.exe"))
OUT = os.path.join(W, "raw"); TH = os.path.join(W, "thumbs"); MEI = os.path.join(W, "mei")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
SEP = "\x1f"
FIELDS = ["id", "view_count", "like_count", "comment_count", "repost_count", "duration", "upload_date", "track", "title", "description"]

def run(args, t=100):
    env = dict(os.environ, TEMP=MEI, TMP=MEI)
    try:
        r = subprocess.run([YT, "--socket-timeout", "20"] + args, capture_output=True, text=True, timeout=t,
                           encoding="utf-8", errors="replace", env=env)
        return r.stdout, r.stderr
    except subprocess.TimeoutExpired:
        return "", "TIMEOUT"

def get(url, binary=False):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    data = urllib.request.urlopen(req, timeout=25).read()
    return data if binary else data.decode("utf-8", "replace")

def num(x):
    try: return int(float(x))
    except Exception: return None

def collect(platform, handle):
    base = f"https://www.tiktok.com/@{handle}" if platform == "tiktok" else f"https://www.youtube.com/@{handle}/shorts"
    tpl = SEP.join(f"%({f})j" for f in FIELDS)   # json-encode each field so newlines in captions survive
    out, err = run(["--flat-playlist", "-I", "1:35", "--print", tpl, base])
    vids = []
    for line in out.splitlines():
        p = line.split(SEP)
        if len(p) != len(FIELDS): continue
        d = {}
        for f, raw in zip(FIELDS, p):
            try: d[f] = json.loads(raw)
            except Exception: d[f] = None
        if num(d.get("view_count")) is None: continue
        d["view_count"] = num(d["view_count"])
        d["url"] = f"https://www.tiktok.com/@{handle}/video/{d['id']}" if platform == "tiktok" else f"https://www.youtube.com/shorts/{d['id']}"
        vids.append(d)
    if not vids:
        print(handle, "NO LIST", (err or "")[-160:].replace("\n", " "), flush=True); return False
    med = statistics.median(v["view_count"] for v in vids)
    for v in vids:
        th = os.path.join(TH, f"{handle}_{v['id']}.img")
        if os.path.exists(th): continue
        try:
            if platform == "tiktok":
                j = json.loads(get("https://www.tiktok.com/oembed?url=" + urllib.parse.quote(v["url"], safe="")))
                src = j.get("thumbnail_url")
            else:
                src = f"https://i.ytimg.com/vi/{v['id']}/hqdefault.jpg"
            if src:
                open(th, "wb").write(get(src, binary=True))
        except Exception as e:
            print("thumb fail", v["id"], repr(e)[:80], flush=True)
        time.sleep(0.8)
    acct = {"handle": handle, "platform": platform, "listed_n": len(vids), "median_views_listed": med,
            "collected": time.strftime("%Y-%m-%d"), "method": "flat listing, all posts in window", "videos": vids}
    json.dump(acct, open(os.path.join(OUT, f"{platform}_{handle}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(handle, "ok", len(vids), "median", med, "max", max(v["view_count"] for v in vids), flush=True)
    return True

if __name__ == "__main__":
    plat = sys.argv[1]
    for h in sys.argv[2:]:
        ok = False
        for attempt in (1, 2):
            try: ok = collect(plat, h)
            except Exception as e: print(h, "ACCOUNT FAIL", repr(e)[:150], flush=True)
            if ok: break
            if attempt == 1: time.sleep(40)
        with open(os.path.join(W, "collect_log.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps({"t": time.strftime("%Y-%m-%d %H:%M"), "mode": "flat", "platform": plat, "handle": h, "ok": ok}) + "\n")
        time.sleep(8)
