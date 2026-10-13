"""Re-fetch cover images that failed during collect.py (network blips). Uses the cover URL already in raw/.
usage: py -I retry_thumbs.py <platform>_<handle> ..."""
import json, os, sys, time, urllib.request
sys.stdout.reconfigure(encoding="utf-8")
S = os.path.dirname(os.path.abspath(__file__))
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
for name in sys.argv[1:]:
    p = os.path.join(S, "raw", name + ".json"); a = json.load(open(p, encoding="utf-8")); h = a["handle"]; fixed = miss = 0
    for v in a["videos"]:
        f = os.path.join(S, "thumbs", f"{h}_{v['id']}.img")
        if os.path.exists(f) and os.path.getsize(f) > 0: continue
        try:
            d = urllib.request.urlopen(urllib.request.Request(v["thumbnail"], headers={"User-Agent": UA}), timeout=30).read()
            open(f, "wb").write(d); v["thumb_ok"] = True; fixed += 1
        except Exception as e:
            miss += 1; print("still failing", v["id"], repr(e)[:80])
        time.sleep(0.5)
    json.dump(a, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(name, "fixed", fixed, "still missing", miss)
