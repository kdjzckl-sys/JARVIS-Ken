"""Showcase lab, step 1: list + sample. Public metadata only (yt-dlp), no login, no cookies, nothing posted.

For each account in accounts.json:
  - list its ~35 most recent posts with view counts (TikTok profile / YouTube /shorts or /videos tab)
    -> account baseline = median views of that listing (same convention as startup-reels-lab)
  - sample a CONTRAST set (top 3, median, bottom 2, + fill to PICK) among posts >= 7 days old
    (TikTok age comes from the id timestamp; YouTube age is checked after the -J fetch)
  - fetch per-post metadata (-J) for the sample: views, likes, comments, reposts, duration, caption, audio, subtitles
Incremental: the listing is re-pulled every run (views refresh, new ids merge in); an existing sample is kept and
only NEW listed posts that are clear breakouts (>=2x) or duds (<=0.5x) are added, max 2 per account per run.
Writes raw/<platform>_<handle>.json. Logs every failure to collect_log.jsonl; never fills a missing number.

Usage: python collect.py [handle ...]      (default: every account in accounts.json)
"""
import json, os, sys, time, statistics, subprocess, datetime
S = os.path.dirname(os.path.abspath(__file__))
YT = next((p for p in [os.path.join(S, "bin", "yt-dlp.exe"),
                       os.path.join(S, "..", "startup-reels-lab", "bin", "yt-dlp.exe")] if os.path.exists(p)), "yt-dlp")
RAW = os.path.join(S, "raw"); os.makedirs(RAW, exist_ok=True)
MEI = os.path.join(S, "mei"); os.makedirs(MEI, exist_ok=True)
LOG = os.path.join(S, "collect_log.jsonl")
N_LIST, PICK, MIN_AGE_D = 35, 7, 7
KEEP = ["id", "title", "description", "upload_date", "timestamp", "duration", "view_count", "like_count", "comment_count",
        "repost_count", "channel_follower_count", "uploader", "track", "artist", "width", "height", "webpage_url", "language"]

def log(**k):
    k["t"] = time.strftime("%Y-%m-%d %H:%M")
    with open(LOG, "a", encoding="utf-8") as f: f.write(json.dumps(k) + "\n")

def ytdlp(args, t=120):
    env = dict(os.environ, TEMP=MEI, TMP=MEI)  # PyInstaller unpacks ~10 MB per call; keep it inside the lab
    try:
        r = subprocess.run([YT, "--socket-timeout", "20"] + args, capture_output=True, text=True, timeout=t,
                           encoding="utf-8", errors="replace", env=env, stdin=subprocess.DEVNULL)
        return r.stdout, r.stderr
    except subprocess.TimeoutExpired:
        return "", "timeout"

def tiktok_age_days(vid):
    try: return (time.time() - (int(vid) >> 32)) / 86400
    except Exception: return None

def post_url(a, vid):
    return f"https://www.tiktok.com/@{a['handle']}/video/{vid}" if a["platform"] == "tiktok" else \
           (f"https://www.youtube.com/shorts/{vid}" if a.get("tab", "shorts") == "shorts" else f"https://www.youtube.com/watch?v={vid}")

def listing(a):
    base = f"https://www.tiktok.com/@{a['handle']}" if a["platform"] == "tiktok" else \
           f"https://www.youtube.com/@{a['handle']}/{a.get('tab', 'shorts')}"
    out, err = ytdlp(["--flat-playlist", "-I", f"1:{N_LIST}", "--print", "%(id)s\t%(view_count)s\t%(duration)s", base], 240)
    rows = []
    for i, line in enumerate(out.splitlines()):
        p = line.split("\t")
        if len(p) == 3 and p[1].isdigit():
            rows.append({"id": p[0], "views": int(p[1]), "duration": float(p[2]) if p[2] not in ("NA", "None", "") else None, "pos": i})
    return rows, err[-300:]

