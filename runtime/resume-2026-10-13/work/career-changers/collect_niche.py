"""Career-changer niche collector (ferrari, 2026-10-13). Same sampling as os/altego/startup-reels-lab/collect.py
(last 35 listed posts -> median baseline; top 3 + median + bottom 2, filled to 8) but writes ONLY to this work dir,
so the lab corpus is untouched. Every yt-dlp call carries a hard subprocess timeout. One process at a time.

usage: python -I collect_niche.py probe tiktok h1 h2 ...      (list only: does the handle exist, median, n)
       python -I collect_niche.py collect youtube H1 H2 ...    (full: list + per-video metadata + thumbnails)
"""
import json, subprocess, sys, os, re, time, statistics, urllib.request
sys.stdout.reconfigure(encoding="utf-8")
W = os.path.dirname(os.path.abspath(__file__))
YT = os.path.join(W, "..", "..", "..", "..", "os", "altego", "startup-reels-lab", "bin", "yt-dlp.exe")
YT = os.path.abspath(YT)
OUT = os.path.join(W, "raw"); TH = os.path.join(W, "thumbs"); MEI = os.path.join(W, "mei")
for d in (OUT, TH, MEI): os.makedirs(d, exist_ok=True)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
LOG = os.path.join(W, "collect_log.jsonl")

def run(args, t=90):
    env = dict(os.environ, TEMP=MEI, TMP=MEI)
    try:
        r = subprocess.run([YT, "--socket-timeout", "20"] + args, capture_output=True, text=True, timeout=t,
                           encoding="utf-8", errors="replace", env=env)
        return r.stdout, r.stderr
    except subprocess.TimeoutExpired:
        return "", "TIMEOUT"

def base_url(platform, handle):
    return f"https://www.tiktok.com/@{handle}" if platform == "tiktok" else f"https://www.youtube.com/@{handle}/shorts"

def tiktok_followers(handle):
    req = urllib.request.Request(f"https://www.tiktok.com/@{handle}", headers={"User-Agent": UA})
    try:
        html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
        m = re.search(r'"followerCount":(\d+)', html)
        return int(m.group(1)) if m else None
    except Exception:
        return None

def listing(platform, handle, n=35):
    out, err = run(["--flat-playlist", "-I", f"1:{n}", "--print", "%(id)s\t%(view_count)s\t%(upload_date)s", base_url(platform, handle)], 90)
    rows = []
    for line in out.splitlines():
        p = line.split("\t")
        if len(p) >= 2 and p[1].isdigit():
            rows.append((p[0], int(p[1]), p[2] if len(p) > 2 else None))
    return rows, err

def log(**k):
    k["t"] = time.strftime("%Y-%m-%d %H:%M")
    with open(LOG, "a", encoding="utf-8") as f: f.write(json.dumps(k) + "\n")

def probe(platform, handle):
    rows, err = listing(platform, handle)
    if not rows:
        print(platform, handle, "NO LIST", (err or "")[-160:].replace("\n", " "), flush=True)
        log(mode="probe", platform=platform, handle=handle, status="no_list"); return
    print(platform, handle, "n", len(rows), "median", statistics.median([r[1] for r in rows]),
          "max", max(r[1] for r in rows), "dates", rows[-1][2], "->", rows[0][2], flush=True)
    log(mode="probe", platform=platform, handle=handle, status="ok", n=len(rows))

def collect(platform, handle, pick=8):
    if os.path.exists(os.path.join(OUT, f"{platform}_{handle}.json")):
        print(handle, "already collected"); return True
    rows, err = listing(platform, handle)
    if not rows:
        print(handle, "NO LIST", (err or "")[-160:].replace("\n", " "), flush=True); return False
    s = sorted(rows, key=lambda r: -r[1])
    chosen = []
    for r in s[:3] + s[-2:] + [s[len(s) // 2]]:
        if r not in chosen: chosen.append(r)
    for r in s:
        if len(chosen) >= min(pick, len(s)): break
        if r not in chosen: chosen.append(r)
    med = statistics.median([r[1] for r in rows])
    acct = {"handle": handle, "platform": platform, "listed_n": len(rows), "median_views_listed": med,
            "followers": tiktok_followers(handle) if platform == "tiktok" else None,
            "listed": [{"id": r[0], "views": r[1], "date": r[2]} for r in rows], "videos": []}
    for vid, _, _ in chosen:
        url = f"https://www.tiktok.com/@{handle}/video/{vid}" if platform == "tiktok" else f"https://www.youtube.com/shorts/{vid}"
        js, err = run(["-J", "--skip-download", url], 90)
        try:
            d = json.loads(js)
            if not isinstance(d, dict): raise ValueError
        except Exception:
            print(handle, vid, "META FAIL", (err or "")[-120:].replace("\n", " "), flush=True); continue
        keep = {k: d.get(k) for k in ["id", "title", "description", "upload_date", "duration", "view_count", "like_count",
                                      "comment_count", "repost_count", "channel_follower_count", "uploader", "track",
                                      "artist", "thumbnail", "webpage_url", "language"]}
        keep["url"] = url
        acct["videos"].append(keep)
        th = d.get("thumbnail")
        if th:
            try:
                req = urllib.request.Request(th, headers={"User-Agent": UA})
                data = urllib.request.urlopen(req, timeout=30).read()
                with open(os.path.join(TH, f"{handle}_{vid}.img"), "wb") as f: f.write(data)
            except Exception as e:
                print("thumb fail", vid, repr(e)[:80])
        time.sleep(1.5)
    acct["collected"] = time.strftime("%Y-%m-%d")
    with open(os.path.join(OUT, f"{platform}_{handle}.json"), "w", encoding="utf-8") as f:
        json.dump(acct, f, ensure_ascii=False, indent=1)
    print(handle, "ok", len(acct["videos"]), "listed", len(rows), "median", med, "fol", acct["followers"], flush=True)
    return True

if __name__ == "__main__":
    mode, plat = sys.argv[1], sys.argv[2]
    for h in sys.argv[3:]:
        if mode == "probe":
            probe(plat, h); time.sleep(4)
        else:
            ok = False
            for attempt in (1, 2):
                try: ok = collect(plat, h)
                except Exception as e: print(h, "ACCOUNT FAIL", repr(e)[:150], flush=True)
                if ok: break
                if attempt == 1: time.sleep(45)
            log(mode="collect", platform=plat, handle=h, status="ok" if ok else "blocked_twice")
            time.sleep(12)
