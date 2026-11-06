"""Read public YouTube channel /videos pages (Latest and Popular tabs) and extract per-video
title, duration, view text, age text. MEASURED, public pages only, no login.
Usage: py -3 -I yt.py <outdir> handle1 handle2 ..."""
import json, re, sys, time, urllib.request, datetime

sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
OUT = sys.argv[1]
HANDLES = sys.argv[2:]

def get(url, data=None, headers=None):
    h = {"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"}
    if headers:
        h.update(headers)
    req = urllib.request.Request(url, data=data, headers=h)
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8", "replace")

def extract_initial(html):
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", html, re.S)
    if not m:
        m = re.search(r"ytInitialData\"?\]? = (\{.*?\});", html, re.S)
    return json.loads(m.group(1)) if m else None

def walk(o, key):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key:
                yield v
            yield from walk(v, key)
    elif isinstance(o, list):
        for x in o:
            yield from walk(x, key)

def txt(x):
    if not x:
        return None
    if isinstance(x, str):
        return x
    if "simpleText" in x:
        return x["simpleText"]
    if "runs" in x:
        return "".join(r.get("text", "") for r in x["runs"])
    if "content" in x:
        return x["content"]
    return None

def videos_from(data):
    out = []
    for vr in walk(data, "videoRenderer"):
        out.append({"id": vr.get("videoId"), "title": txt(vr.get("title")), "length": txt(vr.get("lengthText")),
                    "views": txt(vr.get("viewCountText")), "age": txt(vr.get("publishedTimeText"))})
    if out:
        return out
    for lv in walk(data, "lockupViewModel"):
        s = json.dumps(lv)
        title = None
        t = list(walk(lv, "title"))
        for c in t:
            tt = txt(c) if isinstance(c, dict) else c
            if tt:
                title = tt
                break
        length = None
        for b in walk(lv, "thumbnailBadgeViewModel"):
            length = b.get("text")
        rows = [txt(p.get("text")) for p in walk(lv, "metadataParts") for p in (p if isinstance(p, list) else [p]) if isinstance(p, dict)]
        out.append({"id": lv.get("contentId"), "title": title, "length": length, "meta": rows})
    return out

def secs(l):
    if not l or ":" not in l:
        return None
    p = [int(x) for x in l.split(":") if x.isdigit()]
    s = 0
    for x in p:
        s = s * 60 + x
    return s

def views_num(v):
    if not v:
        return None
    m = re.search(r"([\d,.]+)\s*([KMB]?)", v.replace(",", ""))
    if not m:
        return None
    n = float(m.group(1))
    return int(n * {"": 1, "K": 1e3, "M": 1e6, "B": 1e9}[m.group(2)])

result = {"measured_at": datetime.datetime.now().isoformat(timespec="seconds"), "channels": {}}
for h in HANDLES:
    rec = {"handle": h}
    try:
        html = get(f"https://www.youtube.com/@{h}/videos")
        m = re.search(r'([\d.]+[KM]?) subscribers', html)
        rec["subs"] = m.group(1) if m else None
        m = re.search(r'([\d,]+) videos', html)
        rec["video_count"] = m.group(1) if m else None
        data = extract_initial(html)
        rec["latest"] = videos_from(data) if data else []
        # Popular chip: find continuation token for the "Popular" chip
        key = re.search(r'"INNERTUBE_API_KEY":"([^"]+)"', html)
        ver = re.search(r'"INNERTUBE_CLIENT_VERSION":"([^"]+)"', html)
        tok = None
        for chip in walk(data, "chipViewModel"):
            if chip.get("text") == "Popular":
                for c in walk(chip, "continuationCommand"):
                    tok = c.get("token")
        if not tok:
            for li in walk(data, "listItemViewModel"):
                if isinstance(li.get("title"), dict) and li["title"].get("content") == "Popular":
                    for c in walk(li, "continuationCommand"):
                        tok = c.get("token")
        if not tok:
            for chip in walk(data, "chipCloudChipRenderer"):
                if txt(chip.get("text")) == "Popular":
                    for c in walk(chip, "continuationCommand"):
                        tok = c.get("token")
        if tok and key and ver:
            body = json.dumps({"context": {"client": {"clientName": "WEB", "clientVersion": ver.group(1), "hl": "en", "gl": "US"}}, "continuation": tok}).encode()
            pj = json.loads(get(f"https://www.youtube.com/youtubei/v1/browse?key={key.group(1)}", data=body, headers={"Content-Type": "application/json"}))
            rec["popular"] = videos_from(pj)
        else:
            rec["popular"] = []
            rec["popular_note"] = "no Popular chip token found"
    except Exception as e:
        rec["error"] = repr(e)[:200]
    result["channels"][h] = rec
    time.sleep(1.0)

tag = HANDLES[0] if len(HANDLES) == 1 else "batch_" + HANDLES[0]
with open(f"{OUT}/yt_raw_{tag}.json", "w", encoding="utf-8") as f:
    json.dump(result, f, indent=1, ensure_ascii=False)

def stats(vs):
    ss = sorted(x for x in (secs(v.get("length")) for v in vs) if x)
    if not ss:
        return "n/a"
    med = ss[len(ss) // 2]
    return f"n={len(ss)} median={med//60}:{med%60:02d} min={ss[0]//60}:{ss[0]%60:02d} max={ss[-1]//60}:{ss[-1]%60:02d}"

for h, r in result["channels"].items():
    print(f"== {h} subs={r.get('subs')} videos={r.get('video_count')} err={r.get('error')}")
    print("  latest:", stats(r.get("latest", [])))
    print("  popular:", stats(r.get("popular", [])), r.get("popular_note", ""))
    for v in (r.get("popular") or [])[:6]:
        print("   P", v.get("length"), "|", v.get("views") or v.get("meta"), "|", (v.get("title") or "")[:90])
