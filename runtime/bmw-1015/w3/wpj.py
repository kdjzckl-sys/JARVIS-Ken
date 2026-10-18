"""Usage: python wpj.py file.json  -> date | title | link | short content for WP REST lists."""
import sys, json, re, html as H
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
d = json.load(open(sys.argv[1], encoding='utf-8', errors='replace'))
if isinstance(d, dict):
    print(str(d)[:500]); sys.exit()
for x in d:
    t = H.unescape(re.sub('<[^>]+>', ' ', x.get('title', {}).get('rendered', '')))
    c = H.unescape(re.sub('<[^>]+>', ' ', x.get('content', {}).get('rendered', '') or x.get('excerpt', {}).get('rendered', '')))
    c = re.sub(r'\s+', ' ', c)[:220]
    print(x.get('date', '')[:10], '|', t.strip(), '|', x.get('link'), '|', c)
    if 'acf' in x and x['acf']:
        print('   acf:', str(x['acf'])[:200])
