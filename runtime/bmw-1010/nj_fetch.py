"""Fetch a URL to a file. Usage: python nj_fetch.py <url> <outfile>"""
import sys, urllib.request
url, out = sys.argv[1], sys.argv[2]
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36'})
with urllib.request.urlopen(req, timeout=90) as r:
    data = r.read()
    ct = r.headers.get('Content-Type')
open(out, 'wb').write(data)
print(len(data), ct)
