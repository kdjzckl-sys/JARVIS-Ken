import sys, re, html, time, urllib.parse
import requests
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
      "Accept-Language": "en-US,en;q=0.9"}
s = requests.Session(); s.headers.update(UA)
for q in sys.argv[1:]:
    try:
        r = s.get("https://www.bing.com/search", params={"q": q, "count": "10", "setlang": "en-US", "cc": "US"}, timeout=30)
        blocks = re.findall(r'<li class="b_algo"(.*?)</li>', r.text, re.S)
        print("=== ", q, "| status", r.status_code, "| n", len(blocks))
        for b in blocks[:8]:
            m = re.search(r'<h2[^>]*>\s*<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', b, re.S)
            if not m:
                continue
            url = html.unescape(m.group(1)); t = html.unescape(re.sub('<[^>]+>', '', m.group(2)))
            mu = re.search(r'[?&]u=a1([^&]+)', url)
            if mu:
                import base64
                enc = mu.group(1); enc += '=' * (-len(enc) % 4)
                try:
                    url = base64.urlsafe_b64decode(enc).decode('utf-8', 'replace')
                except Exception:
                    pass
            sn = re.search(r'<p[^>]*>(.*?)</p>', b, re.S)
            sn = html.unescape(re.sub('<[^>]+>', '', sn.group(1)))[:170] if sn else ''
            print("  -", url[:120], "|", t[:70], "|", sn)
    except Exception as e:
        print("=== ", q, "ERR", e)
    time.sleep(1.2)
