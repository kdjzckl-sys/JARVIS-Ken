import sys, re
# usage: python -I ria_ext.py <advdir> crd...
d = sys.argv[1]
for crd in sys.argv[2:]:
    t = open('%s/%s.txt' % (d, crd), encoding='utf-8', errors='replace').read()
    m = re.search(r'Telephone number at this location:\s*([0-9\-\(\) ]{10,16})', t)
    ph = m.group(1).strip() if m else '?'
    w = re.findall(r'(?:https?://|www\.)[^\s]+', t[:60000])
    w = [x for x in w if 'sec.gov' not in x and 'adviserinfo' not in x][:2]
    a = t.find('FULL LEGAL NAME', t.find('Direct Owners and Executive Officers'))
    b = t.find('Schedule B', a)
    blk = t[a:b if b > 0 else a + 6000]
    ppl = []
    L = blk.split(chr(10))
    for i, ln in enumerate(L):
        s = re.sub(r'\s+', ' ', ln.strip())
        nx = re.sub(r'\s+', ' ', L[i + 1].strip())[:22] if i + 1 < len(L) else ''
        if ' I ' in (' ' + s + ' ') and re.search(r'CHIEF|PRESIDENT|CEO|MANAGING|PARTNER|DIRECTOR|COO|FOUNDER|PRINCIPAL|CHAIR|EXECUTIVE|SECRETARY|TREAS|OWNER|MEMBER|MANAGER|CCO|CFO', s, re.I):
            ppl.append(re.sub(r' (NA|[A-F]) [YN] [YN].*', '', s)[:70] + ' | ' + nx)
    print('##', crd, ph, ' '.join(w))
    for p in ppl[:6]:
        print('   ', p)
