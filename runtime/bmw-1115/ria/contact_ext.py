import re, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
for fn in sys.argv[1:]:
    t = open(fn, encoding='utf-8', errors='replace').read()
    t = re.sub(r'<[^>]+>', ' ', t)
    t = re.sub(r'\s+', ' ', t)
    i = t.find('Media Contact')
    if i < 0:
        i = t.find('Contacts')
    print(fn, '::', t[i:i + 300] if i >= 0 else 'no contact block')
