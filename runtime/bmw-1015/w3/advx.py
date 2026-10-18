"""Usage: python advx.py prn3.txt -> for each release URL in file, print the advisor phrases."""
import sys, re, urllib.request, html as H
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126 Safari/537.36'}
urls = []
for line in open(sys.argv[1], encoding='utf-8', errors='replace'):
    m = re.search(r'(https://www\.prnewswire\.com/news-releases/\S+\.html)', line)
    if m and m.group(1) not in urls:
        urls.append(m.group(1))
pat = re.compile(r"([A-Z][A-Za-z0-9&.,'+ -]{2,70}?)(?:,? LLC|,? Inc\.?|,? L\.P\.)?(?: \([^)]*\))? (?:served|serves|acted|acts|is serving|is acting|was) as (?:the )?(?:exclusive |sole |lead |co-)?(?:financial|M&A|investment banking|strategic|sell-side|buy-side)[^.]{0,20}advis", re.S)
pat2 = re.compile(r"([A-Z][A-Za-z0-9&.,'+ -]{2,60}?) (?:is|was) (?:the )?(?:exclusive )?financial advisor", re.S)
for u in urls:
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read().decode('utf-8', 'replace')
    except Exception as e:
        print('ERR', u); continue
    txt = re.sub(r'\s+', ' ', H.unescape(re.sub('<[^>]+>', ' ', re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', r))))
    hits = set(m.group(1).strip()[-60:] for m in pat.finditer(txt)) | set(m.group(1).strip()[-60:] for m in pat2.finditer(txt))
    if hits:
        print(u.split('/')[-1][:90], '=>', ' ;; '.join(sorted(hits)))
