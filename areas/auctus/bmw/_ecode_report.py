import json,re
from _county_map import COUNTIES
import unicodedata
d=json.load(open('_ecode_sweep_out.json'))
# build town->county
t2c={}
for c,s in COUNTIES.items():
    toks=s.split()
    # multiword handled by longest-match on the name string
for c,s in COUNTIES.items():
    for name in re.findall(r'[A-Z][\w\-]*(?:\s(?:Park|Lakes|Ridge|Brook|Grove|Falls|Heights|Beach|Hill|Hills|Haven|Bank|Branch|Amboy|Brunswick|Plainfield|River|Fells|Lawn|City|Highlands|Rutherford|Arlington|Tappan|Saddle River|Caldwell|Orange|Ferry|Milford|Lake|Bound Brook|Girt|Como|Arbour|Neck|Silver|Freehold|Plains|Olive|Arlington))*',s):
        pass
# simpler: exact token-window match against known multi-word list
MULTI={}
for c,s in COUNTIES.items():
    for n in s.split('  '): pass
# fall back: substring test
hits=[]
for muni,rec in d.items():
    if not rec.get('hits'): continue
    nm=re.sub(r'^(Township|Borough|City|Town|Village) of ','',muni)
    county=None
    for c,s in COUNTIES.items():
        if re.search(r'(?:^|\s)'+re.escape(nm)+r'(?:$|\s)',s): county=c;break
    if county: hits.append((county,nm,rec))
hits.sort()
KEY=re.compile(r'certificat|occupanc|property maintenance|construction cod|building and housing|uniform|fee|permit|rental|inspection|housing standards',re.I)
for county,nm,rec in hits:
    rows=[h for h in rec['hits'] if KEY.search(h['subject'])]
    if not rows: continue
    print("### %s -- %s (%s)"%(county,nm,rec['code']))
    for h in sorted(rows,key=lambda x:x['adopted'],reverse=True):
        print("   %s  %-22s %s"%(h['adopted'],h['ord'],h['subject']))
