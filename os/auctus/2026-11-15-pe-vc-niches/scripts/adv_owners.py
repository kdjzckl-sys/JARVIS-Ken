import sys, re, os

d = sys.argv[1]
samples = []
for fn in sys.argv[2:]:
    for line in open(fn, encoding='utf-8'):
        parts = line.strip().split('|')
        if len(parts) >= 4:
            samples.append(parts)

for crd, st, name, raum in samples:
    p = os.path.join(d, crd + '.txt')
    if not os.path.exists(p):
        print('MISSING', crd, name)
        continue
    txt = open(p, encoding='utf-8', errors='replace').read()
    a = txt.find('Schedule A' + chr(10) + 'Direct Owners')
    if a < 0:
        a = txt.find('Direct Owners and Executive Officers')
    b = txt.find('Schedule D', a + 10)
    block = txt[a:b] if a >= 0 else ''
    lines = block.split(chr(10))
    ent = []
    for ln in lines:
        s = ln.strip()
        if re.search(r'\s(DE|FE)\s', ' ' + s + ' ') and not s.startswith('4.') and 'DE/FE/I' not in s and 'domestic entity' not in s:
            ent.append(re.sub(r'\s+', ' ', s)[:150])
    ctl = '10A=Y' if re.search(r'control your management or policies\?\s*\n?\s*Yes', txt) else ''
    print('==', crd, st, name, 'RAUM$M', raum, ctl)
    for e in ent[:8]:
        print('    ', e)
