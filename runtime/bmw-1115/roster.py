import csv, re, sys, json
sys.path.insert(0,'../bmw-nightly')
STOP = {"llc","inc","lp","l","p","corp","corporation","co","company","the","group","securities","capital","partners","financial","services","management","advisors","llp","ltd","and","of","investments","investment","markets"}
def stem(n):
    n=re.sub(r"[^a-z0-9 ]"," ",n.lower()); return " ".join(t for t in n.split() if t not in STOP)
names=[l.strip() for l in open('../bmw-nightly/corpus-names.txt',encoding='utf-8') if l.strip()]
cstems={stem(n) for n in names}; clow={n.lower() for n in names}
f=open('ia/IA_SEC_-_FIRM_ROSTER_FOIA_DOWNLOAD_-_34688412.CSV',encoding='latin-1')
r=csv.reader(f); h=next(r); ix={x:i for i,x in enumerate(h)}
def g(row,k): return row[ix[k]].strip()
def num(s):
    try: return int(float(s.replace(',','')))
    except: return 0
out=[]
for row in r:
    st=g(row,'Main Office State')
    if st not in ('NJ','NY'): continue
    emp=num(g(row,'5A'))
    if emp<25 or emp>600: continue
    hnw=num(g(row,'5D(b)(1)')); ind=num(g(row,'5D(a)(1)'))
    pb=g(row,'Primary Business Name'); ln=g(row,'Legal Name')
    dup = pb.lower() in clow or ln.lower() in clow or stem(pb) in cstems or stem(ln) in cstems
    aum=num(g(row,'5F(2)(c)'))
    out.append(dict(crd=g(row,'Organization CRD#'),name=pb,legal=ln,st=st,city=row[ix['Main Office State']-2].strip() if False else '',phone=g(row,'Main Office Telephone Number'),emp=emp,adv_emp=num(g(row,'5B(1)')),hnw=hnw,ind=ind,aum=aum,web=g(row,'Website Address'),dup=dup,filed=g(row,'Latest ADV Filing Date')))
json.dump(out,open('roster.json','w'),indent=0)
w=[o for o in out if (o['hnw']+o['ind'])>=100]
print('NJ/NY 25-600:',len(out),' wealth-shaped (>=100 indiv/HNW clients):',len(w),' dup:',sum(o['dup'] for o in w))
print('NJ',sum(o['st']=='NJ' for o in w),'NY',sum(o['st']=='NY' for o in w))
