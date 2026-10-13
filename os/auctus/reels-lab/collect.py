"""Auctus reels lab collector. Adapted from os/altego/startup-reels-lab/collect.py (that file is untouched).

Differences from the Alt. Ego collector, all deliberate:
  * Every recent post is kept (up to 35), not a stratified 6-8 sample. The brief asked for 25-35 posts per account,
    and labelling all of them removes the top-3/bottom-2 sampling bias noted in the Alt. Ego notes.md.
  * Posts younger than FRESH_DAYS at collection are flagged `fresh` and kept OUT of the baseline median and out of
    scoring, because their views are still accruing. The baseline = median views of the account's listed posts that
    are at least FRESH_DAYS old (`median_views_listed`).
  * TikTok: one listing call returns full public metadata (views, likes, comments, reposts, saves, duration, caption,
    timestamp, cover) so no per-post call is needed. Listing pulls 40 and keeps the 35 most recent by timestamp,
    which drops old pinned posts that TikTok serves at the top of a profile.
  * YouTube Shorts: the /shorts listing gives id, title, views and the vertical cover; one batched yt-dlp -j call per
    account then fills duration, likes, comments and upload date.
Public endpoints only. No login, no cookies, no browser, no video download. One process at a time.

usage: py collect.py tiktok h1 h2 ...   |   py collect.py youtube H1 H2 ...
"""
import json, subprocess, sys, os, re, time, statistics, urllib.request, datetime
sys.stdout.reconfigure(encoding="utf-8")
S = os.path.dirname(os.path.abspath(__file__))
YT = os.environ.get("YTDLP") or next(p for p in (os.path.join(S, "bin", "yt-dlp.exe"),
     os.path.join(S, "..", "..", "altego", "startup-reels-lab", "bin", "yt-dlp.exe")) if os.path.exists(p))
OUT = os.path.join(S, "raw"); os.makedirs(OUT, exist_ok=True)
TH = os.path.join(S, "thumbs"); os.makedirs(TH, exist_ok=True)
MEI = os.path.join(S, "mei"); os.makedirs(MEI, exist_ok=True)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
N_LIST, KEEP, FRESH_DAYS = 60, 35, 7
TODAY = datetime.date.today()

def run(args, t=180):
    env = dict(os.environ, TEMP=MEI, TMP=MEI)
    try:
        p = subprocess.run([YT, "--socket-timeout", "20", "--encoding", "utf-8", "--no-warnings"] + args,
                           capture_output=True, text=True, timeout=t, encoding="utf-8", errors="replace", env=env)
        return p.stdout, p.stderr
    except subprocess.TimeoutExpired:
        return "", "TIMEOUT"

def fetch(url, binary=False):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    d = urllib.request.urlopen(req, timeout=30).read()
    return d if binary else d.decode("utf-8", "replace")

def tiktok_followers(h):
    try:
        m = re.search(r'"followerCount":(\d+)', fetch(f"https://www.tiktok.com/@{h}"))
        return int(m.group(1)) if m else None
    except Exception:
        return None

def age_days(v):
    d = v.get("upload_date")
    if not d and v.get("timestamp"):
        d = datetime.datetime.fromtimestamp(v["timestamp"], datetime.timezone.utc).strftime("%Y%m%d")
        v["upload_date"] = d
    if not d: return None
    return (TODAY - datetime.date(int(d[:4]), int(d[4:6]), int(d[6:8]))).days

def save_thumb(h, vid, url):
    if not url: return False
    try:
        data = fetch(url, binary=True)
        open(os.path.join(TH, f"{h}_{vid}.img"), "wb").write(data); return True
    except Exception as e:
        print("thumb fail", vid, repr(e)[:80]); return False

KEYS = ["id", "title", "description", "upload_date", "timestamp", "duration", "view_count", "like_count", "comment_count",
        "repost_count", "save_count", "channel_follower_count", "uploader", "track", "artist", "webpage_url", "language"]

def collect_tiktok(h):
    out, err = run(["--flat-playlist", "-I", f"1:{N_LIST}", "-J", f"https://www.tiktok.com/@{h}"], 240)
    try: entries = json.loads(out).get("entries") or []
    except Exception: entries = []
    entries = [e for e in entries if isinstance(e.get("view_count"), int)]
    if not entries:
        print(h, "NO LIST", err.strip()[:160]); return None
    entries.sort(key=lambda e: -(e.get("timestamp") or 0))
    vids = []
    for e in entries:
        v = {k: e.get(k) for k in KEYS}
        v["url"] = f"https://www.tiktok.com/@{h}/video/{e['id']}"
        th = next((t.get("url") for t in (e.get("thumbnails") or []) if t.get("id") == "cover"), None) \
             or next((t.get("url") for t in (e.get("thumbnails") or []) if t.get("url")), None)
        v["thumbnail"] = th
        vids.append(v)
    return {"followers": tiktok_followers(h), "videos": vids}

def _pick(tracks, prefs):
    for lang in prefs:
        for k, lst in (tracks or {}).items():
            if k == lang or (lang.endswith("*") and k.startswith(lang[:-1])):
                for f in lst or []:
                    if f.get("url") and f.get("ext") == "json3": return f["url"]
    return None

