"""Fetch a URL to a file. Usage: python -I fetch.py <url> <outfile>"""
import sys, urllib.request
url, out = sys.argv[1], sys.argv[2]
req = urllib.request.Request(url, headers={
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/pdf,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.9'})
try:
    with urllib.request.urlopen(req, timeout=90) as r:
        data = r.read()
        ct = r.headers.get('Content-Type')
        final = r.geturl()
    open(out, 'wb').write(data)
    print(len(data), ct, final)
except Exception as e:
    print('ERR', type(e).__name__, e)
