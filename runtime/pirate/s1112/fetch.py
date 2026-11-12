import sys, re, urllib.request, html
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
urls = [l.strip() for l in open(sys.argv[1]) if l.strip() and not l.startswith("#")]
for u in urls:
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36"})
        raw = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "ignore")
    except Exception as e:
        print(f"=== {u}\nERR {e}\n")
        continue
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S | re.I)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    t = re.sub(r"\s+", " ", t)
    title = re.search(r"<title>(.*?)</title>", raw, re.S | re.I)
    print(f"=== {u}\nlen={len(t)} title={html.unescape(title.group(1).strip()) if title else ''}")
    tms = re.findall(r"[^.]{0,80}(?:Senior Vice President|First Vice President|Managing Director|Executive Director|Wealth Management Advisor|Private Wealth Advisor|Portfolio Manager|Branch Manager|Associate Vice President|Senior Portfolio)[^.]{0,80}", t)
    print("  TITLE-CTX: " + (" || ".join(x.strip() for x in tms[:3]) if tms else "(none)"))
    hits = list(re.finditer(r"Seton Hall|Stillman", t))
    if not hits:
        print("  (no Seton Hall string)")
    last = -1000
    for m in hits:
        if m.start() - last < 300:
            continue
        last = m.start()
        s = max(0, m.start() - 320)
        print("  ..." + t[s:m.end() + 220] + "...")
    print()
