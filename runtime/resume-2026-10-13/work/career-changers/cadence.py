"""Per-account cadence + reach summary from raw/*.json, plus TikTok follower counts over plain HTTP (no yt-dlp,
nothing written but this script's stdout)."""
import json, os, glob, sys, re, datetime as dt, statistics as st, urllib.request, time
sys.stdout.reconfigure(encoding="utf-8")
W = os.path.dirname(os.path.abspath(__file__))
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
def fol(h):
    try:
        html = urllib.request.urlopen(urllib.request.Request(f"https://www.tiktok.com/@{h}", headers={"User-Agent": UA}), timeout=25).read().decode("utf-8", "replace")
        m = re.search(r'"followerCount":(\d+)', html); return int(m.group(1)) if m else None
    except Exception:
        return None
d = lambda s: dt.date(int(s[:4]), int(s[4:6]), int(s[6:8]))
for p in sorted(glob.glob(os.path.join(W, "raw", "*.json"))):
    a = json.load(open(p, encoding="utf-8")); vs = a["videos"]
    dates = sorted(d(str(v["upload_date"])) for v in vs if v.get("upload_date") and len(str(v["upload_date"])) == 8)
    span = (dates[-1] - dates[0]).days if len(dates) > 1 else None
    per_wk = round((len(dates) - 1) / span * 7, 1) if span else None
    durs = [v["duration"] for v in vs if isinstance(v.get("duration"), (int, float))]
    com = [v["comment_count"] for v in vs if isinstance(v.get("comment_count"), int)]
    f = fol(a["handle"]) if a["platform"] == "tiktok" else None
    if a["platform"] == "tiktok": time.sleep(2)
    print(f"{a['platform']}_{a['handle']}: n={len(vs)} median_views={a['median_views_listed']} max={max(v['view_count'] for v in vs)} "
          f"window={dates[0] if dates else '-'}..{dates[-1] if dates else '-'} posts/wk={per_wk} median_dur={st.median(durs) if durs else '-'}s "
          f"median_comments={st.median(com) if com else '-'} tiktok_followers={f}")