def _json3_head(url):
    d = json.loads(fetch(url))
    w = " ".join("".join(s.get("utf8", "") for s in ev.get("segs") or []) for ev in d.get("events") or []).split()
    return {"head": " ".join(w[:60]), "words": len(w)}

def collect_youtube(h):
    out, err = run(["--flat-playlist", "-I", "1:45", "-J", f"https://www.youtube.com/@{h}/shorts"], 240)
    try: entries = json.loads(out).get("entries") or []
    except Exception: entries = []
    entries = [e for e in entries if isinstance(e.get("view_count"), int)]
    if not entries:
        print(h, "NO LIST", err.strip()[:160]); return None
    urls = [f"https://www.youtube.com/shorts/{e['id']}" for e in entries]
    out2, err2 = run(["-j", "--skip-download", "--sleep-requests", "1", "--ignore-errors"] + urls, 1200)
    meta = {}
    for line in out2.splitlines():
        try: d = json.loads(line); meta[d["id"]] = d
        except Exception: pass
    vids, fol = [], None
    for e in entries:
        d = meta.get(e["id"], {})
        v = {k: d.get(k, e.get(k)) for k in KEYS}
        v["view_count"] = d.get("view_count") or e.get("view_count")   # per-post count is fresher; fall back to listing
        v["title"] = d.get("title") or e.get("title")
        v["url"] = f"https://www.youtube.com/shorts/{e['id']}"
        v["meta_ok"] = bool(d)
        v["_cap"] = _pick(d.get("subtitles"), ["en*"]) or _pick(d.get("automatic_captions"), ["en-orig", "en"])
        fol = fol or d.get("channel_follower_count")
        th = next((t.get("url") for t in (e.get("thumbnails") or []) if "oar" in (t.get("url") or "")), None)
        v["thumbnail"] = th or f"https://i.ytimg.com/vi/{e['id']}/oar2.jpg"
        vids.append(v)
    miss = sum(not v["meta_ok"] for v in vids)
    if miss: print(h, "per-post META FAIL on", miss, "of", len(vids), err2.strip()[:160])
    return {"followers": fol, "videos": vids}

def collect(platform, h):
    r = collect_tiktok(h) if platform == "tiktok" else collect_youtube(h)
    if not r: return False
    allv = r["videos"]
    for v in allv:
        a = age_days(v)
        v["age_days"] = a
        v["fresh"] = a is not None and a < FRESH_DAYS
    # keep the KEEP most recent posts that are at least FRESH_DAYS old (YouTube listing is newest-first already)
    vids = [v for v in allv if not v["fresh"] and isinstance(v.get("view_count"), int)][:KEEP]
    fresh = [{"id": v["id"], "views": v.get("view_count"), "date": v.get("upload_date")} for v in allv if v["fresh"]]
    aged = [v["view_count"] for v in vids]
    med = statistics.median(aged) if aged else None
    for v in vids:
        v["thumb_ok"] = save_thumb(h, v["id"], v.get("thumbnail")); time.sleep(0.3)
    dates = sorted(v["upload_date"] for v in vids if v.get("upload_date"))
    acct = {"handle": h, "platform": platform, "listed_n": len(vids), "aged_n": len(aged), "fresh_excluded": fresh, "pulled_n": len(allv), "median_views_listed": med,
            "followers": r["followers"], "date_range": [dates[0], dates[-1]] if dates else None,
            "collected": TODAY.isoformat(), "videos": vids}
    caps = {}
    for v in allv:
        u = v.pop("_cap", None)
        if u and v in vids:
            try: caps[v["id"]] = _json3_head(u)
            except Exception as e: print("caption fail", v["id"], repr(e)[:80])
            time.sleep(0.4)
    if platform == "youtube":
        json.dump(caps, open(os.path.join(OUT, f"{platform}_{h}.captions.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(acct, open(os.path.join(OUT, f"{platform}_{h}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(h, "ok kept", len(vids), "pulled", len(allv), "fresh", len(fresh), "median", med, "fol", r["followers"], "range", acct["date_range"], flush=True)
    return True

LOG = os.path.join(S, "collect_log.jsonl")
def log(**k):
    k["t"] = time.strftime("%Y-%m-%d %H:%M")
    open(LOG, "a", encoding="utf-8").write(json.dumps(k) + "\n")

if __name__ == "__main__":
    # One account at a time, 20s between accounts, one retry after a 60s cooldown, then log + move on. Idempotent.
    plat = sys.argv[1]
    for h in sys.argv[2:]:
        if os.path.exists(os.path.join(OUT, f"{plat}_{h}.json")):
            print(h, "already collected"); continue
        ok = False
        for attempt in (1, 2):
            try: ok = collect(plat, h)
            except Exception as e: print(h, "ACCOUNT FAIL", repr(e)[:150], flush=True)
            if ok: break
            if attempt == 1: time.sleep(60)
        log(platform=plat, handle=h, status="ok" if ok else "blocked_twice")
        time.sleep(20)
