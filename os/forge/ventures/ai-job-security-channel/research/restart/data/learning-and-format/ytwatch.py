"""Two modes, public pages only, MEASURED.
  search <out.json> "query1" "query2" ...   -> top results (title, channel, views, length) per query
  watch  <out.json> <in.json|ids...>          -> per video: title, author, lengthSeconds, viewCount, publishDate,
                                               chapters parsed from description, practice-file signals
"""
import json, re, sys, time, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding="utf-8")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read().decode("utf-8", "replace")

def jblob(html, var):
    m = re.search(var + r" = (\{.*?\});(?:var |</script>)", html, re.S)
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
    return None

mode, out = sys.argv[1], sys.argv[2]
res = {}
if mode == "search":
    for q in sys.argv[3:]:
        html = get("https://www.youtube.com/results?" + urllib.parse.urlencode({"search_query": q, "hl": "en", "gl": "US"}))
        d = jblob(html, r"var ytInitialData")
        rows = []
        for vr in walk(d, "videoRenderer"):
            rows.append({"id": vr.get("videoId"), "title": txt(vr.get("title")), "channel": txt(vr.get("ownerText")),
                         "views": txt(vr.get("viewCountText")), "length": txt(vr.get("lengthText")), "age": txt(vr.get("publishedTimeText"))})
        res[q] = rows[:12]
        print(f"## {q}")
        for r in rows[:10]:
            print(f"   {r['length']} | {r['views']} | {r['age']} | {r['channel']} | {r['title']}")
        time.sleep(1.2)
else:
    ids = sys.argv[3:]
    TS = re.compile(r"^\s*[\(\[]?((?:\d{1,2}:)?\d{1,2}:\d{2})[\)\]]?\s*[-–—:|]?\s*(.+)$")
    for vid in ids:
        try:
            html = get(f"https://www.youtube.com/watch?v={vid}&hl=en")
            p = jblob(html, r"var ytInitialPlayerResponse")
            vd = p.get("videoDetails", {}) if p else {}
            mf = (p or {}).get("microformat", {}).get("playerMicroformatRenderer", {})
            desc = vd.get("shortDescription", "")
            chapters = []
            for line in desc.splitlines():
                m = TS.match(line)
                if m:
                    chapters.append([m.group(1), m.group(2).strip()[:80]])
            low = desc.lower()
            signals = [w for w in ("practice file", "download", "workbook", "exercise file", "sample file", "follow along", "template", "free file", "cheat sheet", "prompt") if w in low]
            rec = {"title": vd.get("title"), "author": vd.get("author"), "lengthSeconds": int(vd.get("lengthSeconds", 0) or 0),
                   "viewCount": int(vd.get("viewCount", 0) or 0), "publishDate": mf.get("publishDate"), "chapters": chapters,
                   "desc_signals": signals}
            res[vid] = rec
            L = rec["lengthSeconds"]
            print(f"## {vid} | {rec['author']} | {rec['title']} | {L//60}:{L%60:02d} | {rec['viewCount']:,} views | {rec['publishDate']}")
            print(f"   signals: {signals}")
            for c in chapters[:20]:
                print(f"   {c[0]}  {c[1]}")
        except Exception as e:
            res[vid] = {"error": repr(e)[:200]}
            print("## ", vid, "ERR", repr(e)[:200])
        time.sleep(1.0)
json.dump(res, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
