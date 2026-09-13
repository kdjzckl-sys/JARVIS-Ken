import json,glob,csv,re,sys,os
STOP={'llc','inc','corp','corporation','company','co','group','the','of','and','&','ltd','lp','llp','pc','pa','agency','agencies','services','service','associates','real','estate','realty','properties','property','management','partners','title','abstract','settlement','settlements','escrow','holdings','enterprises','team','network','advisors','solutions','nj','ny','new','jersey','york'}
def norm(s):
    s=(s or '').lower()
    s=re.sub(r'\(.*?\)',' ',s)
    s=re.sub(r'[^a-z0-9 ]',' ',s)
    return ' '.join(s.split())
def toks(s):
    return frozenset(w for w in norm(s).split() if w not in STOP and len(w)>1)
corpus=[]  # (raw, source)
d=json.load(open('areas/auctus/lambo/deals.json',encoding='utf-8'))
rows=d if isinstance(d,list) else d.get('deals',d)
if isinstance(rows,dict): rows=list(rows.values())
for r in rows:
    corpus.append((r.get('title') or '', 'deals.json'))
for f in glob.glob('JARVIS/wiki/raw/agents/bmw/*.csv'):
    try:
        with open(f,newline='',encoding='utf-8-sig',errors='replace') as fh:
            for row in csv.DictReader(fh):
                c=(row.get('company') or row.get('Company') or '').strip()
                if c: corpus.append((c,os.path.basename(f)))
    except Exception as e:
        print('ERR',f,e)
idx_exact={}; idx_stem={}; idx_tok={}
for c,src in corpus:
    idx_exact.setdefault(norm(c),set()).add((c,src))
    stem=norm(c).replace(' ','')
    idx_stem.setdefault(stem,set()).add((c,src))
    t=toks(c)
    if t: idx_tok.setdefault(t,set()).add((c,src))
print('corpus rows',len(corpus),'unique norm',len(idx_exact))
def check(name):
    out=[]
    n=norm(name); st=n.replace(' ',''); t=toks(name)
    if n in idx_exact: out.append(('EXACT',list(idx_exact[n])[:3]))
    if st in idx_stem: out.append(('STEM',list(idx_stem[st])[:3]))
    if t:
        for kt,v in idx_tok.items():
            if kt==t:
                out.append(('TOKEQ',list(v)[:2]))
            elif t<=kt or kt<=t:
                # Suppress degenerate subset hits: if either side collapses to a
                # single generic token after stopwording, the overlap is an artifact
                # (e.g. corpus row "New Jersey Mortgage Services" -> {mortgage},
                # which is a subset of every mortgage company name in existence).
                if min(len(kt),len(t))<2: continue
                out.append(('SUBSET',list(v)[:2]))
    return out
if __name__=='__main__':
    for name in sys.argv[1:]:
        r=check(name)
        print(('DUP ' if r else 'NEW ')+name+' | '+ (json.dumps(r,ensure_ascii=False)[:400] if r else ''))
