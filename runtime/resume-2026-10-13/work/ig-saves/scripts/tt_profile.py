"""Public TikTok profile counts from the SSR HTML (same method as the lab's collect.followers). usage: tt_profile.py h1 h2 ..."""
import re, sys, urllib.request, time
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
sys.stdout.reconfigure(encoding='utf-8')
for h in sys.argv[1:]:
    try:
        html = urllib.request.urlopen(urllib.request.Request(f"https://www.tiktok.com/@{h}", headers={'User-Agent': UA}), timeout=30).read().decode('utf-8', 'replace')
        g = lambda k: (re.search(r'"%s":(\d+)' % k, html) or [None, None])[1]
        print(h, 'followers', g('followerCount'), 'videos', g('videoCount'), 'hearts', g('heartCount'), 'status', (re.search(r'"statusCode":(\d+)', html) or [None,None])[1])
    except Exception as e:
        print(h, 'ERR', repr(e)[:120])
    time.sleep(3)
