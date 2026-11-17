import sys, re, urllib.request, html
# Fetch public profile pages and print Seton Hall / education context. Declared browser UA, read-only.
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
for u in sys.argv[1:]:
    try:
        raw = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=30).read().decode('utf-8', 'ignore')
    except Exception as e:
        print('##', u, 'ERR', str(e)[:80])
        continue
    t = re.sub(r'<script[^>]*>.*?</script>', ' ', raw, flags=re.S)
    t = re.sub(r'<style[^>]*>.*?</style>', ' ', t, flags=re.S)
    t = html.unescape(re.sub(r'\s+', ' ', t))
    t2 = re.sub(r'<[^>]+>', ' | ', t)
    t2 = re.sub(r'( \| )+', ' | ', t2)
    print('##', u, len(raw))
    ti = re.search(r'<title>(.*?)</title>', t)
    print('TITLE:', ti.group(1)[:150] if ti else None)
    for m in list(re.finditer(r'Seton Hall|Stillman', t2))[:4]:
        print('  ..', t2[max(0, m.start() - 350):m.end() + 220])
    for kw in ['Education', 'Vice President', 'Managing Director', 'Financial Advisor', 'Wealth']:
        i = t2.find(kw)
        if i >= 0:
            print('  [' + kw + ']', t2[i:i + 220])
