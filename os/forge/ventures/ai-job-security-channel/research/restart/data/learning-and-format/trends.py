"""Google Trends interest-over-time via the public explore endpoints (no login). MEASURED.
Values are relative (0-100) within each comparison set; ratios inside a set are meaningful,
across sets they are not. Usage: py -3 -I trends.py <outdir>"""
import json, sys, time, urllib.parse, urllib.request, http.cookiejar, datetime

OUT = sys.argv[1]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
cj = http.cookiejar.CookieJar()
op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
op.addheaders = [("User-Agent", UA), ("Accept-Language", "en-US,en;q=0.9")]
op.open("https://trends.google.com/trends/?geo=US", timeout=20).read()

SETS = [
    ("yt", "today 5-y", ["excel tutorial", "chatgpt tutorial", "power bi tutorial", "sql tutorial", "ai tutorial"]),
    ("yt", "today 5-y", ["how to use chatgpt", "how to use ai", "how to use copilot", "how to use claude", "how to use gemini"]),
    ("yt", "today 5-y", ["excel formulas", "chatgpt excel", "copilot excel", "excel ai"]),
    ("yt", "today 5-y", ["will ai take my job", "how to use ai", "ai skills", "learn ai"]),
    ("yt", "today 5-y", ["prompt engineering", "ai agents", "chatgpt tutorial", "claude code"]),
    ("web", "today 5-y", ["how to use chatgpt", "how to use ai", "how to use copilot", "how to use claude", "how to use gemini"]),
    ("web", "today 5-y", ["ai skills", "ai literacy", "ai course", "prompt engineering"]),
    ("web", "today 5-y", ["pivot table", "vlookup", "xlookup", "chatgpt excel", "copilot excel"]),
    ("web", "today 5-y", ["resume", "chatgpt resume", "ai resume"]),
]

if len(sys.argv) > 2 and sys.argv[2] == "set2":
    SETS = [
        ("yt", "today 5-y", ["excel tutorial", "how to use ai", "resume tips", "will ai take my job"]),
        ("yt", "today 5-y", ["pivot table", "copilot excel", "excel ai", "chatgpt excel"]),
        ("web", "today 5-y", ["will ai take my job", "jobs ai can't replace", "ai proof jobs", "how to use ai"]),
        ("yt", "today 5-y", ["cover letter", "ai cover letter", "chatgpt cover letter"]),
        ("yt", "today 5-y", ["bookkeeping", "quickbooks tutorial", "ai bookkeeping", "ai accounting"]),
    ]

def fetch(prop, tf, kws):
    req = {"comparisonItem": [{"keyword": k, "geo": "US", "time": tf} for k in kws], "category": 0,
           "property": "youtube" if prop == "yt" else ""}
    url = "https://trends.google.com/trends/api/explore?" + urllib.parse.urlencode({"hl": "en-US", "tz": "300", "req": json.dumps(req)})
    raw = op.open(url, timeout=25).read().decode("utf-8")
    ex = json.loads(raw[raw.index("{"):])
    w = [x for x in ex["widgets"] if x["id"] == "TIMESERIES"][0]
    url2 = "https://trends.google.com/trends/api/widgetdata/multiline?" + urllib.parse.urlencode({"hl": "en-US", "tz": "300", "req": json.dumps(w["request"]), "token": w["token"]})
    raw2 = op.open(url2, timeout=25).read().decode("utf-8")
    js = json.loads(raw2[raw2.index("{"):])
    return js["default"]["timelineData"]

res = {"measured_at": datetime.datetime.now().isoformat(timespec="seconds"), "geo": "US", "sets": []}
for prop, tf, kws in SETS:
    rec = {"property": prop, "timeframe": tf, "keywords": kws}
    for attempt in range(3):
        try:
            tl = fetch(prop, tf, kws)
            rec["points"] = [{"t": p["formattedTime"], "v": p["value"]} for p in tl]
            break
        except Exception as e:
            rec["error"] = repr(e)[:200]
            time.sleep(8)
    res["sets"].append(rec)
    time.sleep(4)

suffix = "_set2" if len(sys.argv) > 2 else ""
with open(f"{OUT}/trends_raw{suffix}.json", "w", encoding="utf-8") as f:
    json.dump(res, f, indent=1)
sys.exit(0)

for s in res["sets"]:
    print(f"== [{s['property']}] {s['timeframe']} {s['keywords']} err={s.get('error') if 'points' not in s else None}")
    pts = s.get("points")
    if not pts:
        continue
    n = len(pts)
    last = pts[-52:] if n >= 104 else pts[-n // 2:]
    prev = pts[-104:-52] if n >= 104 else pts[: n // 2]
    for i, k in enumerate(s["keywords"]):
        a = sum(p["v"][i] for p in last) / len(last)
        b = sum(p["v"][i] for p in prev) / len(prev)
        allv = [p["v"][i] for p in pts]
        pk = max(range(n), key=lambda j: allv[j])
        yoy = f"{(a / b - 1) * 100:+.0f}%" if b > 0 else "n/a (prior=0)"
        print(f"  {k:25s} last52w avg={a:5.1f} prior52w avg={b:5.1f} YoY={yoy:>8s} peak={pts[pk]['t']} latest={allv[-1]}")