def meta(a, vid):
    out, err = ytdlp(["-J", "--skip-download", post_url(a, vid)], 120)
    try:
        d = json.loads(out)
        assert isinstance(d, dict)
    except Exception:
        return None, err[-300:]
    k = {x: d.get(x) for x in KEEP}
    k["url"] = post_url(a, vid)
    subs = {**(d.get("subtitles") or {})}
    auto = d.get("automatic_captions") or {}
    # YouTube: only the ORIGINAL-language ASR track counts (translations exist for every video); TikTok: subtitles
    orig = [l for l in auto if l.endswith("-orig")]
    k["sub_tracks"] = {l: next((f["url"] for f in v if f.get("ext") == "vtt"), None) for l, v in subs.items()} or \
                      {l: next((f["url"] for f in auto[l] if f.get("ext") == "vtt"), None) for l in orig}
    return k, ""

def pick(rows, med, have):
    """Contrast sample: top 3, median, bottom 2, fill by alternating rank ends. Only mature posts."""
    s = sorted(rows, key=lambda r: -r["views"])
    chosen = [r for r in s[:3] + [s[len(s) // 2]] + s[-2:]]
    out = []
    for r in chosen + s:
        if len(out) >= PICK: break
        if r["id"] not in [o["id"] for o in out] and r["id"] not in have: out.append(r)
    return out

def collect(a):
    fn = os.path.join(RAW, f"{a['platform']}_{a['handle']}.json")
    prev = json.load(open(fn, encoding="utf-8")) if os.path.exists(fn) else None
    rows, err = listing(a)
    if not rows:
        log(handle=a["handle"], platform=a["platform"], step="listing", status="fail", err=err); print(a["handle"], "NO LIST", err[-120:]); return False
    med = statistics.median(r["views"] for r in rows)
    # maturity: TikTok via id timestamp; YouTube unknown until -J (checked below)
    elig = []
    for r in rows:
        age = tiktok_age_days(r["id"]) if a["platform"] == "tiktok" else None
        if age is not None and age < MIN_AGE_D: continue
        if a.get("max_dur") and r["duration"] and r["duration"] > a["max_dur"]: continue
        elig.append(r)
    sample = {v["id"]: v for v in (prev or {}).get("videos", [])}
    if prev:  # incremental: only clear outliers that are new since the last listing
        seen = {r["id"] for r in prev.get("listing", [])}
        new = [r for r in elig if r["id"] not in seen and (r["views"] >= 2 * med or r["views"] <= 0.5 * med)][:2]
    else:
        new = pick(elig, med, set())
    for r in new:
        k, e = meta(a, r["id"])
        if not k:
            log(handle=a["handle"], id=r["id"], step="meta", status="fail", err=e); print(a["handle"], r["id"], "META FAIL"); continue
        if k.get("upload_date"):
            age = (datetime.date.today() - datetime.datetime.strptime(k["upload_date"], "%Y%m%d").date()).days
            if age < MIN_AGE_D:
                log(handle=a["handle"], id=r["id"], step="meta", status="skipped_immature", age_d=age); continue
        k["sampled_on"] = time.strftime("%Y-%m-%d"); k["listed_rank"] = sorted(rows, key=lambda x: -x["views"]).index(r) + 1
        sample[r["id"]] = k
        time.sleep(1.5)
    # refresh views on the stored sample from the listing where present (keeps the latest public count)
    lv = {r["id"]: r["views"] for r in rows}
    acct = {**a, "collected": time.strftime("%Y-%m-%d"), "listed_n": len(rows), "median_views_listed": med,
            "listing": rows, "videos": list(sample.values()), "listing_views_refreshed": {i: lv[i] for i in sample if i in lv}}
    json.dump(acct, open(fn, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    log(handle=a["handle"], platform=a["platform"], step="collect", status="ok", listed=len(rows), sampled=len(sample), added=len(new))
    print(a["handle"], "ok listed", len(rows), "median", med, "sample", len(sample), "added", len(new), flush=True)
    return True

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    accts = json.load(open(os.path.join(S, "accounts.json"), encoding="utf-8"))["accounts"]
    want = set(sys.argv[1:])
    for a in accts:
        if want and a["handle"] not in want: continue
        ok = False
        for attempt in (1, 2):
            try: ok = collect(a)
            except Exception as e: print(a["handle"], "ACCOUNT FAIL", repr(e)[:160]); log(handle=a["handle"], step="collect", status="exception", err=repr(e)[:300])
            if ok: break
            time.sleep(45)
        time.sleep(12)
