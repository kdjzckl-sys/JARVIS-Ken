import sys, re, html, time, urllib.parse
import requests
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"}
s = requests.Session(); s.headers.update(UA)
for q in sys.argv[1:]:
    try:
        r = s.post("https://html.duckduckgo.com/html/", data={"q": q}, timeout=30)
        items = re.findall(r'<a rel="nofollow" class="result__a" href="(.*?)">(.*?)</a>.*?<a class="result__snippet"[^>]*>(.*?)</a>', r.text, re.S)
        print("=== ", q, "| status", r.status_code, "| n", len(items))
        for href, title, snip in items[:8]:
            m = re.search(r'uddg=([^&]+)', href)
            url = urllib.parse.unquote(m.group(1)) if m else href
            t = html.unescape(re.sub('<[^>]+>', '', title))
            sn = html.unescape(re.sub('<[^>]+>', '', snip))[:160]
            print("  -", url, "|", t[:80], "|", sn)
    except Exception as e:
        print("=== ", q, "ERR", e)
    time.sleep(1.5)
