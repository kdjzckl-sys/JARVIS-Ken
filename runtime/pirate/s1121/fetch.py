"""pirate 2026-11-21: fetch public pages, print text around each 'Seton Hall' mention.
Usage: py -3 -I fetch.py <url> [<url> ...]   (read-only; no login, no LinkedIn)"""
import html
import re
import sys
import urllib.request

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"
TAG = re.compile(r"<[^>]+>")
SCRIPT = re.compile(r"(?is)<(script|style|noscript).*?</\1>")
WS = re.compile(r"\s+")

for url in sys.argv[1:]:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        raw = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "ignore")
    except Exception as e:  # noqa: BLE001
        print("=====", url, "ERROR", e)
        continue
    text = WS.sub(" ", html.unescape(TAG.sub(" ", SCRIPT.sub(" ", raw))))
    hits = [m.start() for m in re.finditer(r"Seton Hall", text)]
    print("=====", url, "chars", len(text), "SHU hits", len(hits))
    for h in hits[:4]:
        print("  ...", text[max(0, h - 650): h + 250])
