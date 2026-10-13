"""Cheap handle check before spending a yt-dlp listing call. Public profile HTML only, no login, no cookies.
usage: py -I probe.py tiktok h1 h2 ...   |   py -I probe.py youtube H1 H2 ...
Prints one line per handle: followers / video count / nickname / bio for TikTok; channel title + subscriber text for YouTube.
Appends every result to probe_log.jsonl so sources.md can cite it."""
import json, os, re, sys, time, urllib.request
sys.stdout.reconfigure(encoding="utf-8")
S = os.path.dirname(os.path.abspath(__file__))
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})
    return urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")

def tiktok(h):
    html = get(f"https://www.tiktok.com/@{h}")
    g = lambda pat: (re.search(pat, html) or [None, None])[1]
    return {"followers": g(r'"followerCount":(\d+)'), "videos": g(r'"videoCount":(\d+)'),
            "nickname": g(r'"nickname":"([^"]{0,80})"'), "bio": (g(r'"signature":"([^"]{0,160})"') or "")}

def youtube(h):
    html = get(f"https://www.youtube.com/@{h}")
    g = lambda pat: (re.search(pat, html) or [None, None])[1]
    return {"title": g(r'<meta property="og:title" content="([^"]{0,120})"'),
            "subs": g(r'"(?:subscriberCountText|metadataParts)".{0,200}?"content":"([^"]{0,40}subscribers?)"') or g(r'([\d.,]+[KM]? subscribers)'),
            "desc": (g(r'<meta property="og:description" content="([^"]{0,200})"') or "")}

if __name__ == "__main__":
    plat = sys.argv[1]
    for h in sys.argv[2:]:
        try:
            r = tiktok(h) if plat == "tiktok" else youtube(h)
        except Exception as e:
            r = {"error": repr(e)[:120]}
        r.update(platform=plat, handle=h, t=time.strftime("%Y-%m-%d %H:%M"))
        print(json.dumps(r, ensure_ascii=False))
        open(os.path.join(S, "probe_log.jsonl"), "a", encoding="utf-8").write(json.dumps(r, ensure_ascii=False) + "\n")
        time.sleep(3)
